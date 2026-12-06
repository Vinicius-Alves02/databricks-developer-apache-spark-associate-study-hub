/* ==========================================================================
   Apache Spark Associate Study Hub — application code
   Seções: UTIL · STORAGE_MANAGER · APP_STATE · THEME_MANAGER · PROGRESS_MANAGER
           SEARCH · QUIZ_ENGINE · RENDERERS · NAVIGATION · BOOT
   Dados (gerados no build): CONTENT_DATA, QUESTION_BANK, FLASHCARD_DATA, API_REF, SQL_REF
   ========================================================================== */
(function () {
'use strict';

/* ============================== UTIL ============================== */
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const norm = (s) => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
const pct = (a, b) => b ? Math.round(100 * a / b) : 0;
const fmtDate = (ts) => ts ? new Date(ts).toLocaleString('pt-BR', {dateStyle:'short', timeStyle:'short'}) : '—';
const EXAM_DATE = new Date(2026, 11, 14); // 14/12/2026 (data informada pelo usuário)
function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove('show'), 2200); }

const DOMAINS = CONTENT_DATA.domains;
const DOMAIN = Object.fromEntries(DOMAINS.map(d => [d.id, d]));
const MODULES = CONTENT_DATA.modules;
const MODULE = Object.fromEntries(MODULES.map(m => [m.id, m]));
const TOPIC_LIST = []; // ordem linear para prev/next
MODULES.forEach(m => m.topics.forEach(t => { t.module = m.id; t.key = m.id + '/' + t.id; TOPIC_LIST.push(t); }));
const TOPIC = Object.fromEntries(TOPIC_LIST.map(t => [t.key, t]));
const PRIO_CLASS = {'ESSENCIAL':'essencial','MÁXIMA':'essencial','MUITO ALTA':'essencial','ALTA':'alta','MÉDIA':'alta','COMPLEMENTAR':'comp','DATABRICKS':'dbx'};

/* ============================== STORAGE_MANAGER ============================== */
const STORAGE_MANAGER = (() => {
  const KEY = 'sparkStudyHub.v1';
  let available = false;
  try { const k = '__sh_test__'; localStorage.setItem(k, '1'); localStorage.removeItem(k); available = true; } catch (e) { available = false; }
  function load() {
    if (!available) return null;
    try { const raw = localStorage.getItem(KEY); return raw ? JSON.parse(raw) : null; } catch (e) { console.warn('Falha ao ler progresso', e); return null; }
  }
  function save(state) {
    if (!available) return false;
    try { localStorage.setItem(KEY, JSON.stringify(state)); return true; }
    catch (e) { console.warn('Falha ao salvar', e); available = false; renderStorageNotice(); return false; }
  }
  function clear() { if (available) try { localStorage.removeItem(KEY); } catch (e) {} }
  return { load, save, clear, get available() { return available; } };
})();

/* ============================== APP_STATE ============================== */
const DEFAULT_STATE = () => ({ v: 1, topics: {}, modulesDone: {}, quiz: {}, flash: {}, favs: {}, history: [], prefs: { theme: null }, lastSession: null, created: Date.now() });
function validateState(s) {
  if (!s || typeof s !== 'object' || s.v !== 1) return false;
  for (const k of ['topics','modulesDone','quiz','flash','favs','prefs']) if (s[k] == null || typeof s[k] !== 'object' || Array.isArray(s[k])) return false;
  if (!Array.isArray(s.history)) return false;
  return true;
}
const APP_STATE = (() => {
  let s = STORAGE_MANAGER.load();
  if (!validateState(s)) s = DEFAULT_STATE();
  let timer = null;
  function persist() { clearTimeout(timer); timer = setTimeout(() => STORAGE_MANAGER.save(s), 150); }
  return {
    get: () => s,
    set(fn) { fn(s); persist(); },
    replace(ns) { s = ns; STORAGE_MANAGER.save(s); },
    reset() { s = DEFAULT_STATE(); STORAGE_MANAGER.clear(); STORAGE_MANAGER.save(s); }
  };
})();
window.addEventListener('beforeunload', () => STORAGE_MANAGER.save(APP_STATE.get()));

/* ============================== THEME_MANAGER ============================== */
const THEME_MANAGER = {
  init() {
    const pref = APP_STATE.get().prefs.theme;
    const sys = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    this.apply(pref || sys);
  },
  apply(t) { document.documentElement.setAttribute('data-theme', t); },
  toggle() {
    const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    this.apply(next); APP_STATE.set(s => { s.prefs.theme = next; });
  }
};

/* ============================== PROGRESS_MANAGER ============================== */
const PROGRESS_MANAGER = {
  isStudied: (key) => !!(APP_STATE.get().topics[key] && APP_STATE.get().topics[key].studied),
  toggleStudied(key) {
    const now = !this.isStudied(key);
    APP_STATE.set(s => { s.topics[key] = { studied: now, ts: Date.now() }; });
    return now;
  },
  moduleStats(mid) {
    const m = MODULE[mid]; const done = m.topics.filter(t => this.isStudied(t.key)).length;
    return { done, total: m.topics.length, pct: pct(done, m.topics.length), complete: done === m.topics.length && m.topics.length > 0 };
  },
  domainStats(did) {
    const ts = TOPIC_LIST.filter(t => MODULE[t.module].domains.includes(did));
    const done = ts.filter(t => this.isStudied(t.key)).length;
    const qs = QUESTION_BANK.filter(q => q.domain === did); const st = APP_STATE.get().quiz;
    const answered = qs.filter(q => st[q.id]); const correct = answered.filter(q => st[q.id].firstOk);
    return { done, total: ts.length, pct: pct(done, ts.length), qTotal: qs.length, qAnswered: answered.length, qCorrect: correct.length };
  },
  overall() {
    const done = TOPIC_LIST.filter(t => this.isStudied(t.key)).length;
    const st = APP_STATE.get().quiz; const ans = Object.keys(st).filter(id => QUESTION_BANK.some(q => q.id === id));
    const ok = ans.filter(id => st[id].firstOk).length;
    const fl = APP_STATE.get().flash; const mastered = Object.values(fl).filter(v => v === 'know').length;
    return { done, total: TOPIC_LIST.length, pct: pct(done, TOPIC_LIST.length), qAnswered: ans.length, qCorrect: ok, acc: pct(ok, ans.length), mastered };
  },
  weakTopics() {
    const st = APP_STATE.get().quiz; const map = {};
    QUESTION_BANK.forEach(q => { const r = st[q.id]; if (r && !r.firstOk) { const k = q.module + '/' + q.topic; map[k] = (map[k] || 0) + 1; } });
    Object.entries(APP_STATE.get().flash).forEach(([id, v]) => { if (v === 'dont' || v === 'review') { const f = FLASHCARD_DATA.find(x => x.id === id); if (f && f.ref) map[f.ref] = (map[f.ref] || 0) + (v === 'dont' ? 1 : 0.5); } });
    return Object.entries(map).filter(([k]) => TOPIC[k]).sort((a, b) => b[1] - a[1]).slice(0, 8).map(([k, n]) => ({ topic: TOPIC[k], n }));
  },
  visit(route, title) {
    APP_STATE.set(s => {
      s.lastSession = Date.now();
      s.history = [{ route, title, ts: Date.now() }, ...s.history.filter(h => h.route !== route)].slice(0, 30);
    });
  },
  isFav: (k) => !!APP_STATE.get().favs[k],
  toggleFav(k) { const on = !this.isFav(k); APP_STATE.set(s => { if (on) s.favs[k] = Date.now(); else delete s.favs[k]; }); return on; }
};

