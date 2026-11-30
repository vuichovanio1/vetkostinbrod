(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // [day 0=Sun..6=Sat]: [open, close] in minutes
  var HOURS = { 0: [600, 840], 1: [540, 1140], 2: [540, 1140], 3: [540, 1140], 4: [540, 1140], 5: [540, 1140], 6: [600, 960] };
  var parts = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Sofia', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date());
  var get = function (t) { return (parts.find(function (p) { return p.type === t; }) || {}).value; };
  var day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(get('weekday'));
  var now = parseInt(get('hour'), 10) * 60 + parseInt(get('minute'), 10);
  var fmt = function (m) { return Math.floor(m / 60) + ':' + ('0' + (m % 60)).slice(-2); };
  var h = HOURS[day];
  var text, open = now >= h[0] && now < h[1];
  if (open) {
    text = 'Отворено сега · до ' + fmt(h[1]) + ' ч.';
  } else if (now < h[0]) {
    text = 'Затворено · отваряме днес в ' + fmt(h[0]) + ' ч.';
  } else {
    text = 'Затворено · отваряме утре в ' + fmt(HOURS[(day + 1) % 7][0]) + ' ч.';
  }
  document.querySelectorAll('[data-status]').forEach(function (el) {
    el.textContent = text;
    el.classList.add(open ? 'open' : 'closed');
  });
  document.querySelectorAll('.hours tr[data-day="' + day + '"]').forEach(function (tr) { tr.classList.add('today'); });

  document.querySelectorAll('[data-map]').forEach(function (box) {
    var b = box.querySelector('button');
    if (!b) return;
    b.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = box.getAttribute('data-map');
      f.title = 'Карта: Ветеринарен център Костинброд, ул. Охрид 24А';
      f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      f.allowFullscreen = true;
      box.innerHTML = '';
      box.appendChild(f);
    });
  });

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // Леки reveal анимации при скрол — без библиотеки, само opacity/transform
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Хедърът изчезва при скрол надолу и се връща нагоре
  var top = document.getElementById('top');
  if (top && !reduce) {
    var lastY = window.scrollY || 0;
    var ticking = false;
    var onScroll = function () {
      var y = window.scrollY || 0;
      if (y < 48) {
        top.classList.remove('is-hidden');
      } else if (y > lastY + 6) {
        top.classList.add('is-hidden');
        if (nav) nav.classList.remove('open');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      } else if (y < lastY - 6) {
        top.classList.remove('is-hidden');
      }
      lastY = y;
      ticking = false;
    };
    window.addEventListener('scroll', function () {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(onScroll);
    }, { passive: true });
  }
  if (!reduce && 'IntersectionObserver' in window) {
    var targets = document.querySelectorAll(
      '.strip ul, .head, .grid > .card, .split > *, .notice, .rev-sum, .review, .svc, .gallery figure, .cta, .faq details, .page-head'
    );
    if (targets.length) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add('is-in');
          io.unobserve(entry.target);
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
      targets.forEach(function (el, i) {
        el.classList.add('reveal');
        if (i % 4 === 1) el.classList.add('reveal-delay-1');
        else if (i % 4 === 2) el.classList.add('reveal-delay-2');
        else if (i % 4 === 3) el.classList.add('reveal-delay-3');
        io.observe(el);
      });
    }
  }
})();
