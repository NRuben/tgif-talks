const corePath = '/Users/Noah.Ruben/dev/dvag/mfe-bridge/src/core.ts';

// Demo-only: inject console logging for the announce/ack handshake at bundle time,
// so the bridge checkout itself stays untouched.
const handshakeLogging = {
  name: 'handshake-logging',
  setup(build) {
    build.onLoad({ filter: /mfe-bridge\/src\/core\.ts$/ }, async ({ path }) => {
      let code = await Bun.file(path).text();
      const inject = (anchor, before) => {
        if (!code.includes(anchor)) throw new Error(`Handshake logging anchor not found: ${anchor}`);
        code = code.replace(anchor, `${before}\n${anchor}`);
      };
      const replace = (anchor, text) => {
        if (!code.includes(anchor)) throw new Error(`Handshake logging anchor not found: ${anchor}`);
        code = code.replace(anchor, text);
      };
      const tag = '`[bridge ${windowRef.location.pathname} ${hsName}]`';
      // Manual pages (/manual-*): the host withholds the ack until sendAck(mfeId) is called.
      inject('hostEventBuffer.intercept((event) => {', `
  // Several bridge contexts can share one window; the label tells their logs and events apart.
  let hsName = "#" + (globalThis.__hsSeq = (globalThis.__hsSeq ?? 0) + 1);
  const setDebugLabel = (name) => { hsName = name; };
  const hsLog = (...args) => console.log(${tag}, ...args);
  const hsCount = {};
  const hsThrottle = (key) => (hsCount[key] = (hsCount[key] ?? 0) + 1) <= 3 || hsCount[key] % 20 === 0;
  const hsEmit = (type, mfeId, attempt) => windowRef.dispatchEvent(new CustomEvent("bridge-handshake", { detail: { type, mfeId, attempt, instance: hsName } }));
  let hsAnnouncedId;
  let hsManual = false;
  try { hsManual = windowRef.top.location.pathname.startsWith("/manual-"); } catch {}
  const hsPendingAcks = new Set();
  function sendAck(mfeId) {
    const state = mfeConnectionState.get(mfeId);
    if (!state) return false;
    hsPendingAcks.delete(mfeId);
    hsLog("sending ack to", mfeId);
    state.portBuffer.send({ type: "mfe-bridge:ack" });
    hsEmit("ack-sent", mfeId);
    return true;
  }`);
      inject('if (announcedToHost === 1) {', 'hsLog("ack received from host (state:", announcedToHost, ")");\n      hsEmit("ack-received", hsAnnouncedId);');
      inject('const mfeState = mfeConnectionState.get(json.mfeId);', 'if (hsThrottle("recv:" + json.mfeId)) hsLog("announce received from", json.mfeId, "ports:", event.ports.length);');
      replace('if (!mfeState) {', 'if (!mfeState) {\n        if (hsThrottle("unregistered:" + json.mfeId)) hsLog("announce for not (yet) registered MFE, waiting for registerChildMFE; the MFE keeps retrying:", json.mfeId);\n        hsEmit("announce-not-registered", json.mfeId);');
      replace('mfeState.portBuffer.send({ type: "mfe-bridge:ack" });', `hsEmit("announce-received", json.mfeId);
      if (hsManual) {
        hsPendingAcks.add(json.mfeId);
        if (hsThrottle("pending:" + json.mfeId)) hsLog("port set, ack withheld (manual) for", json.mfeId);
        hsEmit("ack-pending", json.mfeId);
      } else {
        sendAck(json.mfeId);
      }`);
      replace('function resetAnnounce() {', 'function resetAnnounce() {\n    hsLog("resetAnnounce");\n    hsEmit("announce-reset", hsAnnouncedId);');
      inject('const tryAnnounce = () => {', 'let attempt = 0;');
      inject('hostChannel = new MessageChannel();\n      iFrameHostChannel', 'hsLog("tryAnnounce attempt", ++attempt, "as", mfeId);\n      hsEmit("announce-attempt", mfeId, attempt);');
      inject('announcedToHost = 1;\n\n    const announceMessage', 'hsAnnouncedId = mfeId;\n    hsLog("announceToHost start:", mfeId);\n    hsEmit("announce-start", mfeId);');
      replace('const bridge = {', 'const bridge = {\n    sendAck,\n    setDebugLabel,');
      return { contents: code, loader: 'ts' };
    });
  },
};

const { outputs: [bundle] } = await Bun.build({
  entrypoints: [corePath],
  target: 'browser',
  format: 'esm',
  plugins: [handshakeLogging],
});

const files = new Map([
  ['/', 'shell-nested.html'],
  ['/shell.html', 'shell-nested.html'],
  ['/shell-nested.html', 'shell-nested.html'],
  ['/shell-siblings.html', 'shell-siblings.html'],
  ['/shell-inline.html', 'shell-inline.html'],
  ['/a.html', 'a.html'],
  ['/b.html', 'b.html'],
  ['/manual-nested.html', 'manual-nested.html'],
  ['/manual-siblings.html', 'manual-siblings.html'],
  ['/manual-inline.html', 'manual-inline.html'],
  ['/manual-two-shells.html', 'manual-two-shells.html'],
  ['/manual-a.html', 'manual-a.html'],
  ['/manual-b.html', 'manual-b.html'],
  ['/style.css', 'style.css'],
]);

const server = Bun.serve({
  hostname: '127.0.0.1',
  port: Number(process.env.PORT ?? 4747),
  fetch(request) {
    const { pathname } = new URL(request.url);
    if (pathname === '/bridge.js') return new Response(bundle);
    const file = files.get(pathname);
    if (file) return new Response(Bun.file(new URL(file, import.meta.url)));
    return new Response('Not found', { status: 404 });
  },
});

console.log(`MFE Bridge demo: ${server.url}`);