/* ============================== SEARCH ============================== */
const SEARCH = (() => {
  const idx = [];
  TOPIC_LIST.forEach(t => idx.push({ kind: 'Assunto', title: t.title, sub: 'Módulo ' + MODULE[t.module].num + ' · ' + MODULE[t.module].title, route: '#/module/' + t.key, hay: norm(t.title + ' ' + t.text), tnorm: norm(t.title) }));
  MODULES.forEach(m => idx.push({ kind: 'Módulo', title: m.num + ' · ' + m.title, sub: m.summary, route: '#/module/' + m.id, hay: norm(m.title + ' ' + m.summary), tnorm: norm(m.title) }));
  API_REF.forEach(a => idx.push({ kind: 'PySpark API', title: a.name, sub: a.desc, route: '#/api/' + encodeURIComponent(a.id), hay: norm(a.name + ' ' + a.sig + ' ' + a.desc + ' ' + a.cat), tnorm: norm(a.name) }));
  SQL_REF.forEach(a => idx.push({ kind: 'Spark SQL', title: a.name, sub: a.desc, route: '#/sql/' + encodeURIComponent(a.id), hay: norm(a.name + ' ' + a.desc + ' ' + a.cat + ' ' + a.syntaxText), tnorm: norm(a.name) }));
  FLASHCARD_DATA.forEach(f => idx.push({ kind: 'Flashcard', title: f.q, sub: f.a, route: '#/flashcards/' + f.id, hay: norm(f.q + ' ' + f.a), tnorm: norm(f.q) }));
  function query(q) {
    const terms = norm(q).split(/\s+/).filter(Boolean); if (!terms.length) return [];
    const res = [];
    for (const it of idx) {
      let score = 0, all = true;
      for (const term of terms) {
        if (!it.hay.includes(term)) { all = false; break; }
        if (it.tnorm === term) score += 30; else if (it.tnorm.startsWith(term)) score += 15; else if (it.tnorm.includes(term)) score += 8; else score += 1;
      }
      if (all) res.push({ it, score: score + (it.kind === 'PySpark API' || it.kind === 'Spark SQL' ? 2 : 0) });
    }
    return res.sort((a, b) => b.score - a.score).slice(0, 25).map(r => r.it);
  }
  function snippet(it, q) {
    const terms = norm(q).split(/\s+/).filter(Boolean); let s = esc(it.sub || '').slice(0, 160);
    return s;
  }
  return { query, snippet };
})();

/* ============================== QUIZ_ENGINE ============================== */
const QUIZ_ENGINE = {
  render(q, opts = {}) {
    const rec = APP_STATE.get().quiz[q.id];
    const letters = 'ABCDEFG';
    const lvl = { basico: 'Básico', intermediario: 'Intermediário', avancado: 'Avançado (Associate)' }[q.level] || q.level;
    const head = `<div class="q-meta"><span class="pill">${esc(q.id)}</span><span class="pill">${esc(DOMAIN[q.domain] ? DOMAIN[q.domain].short : q.domain)}</span><span class="pill">${esc(lvl)}</span>${opts.showRef && TOPIC[q.module + '/' + q.topic] ? `<a class="pill" href="#/module/${q.module}/${q.topic}">Estudar: ${esc(TOPIC[q.module + '/' + q.topic].title)}</a>` : ''}${rec ? `<span class="pill" style="color:${rec.firstOk ? 'var(--ok)' : 'var(--bad)'}">${rec.firstOk ? '✓ acertou na 1ª' : '✗ errou na 1ª'}</span>` : ''}</div>`;
    const list = q.opts.map((o, i) => `<li><button class="opt" data-q="${esc(q.id)}" data-i="${i}"><span class="letter">${letters[i]})</span><span>${o}</span></button></li>`).join('');
    return `<div class="quiz" id="quiz-${esc(q.id)}" data-qid="${esc(q.id)}">${head}<div class="q-stem">${q.stem}</div><ol class="opts">${list}</ol><div class="explain" hidden></div><div class="btn-row" style="margin-top:8px" hidden data-retry><button class="btn" data-retry-btn="${esc(q.id)}">Tentar novamente</button></div></div>`;
  },
  answer(qid, i) {
    const q = QUESTION_BANK.find(x => x.id === qid); if (!q) return;
    const box = document.getElementById('quiz-' + qid); if (!box) return;
    const ok = i === q.ans;
    APP_STATE.set(s => { const r = s.quiz[qid]; s.quiz[qid] = { firstOk: r ? r.firstOk : ok, lastOk: ok, last: i, attempts: (r ? r.attempts : 0) + 1, ts: Date.now() }; });
    $$('.opt', box).forEach((b, j) => { b.disabled = true; if (j === q.ans) b.classList.add('correct'); else if (j === i) b.classList.add('wrong'); });
    const letters = 'ABCDEFG';
    const why = q.why.map((w, j) => w && j !== q.ans ? `<li><b>${letters[j]})</b> ${w}</li>` : '').join('');
    const ex = $('.explain', box);
    ex.innerHTML = `<b style="color:${ok ? 'var(--ok)' : 'var(--bad)'}">${ok ? '✓ Correto.' : '✗ Incorreto.'}</b> Resposta: <b>${letters[q.ans]}</b>.<div style="margin-top:6px">${q.exp}</div>${why ? `<div style="margin-top:6px"><b>Por que as outras estão erradas:</b><ul>${why}</ul></div>` : ''}`;
    ex.hidden = false; $('[data-retry]', box).hidden = false;
  },
  reset(qid) {
    const box = document.getElementById('quiz-' + qid); if (!box) return;
    $$('.opt', box).forEach(b => { b.disabled = false; b.classList.remove('correct', 'wrong'); });
    $('.explain', box).hidden = true; $('[data-retry]', box).hidden = true;
  }
};

/* ============================== RENDERERS ============================== */
function badgeOrigin(o) {
  return ({ spark: '<span class="badge spark">Apache Spark</span>', dbx: '<span class="badge dbx">Databricks</span>', delta: '<span class="badge delta">Delta Lake</span>', mixed: '<span class="badge spark">Apache Spark</span> <span class="badge dbx">Databricks</span>' })[o] || '';
}
function prioBadge(p) { return `<span class="badge ${PRIO_CLASS[p] || 'prio'}">${esc(p)}</span>`; }
function bar(p, cls = '') { return `<div class="bar ${cls}" role="progressbar" aria-valuenow="${p}" aria-valuemin="0" aria-valuemax="100"><span style="width:${p}%"></span></div>`; }
function favBtn(key, label) { const on = PROGRESS_MANAGER.isFav(key); return `<button class="fav-btn" data-fav="${esc(key)}" aria-pressed="${on}" aria-label="${on ? 'Remover dos' : 'Adicionar aos'} favoritos: ${esc(label)}" title="Favorito">${on ? '★' : '☆'}</button>`; }

