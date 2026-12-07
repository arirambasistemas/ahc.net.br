/* Açaí Hacker Club — Scripts base (menu, cópia de código e filtros) */
(function () {
  'use strict';

  /* Menu responsivo acessível */
  var menuBtn = document.querySelector('.menu-btn');
  var siteNav = document.getElementById('site-nav');
  if (menuBtn && siteNav) {
    menuBtn.addEventListener('click', function () {
      var open = siteNav.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    siteNav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        siteNav.classList.remove('is-open');
        menuBtn.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* Botões para copiar blocos de código */
  document.querySelectorAll('[data-copy-target]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var targetId = btn.getAttribute('data-copy-target');
      var codeEl = targetId ? document.getElementById(targetId) : null;
      if (!codeEl) return;
      var text = codeEl.textContent || '';
      var original = btn.textContent;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          btn.textContent = 'Copiado!';
          setTimeout(function () { btn.textContent = original; }, 1800);
        });
      }
    });
  });

  /* Filtros do catálogo de projetos e diário */
  document.querySelectorAll('[data-filter-group]').forEach(function (group) {
    var targetSelector = group.getAttribute('data-filter-group');
    var items = Array.prototype.slice.call(document.querySelectorAll(targetSelector));
    var emptyEl = document.getElementById(group.getAttribute('data-empty-id') || '');
    var buttons = Array.prototype.slice.call(group.querySelectorAll('[data-filter]'));

    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var filter = btn.getAttribute('data-filter') || 'todos';
        buttons.forEach(function (b) { b.classList.remove('is-active'); });
        btn.classList.add('is-active');

        var visible = 0;
        items.forEach(function (item) {
          var tags = (item.getAttribute('data-tags') || '').split(',');
          var show = filter === 'todos' || tags.indexOf(filter) !== -1;
          item.hidden = !show;
          if (show) visible += 1;
        });

        if (emptyEl) {
          emptyEl.hidden = visible > 0;
        }
      });
    });
  });
})();
