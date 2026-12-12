(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open);
    });
    // On mobile, first tap on a parent item opens its submenu
    nav.querySelectorAll('.has-sub > a').forEach(function (a) {
      a.addEventListener('click', function (e) {
        if (window.innerWidth > 1020) return;
        var li = a.parentElement;
        if (!li.classList.contains('open')) { e.preventDefault(); li.classList.add('open'); }
      });
    });
  }

  // Category cards: play a muted preview of the category video on hover (desktop only)
  if (window.matchMedia('(hover: hover)').matches) {
    document.querySelectorAll('.cat-card[data-preview]').forEach(function (card) {
      var v;
      card.addEventListener('mouseenter', function () {
        if (!v) {
          v = document.createElement('video');
          v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'auto';
          v.src = card.dataset.preview;
          v.setAttribute('aria-hidden', 'true');
          card.querySelector('.cat-media').appendChild(v);
        }
        v.currentTime = 0;
        v.play().then(function () { card.classList.add('playing'); }).catch(function () {});
      });
      card.addEventListener('mouseleave', function () {
        card.classList.remove('playing');
        if (v) v.pause();
      });
    });
  }

  // Only one video plays at a time
  document.addEventListener('play', function (e) {
    if (e.target.tagName !== 'VIDEO' || e.target.muted) return;
    document.querySelectorAll('video').forEach(function (o) { if (o !== e.target && !o.muted) o.pause(); });
  }, true);

  // Tap-to-play videos. Two problems on a phone: nothing is loaded until you
  // tap, and buffering looks identical to a video that is simply broken.
  var vids = [].slice.call(document.querySelectorAll('.vid video'));
  if (vids.length) {
    // Fetch the header only once a video is near the screen, so a page with a
    // dozen videos does not cost a dozen requests on a mobile connection.
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          if (en.target.preload === 'none') en.target.preload = 'metadata';
          io.unobserve(en.target);
        });
      }, { rootMargin: '400px 0px' });
      vids.forEach(function (v) { io.observe(v); });
    } else {
      vids.forEach(function (v) { v.preload = 'metadata'; });
    }

    // Spinner while it buffers, so a tap always looks like something happened.
    vids.forEach(function (v) {
      var fig = v.parentNode;
      function busy(on) { if (fig && fig.classList) fig.classList.toggle('loading', on); }
      v.addEventListener('play', function () { if (v.readyState < 3) busy(true); });
      v.addEventListener('waiting', function () { busy(true); });
      v.addEventListener('stalled', function () { busy(true); });
      ['playing', 'pause', 'error', 'ended', 'canplay'].forEach(function (ev) {
        v.addEventListener(ev, function () { busy(false); });
      });
    });
  }

  // Booking form: validate, then open WhatsApp with the booking filled in (no backend needed)
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  var today = new Date();
  var minDate = today.getFullYear() + '-' + pad(today.getMonth() + 1) + '-' + pad(today.getDate());
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

  document.querySelectorAll('.book-form').forEach(function (form) {
    var date = form.querySelector('[name="date"]');
    var err = form.querySelector('.bf-error');
    if (date) date.min = minDate;

    function fail(msg, field) {
      err.textContent = msg;
      err.hidden = false;
      if (field) { field.setAttribute('aria-invalid', 'true'); field.focus(); }
    }

    form.addEventListener('input', function (e) {
      e.target.removeAttribute('aria-invalid');
      err.hidden = true;
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var name = (d.get('name') || '').trim();
      var phone = (d.get('phone') || '').trim();
      var digits = phone.replace(/[^0-9]/g, '');
      if (!name) return fail('Please add your name.', form.querySelector('[name="name"]'));
      if (digits.length < 9) return fail('Please add a phone number Coach Don can reach you on.', form.querySelector('[name="phone"]'));
      if (!d.get('date')) return fail('Please pick a preferred date.', date);
      if (d.get('date') < minDate) return fail('Please pick today or a later date.', date);

      var p = d.get('date').split('-');
      var dt = new Date(+p[0], +p[1] - 1, +p[2]);
      var nice = DAYS[dt.getDay()] + ' ' + dt.getDate() + ' ' + MONTHS[dt.getMonth()] + ' ' + dt.getFullYear();
      var goal = (d.get('goal') || '').trim();

      var msg = 'Hi Coach Don, I would like to book a training session.\n\n' +
        'Name: ' + name + '\n' +
        'Phone: ' + phone + '\n' +
        'Training: ' + d.get('training') + '\n' +
        'Session type: ' + d.get('session') + '\n' +
        'Level: ' + d.get('level') + '\n' +
        'Area: ' + d.get('area') + '\n' +
        'Preferred date: ' + nice + '\n' +
        'Preferred time: ' + d.get('time') +
        (goal ? '\nGoal: ' + goal : '');

      var url = 'https://wa.me/' + form.dataset.wa + '?text=' + encodeURIComponent(msg);
      var w = window.open(url, '_blank');
      if (w) { w.opener = null; } else { window.location.href = url; }
    });
  });
})();