const RENDERERS = {
  dashboard() {
    const o = PROGRESS_MANAGER.overall(); const s = APP_STATE.get();
    const days = Math.ceil((EXAM_DATE - new Date(new Date().toDateString())) / 86400000);
    const last = s.history[0];
    const weak = PROGRESS_MANAGER.weakTopics();
    const doms = DOMAINS.map(d => { const st = PROGRESS_MANAGER.domainStats(d.id); return `<div class="domain-row"><div><a href="#/domain/${d.id}"><b>${esc(d.name)}</b></a><div class="small muted">${st.done}/${st.total} assuntos · ${st.qAnswered}/${st.qTotal} questões</div></div><div><b>${d.weight}%</b></div><div class="bar-col">${bar(st.pct)}</div></div>`; }).join('');
    const mods = MODULES.map(m => { const st = PROGRESS_MANAGER.moduleStats(m.id); return `<a class="card" href="#/module/${m.id}" style="padding:12px 14px"><div class="small muted">Módulo ${m.num}</div><div style="font-weight:600;margin-bottom:6px">${esc(m.title)}</div>${bar(st.pct)}<div class="small muted" style="margin-top:4px">${st.done}/${st.total}</div></a>`; }).join('');
    return `
      <h1>Apache Spark Associate Study Hub</h1>
      <p class="lead">Databricks Certified Associate Developer for Apache Spark · prova em <b>14/12/2026</b>${days >= 0 ? ` (faltam <b>${days}</b> dia${days === 1 ? '' : 's'})` : ''}.</p>
      ${storageNoticeHtml()}
      <div class="grid g4">
        <div class="card"><div class="stat">${o.pct}%</div><div class="stat-label">Progresso geral (${o.done}/${o.total} assuntos)</div><div style="margin-top:8px">${bar(o.pct)}</div></div>
        <div class="card"><div class="stat">${o.qAnswered}</div><div class="stat-label">Questões de fixação respondidas (de ${QUESTION_BANK.length})</div></div>
        <div class="card"><div class="stat">${o.qAnswered ? o.acc + '%' : '—'}</div><div class="stat-label">Acerto na 1ª tentativa</div></div>
        <div class="card"><div class="stat">${o.mastered}</div><div class="stat-label">Flashcards dominados (de ${FLASHCARD_DATA.length})</div></div>
      </div>
      <div class="grid g2" style="margin-top:14px">
        <div class="card"><h3>Continuar de onde parei</h3>${last ? `<p><a href="${esc(last.route)}">${esc(last.title)}</a><br><span class="small muted">Última sessão: ${fmtDate(s.lastSession)}</span></p>` : '<p class="muted">Nenhuma sessão registrada ainda.</p>'}
          <div class="btn-row">${nextUnstudied() ? `<a class="btn primary" href="#/module/${nextUnstudied().key}">Próximo assunto não estudado →</a>` : ''}<a class="btn" href="#/review">Revisão rápida</a></div></div>
        <div class="card"><h3>Assuntos com maior dificuldade</h3>${weak.length ? '<ul class="content" style="margin:0;padding-left:18px">' + weak.map(w => `<li><a href="#/module/${w.topic.key}">${esc(w.topic.title)}</a> <span class="small muted">(${MODULE[w.topic.module].title})</span></li>`).join('') + '</ul>' : '<p class="muted">Aparecem aqui os assuntos das questões que você errou na 1ª tentativa e dos flashcards marcados como “Não sei”.</p>'}</div>
      </div>
      <h2>Progresso por domínio (peso oficial)</h2>
      <div class="card">${doms}</div>
      <h2>Progresso por módulo</h2>
      <div class="grid g3">${mods}</div>`;
  },

  blueprint() {
    const rows = DOMAINS.map(d => {
      const st = PROGRESS_MANAGER.domainStats(d.id);
      const mods = MODULES.filter(m => m.domains.includes(d.id));
      return `<div class="card" style="margin-bottom:12px"><div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap"><h3 style="margin:0;flex:1">${esc(d.name)}</h3><span class="badge essencial">${d.weight}%</span><span class="small muted">≈ ${d.approxQ} de 45 questões</span></div>
        <div style="margin:10px 0">${bar(st.pct)}<div class="small muted">${st.done}/${st.total} assuntos estudados</div></div>
        <div class="content"><b>Objetivos oficiais (resumo do Exam Guide):</b><ul>${d.objectives.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>
        <div class="btn-row"><a class="btn primary" href="#/domain/${d.id}">Abrir domínio</a>${mods.map(m => `<a class="btn" href="#/module/${m.id}">M${m.num} ${esc(m.title)}</a>`).join('')}</div></div>`;
    }).join('');
    return `<h1>Exam Blueprint</h1>
      <p class="lead">Os sete domínios oficiais e seus pesos. Fonte: Exam Guide oficial da Databricks (edição “August 2026”, atualizada em 08/10/2026).</p>
      <div class="callout note"><div class="c-title">Formato do exame</div><p>45 questões pontuadas de múltipla escolha · 90 minutos · exemplos de código em Python. O guia informa que podem aparecer itens adicionais não pontuados. O guia não fixa uma nota de corte nem a versão do Spark: confira a página oficial antes da prova.</p></div>
      <div class="card" style="margin-bottom:16px">${DOMAINS.map(d => `<div class="domain-row"><div>${esc(d.name)}</div><div><b>${d.weight}%</b></div><div class="bar-col"><div class="weight-bar" style="width:${d.weight / 30 * 100}%"></div></div></div>`).join('')}</div>
      ${rows}`;
  },

  modules() {
    return `<h1>Study Modules</h1><p class="lead">Os 18 módulos do curso de referência, com prioridade ajustada ao peso do exame.</p>
      <div class="grid g2">${MODULES.map(m => { const st = PROGRESS_MANAGER.moduleStats(m.id); return `<a class="card" href="#/module/${m.id}"><div class="topic-head" style="margin:0 0 4px"><span class="small muted">Módulo ${m.num}</span>${prioBadge(m.priority)}${badgeOrigin(m.origin)}</div><div style="font-weight:700;font-size:17px">${esc(m.title)}</div><p class="small muted" style="margin:4px 0 8px">${esc(m.summary)}</p>${bar(st.pct)}<div class="small muted" style="margin-top:4px">${st.done}/${st.total} assuntos${st.complete ? ' · ✓ concluído' : ''}</div></a>`; }).join('')}</div>`;
  },

  module(mid) {
    const m = MODULE[mid]; if (!m) return RENDERERS.notFound();
    const st = PROGRESS_MANAGER.moduleStats(mid);
    const qs = QUESTION_BANK.filter(q => q.module === mid);
    return `<div class="crumbs"><a href="#/modules">Study Modules</a> › Módulo ${m.num}</div>
      <h1>${esc(m.title)} ${favBtn('module:' + mid, m.title)}</h1>
      <div class="topic-head">${prioBadge(m.priority)}${badgeOrigin(m.origin)}${m.domains.map(d => `<a class="pill" href="#/domain/${d}">${esc(DOMAIN[d].short)} · ${DOMAIN[d].weight}%</a>`).join('')}</div>
      <p class="lead">${esc(m.summary)}</p>
      <div style="margin-bottom:16px">${bar(st.pct)}<div class="small muted">${st.done}/${st.total} assuntos estudados${st.complete ? ' · ✓ módulo concluído' : ''}</div></div>
      <h2 style="border:0">Assuntos</h2>
      <ol class="module-toc">${m.topics.map((t, i) => `<li><a href="#/module/${t.key}"><span class="check ${PROGRESS_MANAGER.isStudied(t.key) ? 'on' : ''}" aria-hidden="true">${PROGRESS_MANAGER.isStudied(t.key) ? '✓' : ''}</span><span class="num muted" style="font-family:var(--mono);font-size:13px">${i + 1}.</span><span>${esc(t.title)}</span>${QUESTION_BANK.some(q => q.module === mid && q.topic === t.id) ? '<span class="pill" style="margin-left:auto">questão</span>' : ''}</a></li>`).join('')}</ol>
      <div class="btn-row">${m.topics.length ? `<a class="btn primary" href="#/module/${(m.topics.find(t => !PROGRESS_MANAGER.isStudied(t.key)) || m.topics[0]).key}">${st.done ? 'Continuar' : 'Começar'} →</a>` : ''}<button class="btn" data-mark-module="${mid}">${st.complete ? 'Desmarcar módulo' : 'Marcar módulo como concluído'}</button></div>
      ${qs.length ? `<h2>Questões rápidas do módulo (${qs.length})</h2>` + qs.map(q => QUIZ_ENGINE.render(q, { showRef: true })).join('') : ''}`;
  },

  topic(mid, tid) {
    const t = TOPIC[mid + '/' + tid]; if (!t) return RENDERERS.notFound();
    const m = MODULE[mid]; const i = TOPIC_LIST.indexOf(t);
    const prev = TOPIC_LIST[i - 1], next = TOPIC_LIST[i + 1];
    const studied = PROGRESS_MANAGER.isStudied(t.key);
    const qs = QUESTION_BANK.filter(q => q.module === mid && q.topic === tid);
    return `<div class="crumbs"><a href="#/modules">Study Modules</a> › <a href="#/module/${mid}">Módulo ${m.num} · ${esc(m.title)}</a></div>
      <h1>${esc(t.title)} ${favBtn('topic:' + t.key, t.title)}</h1>
      <div class="topic-head">${prioBadge(t.prio || m.priority)}${m.domains.map(d => `<a class="pill" href="#/domain/${d}">${esc(DOMAIN[d].short)}</a>`).join('')}<span class="small muted">Assunto ${m.topics.indexOf(t) + 1} de ${m.topics.length}</span></div>
      <article class="content">${t.html}</article>
      ${qs.length ? `<h2>Questão de fixação</h2>${qs.map(q => QUIZ_ENGINE.render(q)).join('')}` : ''}
      <div class="topic-actions"><div class="btn-row"><button class="btn ${studied ? 'ok' : 'primary'}" data-studied="${t.key}" aria-pressed="${studied}">${studied ? '✓ Estudado' : 'Marcar como estudado (m)'}</button></div></div>
      <nav class="topic-nav" aria-label="Navegação entre assuntos">${prev ? `<a class="btn" href="#/module/${prev.key}">← ${esc(prev.title)}</a>` : '<span></span>'}${next ? `<a class="btn" href="#/module/${next.key}">${esc(next.title)} →</a>` : '<span></span>'}</nav>`;
  },

  domain(did) {
    const d = DOMAIN[did]; if (!d) return RENDERERS.notFound();
    const mods = MODULES.filter(m => m.domains.includes(did));
    const st = PROGRESS_MANAGER.domainStats(did);
    const qs = QUESTION_BANK.filter(q => q.domain === did);
    return `<div class="crumbs"><a href="#/blueprint">Exam Blueprint</a> › Domínio</div>
      <h1>${esc(d.hubTitle || d.name)}</h1>
      <div class="topic-head"><span class="badge essencial">${d.weight}% do exame</span><span class="small muted">≈ ${d.approxQ} de 45 questões</span></div>
      <p class="lead">${esc(d.desc)}</p>
      <div style="margin-bottom:16px">${bar(st.pct)}<div class="small muted">${st.done}/${st.total} assuntos estudados · ${st.qAnswered}/${st.qTotal} questões de fixação respondidas</div></div>
      <div class="card content" style="margin-bottom:16px"><b>Objetivos oficiais (resumo):</b><ul>${d.objectives.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>
      ${mods.map(m => `<h2>Módulo ${m.num} · ${esc(m.title)} ${prioBadge(m.priority)}</h2><ol class="module-toc">${m.topics.map(t => `<li><a href="#/module/${t.key}"><span class="check ${PROGRESS_MANAGER.isStudied(t.key) ? 'on' : ''}" aria-hidden="true">${PROGRESS_MANAGER.isStudied(t.key) ? '✓' : ''}</span>${esc(t.title)}</a></li>`).join('')}</ol>`).join('')}
      ${qs.length ? `<h2>Praticar este domínio</h2><a class="btn primary" href="#/questions?d=${did}">Abrir as ${qs.length} questões do domínio</a>` : ''}`;
  },

  api(id) {
    return catalog({ title: 'PySpark API Reference', lead: 'Catálogo pesquisável das APIs cobradas. Filtre por nome, categoria, tipo de operação ou domínio. Assinaturas conferidas com a documentação do PySpark 4.x.', items: API_REF, kind: 'api', openId: id,
      cats: [...new Set(API_REF.map(a => a.cat))], kinds: [...new Set(API_REF.map(a => a.kind).filter(Boolean))] });
  },
  sql(id) {
    return catalog({ title: 'Spark SQL Reference', lead: 'Comandos e funções SQL mais relevantes para o exame, com equivalência na DataFrame API quando útil.', items: SQL_REF, kind: 'sql', openId: id,
      cats: [...new Set(SQL_REF.map(a => a.cat))], kinds: [] });
  },

  flashcards(id) {
    return `<h1>Flashcards</h1><p class="lead">Revise conceitos-chave. Classifique cada cartão; os marcados como “Não sei” e “Preciso revisar” voltam primeiro.</p>
      <div class="filters"><select id="fcDomain" aria-label="Filtrar por domínio"><option value="">Todos os domínios</option>${DOMAINS.map(d => `<option value="${d.id}">${esc(d.short)}</option>`).join('')}</select>
      <select id="fcStatus" aria-label="Filtrar por status"><option value="">Todos os status</option><option value="new">Não classificados</option><option value="dont">Não sei</option><option value="review">Preciso revisar</option><option value="know">Dominei</option></select></div>
      <div id="fcArea" data-start="${esc(id || '')}"></div>`;
  },

  questions(params) {
    return `<h1>Questões de fixação</h1><p class="lead">Uma ou duas questões curtas por tema, para checar a compreensão. A resposta só aparece depois da escolha. Os simulados completos ficam fora deste app (ver Decisões técnicas, TD-001).</p>
      <div class="filters"><select id="qDomain" aria-label="Domínio"><option value="">Todos os domínios</option>${DOMAINS.map(d => `<option value="${d.id}" ${params.d === d.id ? 'selected' : ''}>${esc(d.short)}</option>`).join('')}</select>
      <select id="qStatus" aria-label="Status"><option value="">Todas</option><option value="new">Não respondidas</option><option value="wrong">Erradas na 1ª tentativa</option><option value="right">Acertadas</option></select>
      <select id="qLevel" aria-label="Dificuldade"><option value="">Todas as dificuldades</option><option value="basico">Básico</option><option value="intermediario">Intermediário</option><option value="avancado">Avançado</option></select></div>
      <div id="qArea"></div>`;
  },

  compare() {
    const groups = {};
    CONTENT_DATA.compare.forEach(c => { (groups[c.module] = groups[c.module] || []).push(c); });
    return `<h1>Quadros comparativos</h1><p class="lead">Todas as comparações obrigatórias, reunidas em um lugar. Cada uma abre o assunto onde está explicada.</p>
      ${Object.keys(groups).map(mid => `<h2>Módulo ${MODULE[mid].num} · ${esc(MODULE[mid].title)}</h2><div class="grid g2">${groups[mid].map(c => `<a class="card" href="#/module/${c.module}/${c.topic}"><b>${esc(c.title)}</b><div class="small muted">${esc(TOPIC[c.module + '/' + c.topic].title)}</div></a>`).join('')}</div>`).join('')}`;
  },

  review() {
    const groups = {};
    CONTENT_DATA.review.forEach(r => { (groups[r.module] = groups[r.module] || []).push(r); });
    return `<h1>Revisão rápida</h1><p class="lead">Somente as dicas de prova e pegadinhas de todos os módulos, em ordem. Ideal para os últimos dias antes do exame.</p>
      <div class="filters"><select id="rvDomain" aria-label="Domínio"><option value="">Todos os domínios</option>${DOMAINS.map(d => `<option value="${d.id}">${esc(d.short)}</option>`).join('')}</select></div>
      <div class="content" id="rvArea">${Object.keys(groups).map(mid => `<section data-domains="${MODULE[mid].domains.join(' ')}"><h2>Módulo ${MODULE[mid].num} · ${esc(MODULE[mid].title)}</h2>${groups[mid].map(r => `<div class="small muted" style="margin:-4px 0 4px"><a href="#/module/${r.module}/${r.topic}">${esc(TOPIC[r.module + '/' + r.topic].title)}</a></div>${r.html}`).join('')}</section>`).join('')}</div>`;
  },

  progress() {
    const s = APP_STATE.get(); const o = PROGRESS_MANAGER.overall();
    const fl = Object.values(s.flash);
    const wrong = QUESTION_BANK.filter(q => s.quiz[q.id] && !s.quiz[q.id].firstOk);
    return `<h1>Progress Tracker</h1>
      ${storageNoticeHtml()}
      <div class="grid g4">
        <div class="card"><div class="stat">${o.done}/${o.total}</div><div class="stat-label">Assuntos estudados</div></div>
        <div class="card"><div class="stat">${MODULES.filter(m => s.modulesDone[m.id] || PROGRESS_MANAGER.moduleStats(m.id).complete).length}/${MODULES.length}</div><div class="stat-label">Módulos concluídos</div></div>
        <div class="card"><div class="stat">${o.qAnswered ? o.acc + '%' : '—'}</div><div class="stat-label">Acerto (1ª tentativa) em ${o.qAnswered} questões</div></div>
        <div class="card"><div class="stat">${fl.filter(v => v === 'know').length} / ${fl.filter(v => v === 'review').length} / ${fl.filter(v => v === 'dont').length}</div><div class="stat-label">Flashcards: dominei / revisar / não sei</div></div>
      </div>
      <h2>Por domínio</h2>
      <div class="card">${DOMAINS.map(d => { const st = PROGRESS_MANAGER.domainStats(d.id); return `<div class="domain-row"><div><b>${esc(d.short)}</b><div class="small muted">${st.done}/${st.total} assuntos · ${st.qCorrect}/${st.qAnswered} acertos</div></div><div>${d.weight}%</div><div class="bar-col">${bar(st.pct)}</div></div>`; }).join('')}</div>
      <h2>Erros recorrentes</h2>
      ${wrong.length ? `<div class="card content"><ul>${wrong.map(q => `<li><a href="#/module/${q.module}/${q.topic}">${esc((TOPIC[q.module + '/' + q.topic] || {}).title || q.topic)}</a> — <span class="muted">${esc(q.id)}</span>${s.quiz[q.id].lastOk ? ' <span class="pill" style="color:var(--ok)">corrigido depois</span>' : ''}</li>`).join('')}</ul><a class="btn" href="#/questions">Refazer as erradas</a></div>` : '<p class="muted">Nenhum erro registrado.</p>'}
      <h2>Histórico de estudos</h2>
      ${s.history.length ? `<div class="card content"><ul>${s.history.slice(0, 15).map(h => `<li><a href="${esc(h.route)}">${esc(h.title)}</a> <span class="small muted">${fmtDate(h.ts)}</span></li>`).join('')}</ul></div>` : '<p class="muted">Sem histórico.</p>'}
      <h2>Backup e restauração</h2>
      <div class="card"><p>O progresso fica no armazenamento local deste navegador${STORAGE_MANAGER.available ? '' : ' (<b>indisponível agora</b>)'}. Não há sincronização entre dispositivos: use o backup JSON para levar o progresso para outro navegador ou computador.</p>
        <div class="btn-row"><button class="btn primary" id="exportBtn">Exportar progresso (JSON)</button><label class="btn" for="importFile">Importar JSON</label><input type="file" id="importFile" accept="application/json,.json" hidden><button class="btn danger" id="resetBtn">Reiniciar todo o progresso</button></div></div>`;
  },

  favorites() {
    const favs = Object.entries(APP_STATE.get().favs).sort((a, b) => b[1] - a[1]);
    const rows = favs.map(([k]) => {
      const [type, ...rest] = k.split(':'); const id = rest.join(':');
      if (type === 'topic' && TOPIC[id]) return `<li><a href="#/module/${id}">${esc(TOPIC[id].title)}</a> <span class="small muted">Assunto · ${esc(MODULE[TOPIC[id].module].title)}</span> ${favBtn(k, TOPIC[id].title)}</li>`;
      if (type === 'module' && MODULE[id]) return `<li><a href="#/module/${id}">Módulo ${MODULE[id].num} · ${esc(MODULE[id].title)}</a> ${favBtn(k, MODULE[id].title)}</li>`;
      if (type === 'api') { const a = API_REF.find(x => x.id === id); if (a) return `<li><a href="#/api/${encodeURIComponent(id)}"><code>${esc(a.name)}</code></a> <span class="small muted">PySpark API</span> ${favBtn(k, a.name)}</li>`; }
      if (type === 'sql') { const a = SQL_REF.find(x => x.id === id); if (a) return `<li><a href="#/sql/${encodeURIComponent(id)}"><code>${esc(a.name)}</code></a> <span class="small muted">Spark SQL</span> ${favBtn(k, a.name)}</li>`; }
      return '';
    }).join('');
    return `<h1>Favoritos</h1><p class="lead">Assuntos, módulos e APIs marcados com ☆.</p>${rows ? `<div class="card content"><ul>${rows}</ul></div>` : '<div class="empty">Nenhum favorito ainda. Use a estrela ☆ ao lado dos títulos.</div>'}`;
  },

  references() { return CONTENT_DATA.referencesHtml; },
  notFound() { return '<h1>Página não encontrada</h1><p><a href="#/dashboard">Voltar ao Dashboard</a></p>'; }
};

