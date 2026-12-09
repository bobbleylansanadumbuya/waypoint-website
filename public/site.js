/* WAYPOINT v4 shared behaviour */
(function () {   /* menu button below desktop width */
  var nav = document.getElementById('wp-nav'), btn = document.getElementById('wp-menu');
  if (!nav || !btn) return;
  var label = btn.querySelector('span');
  function set(open) { nav.classList.toggle('open', open); btn.setAttribute('aria-expanded', String(open)); label.textContent = open ? 'Close' : 'Menu'; }
  btn.addEventListener('click', function () { set(!nav.classList.contains('open')); });
  nav.addEventListener('click', function (e) { if (e.target.closest('.wp-links a')) set(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { set(false); btn.focus(); } });
})();

(function () {   /* gentle reveal as sections enter the viewport */
  var els = document.querySelectorAll('.rv');
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) { els.forEach(function (el) { el.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
  els.forEach(function (el) { io.observe(el); });
})();

(function () {   /* contact form: preview only, nothing is sent yet */
  var form = document.getElementById('contact-form');
  if (!form) return;
  var note = document.getElementById('contact-note');
  var topic = new URLSearchParams(location.search).get('topic');
  if (topic && form.topic.querySelector('option[value="' + topic.replace(/[^a-z-]/g, '') + '"]')) form.topic.value = topic;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var bad = null;
    ['name', 'email', 'message'].forEach(function (n) {
      var f = form[n], ok = f.value.trim() && f.checkValidity();
      if (ok) f.removeAttribute('aria-invalid'); else { f.setAttribute('aria-invalid', 'true'); bad = bad || f; }
    });
    note.classList.remove('is-ok', 'is-error');
    if (bad) { note.textContent = 'Please complete the highlighted fields.'; note.classList.add('is-error'); bad.focus(); return; }
    note.textContent = 'Thank you. This is a preview of the site, so your message has not been sent yet. Once the site is live, messages will go straight to Dr. Ann.';
    note.classList.add('is-ok');
  });
})();

