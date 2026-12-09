/* Newsletter signup (homepage) */
/* Newsletter signup: Mailchimp.
   Paste your Mailchimp embedded-form action URL below. In Mailchimp: Audience > Signup forms >
   Embedded form, then copy the URL from action="..." in the generated code. It looks like
   https://XXXX.usNN.list-manage.com/subscribe/post?u=YYYY&id=ZZZZ
   Optional: add the Mailchimp tag IDs for each topic so subscribers are tagged by interest. */
var MAILCHIMP_FORM_ACTION = '';
var MAILCHIMP_TAG_IDS = { leadership: '', parenting: '', fieldguide: '' };  // fieldguide = the Field Guide waitlist tag

(function () {
  var form = document.getElementById('signup-form');
  if (!form) return;
  var email = document.getElementById('signup-email');
  var fname = document.getElementById('signup-fname');
  var hp = document.getElementById('signup-hp');
  var note = document.getElementById('signup-note');
  var button = document.getElementById('signup-submit');
  var defaultNote = note.textContent;

  function say(text, kind) {
    note.textContent = text;
    note.classList.toggle('is-error', kind === 'error');
    note.classList.toggle('is-ok', kind === 'ok');
  }
  function busy(on) { button.disabled = on; button.textContent = on ? 'Subscribing…' : 'Subscribe'; }

  // The honeypot field must be named b_<u>_<id> for Mailchimp's bot filter.
  var params = null;
  if (MAILCHIMP_FORM_ACTION) {
    try {
      var url = new URL(MAILCHIMP_FORM_ACTION);
      params = { base: url.origin + url.pathname, u: url.searchParams.get('u'), id: url.searchParams.get('id') };
      hp.name = 'b_' + params.u + '_' + params.id;
      form.action = MAILCHIMP_FORM_ACTION;
    } catch (err) { params = null; }
  }

  function tags() {
    var list = [];
    function on(id) { var el = document.getElementById(id); return el && el.checked; }
    if (on('topic-leadership') && MAILCHIMP_TAG_IDS.leadership) list.push(MAILCHIMP_TAG_IDS.leadership);
    if (on('topic-parenting') && MAILCHIMP_TAG_IDS.parenting) list.push(MAILCHIMP_TAG_IDS.parenting);
    var extra = form.getAttribute('data-tag');            // e.g. the Field Guide waitlist form
    if (extra && MAILCHIMP_TAG_IDS[extra]) list.push(MAILCHIMP_TAG_IDS[extra]);
    return list.join(',');
  }

  // Mailchimp's JSONP endpoint lets the page show the result inline instead of opening Mailchimp.
  function sendJsonp(done) {
    var cb = 'mc_cb_' + Date.now();
    var q = new URLSearchParams({ u: params.u, id: params.id, EMAIL: email.value.trim(), FNAME: fname.value.trim(), c: cb });
    q.set(hp.name, hp.value);
    var t = tags(); if (t) q.set('tags', t);
    var script = document.createElement('script');
    var timer = setTimeout(function () { finish({ result: 'error', msg: 'timeout' }); }, 10000);
    function finish(res) {
      clearTimeout(timer); delete window[cb]; script.remove(); done(res);
    }
    window[cb] = finish;
    script.onerror = function () { finish({ result: 'error', msg: 'network' }); };
    script.src = params.base.replace('/post', '/post-json') + '?' + q.toString();
    document.body.appendChild(script);
  }

  email.addEventListener('input', function () {
    if (email.getAttribute('aria-invalid')) { email.removeAttribute('aria-invalid'); say(defaultNote); }
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!email.value.trim() || !email.checkValidity()) {
      email.setAttribute('aria-invalid', 'true');
      say('Enter an email address like name@example.com.', 'error');
      email.focus(); return;
    }
    if (hp.value) return;                       // a bot filled the hidden field
    if (!params) {
      say('Mailchimp is not connected yet, so this address was not saved. Add the Mailchimp form URL to switch it on.', 'error');
      return;
    }
    busy(true);
    sendJsonp(function (res) {
      busy(false);
      if (res.result === 'success') {
        say(form.getAttribute('data-success') || 'Almost done. Check your inbox and confirm your subscription.', 'ok');
        form.reset();
        return;
      }
      if (res.msg === 'network' || res.msg === 'timeout') {
        // Some browsers block the inline request: fall back to Mailchimp's own confirmation page.
        say('Opening Mailchimp to finish your subscription…', 'ok');
        form.submit();
        return;
      }
      var msg = String(res.msg || '').replace(/^\d+\s*-\s*/, '').replace(/<[^>]+>/g, '');
      if (/already subscribed/i.test(msg)) say('You are already subscribed with this address.', 'ok');
      else say(msg || 'That did not go through. Check the address and try again.', 'error');
    });
  });
})();