function nextUnstudied() { return TOPIC_LIST.find(t => !PROGRESS_MANAGER.isStudied(t.key)); }
function storageNoticeHtml() { return STORAGE_MANAGER.available ? '' : '<div class="notice" role="alert"><b>Persistência indisponível.</b> Este navegador bloqueou o armazenamento local para arquivos abertos via file://. Seu progresso vale só nesta aba: use <a href="#/progress">Exportar progresso</a> antes de fechar.</div>'; }
function renderStorageNotice() { const m = $('#main'); if (m && !$('.notice', m)) m.insertAdjacentHTML('afterbegin', storageNoticeHtml()); }

/* Catálogo genérico (API e SQL) */
function catalog(cfg) {
  const domOpts = DOMAINS.map(d => `<option value="${d.id}">${esc(d.short)}</option>`).join('');
  return `<h1>${cfg.title}</h1><p class="lead">${cfg.lead}</p>
    <div class="filters" data-catalog="${cfg.kind}">
      <input type="search" id="catQ" placeholder="Filtrar por nome ou finalidade…" aria-label="Filtrar catálogo">
      <select id="catCat" aria-label="Categoria"><option value="">Todas as categorias</option>${cfg.cats.map(c => `<option>${esc(c)}</option>`).join('')}</select>
      ${cfg.kinds.length ? `<select id="catKind" aria-label="Tipo de operação"><option value="">Todos os tipos</option>${cfg.kinds.map(c => `<option>${esc(c)}</option>`).join('')}</select>` : ''}
      <select id="catDom" aria-label="Domínio"><option value="">Todos os domínios</option>${domOpts}</select>
    </div>
    <div class="small muted" id="catCount" style="margin-bottom:8px"></div>
    <div id="catList" data-open="${esc(cfg.openId || '')}"></div>`;
}
function catalogItemHtml(a, kind) {
  const favKey = kind + ':' + a.id;
  const kindPill = a.kind ? `<span class="pill">${esc(a.kind)}</span>` : '';
  if (kind === 'api') {
    return `<details class="api-item" id="item-${esc(a.id)}"><summary>${favBtn(favKey, a.name)}<span class="api-name">${esc(a.name)}</span><span class="pill">${esc(a.cat)}</span>${kindPill}<span class="api-desc">${esc(a.desc)}</span></summary>
      <div class="api-body content"><div class="codehilite"><pre><code>${esc(a.sig)}</code></pre></div>
      <dl><dt>Parâmetros</dt><dd>${a.params}</dd><dt>Retorno</dt><dd>${a.ret}</dd>${a.notes ? `<dt>Observações</dt><dd>${a.notes}</dd>` : ''}<dt>Compatibilidade</dt><dd>${a.compat}</dd><dt>Domínio</dt><dd>${a.domains.map(d => esc(DOMAIN[d].short)).join(', ')}</dd>${a.ref ? `<dt>Estudar</dt><dd><a href="#/module/${a.ref}">${esc((TOPIC[a.ref] || {}).title || a.ref)}</a></dd>` : ''}</dl>
      ${a.ex}</div></details>`;
  }
  return `<details class="api-item" id="item-${esc(a.id)}"><summary>${favBtn(favKey, a.name)}<span class="api-name">${esc(a.name)}</span><span class="pill">${esc(a.cat)}</span><span class="api-desc">${esc(a.desc)}</span></summary>
    <div class="api-body content">${a.syntax}${a.notes ? `<p><b>Observações:</b> ${a.notes}</p>` : ''}${a.df ? `<p><b>Equivalente na DataFrame API:</b></p>${a.df}` : ''}${a.ref ? `<p><a href="#/module/${a.ref}">Estudar: ${esc((TOPIC[a.ref] || {}).title || a.ref)}</a></p>` : ''}</div></details>`;
}
function bindCatalog(kind) {
  const items = kind === 'api' ? API_REF : SQL_REF;
  const list = $('#catList'); const openId = decodeURIComponent(list.dataset.open || '');
  function draw() {
    const q = norm($('#catQ').value), c = $('#catCat').value, k = $('#catKind') ? $('#catKind').value : '', d = $('#catDom').value;
    const f = items.filter(a => (!q || norm(a.name + ' ' + a.desc + ' ' + a.cat + ' ' + (a.sig || a.syntaxText || '')).includes(q)) && (!c || a.cat === c) && (!k || a.kind === k) && (!d || a.domains.includes(d)));
    $('#catCount').textContent = f.length + ' de ' + items.length + ' itens';
    list.innerHTML = f.length ? f.map(a => catalogItemHtml(a, kind)).join('') : '<div class="empty">Nada encontrado com esses filtros.</div>';
    enhanceCode(list);
  }
  ['catQ', 'catCat', 'catKind', 'catDom'].forEach(id => { const el = document.getElementById(id); if (el) el.addEventListener('input', draw); });
  draw();
  if (openId) { const el = document.getElementById('item-' + openId); if (el) { el.open = true; setTimeout(() => el.scrollIntoView({ block: 'start' }), 30); } }
}

