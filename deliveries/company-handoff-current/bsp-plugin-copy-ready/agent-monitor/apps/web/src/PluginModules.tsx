import {useCallback,useEffect,useRef,useState,type ReactNode} from 'react';
import {api,type Data} from './api';

type Props={active:boolean;modules:Data[];onChange:(modules:Data[])=>void;onRemove:(index:number)=>void;targets?:(module:Data,index:number)=>ReactNode};

type Candidate = {stable_key:string; name:string; group:'boot'|'main'; target_paths:string[]};
type Catalog = {version:number; modules:Candidate[]};
const catalogPath = '/config/modules';

function readCatalog(value:Data):Catalog {
  const valid = value && Number.isSafeInteger(value.version) && value.version >= 0
    && Array.isArray(value.modules) && value.modules.every((m:Data) =>
      m && typeof m.stable_key === 'string' && m.stable_key.trim()
      && typeof m.name === 'string' && m.name.trim() && ['boot','main'].includes(m.group)
      && Array.isArray(m.target_paths) && m.target_paths.every((path:unknown) => typeof path === 'string'));
  if (!valid) throw Error('플러그인 모듈 목록 형식을 확인하세요.');
  return {version:value.version, modules:value.modules};
}

function describeRefresh(before:Catalog|null, after:Catalog):string[] {
  const summary = `후보 ${after.modules.length}개`;
  if (!before) return [`첫 조회 · v${after.version} · ${summary}`, ...after.modules.map(m => m.name)];
  const previous = new Map(before.modules.map(m => [m.stable_key, m]));
  const added:string[] = [], changed:string[] = [], same:string[] = [];
  for (const item of after.modules) {
    const old = previous.get(item.stable_key);
    if (!old) { added.push(item.name); continue; }
    previous.delete(item.stable_key);
    const fields = [];
    if (old.name !== item.name) fields.push(`이름 ${old.name} → ${item.name}`);
    if (old.group !== item.group) fields.push('선행 그룹');
    if (JSON.stringify(old.target_paths) !== JSON.stringify(item.target_paths)) fields.push('대상 경로');
    if (fields.length) changed.push(`${item.name} (${fields.join(', ')})`);
    else same.push(item.name);
  }
  const removed = Array.from(previous.values(), m => m.name);
  const reordered = !added.length && !removed.length && before.modules.some((m,i) => m.stable_key !== after.modules[i].stable_key);
  const lines = [`직전 조회 대비 v${before.version} → v${after.version} · ${summary}`];
  if (reordered) lines.push('후보 표시 순서 변경');
  if (!added.length && !removed.length && !changed.length && !reordered) lines.push('변경 없음');
  for (const [label, names] of [['추가', added], ['변경', changed], ['제거', removed], ['동일', same]] as const) {
    if (names.length) lines.push(`${label} ${names.length}개 · ${names.join(', ')}`);
  }
  return lines;
}

