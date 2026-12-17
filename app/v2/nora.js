/**
 * Nora on skylandai.se: the contact form and the voice agent.
 *
 * Same SCC contract as the old void.js and voice.js (Dec 2026 redesign):
 *   - form  → POST /void-submission  (payload unchanged, consent required)
 *   - voice → POST /voice/signed-url, then the ElevenLabs SDK, then /voice/call-ended
 * The session UUID from session.js binds form, voice and CRM, as before.
 * Every first utterance says the visitor is talking to an AI and that the
 * call is recorded (AGENT.md rule 5, integritetspolicy.html).
 */
(function () {
  'use strict';

  var BASE = 'https://scc.skylandai.se/api/v1/webhooks/site';
  var SDK_URL = 'https://cdn.jsdelivr.net/npm/@elevenlabs/client@1.4.0/dist/lib.iife.min.js';
  var EN = (document.documentElement.lang || 'sv').slice(0, 2) === 'en';

  var T = EN ? {
    name: 'Please write your name.',
    email: "That email address doesn't look right.",
    message: 'Write at least 30 characters so Nora understands what it is about.',
    consent: 'Please accept that we process your details before sending.',
    sending: 'Nora is reading your message…',
    slow: 'Taking a little longer than usual. The answer is on its way.',
    failed: "Something went wrong on our side. Try again in a moment or email joakim@skylandai.se.",
    network: "Couldn't reach the server. Check your connection and try again.",
    timeout: 'That took longer than expected. Joakim still gets your message and will get back to you.',
    answer: "Nora's answer",
    logged: 'Your message is logged. Joakim gets in touch if you want to move forward.',
    connecting: 'Connecting…', listening: 'Nora is listening. Tap to end.', speaking: 'Nora is speaking. Tap to end.',
    ended: 'Call ended. Tap to talk again.', vErr: 'Voice is unavailable right now. Try again or use the form.',
    idle: 'Tap to talk to Nora',
    first: "Hi, I'm Nora, Skyland's AI assistant, and this call is recorded. What would you like to know?",
    firstCtx: function (n) { return "Hi" + (n ? ' ' + n : '') + ", I'm Nora, Skyland's AI assistant, and this call is recorded. I saw your message and the answer you got. Want to pick it up from there?"; }
  } : {
    name: 'Skriv ditt namn.',
    email: 'E-postadressen ser inte rätt ut.',
    message: 'Skriv minst 30 tecken så att Nora förstår vad det gäller.',
    consent: 'Godkänn att vi behandlar dina uppgifter innan du skickar.',
    sending: 'Nora läser ditt meddelande…',
    slow: 'Det tar lite längre tid än vanligt. Svaret är på väg.',
    failed: 'Något krånglade hos oss. Försök igen om en stund eller mejla joakim@skylandai.se.',
    network: 'Kunde inte nå servern. Kolla din anslutning och försök igen.',
    timeout: 'Det tog längre tid än väntat. Joakim får ditt meddelande ändå och hör av sig.',
    answer: 'Noras svar',
    logged: 'Ditt meddelande är registrerat. Joakim hör av sig om du vill gå vidare.',
    connecting: 'Kopplar upp…', listening: 'Nora lyssnar. Tryck för att avsluta.', speaking: 'Nora pratar. Tryck för att avsluta.',
    ended: 'Samtalet är avslutat. Tryck för att prata igen.', vErr: 'Rösten går inte att nå just nu. Försök igen eller använd formuläret.',
    idle: 'Tryck för att prata med Nora',
    first: 'Hej, jag heter Nora och är Skylands AI-assistent. Samtalet sparas. Vad vill du veta?',
    firstCtx: function (n) { return 'Hej' + (n ? ' ' + n : '') + ', jag heter Nora och är Skylands AI-assistent. Samtalet sparas. Jag såg ditt meddelande och svaret du fick. Vill du fortsätta därifrån?'; }
  };

  function session() { return window.SkylandSession ? window.SkylandSession.get() : null; }
  function post(path, body, signal) {
    var opts = { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: signal };
    return window.SkylandAPI ? window.SkylandAPI.fetch(BASE + path, opts) : fetch(BASE + path, opts);
  }

  /* ── Form ───────────────────────────────────────────────────────────── */
  var form = document.getElementById('contact-form');
  if (form) {
    var note = form.querySelector('.note');
    var btn = form.querySelector('button[type=submit]');
    var out = document.getElementById('nora-answer');
    var busy = false;

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (busy) return;
      var fd = new FormData(form);
      var name = (fd.get('name') || '').trim();
      var email = (fd.get('email') || '').trim();
      var company = (fd.get('company') || '').trim();
      var message = (fd.get('message') || '').trim();
      var consent = form.querySelector('#consent');

      if (name.length < 2) return say(T.name);
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return say(T.email);
      if (message.length < 30) return say(T.message);
      if (!consent || !consent.checked) return say(T.consent);

      var s = session();
      var payload = {
        session_uuid: s && s.id ? s.id : crypto.randomUUID(),
        name: name, email: email, company: company, website: '', phone: '',
        message: message, consent_given: true
      };

      busy = true; btn.disabled = true; say(T.sending);
      var slow = setTimeout(function () { say(T.slow); }, 14000);
      var ctrl = new AbortController();
      var stop = setTimeout(function () { ctrl.abort(); }, 25000);

      post('/void-submission', payload, ctrl.signal)
        .then(function (r) { return r.json(); })
        .then(function (data) {
          var res = Array.isArray(data) ? data[0] : data;
          if (res && res.status === 'success') {
            try {
              sessionStorage.setItem('skyland_lead_ctx', JSON.stringify({
                name: name, company: company, message: message, ai_response: res.ai_response || '', ts: Date.now()
              }));
            } catch (err) { /* context is optional */ }
            say(T.logged);
            if (out && res.ai_response) {
              out.hidden = false;
              out.querySelector('b').textContent = T.answer;
              out.querySelector('p').textContent = res.ai_response; // text, never markup
            }
            form.reset();
          } else {
            say((res && res.message) || T.failed);
          }
        })
        .catch(function (err) { say(err.name === 'AbortError' ? T.timeout : T.network); })
        .then(function () { clearTimeout(slow); clearTimeout(stop); busy = false; btn.disabled = false; });
    });

    function say(t) { note.textContent = t; }
  }

  /* ── Voice ──────────────────────────────────────────────────────────── */
  var orb = document.querySelector('.orb');
  var vnote = document.querySelector('.vnote');
  var vlabel = document.querySelector('.voice span');
  var conv = null, state = 'idle', startedAt = null, transcript = [], reported = null, sdk = null;

  function setV(s, msg) {
    state = s;
    if (orb) orb.dataset.state = s;
    if (vlabel) vlabel.textContent = msg || T.idle;
  }
  function loadSdk() {
    if (window.ElevenLabsClient && window.ElevenLabsClient.Conversation) return Promise.resolve();
    if (sdk) return sdk;
    sdk = new Promise(function (ok, fail) {
      var el = document.createElement('script');
      el.src = SDK_URL; el.async = true;
      el.onload = function () { window.ElevenLabsClient ? ok() : (sdk = null, fail(new Error('sdk'))); };
      el.onerror = function () { sdk = null; fail(new Error('sdk')); };
      document.head.appendChild(el);
    });
    return sdk;
  }
  function agentId() { return window.SkylandLang ? window.SkylandLang.getAgentId() : undefined; }
  function text(m) {
    if (!m) return '';
    if (typeof m === 'string') return m.trim();
    return (m.message || m.text || m.transcript || '').toString().trim();
  }
  function report(source) {
    if (!conv || typeof conv.getId !== 'function') return Promise.resolve();
    var id = conv.getId();
    if (!id || reported === id) return Promise.resolve();
    reported = id;
    var s = session(), end = new Date();
    return post('/voice/call-ended', {
      session_uuid: s ? s.id : null,
      conversation_id: id,
      agent_id: agentId(),
      started_at: startedAt ? new Date(startedAt).toISOString() : null,
      ended_at: end.toISOString(),
      duration_seconds: startedAt ? Math.round((end - startedAt) / 1000) : null,
      transcript: transcript.map(function (e) { return e.role + ': ' + e.text; }).join('\n'),
      source: source,
      metadata: { entry_module: location.pathname }
    }).catch(function (err) { console.warn('[NORA] call-ended failed', err); });
  }

  async function start() {
    var s = session();
    if (!s || !s.id) { setV('error', T.vErr); return; }
    setV('connecting', T.connecting);
    try {
      var ready = loadSdk();
      var r = await post('/voice/signed-url', { session_uuid: s.id, agent_id: agentId() });
      if (!r.ok) throw new Error('signed-url ' + r.status);
      var signedUrl = (await r.json()).signed_url;
      transcript = []; startedAt = Date.now(); reported = null;

      var cfg = {
        signedUrl: signedUrl,
        overrides: { agent: { firstMessage: T.first } },
        onConnect: function () { setV('listening', T.listening); },
        onModeChange: function (d) { setV(d.mode === 'speaking' ? 'speaking' : 'listening', d.mode === 'speaking' ? T.speaking : T.listening); },
        onMessage: function (m) { var t = text(m); if (t) transcript.push({ role: m.role || m.source || 'message', text: t }); },
        onError: function (err) { console.error('[NORA] voice', err); conv = null; setV('error', T.vErr); },
        onDisconnect: function () {
          report('browser_sdk_disconnect');
          if (window.SkylandTracker) window.SkylandTracker.track('voice_end', { seconds: startedAt ? Math.round((Date.now() - startedAt) / 1000) : null });
          conv = null; setV('ended', T.ended);
        }
      };

      // A visitor who already sent the form gets a personal opening.
      try {
        var ctx = JSON.parse(sessionStorage.getItem('skyland_lead_ctx') || 'null');
        if (ctx) {
          var msg = (ctx.message || '').slice(0, 600), ans = (ctx.ai_response || '').slice(0, 800);
          cfg.dynamicVariables = {
            visitor_name: ctx.name || '', visitor_company: ctx.company || '', visitor_message: msg, ai_answer: ans,
            visitor_context: EN
              ? 'The visitor has already submitted the site form. Name: ' + (ctx.name || '-') + '. Company: ' + (ctx.company || '-') + '. Message: "' + msg + '". AI answer: "' + ans + '". Continue from there.'
              : 'Besökaren har redan skickat formuläret. Namn: ' + (ctx.name || '-') + '. Företag: ' + (ctx.company || '-') + '. Meddelandet: "' + msg + '". AI-svaret: "' + ans + '". Fortsätt därifrån.'
          };
          cfg.overrides.agent.firstMessage = T.firstCtx((ctx.name || '').trim().split(/\s+/)[0]);
        }
      } catch (err) { /* context is optional */ }

      await ready;
      conv = await window.ElevenLabsClient.Conversation.startSession(cfg);
      if (window.SkylandTracker) window.SkylandTracker.track('voice_start', {});
    } catch (err) {
      console.error('[NORA] start failed', err);
      conv = null; setV('error', T.vErr);
    }
  }
  async function stop() {
    if (conv) {
      try { await report('browser_sdk_manual_end'); await conv.endSession(); } catch (err) { console.warn('[NORA] end', err); }
      conv = null;
    }
    setV('ended', T.ended);
  }

  if (orb) {
    setV('idle', T.idle);
    orb.addEventListener('click', function () {
      if (state === 'connecting') return;
      if (conv) stop(); else start();
    });
  }
  if (vnote) vnote.textContent = '';
})();