/* Flashcards */
function bindFlashcards() {
  const area = $('#fcArea'); const s = () => APP_STATE.get();
  const order = { dont: 0, review: 1, undefined: 2, know: 3 };
  let deck = [], pos = 0, shown = false;
  function build() {
    const d = $('#fcDomain').value, st = $('#fcStatus').value;
    deck = FLASHCARD_DATA.filter(f => (!d || f.domain === d) && (!st || (st === 'new' ? !s().flash[f.id] : s().flash[f.id] === st)));
    deck.sort((a, b) => (order[s().flash[a.id]] - order[s().flash[b.id]]));
    const start = area.dataset.start; if (start) { const i = deck.findIndex(f => f.id === start); if (i >= 0) pos = i; area.dataset.start = ''; } else pos = 0;
    shown = false; draw();
  }
  function draw() {
    if (!deck.length) { area.innerHTML = '<div class="empty">Nenhum cartão com esses filtros.</div>'; return; }
    const f = deck[pos]; const cur = s().flash[f.id];
    const lbl = { dont: 'Não sei', review: 'Preciso revisar', know: 'Dominei' };
    area.innerHTML = `<div class="flash"><div class="small muted" style="margin-bottom:6px">Cartão ${pos + 1} de ${deck.length} · ${esc(DOMAIN[f.domain].short)} · ${esc(f.level)}${cur ? ' · status: <b>' + lbl[cur] + '</b>' : ''}</div>
      <div class="flash-card" aria-live="polite"><div class="fc-q">${f.q}</div>${shown ? `<div class="fc-a">${f.a}</div>${f.x ? `<div class="fc-x">${f.x}</div>` : ''}${f.ref && TOPIC[f.ref] ? `<div class="small" style="margin-top:8px"><a href="#/module/${f.ref}">Estudar: ${esc(TOPIC[f.ref].title)}</a></div>` : ''}` : ''}</div>
      <div class="btn-row" style="margin-top:12px;justify-content:center">
        <button class="btn" id="fcPrev" ${pos === 0 ? 'disabled' : ''}>←</button>
        ${shown ? `<button class="btn danger" data-fc="dont">Não sei</button><button class="btn" data-fc="review">Preciso revisar</button><button class="btn ok" data-fc="know">Dominei</button>` : `<button class="btn primary" id="fcShow">Mostrar resposta (espaço)</button>`}
        <button class="btn" id="fcNext" ${pos >= deck.length - 1 ? 'disabled' : ''}>→</button></div></div>`;
  }
  area.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.id === 'fcShow') { shown = true; draw(); }
    else if (b.id === 'fcPrev') { pos = Math.max(0, pos - 1); shown = false; draw(); }
    else if (b.id === 'fcNext') { pos = Math.min(deck.length - 1, pos + 1); shown = false; draw(); }
    else if (b.dataset.fc) { const f = deck[pos]; APP_STATE.set(st => { st.flash[f.id] = b.dataset.fc; }); if (pos < deck.length - 1) pos++; shown = false; draw(); }
  });
  bindFlashcards.key = (e) => { if (!$('#fcArea')) return false; if (e.key === ' ') { const sb = $('#fcShow'); if (sb) { sb.click(); return true; } } if (e.key === 'ArrowRight') { const n = $('#fcNext'); if (n && !n.disabled) n.click(); return true; } if (e.key === 'ArrowLeft') { const p = $('#fcPrev'); if (p && !p.disabled) p.click(); return true; } return false; };
  $('#fcDomain').addEventListener('input', build); $('#fcStatus').addEventListener('input', build);
  build();
}

