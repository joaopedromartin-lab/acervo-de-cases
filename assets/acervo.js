/* =====================================================================
   Acervo de Cases V4 · comportamento
   Motion com as curvas do DS (spring em linear() no CSS), scramble do label,
   glitch, busca com sugestões (combobox), filtros, ordenação e estado na URL.
   ===================================================================== */
(function () {
  'use strict';
  var REDUCE = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var norm = function (s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().trim(); };

  function onView(el, fn, th) {
    if (!('IntersectionObserver' in window)) { fn(); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.disconnect(); fn(); } }); }, { threshold: th || 0 });
    io.observe(el);
  }

  /* ---------- entrada por linha: palavras agrupadas por linha, 0.1s por linha ---------- */
  function split(el) {
    var nodes = Array.prototype.slice.call(el.childNodes), frag = document.createDocumentFragment();
    nodes.forEach(function (n) {
      if (n.nodeType === 3) {
        n.nodeValue.split(/( +)/).forEach(function (part, k) {
          if (!part) return;
          /* pontuação colada ao destaque anterior ("<b>x</b>.") não pode cair sozinha na linha seguinte */
          var prev = frag.lastChild;
          if (k === 0 && !/^ +$/.test(part) && prev && prev.nodeType === 1 && prev.className === 'w') { prev.appendChild(document.createTextNode(part)); return; }
          if (/^ +$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
          var w = document.createElement('span'); w.className = 'w'; w.textContent = part; frag.appendChild(w);
        });
      } else if (n.nodeType === 1) {
        /* destaque (<b>): quebra por palavra, mantendo o peso em cada uma */
        n.textContent.split(/( +)/).forEach(function (part) {
          if (!part) return;
          if (/^ +$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
          var w2 = document.createElement('span'), b = n.cloneNode(false);
          w2.className = 'w'; b.textContent = part; w2.appendChild(b); frag.appendChild(w2);
        });
      }
    });
    el.textContent = ''; el.appendChild(frag);
  }
  function playLines(el, start, stagger) {
    var last = null, line = -1;
    $$('.w', el).forEach(function (w) {
      var top = Math.round(w.offsetTop);
      if (last === null || Math.abs(top - last) > 4) { line++; last = top; }
      w.style.setProperty('--d', (start + line * stagger).toFixed(2) + 's');
    });
    el.classList.add('is-in');
  }

  /* ---------- scramble (porta do "Scramble Appear" do DS) ---------- */
  var SCR = '@#$%^&*()_+[]{}|;:,.<>?~';
  function scramble(p, o) {
    var text = o.text, len = text.length, n = o.letters;
    var w = 0.2 + (o.speed - 1) / 99 * (0.002 - 0.2), total = w * (len + n) * 1000;
    function rnd() { var s = ''; for (var i = 0; i < len; i++) { var c = SCR[Math.floor(Math.random() * SCR.length)]; s += text[i] === ' ' ? ' ' : c; } return s; }
    function I(e, t, n2, r, i) { return t === n2 ? r : r + (e - t) / (n2 - t) * (i - r); }
    function L(e, a, b) { return Math.max(a, Math.min(e, b)); }
    function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
    var r = rnd(), lastSwap = 0, t0 = null;
    function render(g) {
      var e2 = I(g, 0, 1, len, -n), t2 = I(g, 0, 1, len + n, 0);
      var segs = [[text.substring(0, L(e2, 0, len)), 0], [r.substring(L(e2, 0, len), L(t2, 0, len)), 1], [text.substring(L(t2, 0, len), len), 2]];
      p.innerHTML = segs.filter(function (s) { return s[0].length; }).map(function (s) {
        return s[1] === 0 ? '<span style="opacity:0">' + esc(s[0]) + '</span>' : s[1] === 1 ? '<span style="color:' + o.color + '">' + esc(s[0]) + '</span>' : esc(s[0]);
      }).join('');
    }
    render(0);
    function frame(now) {
      if (t0 === null) { t0 = now; lastSwap = now; }
      if (now - lastSwap >= w * 1000) { r = rnd(); lastSwap = now; }
      var g = Math.min(1, (now - t0) / total);
      render(g);
      if (g < 1) requestAnimationFrame(frame); else p.textContent = text;
    }
    setTimeout(function () { requestAnimationFrame(frame); }, (o.delay || 0) * 1000);
  }

  /* ---------- motion geral ---------- */
  function motion() {
    // títulos e subtítulos com entrada por linha
    $$('.split').forEach(function (el) {
      split(el);
      var hero = el.closest('[data-hero]');
      var start = parseFloat(el.getAttribute('data-start') || (hero ? '0.9' : '0.2'));
      var stag = parseFloat(el.getAttribute('data-stagger') || '0.1');
      if (REDUCE) { el.classList.add('is-in'); return; }
      if (hero) { requestAnimationFrame(function () { playLines(el, start, stag); }); }
      else onView(el, function () { playLines(el, start, stag); }, 0.5);
    });
    // blocos que sobem / aparecem
    $$('.rise,.fade-up,[data-reveal]').forEach(function (el) {
      if (el.closest('[data-hero]')) { requestAnimationFrame(function () { el.classList.add('is-in'); }); return; }
      onView(el, function () { el.classList.add('is-in'); }, 0.15);
    });
    // label de seção: scramble da direita, 10 letras, início 0.5s, letras verdes
    $$('[data-scramble]').forEach(function (l) {
      if (REDUCE) return;
      var text = l.textContent;
      l.innerHTML = '<span style="opacity:0">' + text.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span>';
      onView(l, function () { scramble(l, { text: text, letters: 10, speed: 92, color: '#0e8420', delay: 0.5 }); }, 0.5);
    });
    // glitch: liga depois da entrada da headline
    $$('.v4-glitch').forEach(function (g) {
      if (REDUCE) return;
      setTimeout(function () { g.style.setProperty('--v4-glitch-delay', (-Math.random() * 3.6).toFixed(2) + 's'); g.classList.add('is-glitch-live'); }, 2400);
    });
    // pausar animações contínuas (linhas, faixa de clientes, glitch)
    $$('[data-motion-toggle]').forEach(function (b) {
      var label = b.querySelector('span');
      b.addEventListener('click', function () {
        var paused = document.documentElement.classList.toggle('is-paused');
        var t = paused ? 'Retomar animações' : 'Pausar animações';
        label.textContent = t; if (b.hasAttribute('aria-label')) b.setAttribute('aria-label', t);
      });
    });
  }

  /* ---------- header: logo vermelho e linha escura fora do hero ---------- */
  function header() {
    var hdr = $('.v4-header'), hero = $('[data-hero]'); if (!hdr || !hero) return;
    function tone() {
      var light = hero.getBoundingClientRect().bottom < hdr.offsetHeight / 2;
      hdr.classList.toggle('is-light', light);
      if (!light) $$('.v4-header-nav a.is-active').forEach(function (a) { a.classList.remove('is-active'); });
    }
    window.addEventListener('scroll', tone, { passive: true }); tone();
    var links = $$('.v4-header-nav a[href^="#"]');
    if (!('IntersectionObserver' in window) || !links.length) return;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && hdr.classList.contains('is-light')) links.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + e.target.id); }); });
    }, { rootMargin: '-45% 0px -50% 0px' });
    links.forEach(function (a) { var t = document.getElementById(a.getAttribute('href').slice(1)); if (t) io.observe(t); });
  }

  /* ---------- toast ---------- */
  var toastT;
  function toast(msg) {
    var t = $('[data-toast]'); if (!t) return;
    t.textContent = msg; t.classList.add('is-on');
    clearTimeout(toastT); toastT = setTimeout(function () { t.classList.remove('is-on'); }, 2200);
  }

  /* ---------- página do case ---------- */
  function casePage() {
    /* foto do topo: encaixa o carro no centro do medidor, em qualquer tela */
    (function () {
      var ph = $('.hero-photo[data-fit="gauge"]'); if (!ph) return;
      var hero = ph.parentElement, g = $('.gauge', hero); if (!g) return;
      var d = ph.dataset, AR = +d.ar || 4000 / 2609, CAR_W = +d.w || .345, CAR_Y = +d.y || .49, CAR_X = +d.x || .5;   /* proporção da foto, largura e centro vertical do objeto */
      function fit() {
        var hr = hero.getBoundingClientRect(), gr = g.getBoundingClientRect();
        var gx = gr.left + gr.width / 2 - hr.left, gy = gr.top + gr.height / 2 - hr.top;
        var W = Math.max(gr.width * 1.35 / CAR_W, hr.height * AR, (hr.width - gx) / (1 - CAR_X)), H = W / AR;   /* cobre até a borda direita */
        var left = gx - W * CAR_X, top = Math.min(0, Math.max(hr.height - H, gy - H * CAR_Y));
        ph.style.backgroundSize = W + 'px ' + H + 'px';
        ph.style.backgroundPosition = left + 'px ' + top + 'px';
        var m = left > 0 ? 'linear-gradient(90deg,transparent ' + left + 'px,#000 ' + (left + 220) + 'px)' : 'none';
        ph.style.webkitMaskImage = m; ph.style.maskImage = m;
      }
      fit();
      addEventListener('resize', function () { requestAnimationFrame(fit); });
      addEventListener('load', fit);
      setTimeout(fit, 1800);   /* depois da entrada do medidor */
    })();
    $$('[data-copy-link]').forEach(function (b) {
      b.addEventListener('click', function () {
        var url = location.href.split('#')[0];
        if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(url).then(function () { toast('Link copiado'); }, function () { toast(url); });
        else { window.prompt('Copie o link do case:', url); }
      });
    });
    $$('[data-print]').forEach(function (b) { b.addEventListener('click', function () { window.print(); }); });
    // modo apresentação: tela cheia
    $$('[data-present]').forEach(function (b) {
      var label = b.querySelector('span');
      if (!document.fullscreenEnabled) { b.hidden = true; return; }
      b.addEventListener('click', function () {
        if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen().catch(function () {});
      });
      document.addEventListener('fullscreenchange', function () {
        label.textContent = document.fullscreenElement ? 'Sair da apresentação' : 'Apresentar';
        if (document.fullscreenElement) window.scrollTo({ top: 0 });
      });
    });
    // contagem do ROAS no medidor (de antes para depois)
    $$('[data-count]').forEach(function (el) {
      var to = parseFloat(el.getAttribute('data-count')), from = parseFloat(el.getAttribute('data-from') || '0'), dec = +el.getAttribute('data-dec');
      var fmt = function (v) { return v.toLocaleString('pt-BR', { minimumFractionDigits: dec, maximumFractionDigits: dec }); };
      if (REDUCE) { el.textContent = fmt(to); return; }
      el.textContent = fmt(from);
      setTimeout(function () {
        var t0 = null, D = 1800;
        function step(now) {
          if (t0 === null) t0 = now;
          var x = Math.min(1, (now - t0) / D), k = 1 - Math.pow(1 - x, 4);
          el.textContent = fmt(from + (to - from) * k);
          if (x < 1) requestAnimationFrame(step); else el.textContent = fmt(to);
        }
        requestAnimationFrame(step);
      }, 900);
    });
  }

  /* ---------- home: busca, filtros, ordenação ---------- */
  function home() {
    var grid = $('[data-grid]'); if (!grid) return;
    var cards = $$('.case-card', grid);
    var input = $('[data-search-input]'), mirror = $('[data-search-mirror]'), form = $('[data-search-form]');
    var list = $('#q-list'), clearBtn = $('[data-search-clear]');
    var sortSel = $('[data-sort]'), countLabel = $('[data-count-label]'), empty = $('[data-empty]'), active = $('[data-active]');
    var KEYS = { segmento: 'seg', solucao: 'sol', porte: 'porte' };
    var state = { q: '', segmento: [], solucao: [], porte: [], ordem: 'regiao' };

    function cardVals(c, key) {
      if (key === 'segmento') return [c.dataset.seg];
      if (key === 'solucao') return c.dataset.sol.split('|');
      return [c.dataset.porte];
    }
    function matchQ(c, q) {
      if (!q) return true;
      var hay = c.dataset.search;
      return norm(q).split(/\s+/).every(function (t) { return hay.indexOf(t) !== -1; });
    }
    function matches(c, skip) {
      if (!matchQ(c, state.q)) return false;
      return Object.keys(KEYS).every(function (k) {
        if (k === skip || !state[k].length) return true;
        var vals = cardVals(c, k);
        return state[k].some(function (v) { return vals.indexOf(v) !== -1; });
      });
    }

    function render() {
      var shown = 0;
      cards.forEach(function (c) { var ok = matches(c); c.hidden = !ok; if (ok) shown++; });
      countLabel.innerHTML = '<b>' + shown + '</b> ' + (shown === 1 ? 'case' : 'cases') + (shown < cards.length ? ' de ' + cards.length : '');
      empty.classList.toggle('is-on', shown === 0);
      // contagem por opção (considerando os outros filtros) e checkboxes
      Object.keys(KEYS).forEach(function (k) {
        $$('input[name="' + k + '"]').forEach(function (inp) {
          inp.checked = state[k].indexOf(inp.value) !== -1;
          var n = cards.filter(function (c) { return matches(c, k) && cardVals(c, k).indexOf(inp.value) !== -1; }).length;
          var lab = inp.closest('.opt'); lab.querySelector('[data-n]').textContent = n; lab.classList.toggle('is-empty', n === 0 && !inp.checked);
        });
        var btn = $('[data-filter-btn="' + k + '"]');
        btn.classList.toggle('has-count', state[k].length > 0);
        btn.querySelector('[data-count]').textContent = state[k].length || '';
      });
      // chips dos filtros ativos
      var chips = '';
      if (state.q) chips += chip('q', state.q, '“' + state.q + '”');
      Object.keys(KEYS).forEach(function (k) { state[k].forEach(function (v) { chips += chip(k, v, v); }); });
      if (chips) chips += '<button class="chip-clear" type="button" data-clear-all>Limpar tudo</button>';
      active.innerHTML = chips;
      // ordenação
      var sorted = cards.slice().sort(function (a, b) {
        if (state.ordem === 'roas') return parseFloat(b.dataset.roas) - parseFloat(a.dataset.roas);
        if (state.ordem === 'nome') return a.dataset.name.localeCompare(b.dataset.name, 'pt-BR');
        return a.dataset.order - b.dataset.order;
      });
      sorted.forEach(function (c) { grid.appendChild(c); });
      sortSel.value = state.ordem;
      if (mirror.value !== state.q) mirror.value = state.q;
      if (input.value !== state.q && document.activeElement !== input) input.value = state.q;
      form.classList.toggle('has-value', !!input.value);
      writeURL();
    }
    function chip(k, v, label) {
      var safe = String(label).replace(/&/g, '&amp;').replace(/</g, '&lt;');
      return '<button class="chip" type="button" data-remove="' + k + '" data-value="' + String(v).replace(/"/g, '&quot;') + '" aria-label="Remover filtro ' + safe + '">' + safe +
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>';
    }

    // estado na URL (o vendedor pode mandar o link já filtrado)
    function writeURL() {
      var p = new URLSearchParams();
      if (state.q) p.set('q', state.q);
      Object.keys(KEYS).forEach(function (k) { if (state[k].length) p.set(k, state[k].join(',')); });
      if (state.ordem !== 'regiao') p.set('ordem', state.ordem);
      var qs = p.toString();
      history.replaceState(null, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
    }
    function readURL() {
      var p = new URLSearchParams(location.search);
      state.q = p.get('q') || '';
      Object.keys(KEYS).forEach(function (k) { state[k] = p.get(k) ? p.get(k).split(',') : []; });
      state.ordem = p.get('ordem') || 'regiao';
      input.value = state.q;
    }

    function toggle(k, v, on) {
      var arr = state[k], i = arr.indexOf(v);
      if (on && i === -1) arr.push(v); else if (!on && i !== -1) arr.splice(i, 1);
      render();
    }
    function clearAll() { state.q = ''; input.value = ''; Object.keys(KEYS).forEach(function (k) { state[k] = []; }); render(); }
    function goToCases() { var s = document.getElementById('cases'); if (s) s.scrollIntoView({ behavior: REDUCE ? 'auto' : 'smooth' }); }

    // filtros
    $$('.filter-panel input[type="checkbox"]').forEach(function (inp) {
      inp.addEventListener('change', function () { toggle(inp.name, inp.value, inp.checked); });
    });
    $$('[data-clear-group]').forEach(function (b) { b.addEventListener('click', function () { state[b.getAttribute('data-clear-group')] = []; render(); }); });
    document.addEventListener('click', function (e) {
      var rm = e.target.closest('[data-remove]');
      if (rm) {
        var k = rm.getAttribute('data-remove');
        if (k === 'q') { state.q = ''; input.value = ''; render(); } else toggle(k, rm.getAttribute('data-value'), false);
        return;
      }
      if (e.target.closest('[data-clear-all]')) clearAll();
    });
    sortSel.addEventListener('change', function () { state.ordem = sortSel.value; render(); });
    mirror.addEventListener('input', function () { state.q = mirror.value.trim(); render(); });

    // atalhos do hero
    $$('[data-quick]').forEach(function (b) {
      b.addEventListener('click', function () {
        var parts = b.getAttribute('data-quick').split(':'), k = parts[0] === 'seg' ? 'segmento' : 'solucao', v = parts.slice(1).join(':');
        if (state[k].indexOf(v) === -1) state[k].push(v);
        var pnl = b.closest('[popover]'); if (pnl && pnl.hidePopover) try { pnl.hidePopover(); } catch (e) {}
        render(); goToCases();
      });
    });

    /* combobox de busca (ARIA 1.2: input role=combobox + listbox) */
    var opts = [], activeIdx = -1;
    function suggest() {
      var q = input.value.trim();
      if (!q) { closeList(); return; }
      var found = cards.filter(function (c) { return matchQ(c, q); });
      var html = '';
      found.slice(0, 6).forEach(function (c, i) {
        html += '<li role="option" id="q-opt-' + i + '" data-href="' + c.getAttribute('href') + '" aria-selected="false">' +
          '<span class="s-name">' + esc(c.dataset.name) + '</span>' +
          '<span class="s-meta">' + esc(c.dataset.segtxt) + ' · ' + esc(c.dataset.city) + '</span>' +
          '<span class="s-roas">ROAS<b>' + esc(c.querySelector('.after').textContent) + '</b></span></li>';
      });
      if (found.length) html += '<li role="option" id="q-opt-all" class="s-all" data-all aria-selected="false"><span>Ver ' + (found.length === 1 ? 'o resultado' : 'os ' + found.length + ' resultados') + ' no acervo</span><span aria-hidden="true">→</span></li>';
      else html = '<li class="s-empty" role="option" aria-disabled="true" aria-selected="false">Nenhum case encontrado para “' + esc(q) + '”</li>';
      list.innerHTML = html; list.hidden = false; input.setAttribute('aria-expanded', 'true');
      opts = $$('li[role="option"]:not([aria-disabled])', list); setActive(-1);
    }
    function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
    function setActive(i) {
      activeIdx = i;
      opts.forEach(function (o, j) { o.setAttribute('aria-selected', j === i ? 'true' : 'false'); });
      if (i >= 0) { input.setAttribute('aria-activedescendant', opts[i].id); opts[i].scrollIntoView({ block: 'nearest' }); }
      else input.removeAttribute('aria-activedescendant');
    }
    function closeList() { list.hidden = true; list.innerHTML = ''; opts = []; activeIdx = -1; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); }
    function choose(o) {
      if (!o) return;
      if (o.hasAttribute('data-all')) { state.q = input.value.trim(); render(); closeList(); goToCases(); return; }
      location.href = o.getAttribute('data-href');
    }
    input.addEventListener('input', function () { form.classList.toggle('has-value', !!input.value); state.q = input.value.trim(); render(); suggest(); });
    input.addEventListener('focus', function () { if (input.value.trim()) suggest(); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); if (list.hidden) suggest(); else if (opts.length) setActive((activeIdx + 1) % opts.length); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); if (opts.length) setActive(activeIdx <= 0 ? opts.length - 1 : activeIdx - 1); }
      else if (e.key === 'Escape') { if (!list.hidden) { e.preventDefault(); closeList(); } }
      else if (e.key === 'Enter' && activeIdx >= 0) { e.preventDefault(); choose(opts[activeIdx]); }
    });
    list.addEventListener('mousedown', function (e) { e.preventDefault(); });
    list.addEventListener('click', function (e) { choose(e.target.closest('li[role="option"]:not([aria-disabled])')); });
    document.addEventListener('click', function (e) { if (!e.target.closest('[data-search-form]')) closeList(); });
    form.addEventListener('submit', function (e) { e.preventDefault(); state.q = input.value.trim(); render(); closeList(); goToCases(); });
    clearBtn.addEventListener('click', function () { input.value = ''; state.q = ''; render(); closeList(); input.focus(); });

    $$('[data-quick-all]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); var pnl = a.closest('[popover]'); if (pnl && pnl.hidePopover) try { pnl.hidePopover(); } catch (er) {} goToCases(); });
    });
    readURL(); render();
    if (location.search && !location.hash) setTimeout(goToCases, 300);
  }

  function boot() { motion(); header(); casePage(); home(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
