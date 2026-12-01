// Host owns authentication, API calls and polling; the reusable view never fetches.
import {mountConnector} from './view.mjs';
let sharedSource = null, statusSequence = 0;
let csrf = '', stopped = false, polling = false, connectorLogPolling = false, connectorLogActive = false, connectorLogTimer = null, command = false, freshUntil = 0;
const base = location.pathname.replace(/\/$/, '');
const ticket = new URLSearchParams(location.hash.slice(1)).get('ticket');
history.replaceState(null, '', location.pathname);
const api = async (path, body) => {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), (path === '/api/status' || path === '/api/connector-log') ? 5000 : path === '/api/pick' ? 185000 : path === '/api/open-task-monitor' ? 25000 : 15000);
  try {
    const response = await fetch(base + path, {method: body === undefined ? 'GET' : 'POST', credentials: 'same-origin', signal:controller.signal,
      headers: body === undefined ? {} : {'Content-Type': 'application/json', 'X-Connector-CSRF': csrf},
      body: body === undefined ? undefined : JSON.stringify(body), cache: 'no-store'});
    const value = await response.json();
    if (!response.ok) { const error = new Error(value.message || '요청을 완료하지 못했습니다.'); error.status = response.status; throw error; }
    return value;
  } catch (error) {
    if (error.name === 'AbortError') throw new Error('응답 시간이 초과됐습니다. 요청이 진행 중일 수 있으니 최근 상태를 확인하세요.');
    throw error;
  } finally { clearTimeout(timeout); }
};
const run = async (task, form) => {
  if (command) return;
  command = true; view.busy(true, form);
  try { await task(); } catch (error) { view.message(error.message, true); }
  finally { command = false; view.busy(false, form); }
};
const sharedRequest = async body => {
  const source = sharedSource;
  const result = await api('/api/shared', body);
  if (source !== sharedSource) return;
  const lookup = view.shared(result);
  if (result.offline_direct) view.message(body ? 'Windows 로컬 설정을 저장했습니다.' : 'Windows 로컬 설정을 불러왔습니다.');
  else if (result.catalog_pending) view.message('서버 설정을 저장했습니다. Windows TC 목록 갱신 대기 중입니다.');
  else view.message(body ? '서버 공통 설정을 저장했습니다. Windows 적용 상태는 별도로 확인하세요.' : lookup);
};
const view = mountConnector(document.getElementById('app'), {
  openTaskMonitor: task_id => {
    if (command) return;
    const tab = window.open('about:blank', '_blank');
    if (!tab) {
      view.message('브라우저에서 팝업 열기를 허용한 뒤 다시 시도하세요.', true);
      return;
    }
    tab.opener = null;
    run(async () => {
      try {
        const value = await api('/api/open-task-monitor', {task_id});
        const url = new URL(value.url);
        if (url.protocol !== 'http:' || url.hostname !== '127.0.0.1' || url.username || url.password
            || url.pathname !== '/plugin-task/' || url.searchParams.get('task') !== task_id
            || !new URLSearchParams(url.hash.slice(1)).get('ticket'))
          throw new Error('연결된 작업 Monitor 주소를 확인할 수 없습니다.');
        tab.location.replace(url.href);
        view.message('');
      } catch (error) {
        tab.close();
        throw error;
      }
    });
  },
  action: (action, payload = {}) => run(async () => {
    view.message({connect:'Windows·SSH -R 연결 중…',disconnect:'연결 종료 중…',putty:'PuTTY를 여는 중…','verify-connection':'양방향 연결 점검 중…','reconnect-ssh':'SSH -R 재연결 중…','restart-host':'로컬 Host 재시작 중 (SSH 터널 유지)…'}[action] || '');
    const result=await api('/api/action', {action, payload});
    view.message(action==='putty'?(result.preview?'미리보기에서는 PuTTY를 실행하지 않습니다.':'PuTTY를 열었습니다.') : action==='open-logs'?'로그 폴더를 열었습니다.' : action==='verify-connection'?'연결 점검이 완료되었습니다.' : action==='reconnect-ssh'?'SSH 재연결을 요청했습니다.' : action==='restart-host'?'로컬 Host를 재시작했습니다.' : '');
    if (result.state && Array.isArray(result.boards) && typeof result.path_text === 'string') {
      statusSequence++;
      polling = false;
      showStatus(result);
    } else {
      await refresh(true);
    }
  }),
  save: body => run(async () => { view.settings(await api('/api/settings', body)); view.message('Windows 설정을 저장했습니다. 연결하면 적용됩니다.'); }, 'local'),
  reload: () => run(async () => { view.settings(await api('/api/settings')); view.message('최신 Windows 설정을 불러왔습니다.'); }, 'local'),
  ports: () => run(async () => { view.ports(await api('/api/ports')); view.message('COM 목록을 갱신했습니다. 포트를 열거나 부팅 상태를 검사하지 않습니다.'); }),
  pick: (kind, input) => run(async () => {
    view.message('Windows 파일 선택창에서 파일을 선택하세요.');
    const value = await api('/api/pick', {kind});
    if (value.path) {
      input.value = value.path;
      input.dispatchEvent(new Event('input', {bubbles:true}));
    }
    view.message('');
  }),
  shared: () => run(() => sharedRequest(), 'shared'),
  saveShared: body => run(() => sharedRequest(body), 'shared'),
  storage: () => run(async () => view.storage(await api('/api/storage')), 'storage'),
  saveStorage: body => run(async () => { view.storage(await api('/api/storage', body)); view.message('정리 기준을 저장했습니다. 커넥터 적용 상태를 확인하세요.'); }, 'storage'),
  cleanup: dry_run => run(async () => view.cleanup(await api('/api/storage-cleanup', {dry_run})), 'storage'),
  paths: (kind, path) => run(async () => {
    const source = sharedSource;
    const value = await api('/api/server-paths', {kind, path});
    if (source === sharedSource) view.paths(value);
  }),
  connectorLogVisible: active => setConnectorLogActive(active),
});
function showStatus(value) {
  const checked = Number(value.last_checked_at);
  freshUntil = value.fresh ? Math.min(Date.now()+15000, checked > 0 ? checked*1000+15000 : Infinity) : 0;
  if (value.fresh && freshUntil <= Date.now()) { freshUntil=0; value.fresh=false; value.stale=true; value.boards=(value.boards || []).map(board=>({...board,stale:true})); }
  if (value.shared_source) sharedSource = JSON.stringify(value.shared_source);
  view.render(value);
}
async function refresh(afterAction = false) {
  if ((polling && !afterAction) || stopped) return;
  const sequence = ++statusSequence;
  polling = true;
  try {
    const value = await api('/api/status');
    if (sequence === statusSequence) showStatus(value);
  } catch (error) {
    if (sequence !== statusSequence) return;
    freshUntil=0; view.unavailable(error.message); if (error.status === 401) stopped = true;
  } finally {
    if (sequence === statusSequence) polling = false;
  }
}
async function refreshConnectorLog() {
  if (connectorLogPolling || stopped || !connectorLogActive) return;
  connectorLogPolling = true;
  try {
    const value = await api('/api/connector-log');
    if (connectorLogActive) view.connectorLog(value);
  } catch (error) {
    if (error.status === 401) stopped = true;
    else if (connectorLogActive) view.connectorLogError(error.message);
  } finally {
    connectorLogPolling = false;
  }
}
async function pollConnectorLog() {
  if (connectorLogTimer) { clearTimeout(connectorLogTimer); connectorLogTimer = null; }
  if (!connectorLogActive || stopped) return;
  await refreshConnectorLog();
  if (connectorLogActive && !stopped) connectorLogTimer = setTimeout(pollConnectorLog, document.hidden ? 4000 : 1200);
}
function setConnectorLogActive(active) {
  const next = Boolean(active);
  if (connectorLogActive === next) return;
  connectorLogActive = next;
  if (!next) {
    if (connectorLogTimer) { clearTimeout(connectorLogTimer); connectorLogTimer = null; }
    return;
  }
  if (!stopped) pollConnectorLog();
}
async function poll() {
  await refresh();
  if (!stopped) setTimeout(poll, document.hidden ? 4000 : 1200);
}
// Runs independently of fetch completion so a pending status request cannot
// keep a previous hardware snapshot displayed as fresh indefinitely.
const watchdog = setInterval(() => {
  if (freshUntil && Date.now() > freshUntil) {
    freshUntil = 0;
    view.unavailable('최근 보드 상태가 만료됐습니다. 연결을 확인하고 새 상태를 기다리세요.');
  }
}, 1000);
try {
  const session = ticket ? await api('/session', {ticket}) : await api('/api/session');
  csrf = session.csrf; view.preview(session.preview);
  view.settings(await api('/api/settings'));
  try { view.ports(await api('/api/ports')); } catch (error) { view.message(error.message, true); }
  poll();
} catch (error) { stopped = true; view.unavailable(error.message); }
// Closing or refreshing a browser tab never disconnects the manager or its work.