/* Questões */
function bindQuestions() {
  function draw() {
    const d = $('#qDomain').value, st = $('#qStatus').value, lv = $('#qLevel').value; const s = APP_STATE.get().quiz;
    const f = QUESTION_BANK.filter(q => (!d || q.domain === d) && (!lv || q.level === lv) && (!st || (st === 'new' ? !s[q.id] : st === 'wrong' ? (s[q.id] && !s[q.id].firstOk) : (s[q.id] && s[q.id].firstOk))));
    $('#qArea').innerHTML = `<div class="small muted" style="margin-bottom:8px">${f.length} questões</div>` + (f.length ? f.map(q => QUIZ_ENGINE.render(q, { showRef: true })).join('') : '<div class="empty">Nenhuma questão com esses filtros.</div>');
    enhanceCode($('#qArea'));
  }
  ['qDomain', 'qStatus', 'qLevel'].forEach(id => $('#' + id).addEventListener('input', draw));
  draw();
}

/* Progresso: export/import/reset */
function bindProgress() {
  $('#exportBtn').addEventListener('click', () => {
    const data = { app: 'apache-spark-associate-study-hub', exportedAt: new Date().toISOString(), state: APP_STATE.get() };
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'spark-study-hub-progresso-' + new Date().toISOString().slice(0, 10) + '.json';
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); toast('Progresso exportado.');
  });
  $('#importFile').addEventListener('change', e => {
    const file = e.target.files[0]; if (!file) return;
    const r = new FileReader();
    r.onload = () => {
      try {
        const data = JSON.parse(r.result); const st = data && data.state;
        if (!data || data.app !== 'apache-spark-associate-study-hub' || !validateState(st)) throw new Error('Arquivo não é um backup válido deste app.');
        if (!confirm('Substituir o progresso atual pelo do arquivo importado?')) return;
        APP_STATE.replace(st); THEME_MANAGER.init(); toast('Progresso importado.'); NAVIGATION.route();
      } catch (err) { alert('Não foi possível importar: ' + err.message); }
    };
    r.onerror = () => alert('Falha ao ler o arquivo.');
    r.readAsText(file); e.target.value = '';
  });
  $('#resetBtn').addEventListener('click', () => {
    if (confirm('Apagar TODO o progresso (assuntos, questões, flashcards, favoritos e histórico)? Esta ação não pode ser desfeita. Recomenda-se exportar antes.')) { APP_STATE.reset(); toast('Progresso reiniciado.'); NAVIGATION.route(); }
  });
}

