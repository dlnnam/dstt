// Chatbot hỏi đáp theo bài viết. Phải chạy TRƯỚC math-init.js để đọc được mã TeX gốc.
(function () {
  var post = document.querySelector('[data-post-content]');
  var me = document.querySelector('script[data-chat-endpoint]');
  if (!me) return;
  post = post || document.getElementById('main');
  var endpoint = me.getAttribute('data-chat-endpoint');
  var indexUrl = me.getAttribute('data-index'), index = null, homework = '';
  var isLesson = post.hasAttribute('data-post-content');
  var copy = isLesson ? post.cloneNode(true) : document.createElement('div');
  copy.querySelectorAll('[data-proof-toolbar], script').forEach(function (n) { n.remove(); });
  var title = (document.querySelector('.post-title') || {}).textContent || document.title;
  var article = copy.textContent.replace(/\n{3,}/g, '\n\n').trim();
  var history = [], quote = '', picked = '', busy = false;

  function el(tag, cls, text, parent) {
    var n = document.createElement(tag);
    n.className = cls;
    if (text) n.textContent = text;
    (parent || document.body).appendChild(n);
    return n;
  }
  function button(cls, text, parent) { var b = el('button', cls, text, parent); b.type = 'button'; return b; }

  var open = button('chat-open no-math', 'Hỏi trợ giảng');
  var box = el('section', 'chat-box');
  box.hidden = true;
  box.setAttribute('aria-label', 'Hỏi đáp về bài viết');
  var head = el('div', 'chat-head', '', box);
  el('strong', '', 'Trợ giảng Đại số tuyến tính', head);
  var close = button('chat-x', '✕', head);
  close.setAttribute('aria-label', 'Đóng khung chat');
  var log = el('div', 'chat-log', '', box);
  log.setAttribute('aria-live', 'polite');
  el('div', 'chat-msg bot', 'Bạn gõ câu hỏi, hoặc bôi đen một đoạn trong bài rồi bấm “Hỏi đoạn này”.', log);
  var chip = el('div', 'chat-quote', '', box);
  chip.hidden = true;
  var chipText = el('span', '', '', chip);
  var drop = button('chat-x', '✕', chip);
  drop.setAttribute('aria-label', 'Bỏ đoạn trích');
  var row = el('div', 'chat-row', '', box);
  var input = el('textarea', '', '', row);
  input.rows = 2;
  input.placeholder = 'Câu hỏi của bạn…';
  var send = button('chat-send', 'Gửi', row);
  var ask = button('chat-ask', 'Hỏi đoạn này');
  ask.hidden = true;

  function math(node) {
    if (window.renderMathInElement) renderMathInElement(node, {
      delimiters: [
        { left: '$$', right: '$$', display: true }, { left: '\\[', right: '\\]', display: true },
        { left: '\\(', right: '\\)', display: false }, { left: '$', right: '$', display: false }
      ],
      macros: Object.assign({}, window.MACROS || { '\\R': '\\mathbb{R}' }),
      throwOnError: false
    });
  }
  function setQuote(q) {
    quote = q.slice(0, 3000);
    chip.hidden = !quote;
    chipText.textContent = quote;
    math(chipText);
  }
  function show(yes) { box.hidden = !yes; open.hidden = yes; if (yes) input.focus(); }
  function say(who, text) {
    var m = el('div', 'chat-msg ' + who, text, log);
    math(m);
    log.scrollTop = who === 'bot' ? m.offsetTop - log.offsetTop : log.scrollHeight;
    return m;
  }

  // Lấy đoạn bôi đen, đổi công thức đã hiển thị về mã TeX
  function selected() {
    var s = window.getSelection();
    if (!s.rangeCount || s.isCollapsed) return '';
    var r = s.getRangeAt(0).cloneRange();
    if (!post.contains(r.commonAncestorContainer)) return '';
    function math_of(n) { return (n.nodeType === 1 ? n : n.parentElement).closest('.katex-display, .katex'); }
    var a = math_of(r.startContainer), b = math_of(r.endContainer);
    if (a) r.setStartBefore(a.closest('.katex-display') || a);
    if (b) r.setEndAfter(b.closest('.katex-display') || b);
    var d = document.createElement('div');
    d.appendChild(r.cloneContents());
    d.querySelectorAll('.katex').forEach(function (k) {
      var t = k.querySelector('annotation');
      if (t) k.replaceWith('$' + t.textContent + '$');
    });
    return d.textContent.trim();
  }

  var timer;
  document.addEventListener('selectionchange', function () {
    clearTimeout(timer);
    timer = setTimeout(function () {
      picked = selected();
      ask.hidden = !picked;
      if (!picked) return;
      var rect = window.getSelection().getRangeAt(0).getBoundingClientRect();
      // đặt nút bên dưới đoạn chọn để không đè lên menu sao chép của điện thoại
      ask.style.top = Math.min(rect.bottom + 8, innerHeight - 48) + 'px';
      ask.style.left = Math.max(8, Math.min(rect.left, innerWidth - 150)) + 'px';
    }, 250);
  });
  addEventListener('scroll', function () { ask.hidden = true; }, { passive: true });
  ask.addEventListener('pointerdown', function (e) { e.preventDefault(); });
  ask.addEventListener('click', function () {
    setQuote(picked);
    ask.hidden = true;
    window.getSelection().removeAllRanges();
    show(true);
  });

  function norm(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd'); }
  // Truy xuất các đoạn liên quan trong toàn bộ giáo trình, ưu tiên bài đang học và bài trước
  function retrieve(q) {
    var load = index ? Promise.resolve(index) : fetch(indexUrl).then(function (r) { return r.json(); }).then(function (d) { index = d; return d; });
    return load.then(function (data) {
      var words = norm(q).match(/[a-z0-9]{2,}/g) || [];
      var here = -1;
      data.forEach(function (d) { if (location.pathname.endsWith(d.u)) here = d.o; });
      var texts = data.map(function (d) { return ' ' + norm(d.t + ' ' + d.x) + ' '; });
      var pairs = words.slice(1).map(function (w, i) { return words[i] + ' ' + w; });
      var terms = Array.from(new Set(words.concat(pairs)));
      var weight = terms.map(function (t) { return Math.log(1 + data.length / (1 + texts.filter(function (x) { return x.indexOf(t) >= 0; }).length)); });
      return data.map(function (d, i) {
        var s = 0;
        terms.forEach(function (t, k) { if (texts[i].indexOf(t) >= 0) s += weight[k] * (t.indexOf(' ') > 0 ? 3 : 1); });
        if (here >= 0) s *= d.o === here ? 1.5 : d.o < here ? 1.2 : 1;
        return { s: s, d: d };
      }).filter(function (r) { return r.s > 0 && !r.d.bt; }).sort(function (a, b) { return b.s - a.s; }).slice(0, 8)
        .map(function (r) { return '[Bài ' + r.d.t + '] ' + r.d.x; }).join('\n\n');
    }).catch(function () { return ''; });
  }
  post.querySelectorAll('li.bt').forEach(function (li) {
    var text = li.textContent.trim();
    var b = button('goi-y no-math', 'Gợi ý', li);
    b.addEventListener('click', function () {
      history = []; homework = text; setQuote(text);
      input.value = 'Hướng dẫn em bắt đầu bài này.'; show(true);
    });
  });

  function submit() {
    var q = input.value.trim() || (quote ? 'Giải thích giúp mình đoạn này.' : '');
    if (!q || busy) return;
    var full = quote ? 'Đoạn trích trong bài:\n"""\n' + quote + '\n"""\n\n' + q : q;
    say('user', quote ? '“' + quote + '”\n\n' + q : q);
    history.push({ role: 'user', content: full });
    input.value = '';
    setQuote('');
    busy = send.disabled = true;
    var wait = say('bot', 'Đang trả lời…');
    retrieve(q + ' ' + full.slice(0, 600)).then(function (context) { return fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title: title, article: article, messages: history.slice(-15), context: context, homework: homework })
    }); }).then(function (res) {
      return res.json().then(function (data) {
        if (!res.ok) throw new Error(data.error || 'Lỗi ' + res.status);
        history.push({ role: 'assistant', content: data.answer });
        wait.remove();
        say('bot', data.answer);
      });
    }).catch(function (e) {
      history.pop();
      input.value = q;
      wait.textContent = endpoint ? 'Chưa gửi được: ' + e.message + '. Bạn thử gửi lại.' : 'Chatbot chưa được cấu hình (thiếu chat_endpoint trong _config.yml).';
    }).then(function () { busy = send.disabled = false; });
  }

  open.addEventListener('click', function () { show(true); });
  close.addEventListener('click', function () { show(false); });
  drop.addEventListener('click', function () { setQuote(''); });
  send.addEventListener('click', submit);
  box.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') show(false);
    if (e.target === input && e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); submit(); }
  });
})();