export default function PluginModules({active,modules,onChange,onRemove,targets}:Props){
  const [view,setView] = useState({catalog:null as Catalog|null, error:'', report:[] as string[]});
  const {catalog,error,report} = view;
  const [refreshing,setRefreshing] = useState(false);
  const request = useRef<AbortController|null>(null);
  const manualInput = useRef<HTMLInputElement>(null);
  const [manualName,setManualName]=useState(''),[manualGroup,setManualGroup]=useState<'boot'|'main'>('main');
  const refresh = useCallback(async (manual = false) => {
    if (!manual && (request.current || document.visibilityState === 'hidden')) return;
    // A click gets a fresh response even if an automatic poll is still pending.
    request.current?.abort();
    const controller = new AbortController();
    request.current = controller;
    if (manual) setRefreshing(true);
    const timeout = setTimeout(() => controller.abort(), 10000);
    try {
      const next = readCatalog(await api(catalogPath, {signal:controller.signal, cache:'no-store'}));
      if (request.current !== controller) return;
      setView(prev => ({catalog:next, error:'', report:manual ? describeRefresh(prev.catalog, next) : prev.report}));
    } catch (e) {
      if (request.current !== controller) return;
      const failure = e as Error & {status?:number};
      const message = controller.signal.aborted ? '조회 제한 시간 10초 초과' :
        [failure.status && `HTTP ${failure.status}`, failure.message].filter(Boolean).join(' · ');
      setView(prev => ({...prev, error:message, report:manual ? [`최신화 실패 · ${message}`,
        prev.catalog ? `마지막 조회 v${prev.catalog.version} · 후보 ${prev.catalog.modules.length}개 유지` : '수신한 후보 목록 없음'] : prev.report}));
    } finally {
      clearTimeout(timeout);
      if (request.current === controller) {
        request.current = null;
        if (manual) setRefreshing(false);
      }
    }
  }, []);
  useEffect(()=>{
    if(!active)return;
    setRefreshing(false);
    const poll = () => {void refresh()};
    poll();
    const timer=setInterval(poll,3000);
    document.addEventListener('visibilitychange',poll);
    return()=>{
      request.current?.abort();
      request.current=null;
      clearInterval(timer);
      document.removeEventListener('visibilitychange',poll);
    };
  },[active,refresh]);
  const choices = catalog?.modules || [];
  const name = manualName.trim();
  const duplicate = modules.some(m=>m.name===name||m.stable_key===name);
  const full = modules.length >= 100;
  const used=(choice:Data,index=-1)=>modules.some((module,i)=>i!==index&&(module.stable_key===choice.stable_key||module.name===choice.name));
  function choose(key:string,index?:number){
    const item=choices.find(choice=>choice.stable_key===key);if(!item||error||used(item,index))return;
    const value=structuredClone(item);
    onChange(index===undefined?[...modules,value]:modules.map((module,i)=>i===index?value:module));
  }
  function addManual(){
    if(!name||duplicate||full)return;
    onChange([...modules,{name,group:manualGroup,stable_key:name,target_paths:[]}]);
    setManualName('');
  }
  return <>
    <button type="button" disabled={refreshing} onClick={()=>void refresh(true)}>모듈 목록 최신화</button>
    {(refreshing||report.length>0)&&<div role="status" aria-label="최근 수동 최신화">
      <strong>최근 수동 최신화</strong> · <code>GET /api/v1{catalogPath}</code>
      <div>회사 플러그인 게시 원본 · <code>bsp list_modules --available --json</code> (실행 여부는 회사 측에서 확인)</div>
      {refreshing ? <div>조회 중…</div> : report.map((line,i)=><div key={i}>{line}</div>)}
    </div>}
    {error&&<p role="status" className="error">모듈 목록 조회 실패 · {error}</p>}
    {!catalog&&!error&&<p role="status">플러그인 모듈 목록 확인 중</p>}
    {catalog&&!error&&!choices.length&&<p role="status">플러그인 모듈 후보가 없습니다. 회사 플러그인에서 <code>bsp list_modules --available --json</code> 결과를 게시하면 여기에 표시됩니다. 아래에서 모듈을 직접 추가할 수도 있습니다.</p>}
    <div className="module-config">{modules.map((module,index)=>{
      const current=choices.find(choice=>choice.stable_key===module.stable_key&&choice.name===module.name);
      const value=current?'plugin:'+current.stable_key:'saved';
      return <div key={index}>
        <select name={`module-${index+1}-name`} aria-label={`모듈 ${index+1} 이름`} value={value} disabled={!choices.length||!!error} onChange={e=>choose(e.target.value.slice(7),index)}>
          {!current&&<option value="saved">{module.name} · 기존 선택</option>}
          {choices.map(choice=><option key={choice.stable_key} value={'plugin:'+choice.stable_key} disabled={used(choice,index)}>{choice.name}</option>)}
        </select>
        <select name={`module-${index+1}-group`} aria-label={`모듈 ${index+1} 그룹`} value={module.group} onChange={e=>onChange(modules.map((item,i)=>i===index?{...item,group:e.target.value}:item))}><option value="boot">부트로더 선행 그룹</option><option value="main">나머지 그룹</option></select>
        <select name={`module-${index+1}-prereq`} aria-label={`모듈 ${index+1} 선행 모듈`} value={module.group} onChange={e=>onChange(modules.map((item,i)=>i===index?{...item,group:e.target.value}:item))}><option value="boot">선행 모듈</option><option value="main">일반 모듈</option></select>
        <button type="button" className="icon-btn" disabled={modules.length===1} aria-label={`모듈 ${index+1} 삭제`} onClick={()=>onRemove(index)}>×</button>
        {targets?.(module,index)}
      </div>;
    })}</div>
    {modules.length===1&&<small>모듈은 한 개 이상 필요합니다.</small>}
    <label>모듈 추가<select aria-label="추가할 플러그인 모듈" value="" disabled={!catalog||!!error||full} onChange={e=>{
      if(e.target.value==='manual') manualInput.current?.focus();
      else choose(e.target.value.slice(7));
    }}>
      <option value="" disabled>{error?'후보 조회 실패':!catalog?'조회 중…':!choices.length?'게시된 후보 없음':choices.every(choice=>used(choice))?'모든 후보가 선택됨':'플러그인 모듈 선택'}</option>
      {choices.map(choice=><option key={choice.stable_key} value={'plugin:'+choice.stable_key} disabled={used(choice)}>{choice.name}</option>)}
      <option value="manual">직접 입력…</option>
    </select></label>
    <div className="module-manual-add"><input ref={manualInput} aria-label="직접 추가할 모듈 이름" placeholder="직접 추가 (예: kernel)" maxLength={80} value={manualName} onChange={e=>setManualName(e.target.value)} onKeyDown={e=>{if(e.key==='Enter'&&!e.nativeEvent.isComposing){e.preventDefault();addManual()}}}/><select aria-label="직접 추가할 모듈 선행 여부" value={manualGroup} onChange={e=>setManualGroup(e.target.value==='boot'?'boot':'main')}><option value="boot">부트로더 선행 그룹 · 선행 모듈</option><option value="main">나머지 그룹 · 일반 모듈</option></select><button type="button" disabled={!name||duplicate||full} onClick={addManual}>직접 추가</button></div>
    {name&&duplicate&&<small>이미 선택한 모듈입니다.</small>}
    {full&&<small>모듈은 최대 100개까지 추가할 수 있습니다.</small>}
  </>;
}