/* Realce: rótulo e botão copiar */
function enhanceCode(root) {
  $$('.codehilite', root).forEach(b => {
    if (b.dataset.enh) return; b.dataset.enh = '1';
    const lang = b.dataset.lang; if (lang) b.insertAdjacentHTML('afterbegin', `<span class="code-label">${esc(lang)}</span>`);
    if (navigator.clipboard) b.insertAdjacentHTML('afterbegin', '<button class="copy-btn" type="button" aria-label="Copiar código">copiar</button>');
  });
  $$('.content table', root).forEach(t => { if (!t.parentElement.classList.contains('table-wrap')) { const w = document.createElement('div'); w.className = 'table-wrap'; t.parentNode.insertBefore(w, t); w.appendChild(t); } });
}

/* ============================== NAVIGATION ============================== */
const NAV_ITEMS = [
  { group: 'Visão geral', items: [['#/dashboard', 'Dashboard'], ['#/blueprint', 'Exam Blueprint'], ['#/modules', 'Study Modules']] },
  { group: 'Consulta', items: [['#/api', 'PySpark API Reference'], ['#/sql', 'Spark SQL Reference'], ['#/compare', 'Quadros comparativos'], ['#/review', 'Revisão rápida']] },
  { group: 'Domínios', items: [['#/domain/df', 'DataFrame API'], ['#/domain/arch', 'Architecture & Execution'], ['#/domain/sql', 'Using Spark SQL'], ['#/domain/tune', 'Performance & Troubleshooting'], ['#/domain/stream', 'Structured Streaming'], ['#/domain/connect', 'Spark Connect'], ['#/domain/pandas', 'Pandas API on Spark']] },
  { group: 'Prática', items: [['#/flashcards', 'Flashcards'], ['#/questions', 'Questões de fixação']] },
  { group: 'Acompanhamento', items: [['#/progress', 'Progress Tracker'], ['#/favorites', 'Favoritos'], ['#/references', 'Official References']] }
];
const NAVIGATION = {
  renderSidebar() {
    const cur = location.hash || '#/dashboard';
    const groups = NAV_ITEMS.map(g => `<div class="nav-group"><h2>${g.group}</h2>${g.items.map(([h, l]) => `<a class="nav-link ${cur === h || (h !== '#/dashboard' && cur.startsWith(h + '/')) || (h === '#/questions' && cur.startsWith('#/questions')) ? 'active' : ''}" href="${h}">${l}</a>`).join('')}</div>`).join('');
    const mods = `<div class="nav-group"><h2>Módulos</h2>${MODULES.map(m => { const st = PROGRESS_MANAGER.moduleStats(m.id); return `<a class="nav-link ${cur === '#/module/' + m.id || cur.startsWith('#/module/' + m.id + '/') ? 'active' : ''}" href="#/module/${m.id}"><span class="num">${m.num}</span>${esc(m.title)}<span class="dot ${st.complete ? 'done' : st.done ? 'part' : ''}" title="${st.done}/${st.total}"></span></a>`; }).join('')}</div>`;
    $('#sidebar').innerHTML = groups + mods;
  },
  parse() {
    const h = (location.hash || '#/dashboard').slice(2); const [path, qs] = h.split('?');
    const params = Object.fromEntries(new URLSearchParams(qs || ''));
    return { parts: path.split('/').filter(Boolean).map(decodeURIComponent), params };
  },
  route() {
    const { parts, params } = this.parse(); const main = $('#main'); let html, title = 'Spark Study Hub', after = null;
    const [a, b, c] = parts;
    try {
      switch (a) {
        case undefined: case 'dashboard': html = RENDERERS.dashboard(); title = 'Dashboard'; break;
        case 'blueprint': html = RENDERERS.blueprint(); title = 'Exam Blueprint'; break;
        case 'modules': html = RENDERERS.modules(); title = 'Study Modules'; break;
        case 'module':
          if (c) { html = RENDERERS.topic(b, c); title = (TOPIC[b + '/' + c] || {}).title || title; }
          else { html = RENDERERS.module(b); title = MODULE[b] ? 'Módulo ' + MODULE[b].num + ' · ' + MODULE[b].title : title; }
          break;
        case 'domain': html = RENDERERS.domain(b); title = DOMAIN[b] ? DOMAIN[b].short : title; break;
        case 'api': html = RENDERERS.api(b); title = 'PySpark API Reference'; after = () => bindCatalog('api'); break;
        case 'sql': html = RENDERERS.sql(b); title = 'Spark SQL Reference'; after = () => bindCatalog('sql'); break;
        case 'flashcards': html = RENDERERS.flashcards(b); title = 'Flashcards'; after = bindFlashcards; break;
        case 'questions': html = RENDERERS.questions(params); title = 'Questões de fixação'; after = bindQuestions; break;
        case 'compare': html = RENDERERS.compare(); title = 'Quadros comparativos'; break;
        case 'review': html = RENDERERS.review(); title = 'Revisão rápida'; after = () => { $('#rvDomain').addEventListener('input', e => { $$('#rvArea section').forEach(s => { s.hidden = !!e.target.value && !s.dataset.domains.split(' ').includes(e.target.value); }); }); }; break;
        case 'progress': html = RENDERERS.progress(); title = 'Progress Tracker'; after = bindProgress; break;
        case 'favorites': html = RENDERERS.favorites(); title = 'Favoritos'; break;
        case 'references': html = RENDERERS.references(); title = 'Official References'; break;
        default: html = RENDERERS.notFound();
      }
    } catch (err) { console.error(err); html = `<h1>Erro ao montar a página</h1><p class="muted">${esc(err.message)}</p><p><a href="#/dashboard">Voltar ao Dashboard</a></p>`; }
    main.innerHTML = html; document.title = title + ' · Spark Study Hub';
    enhanceCode(main); if (after) after();
    this.renderSidebar(); closeMenu();
    const restoring = this._restore; this._restore = false;
    if (!restoring) window.scrollTo(0, 0);
    if (a === 'module' || a === 'domain') PROGRESS_MANAGER.visit(location.hash, title);
    if (!this._first) main.focus({ preventScroll: true }); this._first = false;
  }
};

/* ============================== EVENTS ============================== */
function closeMenu() { $('#sidebar').classList.remove('open'); $('#backdrop').classList.remove('open'); $('#menuBtn').setAttribute('aria-expanded', 'false'); }
function bindGlobal() {
  $('#themeBtn').addEventListener('click', () => THEME_MANAGER.toggle());
  $('#menuBtn').addEventListener('click', () => { const o = !$('#sidebar').classList.contains('open'); $('#sidebar').classList.toggle('open', o); $('#backdrop').classList.toggle('open', o); $('#menuBtn').setAttribute('aria-expanded', String(o)); });
  $('#backdrop').addEventListener('click', closeMenu);
  window.addEventListener('hashchange', () => NAVIGATION.route());

  document.addEventListener('click', e => {
    const opt = e.target.closest('.opt'); if (opt && !opt.disabled) { QUIZ_ENGINE.answer(opt.dataset.q, +opt.dataset.i); return; }
    const rt = e.target.closest('[data-retry-btn]'); if (rt) { QUIZ_ENGINE.reset(rt.dataset.retryBtn); return; }
    const fav = e.target.closest('[data-fav]'); if (fav) { e.preventDefault(); e.stopPropagation(); const on = PROGRESS_MANAGER.toggleFav(fav.dataset.fav); fav.setAttribute('aria-pressed', on); fav.textContent = on ? '★' : '☆'; toast(on ? 'Adicionado aos favoritos' : 'Removido dos favoritos'); return; }
    const st = e.target.closest('[data-studied]'); if (st) { const on = PROGRESS_MANAGER.toggleStudied(st.dataset.studied); st.className = 'btn ' + (on ? 'ok' : 'primary'); st.setAttribute('aria-pressed', on); st.textContent = on ? '✓ Estudado' : 'Marcar como estudado (m)'; NAVIGATION.renderSidebar(); if (on) toast('Assunto marcado como estudado'); return; }
    const mm = e.target.closest('[data-mark-module]'); if (mm) { const mid = mm.dataset.markModule; const all = PROGRESS_MANAGER.moduleStats(mid).complete; APP_STATE.set(s => { MODULE[mid].topics.forEach(t => { s.topics[t.key] = { studied: !all, ts: Date.now() }; }); s.modulesDone[mid] = !all; }); NAVIGATION._restore = true; NAVIGATION.route(); return; }
    const cp = e.target.closest('.copy-btn'); if (cp) { const code = cp.parentElement.querySelector('pre').innerText; navigator.clipboard.writeText(code).then(() => toast('Código copiado'), () => toast('Não foi possível copiar')); return; }
  });

  // Busca global
  const inp = $('#searchInput'), box = $('#searchResults'); let sel = -1;
  function drawSearch() {
    const q = inp.value.trim(); if (q.length < 2) { box.classList.remove('open'); box.innerHTML = ''; return; }
    const r = SEARCH.query(q); sel = -1;
    box.innerHTML = r.length ? r.map((it, i) => `<a href="${esc(it.route)}" role="option" data-i="${i}"><div class="sr-kind">${esc(it.kind)}</div><div>${esc(it.title)}</div><div class="sr-snip">${SEARCH.snippet(it, q)}</div></a>`).join('') : '<div style="padding:12px 14px" class="muted">Nada encontrado.</div>';
    box.classList.add('open');
  }
  inp.addEventListener('input', drawSearch);
  inp.addEventListener('focus', drawSearch);
  inp.addEventListener('keydown', e => {
    const links = $$('a', box);
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (!links.length) return; sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + links.length) % links.length; links.forEach((l, i) => l.classList.toggle('active', i === sel)); links[sel].scrollIntoView({ block: 'nearest' }); }
    else if (e.key === 'Enter') { const l = links[sel >= 0 ? sel : 0]; if (l) { location.hash = l.getAttribute('href'); box.classList.remove('open'); inp.blur(); } }
    else if (e.key === 'Escape') { box.classList.remove('open'); inp.blur(); }
  });
  box.addEventListener('click', e => { if (e.target.closest('a')) { box.classList.remove('open'); inp.value = ''; } });
  document.addEventListener('click', e => { if (!e.target.closest('.search-wrap')) box.classList.remove('open'); });

  // Atalhos de teclado
  document.addEventListener('keydown', e => {
    const tag = (e.target.tagName || '').toLowerCase();
    if (tag === 'input' || tag === 'textarea' || tag === 'select' || e.ctrlKey || e.metaKey || e.altKey) return;
    if (bindFlashcards.key && bindFlashcards.key(e)) { e.preventDefault(); return; }
    if (e.key === '/') { e.preventDefault(); inp.focus(); }
    else if (e.key === 't') THEME_MANAGER.toggle();
    else if (e.key === 'm') { const b = $('[data-studied]'); if (b) b.click(); }
    else if (e.key === ']' || e.key === '[') { const nav = $$('.topic-nav a'); const want = e.key === ']' ? nav.find(a => a.textContent.trim().endsWith('→')) : nav.find(a => a.textContent.trim().startsWith('←')); if (want) location.hash = want.getAttribute('href'); }
  });
}

function countdown() {
  const days = Math.ceil((EXAM_DATE - new Date(new Date().toDateString())) / 86400000);
  $('#countdown').innerHTML = days > 0 ? `Prova em <b>${days}</b> dia${days === 1 ? '' : 's'}` : days === 0 ? '<b>Prova hoje!</b>' : '';
}

/* ============================== BOOT ============================== */
window.addEventListener('error', ev => { console.error('Erro JS:', ev.message); });
THEME_MANAGER.init();
bindGlobal();
countdown();
NAVIGATION._first = true;
NAVIGATION.route();
})();
