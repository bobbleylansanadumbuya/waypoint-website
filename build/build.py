"""WAYPOINT v4: one light colour mode, sage-led design system, shared chrome on every page.
Reads the v3 site for reused content (Journal, Field Guide, articles, scripts), writes /home/user/site-v4."""
import re, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SRC = ROOT + 'source-v3/'
OUT = ROOT + 'public/'
os.makedirs(OUT, exist_ok=True)

def rd(p): return open(p, encoding='utf-8').read()

# ---- borrowed pieces ---------------------------------------------------------------
v2 = rd(HERE + 'illustrations_v2.py')
ns = {}
exec(v2[v2.index('ILL = {'):v2.index("\ncss = '''")], ns)
ILL = ns['ILL']
idx3 = rd(SRC + 'index.html')
MAILCHIMP = idx3[idx3.index('/* Newsletter signup: Mailchimp.'):idx3.index('/* Reduced motion: the hero walker')].strip()
pp3 = rd(SRC + 'parentpoint.html')
CARJS = pp3[pp3.index('/* The car drives the timeline'):]
CARJS = CARJS[:CARJS.index('</script>')].strip()

RING = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M36.3 80.2A35 35 0 1 1 63.7 80.2" fill="none" stroke="currentColor" stroke-width="5.2"/><circle cx="50" cy="71" r="5.4" fill="#C49040"/></svg>'
RING_THIN = '<svg class="ring" viewBox="0 0 100 100" aria-hidden="true"><path d="M36.3 80.2A35 35 0 1 1 63.7 80.2" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="50" cy="71" r="4" fill="#C49040" opacity=".6"/></svg>'
CHEV = '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 3.5 5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'
CAM = '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="13" width="38" height="27" rx="5"/><path d="M17 13l3-5h8l3 5"/><circle cx="24" cy="26.5" r="7.5"/></svg>'
PLAY = '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="none" stroke="currentColor" stroke-width="2"/><path d="M26 21v22l18-11z" fill="currentColor"/></svg>'

def photo_ph(text, ratio='4/3', extra=''):
    return f'<figure class="ph {extra}" style="aspect-ratio:{ratio}" role="img" aria-label="Photo to add: {strip_tags(text)}">{CAM}<b>Photo to add</b><span>{text}</span></figure>'
def video_ph(text, ratio='16/9', extra=''):
    return f'<figure class="ph video {extra}" style="aspect-ratio:{ratio}" role="img" aria-label="Video to add: {strip_tags(text)}">{PLAY}<b>Video to add</b><span>{text}</span></figure>'
def strip_tags(s): return re.sub(r'<[^>]+>', '', s).replace('"', '')

# ---- shared chrome ---------------------------------------------------------------
NAV = [
    ('home', 'Home', './', None),
    ('about', 'About WAYPOINT', 'about.html', [('Our Story &amp; Philosophy', 'about.html#story'), ('What We Do', 'about.html#what'), ('Our Approach', 'about.html#approach'), ('Meet Dr. Ann', 'meet.html')]),
    ('lead', 'Leadership &amp; Organisational Practice', 'leadership.html', [('Executive Coaching', 'leadership.html#compass'), ('Leadership Development', 'leadership.html#development'), ('Organisational Consulting', 'leadership.html#consulting'), ('RESET &amp; Peer Learning', 'leadership.html#circle'), ('Speaking', 'leadership.html#viewpoint')]),
    ('pp', 'ParentPoint', 'parentpoint.html', [('About ParentPoint', 'parentpoint.html#about'), ('Parent Coaching', 'parentpoint.html#pp-coaching'), ('Learning &amp; Resources', 'parentpoint.html#pp-articles'), ('For Parenting Organisations &amp; PTAs', 'parentpoint.html#pp-work')]),
    ('journal', 'The Journal', 'journal.html', None),
]

def header(active):
    if active == 'meet': active = 'about'   # Meet Dr. Ann now lives under About WAYPOINT
    items = []
    for key, label, href, sub in NAV:
        cur = ' aria-current="page"' if key == active else ''
        cls = 'wp-top pp' if key == 'pp' else 'wp-top'
        if sub:
            subs = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in sub)
            items.append(f'<li><a class="{cls}" href="{href}"{cur}>{label}{CHEV}</a><ul class="wp-sub{" pp" if key == "pp" else ""}">{subs}</ul></li>')
        else:
            items.append(f'<li><a class="{cls}" href="{href}"{cur}>{label}</a></li>')
    items.append(f'<li><a class="wp-cta" href="https://cal.com/ann-marie-smith-rnjvr2" target="_blank" rel="noopener">Book a call<span class="sr-only"> (opens Cal.com in a new tab)</span></a></li>')
    return f'''<a class="wp-skip" href="#main">Skip to content</a>
<div class="wp-navwrap"><nav class="wp-nav" id="wp-nav" aria-label="Main">
<a class="wp-brand" href="./" aria-label="WAYPOINT home">{RING}<span>WAYPOINT</span></a>
<button class="wp-menu" type="button" id="wp-menu" aria-expanded="false" aria-controls="wp-links"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 4.5h12M2 8h12M2 11.5h12" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg><span>Menu</span></button>
<ul class="wp-links" id="wp-links">{''.join(items)}</ul>
</nav></div>'''

FOOT_COLS = [
    ('About WAYPOINT', '', [('Our Story &amp; Philosophy', 'about.html#story'), ('Meet Dr. Ann', 'meet.html'), ('Our Approach', 'about.html#approach')]),
    ('Leadership &amp; Organisational Practice', '', [('Executive Coaching', 'leadership.html#compass'), ('Leadership Development', 'leadership.html#development'), ('Organisational Consulting', 'leadership.html#consulting'), ('RESET &amp; Peer Learning', 'leadership.html#circle'), ('Speaking', 'leadership.html#viewpoint')]),
    ('ParentPoint', 'pp-col', [('About ParentPoint', 'parentpoint.html#about'), ('Parent Coaching', 'parentpoint.html#pp-coaching'), ('Learning &amp; Resources', 'parentpoint.html#pp-articles'), ('For Parenting Organisations &amp; Parent Teachers&rsquo; Associations', 'parentpoint.html#pp-work')]),
    ('Explore &amp; Connect', '', [('The Journal', 'journal.html'), ('Articles &amp; Research', 'journal.html#library'), ('Testimonials', 'leadership.html#testimonials'), ('Contact Us', 'contact.html'), ('Stay Oriented', './#stay-oriented')]),
]
def footer():
    cols = ''.join(f'<nav class="{c}" aria-labelledby="f{i}"><h2 id="f{i}">{h}</h2><ul>{"".join(f"<li><a href=\"{u}\">{t}</a></li>" for t, u in links)}</ul></nav>' for i, (h, c, links) in enumerate(FOOT_COLS))
    return f'''<footer class="wp-foot"><div class="fw"><div class="wp-foot-grid">
<div class="wp-foot-brand"><a class="wp-brand" href="./" aria-label="WAYPOINT home">{RING}<span>WAYPOINT</span></a><p>Leadership, learning and parent development. Find direction. Move forward.</p></div>
{cols}</div>
<div class="wp-foot-base"><span>&copy; 2026 WAYPOINT. All rights reserved.</span><span>ParentPoint is a WAYPOINT practice.</span></div></div></footer>'''

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,400&display=swap">'

def head(title, desc):
    return f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light"><meta name="theme-color" content="#DCE6E0">
<title>{title}</title><meta name="description" content="{desc}">
{FONTS}<link rel="stylesheet" href="chrome.css"><link rel="stylesheet" href="site.css">
<script>document.documentElement.classList.add('js')</script>'''

def page(name, title, desc, active, main, main_cls='', scripts=''):
    body = f'''{header(active)}
<main id="main" class="{main_cls}">
{main}
</main>
{footer()}
<script src="site.js"></script>{scripts}'''
    if name == 'index.html':      # the artifact adds its own document skeleton around the homepage
        html = head(title, desc) + '\n' + body
    else:
        html = f'<!doctype html>\n<html lang="en"><head>{head(title, desc)}</head><body>\n{body}\n</body></html>'
    open(OUT + name, 'w', encoding='utf-8').write(html)

def cta(h='The next step doesn&rsquo;t have to be a big one.', p='Whether you&rsquo;re exploring leadership development, seeking parenting support or considering a collaboration, we&rsquo;d welcome the opportunity to hear what you&rsquo;re working through.', a1=('Start a conversation', 'contact.html'), a2=('Talk about parenting support', 'contact.html?topic=parent-coaching')):
    return f'''<section class="sec" aria-labelledby="cta-title"><div class="w"><div class="panel deep rv"><div class="split w75"><div><p class="eyebrow">Let&rsquo;s begin a conversation</p><h2 class="h2" id="cta-title">{h}</h2><p style="margin-top:18px;max-width:52ch">{p}</p></div>
<div class="acts" style="margin-top:0"><a class="pill lt" href="{a1[1]}">{a1[0]}</a><a class="pill pp" href="{a2[1]}">{a2[0]}</a></div></div></div></div></section>'''

HERO_ALT = 'Dr. Ann Marie Smith, smiling with arms folded, wearing glasses and an ivory cowl-neck blouse.'
PORTRAIT_ALT = 'Dr. Ann Marie Smith, smiling, wearing glasses, a deep green jacket and a patterned scarf.'

# ================================================================ HOME
WAYS = [('compass', 'The Compass', 'Coaching', 'Individual coaching for greater clarity, perspective and direction.', 'Book a coaching conversation'),
        ('circle', 'The Circle', 'Peer learning', 'Facilitated learning experiences that bring people together to exchange insights and learn from one another.', 'Explore The Circle'),
        ('reset', 'RESET', 'Retreats &amp; experiences', 'Immersive experiences designed to create space for reflection, renewal and purposeful action.', 'Explore RESET'),
        ('viewpoint', 'The Viewpoint', 'Speaking', 'Thought-provoking presentations and conversations that challenge assumptions and inspire fresh perspectives.', 'Enquire about speaking')]
ways_html = ''.join(f'<a href="leadership.html#{k}"><span class="ill">{ILL[k]}</span><span class="txt"><b>{n}</b><small>{kind}</small><p>{d}</p><span class="go">{go}</span></span></a>' for k, n, kind, d, go in WAYS)

SIGNUP = f'''<section class="sec bg-sage" id="stay-oriented" aria-labelledby="signup-title"><div class="w"><div class="signup">
<div><p class="eyebrow">Newsletter</p><h2 class="h2" id="signup-title">Stay oriented</h2>
<p class="lede" style="margin-top:16px">Stay connected to ideas and perspectives on leadership, learning and parenting. Occasional reflections, articles and resources from WAYPOINT, shared when there&rsquo;s something worth exploring.</p>
<!-- Mailchimp signup. Paste the form action URL from Mailchimp into MAILCHIMP_FORM_ACTION in site.js. -->
<form class="form" id="signup-form" method="post" target="_blank" novalidate>
<div class="field"><label for="signup-fname">First name</label><input id="signup-fname" name="FNAME" type="text" autocomplete="given-name"></div>
<div class="field"><label for="signup-email">Email address</label><input id="signup-email" name="EMAIL" type="email" autocomplete="email" required aria-describedby="signup-note"></div>
<fieldset><legend>I&rsquo;m most interested in</legend><label><input type="checkbox" id="topic-leadership" name="topic-leadership" value="Leadership" checked> Leadership</label><label><input type="checkbox" id="topic-parenting" name="topic-parenting" value="Parenting" checked> Parenting</label></fieldset>
<div class="hp" aria-hidden="true"><input type="text" id="signup-hp" name="b_hp" tabindex="-1" value="" autocomplete="off"></div>
<button class="pill" type="submit" id="signup-submit">Subscribe</button></form>
<p class="note" id="signup-note" aria-live="polite">You can unsubscribe at any time.</p></div>
<blockquote class="so-quote rv">What matters now, and how do we move forward with greater intention?<span>A question at the heart of WAYPOINT</span></blockquote>
</div></div></section>'''

home = f'''<section class="hero home" aria-labelledby="hero-title"><div class="w"><div>
<p class="eyebrow">Leadership, learning and parent development</p>
<h1 class="h1" id="hero-title">Find direction.<br>Move forward.</h1>
<p class="lede">When leadership becomes crowded by demands, complexity and constant movement, WAYPOINT creates space to see clearly what matters and move forward deliberately.</p>
<div class="acts"><a class="pill" href="leadership.html">For leaders</a><a class="pill pp" href="parentpoint.html">For parents</a><a class="tl" href="meet.html">Meet Dr. Ann</a></div>
<ul class="chips" aria-label="What we offer"><li>Executive coaching</li><li>Leadership development</li><li>Organisational consulting</li><li>Parent coaching</li></ul></div>
<figure class="hero-media" style="margin:0"><div class="arch"><img src="ann-marie-smith-white.webp" width="800" height="1000" alt="{HERO_ALT}" fetchpriority="high"></div>
<figcaption class="badge">{RING}<span><b>Dr. Ann Marie Smith</b>Founder and Principal</span></figcaption></figure>
</div></section>

<section class="sec" aria-labelledby="why-title"><div class="w"><div class="split">
<div class="rv"><h2 class="h2" id="why-title">Some moments call for more than another answer. They call for direction.</h2>
<p class="lede" style="margin-top:22px">Whether you&rsquo;re leading an organisation, navigating change, raising a family or reconsidering what comes next, there are moments when familiar approaches no longer seem sufficient.</p>
<p class="soft">WAYPOINT creates space to pause, gain perspective, explore possibilities and move forward with greater clarity and intention.</p></div>
<div class="ask rv"><p class="q">{RING}What brings you here today?</p><ul>
<li><a class="lead" href="leadership.html"><b>I&rsquo;m looking for greater clarity in my leadership.</b><i>Explore Leadership &amp; Organisational Practice</i></a></li>
<li><a class="pp" href="parentpoint.html"><b>I&rsquo;m navigating a parenting challenge or transition.</b><i>Explore ParentPoint</i></a></li>
<li><a class="jr" href="journal.html"><b>I&rsquo;m looking for fresh ideas and perspectives.</b><i>Explore The Journal</i></a></li></ul></div>
</div></div></section>

<section class="sec bg-tint" aria-labelledby="phil-title"><div class="w">
<div class="sec-head c rv"><p class="eyebrow">Two practices</p><h2 class="h2" id="phil-title">One philosophy. Different journeys.</h2><p class="lede">Leadership and parenting are different journeys, but both call for reflection, sound judgement, adaptability and the courage to move forward.</p></div>
<div class="duo"><div class="ld rv"><span class="kind">WAYPOINT</span><h3>Leadership &amp; Organisational Practice</h3><p class="t">Lead with clarity. Navigate complexity. Create meaningful impact.</p><p>We work with leaders, teams and organisations to strengthen leadership, navigate change, build capability and translate insight into meaningful action.</p><p>Our work includes executive coaching, leadership development, organisational consulting, peer learning and immersive experiences.</p><a class="pill" href="leadership.html">Explore leadership</a></div>
<div class="ppc rv"><span class="kind">A WAYPOINT practice</span><h3>ParentPoint</h3><p class="t">Helping parents find direction and move forward.</p><p>Parenting is one of life&rsquo;s most consequential responsibilities. As children grow and circumstances change, parents must continually learn, adapt and reconsider what is needed.</p><p>ParentPoint brings together coaching, practical learning, research and resources to help parents navigate the parenting journey with greater confidence, intention and connection.</p><a class="pill pp" href="parentpoint.html">Explore ParentPoint</a></div></div>
<figure class="bridge rv"><blockquote>&ldquo;Parenting, when done well, demands a high level of executive function, and it is one of the greatest training grounds for leadership.&rdquo;</blockquote><figcaption>Dr. Ann</figcaption></figure>
</div></section>

<section class="sec bg-white" aria-labelledby="ways-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Ways to work together</p><h2 class="h2" id="ways-title">How you can experience WAYPOINT</h2><p class="lede">Different needs call for different kinds of support. Explore the ways WAYPOINT brings people together to reflect, learn, strengthen their capabilities and move forward.</p></div>
<div class="ways rv">{ways_html}</div>
<p class="lx-h">Learn and explore</p><div class="lx"><a href="fieldguide.html"><b>The Field Guide</b><p>Courses, tools and practical learning resources. Coming soon: join the waitlist.</p></a><a href="journal.html"><b>The Journal</b><p>Articles, research and perspectives on leadership, organisations and parenting.</p></a></div>
</div></section>

<section class="sec founder" id="founder" aria-labelledby="founder-title"><div class="w"><div class="panel deep"><div class="split w57">
<figure class="fig rv" style="margin:0"><div class="frame"><img src="ann-speaking.webp" width="800" height="1000" loading="lazy" alt="Dr. Ann Marie Smith speaking beside a podium in front of a presentation screen."></div></figure>
<div class="rv"><p class="eyebrow">Meet the Founder and Principal</p><h2 class="h2" id="founder-title" style="margin-bottom:22px">Dr. Ann Marie Smith</h2>
<p class="q">&ldquo;Some of our most consequential work begins when we create enough space to ask better questions.&rdquo;</p>
<p>A leadership development specialist, executive coach, facilitator and researcher, she has worked across Jamaica and the Caribbean, Sub-Saharan Africa and the Indo-Pacific. Her doctoral research on how Jamaican parents learn to parent now informs ParentPoint.</p>
<div class="acts"><a class="pill lt" href="meet.html">Meet Dr. Ann</a><a class="pill ol" href="contact.html?topic=speaking">Speaking enquiries</a></div>
{video_ph('A 60 to 90 second welcome from Dr. Ann: why she founded WAYPOINT and who it is for.')}</div>
</div></div></div></section>

<section class="sec" id="journal" aria-labelledby="journal-title"><div class="w">
<div class="sec-head row rv"><div><p class="eyebrow">The Journal</p><h2 class="h2" id="journal-title">From The Journal</h2><p class="lede">Ideas, research and reflections to challenge familiar thinking and open new possibilities.</p></div><a class="pill o" href="journal.html">Read all articles</a></div>
<div class="posts rv"><a class="pp" href="https://www.jamaicaobserver.com/2026/10/19/parenting-public-infrastructure/" target="_blank" rel="noopener"><small>Parenting &middot; Jamaica Observer</small><b>Parenting as Public Infrastructure: Private Work, Public Stakes</b><span>Published in the Jamaica Observer &#8599;</span></a><a class="pp" href="article-parenting-is-learned.html"><small>Parenting</small><b>Who Teaches Us How to Parent?</b><span>Why raising children also requires us to develop ourselves</span></a><a href="article-suffering.html"><small>Leadership</small><b>What Suffering Teaches That Success Cannot</b><span>Some lessons are learned in loss</span></a></div>
</div></section>

<section class="sec bg-white" aria-labelledby="voices-title"><div class="w">
<div class="sec-head c rv"><p class="eyebrow">In their words</p><h2 class="h2" id="voices-title">What leaders and parents say</h2></div>
<div class="quotes rv">
<figure class="quote"><span class="who">Leadership</span><blockquote>Her coaching abilities are exceptional, very interesting, and so enlightening that I was looking forward to the next coaching session. Because of her expert guidance, I am a more confident team leader today.</blockquote><figcaption><b>Grace Abioye</b>Principal Manager / Risk Analyst, Office of the Chief Economist, Securities and Exchange Commission</figcaption></figure>
<figure class="quote pp"><span class="who">ParentPoint</span><blockquote>Her guidance helped us navigate some of our most challenging parenting moments with confidence and grace. She didn&rsquo;t just offer advice: she listened, she cared, and she provided practical tools tailored to our unique family dynamics.</blockquote><figcaption><b>Leezo Wallace</b>Senior Director, Sandals Resorts</figcaption></figure>
</div>
<div class="acts" style="justify-content:center"><a class="tl" href="leadership.html#testimonials">More from leaders</a><a class="tl" href="parentpoint.html#pp-voices">More from parents</a></div>
</div></section>

{SIGNUP}

{cta()}'''
page('index.html', 'WAYPOINT', 'WAYPOINT helps leaders, organisations and parents pause, gain perspective and move forward with clarity. Home of ParentPoint.', 'home', home, '', '<script src="signup.js"></script>')

# ================================================================ ABOUT
EXPERIENCE = [
    ('Leadership &amp; Organisational Practice', 'Leadership development &amp; organisational advisory', 'WAYPOINT works with leaders, teams and organisations to strengthen leadership capability and create the conditions for sustained individual and organisational effectiveness. Services may include leadership workshops and programmes, organisational advisory, leadership strategy, facilitated planning and dialogue, executive and team development, and bespoke interventions designed around the organisation&rsquo;s context and priorities.', 'Start a conversation', 'contact.html?topic=leadership-development'),
    ('The Compass', 'Executive &amp; personal coaching', 'The Compass provides personalised coaching for individuals navigating leadership responsibility, transition, complexity, significant decisions, or questions about what comes next. Through reflection, challenge and purposeful conversation, clients clarify what matters, consider new possibilities and identify practical ways to move forward with greater confidence and intention.', 'Book a coaching conversation', 'contact.html?topic=coaching'),
    ('The Circle', 'Small-group leadership &amp; peer learning', 'The Circle creates intentionally designed small-group experiences where leaders learn with and from one another. Through facilitated dialogue, Action Learning, peer reflection and collaborative problem-solving, participants work through real leadership challenges, test new perspectives and strengthen their capacity to lead with greater clarity and intention.', 'Explore The Circle', 'leadership.html#circle'),
    ('RESET', 'Retreats, conferences &amp; bespoke leadership convenings', 'RESET creates immersive leadership experiences that provide space away from the demands of the day-to-day to pause, reflect, renew and realign. From intimate retreats to carefully designed conferences and bespoke convenings, each experience brings together thoughtful programming, meaningful dialogue, connection and opportunities for personal renewal.', 'Explore RESET', 'leadership.html#reset'),
    ('The Viewpoint', 'Speaking &amp; public engagement', 'The Viewpoint brings WAYPOINT&rsquo;s ideas and perspectives to organisations, conferences, professional communities and public audiences. Through keynotes, conference presentations, facilitated conversations, panels and other speaking engagements, Dr. Ann Marie Smith invites audiences to pause, question assumptions and see familiar challenges differently.', 'Make a speaking enquiry', 'contact.html?topic=speaking'),
    ('The Field Guide', 'Courses, tools, frameworks &amp; practical learning', 'The Field Guide brings together structured learning experiences and practical resources designed to help people turn insight into action. Courses, programmes, frameworks, tools, worksheets and guides provide accessible opportunities for continued development across leadership, parenting, and personal and professional growth.', 'Coming soon: join the waitlist', 'fieldguide.html'),
    ('The Journal', 'Articles, videos, research &amp; thoughtful conversations', 'The Journal is WAYPOINT&rsquo;s home for ideas, research, reflection and inquiry. Through articles, videos, interviews, research and thoughtful conversations, it explores the questions shaping how we lead, parent, work, grow and contribute.', 'Read The Journal', 'journal.html'),
]
exp_html = ''
for i, (n, k, d, go, href) in enumerate(EXPERIENCE):
    span = ' style="grid-column:1/-1"' if i == 0 else ''
    exp_html += f'<article class="card rv"{span}><span class="kind">{k}</span><h3>{n}</h3><p class="soft" style="margin-top:12px">{d}</p><a class="tl" href="{href}">{go}</a></article>'

PRINCIPLES = [('Create space', 'Good thinking requires room. We create opportunities to step beyond immediate demands and pay attention to what matters.'),
              ('Start with context', 'There is rarely one answer that works everywhere. People, organisations, families and cultures are different. Context matters.'),
              ('Ask better questions', 'Expertise does not mean arriving with all the answers. Sometimes the question that changes how we see a situation is more valuable than another prescription.'),
              ('Connect reflection with action', 'Reflection matters when it changes what happens next. Our work helps people move from insight toward practical choices, conversations and commitments.'),
              ('Learn with and from others', 'Learning is both individual and relational. We create spaces for people to think for themselves and to benefit from the experience and perspectives of others.'),
              ('Keep growing', 'Leadership changes. Organisations change. Children change. We change. The capacity to learn, adapt and realign is central to moving forward well.')]

about = f'''<section class="hero" aria-labelledby="about-title"><div class="w"><div>
<p class="eyebrow">About WAYPOINT</p>
<h1 class="h1" id="about-title">Some moments call for direction.</h1>
<p class="lede">We live and work in environments filled with movement, decisions to make, people to lead, responsibilities to carry and change to navigate. WAYPOINT creates thoughtful spaces, experiences and resources that help people pause, gain perspective, make deliberate choices and move forward with greater clarity and intention.</p>
<ul class="chips" aria-label="On this page"><li><a href="#story">Why WAYPOINT?</a></li><li><a href="#what">What we do</a></li><li><a href="#approach">Our approach</a></li><li><a href="#experience">How you can experience WAYPOINT</a></li><li><a href="meet.html">Meet the Founder</a></li></ul></div>
<figure class="hero-media wide" style="margin:0"><div class="frame zoom" style="aspect-ratio:5/4"><img src="waypoint-valley-900.webp" srcset="waypoint-valley-900.webp 900w, waypoint-valley-1600.webp 1600w" sizes="(max-width:900px) 92vw, 560px" alt="A path winding through a green valley towards distant hills." fetchpriority="high"></div></figure>
</div></section>

<section class="sec" id="story" aria-labelledby="story-title"><div class="w"><div class="split">
<div class="rv"><p class="eyebrow">Our story &amp; philosophy</p><h2 class="h2" id="story-title">Why WAYPOINT?</h2>
<p class="lede" style="margin-top:20px">We chose the name because it reflects something we believe deeply: direction matters.</p>
<p class="soft">Moving faster is not always the answer. More information is not always the answer. And the way forward is not always immediately obvious. Sometimes we need enough space to see differently, to reconsider assumptions, notice what we may have missed, reconnect with what matters and choose our next step deliberately.</p>
<p style="font:400 24px var(--serif);margin-top:24px">WAYPOINT creates that space.</p></div>
<dl class="define rv"><dt>way&middot;point<i>/&#712;we&#618;.p&#596;&#618;nt/ &nbsp;noun</i></dt><dd>A place along a journey that helps us establish where we are, orient ourselves and determine where we go next.</dd>{RING.replace('aria-hidden="true"', 'aria-hidden="true" class="ring"')}</dl>
</div></div></section>

<section class="sec bg-tint" id="what" aria-labelledby="what-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">What we do</p><h2 class="h2" id="what-title">Two practices, one connected platform</h2><p class="lede">WAYPOINT brings together leadership and organisational practice, coaching, learning, research, thought leadership, convening and parent development. Our work currently has two principal practice areas.</p></div>
<div class="duo"><div class="ld rv"><span class="kind">WAYPOINT</span><h3>Leadership &amp; Organisational Practice</h3><p class="t">We work with leaders, teams and organisations to strengthen leadership, navigate complexity, build capability and translate insight into meaningful action.</p>
<ul class="ticks"><li>Executive and leadership coaching</li><li>Leadership development</li><li>Organisational advisory and consulting</li><li>Workshops and peer-learning experiences</li><li>Retreats and conferences</li></ul><a class="pill" href="leadership.html">Explore leadership</a></div>
<div class="ppc rv"><span class="kind">A WAYPOINT practice</span><h3>ParentPoint</h3><p class="t">Helping parents find direction and move forward.</p><p>Parenting is another consequential form of leadership, which is deeply relational, constantly changing and rarely accompanied by a clear map.</p><p>ParentPoint brings together coaching, courses, articles, videos, research, conversations and practical resources to help parents navigate the changing journey of raising children with greater confidence, intention and connection.</p><a class="pill pp" href="parentpoint.html">Explore ParentPoint</a></div></div>
</div></section>

<section class="sec" id="approach" aria-labelledby="approach-title"><div class="w">
<div class="split w57" style="margin-bottom:clamp(48px,6vw,72px)">
<figure class="fig rv"><div class="frame"><img src="ann-preparing.webp" width="800" height="1000" loading="lazy" alt="Dr. Ann Marie Smith arranging workbooks on a green table before a training session while participants gather."></div><figcaption>Preparing the room: creating space before the conversation begins.</figcaption></figure>
<div class="rv"><p class="eyebrow">Our approach</p><h2 class="h2" id="approach-title">The WAYPOINT approach</h2><p class="tagline">Pause. See differently. Move deliberately.</p>
<p class="lede" style="margin-top:20px">Across our work, with executives, teams, organisations and parents, we return to a few simple principles.</p></div></div>
<ol class="principles">{''.join(f'<li class="rv"><h3>{t}</h3><p>{d}</p></li>' for t, d in PRINCIPLES)}</ol>
</div></section>

<section class="sec" style="padding-top:0" aria-labelledby="one-title"><div class="w"><div class="panel deep rv"><div class="split">
<div><p class="eyebrow">One philosophy. Different journeys.</p><h2 class="h2" id="one-title">Leadership and parenting have more in common than we think.</h2></div>
<div><p>At first glance, leadership development and parenting may appear to belong in different places. For us, the connection is fundamental.</p><p>Both ask us to influence without controlling. Both require judgement, adaptation and self-awareness. Both involve relationships. Both ask us to make decisions when there is no perfect answer. And both benefit from moments when we can step away from immediate demands and ask:</p>
<p style="font:400 clamp(26px,2.6vw,32px)/1.25 var(--serif);color:#fff;margin:24px 0 8px">&ldquo;What is needed from me now?&rdquo;</p><p style="color:var(--brass)">That question sits close to the heart of WAYPOINT.</p></div>
</div></div></div></section>

<section class="sec bg-tint" id="experience" aria-labelledby="exp-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Ways in</p><h2 class="h2" id="exp-title">How you can experience WAYPOINT</h2></div>
<div class="grid2">{exp_html}</div>
</div></section>

<section class="sec bg-white" aria-labelledby="mt-title"><div class="w"><div class="split w75">
<div class="rv"><p class="eyebrow">The founder</p><h2 class="h2" id="mt-title">Meet Dr. Ann Marie Smith</h2><p class="lede" style="margin-top:18px">Founder and Principal of WAYPOINT. A leadership development specialist, executive coach, facilitator, parent coach and researcher whose work spans Jamaica and the Caribbean, Sub-Saharan Africa and the Indo-Pacific.</p><a class="pill" href="meet.html" style="margin-top:12px">Read her story</a></div>
<div class="quote-card sm rv">{RING_THIN}<p class="q">Whether with an executive, an organisation or a parent, the question is remarkably similar: what matters now, and how do we move forward with greater intention?</p><span>Dr. Ann Marie Smith</span></div>
</div></div></section>

{cta()}'''
page('about.html', 'About WAYPOINT', 'Why WAYPOINT exists, what we do, and the approach behind our leadership and parenting work.', 'about', about)

# ================================================================ LEADERSHIP
def row(id_, kind, name, tagline, body, go, href, media):
    return f'''<article class="row rv" id="{id_}"><div class="row-media">{media}</div><div><span class="kind">{kind}</span><h3 class="h2">{name}</h3><p class="tagline">{tagline}</p><p class="soft">{body}</p><a class="pill" href="{href}" style="margin-top:8px">{go}</a></div></article>'''

QUOTES_L = [('In the age of quick fixes and instant solutions, Ann Marie, with her expertise in action learning, helped me and my team members to listen more, ask laser-focused questions, refrain from giving advice too early and not jump to conclusions. Her calm approach was superb and inspiring.', 'Lynda Thandiwe Kananza', 'Chief Examiner, Capital Markets &amp; Microfinance Regulation, Reserve Bank of Malawi'),
            ('Her coaching abilities are exceptional, very interesting, and so enlightening that I was looking forward to the next coaching session. Because of her expert guidance, I am a more confident team leader today.', 'Grace Abioye', 'Principal Manager / Risk Analyst, Office of the Chief Economist, Securities and Exchange Commission'),
            ('She made the class so interactive and brought her rich experience to bear. By the time the group asked you questions, you always realised the solution was in yourself. You can&rsquo;t be the same person after she coaches you.', 'Freda Gyamfua Mensah', 'Manager, Governor&rsquo;s Department, Bank of Ghana')]
ORGS = ['Caribbean Development Bank', 'United Nations Development Programme', 'Toronto Centre', 'CARICAD', 'Caribbean Leadership Project', 'HEART/NSTA Trust', 'Ministry of Finance and the Public Service', 'Ministry of Labour and Social Security', 'Management Institute for National Development', 'JWB Clemens Consulting Inc.']
REGIONS = ['Jamaica &amp; the Caribbean', 'Sub-Saharan Africa', 'The Indo-Pacific']

lead = f'''<section class="hero" aria-labelledby="lead-title"><div class="w"><div>
<p class="eyebrow">WAYPOINT</p>
<h1 class="h1" id="lead-title">Leadership &amp; Organisational Practice</h1>
<p class="tagline">Lead with clarity. Navigate complexity. Create meaningful impact.</p>
<p class="lede">We work with leaders, teams and organisations to strengthen leadership, navigate change, build capability and translate insight into meaningful action.</p>
<div class="acts"><a class="pill" href="contact.html?topic=coaching">Book a coaching conversation</a><a class="tl" href="#offerings">See how we work with you</a></div></div>
<figure class="hero-media wide" style="margin:0"><div class="frame" style="aspect-ratio:7/6"><img src="ann-facilitating.webp" width="1200" height="1027" alt="Dr. Ann Marie Smith facilitating a leadership session beside a flip chart while two leaders listen." fetchpriority="high"></div>
<figcaption class="badge">{RING}<span><b>Facilitated by Dr. Ann</b>Coaching, peer learning, advisory</span></figcaption></figure>
</div></section>

<section class="sec tight bg-white" aria-labelledby="who-title"><div class="w"><div class="strip"><h2 id="who-title">Who we work with</h2><ul><li>Senior leaders and executives</li><li>Leadership teams</li><li>Organisations navigating change</li><li>Public-sector and regional institutions</li></ul></div></div></section>

<section class="sec" id="offerings" aria-labelledby="off-title"><div class="w">
<div class="split off-intro"><div class="sec-head rv" style="margin-bottom:0"><p class="eyebrow">For organisations and leadership teams</p><h2 class="h2" id="off-title">Different needs call for different kinds of support</h2><p class="lede">WAYPOINT works with leaders, teams and organisations to strengthen leadership capability and create the conditions for sustained individual and organisational effectiveness. Every engagement is designed around the organisation&rsquo;s context and priorities.</p></div><figure class="fig rv" style="margin:0"><div class="frame photo32"><img src="ann-strategy-workshop.webp" width="1200" height="800" loading="lazy" alt="Dr. Ann Marie Smith speaking at a strategic planning workshop, with the day&rsquo;s agenda on the screen behind her."></div></figure></div>
<div class="grid2">
<article class="card rv" id="development" style="border-top:6px solid var(--ink)"><span class="kind">Leadership development</span><h3>Building leadership capability</h3><p class="soft" style="margin-top:12px">Programmes and experiences that help leaders and teams grow the judgement, self-awareness and practice their roles now ask of them.</p><ul class="ticks"><li>Leadership workshops &amp; programmes</li><li>Leadership strategy</li><li>Executive &amp; team development</li></ul><div class="acts" style="margin-top:24px"><a class="tl" href="contact.html?topic=leadership-development">Discuss a programme</a></div></article>
<article class="card rv" id="consulting" style="border-top:6px solid var(--ink)"><span class="kind">Organisational consulting</span><h3>Advising organisations through change</h3><p class="soft" style="margin-top:12px">Advisory support for organisations navigating change, building capability and translating strategy into practice.</p><ul class="ticks"><li>Organisational advisory</li><li>Facilitated planning &amp; dialogue</li><li>Bespoke interventions</li></ul><div class="acts" style="margin-top:24px"><a class="tl" href="contact.html?topic=consulting">Start a conversation</a></div></article>
</div></div></section>

<section class="sec bg-white" aria-labelledby="work-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Work with WAYPOINT</p><h2 class="h2" id="work-title">Coaching, peer learning, retreats and speaking</h2></div>
<div class="rows">
{row('compass', 'Coaching', 'The Compass', 'Individual coaching for greater clarity, perspective and direction.', 'Personalised coaching for individuals navigating leadership responsibility, transition, complexity, significant decisions, or questions about what comes next. Through reflection, challenge and purposeful conversation, clients clarify what matters, consider new possibilities and identify practical ways to move forward with greater confidence and intention.', 'Book a coaching conversation', 'contact.html?topic=coaching', '<span class="ill">' + ILL['compass'].replace('<svg ', '<svg preserveAspectRatio="xMidYMid slice" ', 1) + '</span>')}
{row('circle', 'Peer learning', 'The Circle', 'Facilitated learning experiences that bring people together to exchange insights and learn from one another.', 'Intentionally designed small-group experiences where leaders learn with and from one another. Through facilitated dialogue, Action Learning, peer reflection and collaborative problem-solving, participants work through real leadership challenges, test new perspectives and strengthen their capacity to lead with greater clarity and intention.', 'Explore The Circle', 'contact.html?topic=circle', '<div class="frame photo43"><img src="ann-group-session.webp" width="1200" height="900" loading="lazy" alt="Dr. Ann Marie Smith facilitating a group session beside a flip chart covered in participants&rsquo; sticky notes, with a slide titled One organisation: multiple perspectives."></div>')}
{row('reset', 'Retreats &amp; experiences', 'RESET', 'Immersive experiences designed to create space for reflection, renewal and purposeful action.', 'Space away from the demands of the day-to-day to pause, reflect, renew and realign. From intimate retreats to carefully designed conferences and bespoke convenings, each experience brings together thoughtful programming, meaningful dialogue, connection and opportunities for personal renewal, helping leaders return with greater clarity, capacity and direction.', 'Explore RESET', 'contact.html?topic=reset', photo_ph('A RESET retreat or convening: the venue, landscape or a reflective moment with participants.'))}
{row('viewpoint', 'Speaking', 'The Viewpoint', 'Thought-provoking presentations and conversations that challenge assumptions and inspire fresh perspectives.', 'Keynotes, conference presentations, facilitated conversations, panels and other speaking engagements for organisations, conferences, professional communities and public audiences. Dr. Ann Marie Smith invites audiences to pause, question assumptions, see familiar challenges differently and move forward with greater clarity and intention.', 'Enquire about speaking', 'contact.html?topic=speaking', video_ph('A one to two minute speaking reel: clips from keynotes, panels and conference talks.', '4/3'))}
</div></div></section>

<section class="sec bg-tint" id="how" aria-labelledby="how-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Our process</p><h2 class="h2" id="how-title">How an engagement begins</h2><p class="lede">There is rarely one answer that works everywhere. Our work starts with your context, not a ready-made programme.</p></div>
<ol class="steps rv"><li><h3>Start with a conversation</h3><p>We listen to what you are navigating, what you would like to be different and what success would look like.</p></li><li><h3>Understand the context</h3><p>People, teams, organisations and cultures are different. We take time to understand yours before proposing anything.</p></li><li><h3>Design the response</h3><p>Coaching, peer learning, a retreat, a programme or advisory support, shaped around your priorities.</p></li><li><h3>Connect reflection with action</h3><p>Insight matters when it changes what happens next: practical choices, conversations and commitments.</p></li></ol>
</div></section>

<section class="sec" id="reach" aria-labelledby="reach-title"><div class="w"><div class="panel deep rv"><div class="split top">
<div><p class="eyebrow">Where the work has gone</p><h2 class="h2" id="reach-title">Experience across three regions</h2><p style="margin-top:18px">Leadership development experiences for senior leaders, executive and peer coaching, action-learning processes, and advice on organisational and public-sector development.</p><ul class="regions">{''.join(f'<li>{r}</li>' for r in REGIONS)}</ul></div>
<div><p style="color:var(--brass);font-weight:500;margin-bottom:6px">Organisations Dr. Smith has worked with</p><ul class="orgs">{''.join(f'<li>{o}</li>' for o in ORGS)}</ul></div>
</div></div></div></section>

<section class="sec bg-white" id="testimonials" aria-labelledby="t-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Testimonials</p><h2 class="h2" id="t-title">What leaders say</h2></div>
<div class="quotes three rv">{''.join(f'<figure class="quote"><blockquote>{q}</blockquote><figcaption><b>{n}</b>{r}</figcaption></figure>' for q, n, r in QUOTES_L)}</div>
<div class="vwide rv">{video_ph('A short client testimonial: a leader describing what changed after coaching or a Circle (one to two minutes, with their consent).')}</div>
</div></section>

<section class="sec" id="learn" aria-labelledby="learn-title"><div class="w">
<div class="sec-head row rv"><div><p class="eyebrow">Learn and explore</p><h2 class="h2" id="learn-title">Ideas between conversations</h2><p class="lede">Ideas and resources on leadership and organisations.</p></div><a class="pill o" href="journal.html">Leadership articles</a></div>
<div class="posts rv"><a href="article-suffering.html"><small>Leadership</small><b>What Suffering Teaches That Success Cannot</b><span>Some leadership lessons are not learned in boardrooms. Some are learned in loss.</span></a><a href="article-ethics-ai.html"><small>Leadership</small><b>Ethics at the Speed of AI: The leadership imperative</b><span>AI moves at lightning speed, but ethics moves at human speed.</span></a><a href="fieldguide.html" style="background:var(--sage2)"><small>The Field Guide &middot; Coming soon</small><b>Courses, tools and practical learning resources</b><span>Join the waitlist to hear when the first courses open.</span></a></div>
</div></section>

{cta(p='Whether you&rsquo;re exploring coaching for yourself, leadership development for your team or a collaboration with your organisation, we&rsquo;d welcome the opportunity to hear what you&rsquo;re working through.', a2=('Book a coaching conversation', 'contact.html?topic=coaching')).replace('class="pill pp"', 'class="pill ol"')}'''
page('leadership.html', 'Leadership &amp; Organisational Practice', 'Executive coaching, leadership development, organisational consulting, peer learning, retreats and speaking from WAYPOINT.', 'lead', lead)

# ================================================================ PARENTPOINT
CHECK = ['navigating a new stage in your child&rsquo;s development', 'finding that approaches that once worked are no longer working', 'struggling with communication or connection', 'navigating the transition into adolescence or young adulthood', 'trying to establish boundaries while preserving the relationship', 'concerned about technology, social media or other influences', 'experiencing repeated conflict around school, behaviour, responsibilities or expectations', 'parenting differently from your spouse, partner or other caregiver', 'trying to become less reactive and more intentional in how you respond', 'navigating a significant family transition or change', 'simply wondering, &ldquo;Am I approaching this in the best way I can?&rdquo;']
STEPS_P = [('Start with a conversation', 'An initial conversation helps us understand what brings you to coaching, what you would like to be different, and whether ParentPoint Coaching is the right form of support.'),
           ('Identify what matters', 'Together, we clarify the situation, what you are noticing, what concerns you, and what you most want for your relationship with your child and family.'),
           ('Explore', 'Coaching creates space to question assumptions, notice patterns, consider your child&rsquo;s perspective, and explore possible responses.'),
           ('Choose', 'You identify what you want to try, change, say, stop, start or approach differently.'),
           ('Reflect and adjust', 'Parenting is dynamic. We consider what happened, what you learned and what your next step might be.')]
LEAVE = ['greater clarity about what is happening', 'new perspective on their child and the situation', 'greater awareness of their own parenting patterns and responses', 'practical approaches they can try', 'more confidence in making parenting decisions', 'clearer boundaries and expectations', 'greater intentionality in how they communicate and respond', 'a next step that feels realistic for their family']
CAR = pp3[pp3.index('<div class="evolve-wrap" id="evolve">'):]
CAR = CAR[:CAR.index('<h3 class="sub-h">')].strip().replace('class="text-link replay"', 'class="tl replay"')

ppg = f'''<section class="hero pp" aria-labelledby="pp-title"><div class="w"><div>
<p class="eyebrow">A WAYPOINT practice</p>
<h1 class="h1" id="pp-title">ParentPoint</h1>
<p class="tagline">Helping parents find direction and move forward.</p>
<p class="lede">Parenting doesn&rsquo;t come with a map. Children grow. Circumstances change. New questions emerge. And sometimes the parenting that worked yesterday is not quite what is needed today.</p>
<div class="acts"><a class="pill pp" href="contact.html?topic=parent-coaching">Book a ParentPoint conversation</a><a class="tl" href="#pp-how">How coaching works</a></div></div>
<div class="hero-media" style="width:min(100%,460px)"><div class="quote-card">{RING_THIN}<p class="q"><span class="hl">Parenting</span> is the highest form of leadership.</p><span>Parenting doesn&rsquo;t just influence individuals, it builds character, values, and emotional foundations that shape society itself.</span><span class="kicker">Leadership drives performance, but parenting builds humanity.</span><span class="by">Dr. Ann</span></div></div>
</div></section>

<section class="sec" id="about" aria-labelledby="ab-title"><div class="w"><div class="split">
<div class="rv"><p class="eyebrow">About ParentPoint</p><h2 class="h2" id="ab-title">A space to pause, reflect, learn and reconnect with what matters most.</h2>
<p class="lede" style="margin-top:20px">Through coaching, practical learning, research, articles, videos and conversations, ParentPoint helps parents navigate the changing journey of raising children with greater confidence, intention and connection.</p>
<p class="soft">We don&rsquo;t believe there is one formula for good parenting. We believe parents benefit from opportunities to understand what is happening, consider what their child may need, reflect on their own responses, learn from research and experience, and make thoughtful choices about how they want to move forward.</p>
<p style="font:400 24px/1.35 var(--serif);margin-top:20px">Because as children grow, parents grow too.</p></div>
<div class="rv">{video_ph('What is ParentPoint? Dr. Ann explains, in about 90 seconds, who ParentPoint is for and what a first conversation looks like.')}</div>
</div></div></section>

<section class="sec bg-pp" id="pp-start" aria-labelledby="start-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Start where you are</p><h2 class="h2" id="start-title">There are different ways to begin</h2><p class="lede">You may be navigating a particular challenge. Entering a new stage. Wondering how to communicate differently. Or simply asking yourself: what does my child need from me now?</p></div>
<div class="grid3">
<a class="card rv" href="#pp-coaching" style="text-decoration:none"><span class="kind">One-to-one, confidential</span><h3>ParentPoint Coaching</h3><p class="soft" style="margin-top:10px">Space to think through your particular situation, with someone alongside you.</p><span class="go">See how coaching works</span></a>
<a class="card rv" href="#pp-articles" style="text-decoration:none"><span class="kind">Ideas for the moments that shape parenting</span><h3>Articles and videos</h3><p class="soft" style="margin-top:10px">Practical guidance, research and reflections you can read in your own time.</p><span class="go">Read and watch</span></a>
<a class="card rv" href="#pp-work" style="text-decoration:none"><span class="kind">Schools, PTAs, workplaces, churches</span><h3>For organisations and communities</h3><p class="soft" style="margin-top:10px">Workshops, conversations and programmes that strengthen support for parents.</p><span class="go">Work with ParentPoint</span></a>
</div></div></section>

<section class="sec" id="pp-coaching" aria-labelledby="coach-title"><div class="w"><div class="split top">
<div class="rv"><p class="eyebrow">ParentPoint Coaching</p><h2 class="h2" id="coach-title">Parenting changes. Sometimes your approach needs to change too.</h2>
<p class="lede" style="margin-top:20px">No two children are exactly alike. And the child you are parenting today is not the same child you were parenting five years ago.</p>
<p class="soft">As children grow, parents encounter new questions, behaviours, pressures and decisions. Sometimes the challenge is knowing what to do. At other times, it is finding enough space to understand what is happening before deciding how to respond. ParentPoint Coaching provides that space.</p>
<p class="soft">Through thoughtful, confidential one-to-one conversations, parents are supported to pause, reflect on what they are experiencing, consider what their child may need, explore different possibilities, and make parenting choices that are consistent with their values, circumstances and hopes for their family.</p>
<p style="font:400 24px/1.35 var(--serif);margin-top:24px">You know your child. Coaching helps you think more clearly about how you want to parent them.</p></div>
<div class="card rv" style="background:var(--pp-tint);border-color:#F0DDB4"><h3>When might coaching help?</h3><p class="soft" style="margin-top:10px">Sometimes you don&rsquo;t need another parenting tip. You need space to think about your particular situation. Coaching may be helpful when you are:</p><ul class="ticks pp">{''.join(f'<li>{c}</li>' for c in CHECK)}</ul></div>
</div></div></section>

<section class="sec bg-white" id="pp-how" aria-labelledby="how-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">As children grow</p><h2 class="h2" id="how-title">As children grow, parenting has to grow too.</h2><p class="lede">The kind of parenting a young child needs is different from what an adolescent needs. And parenting an emerging adult asks something different again. ParentPoint helps parents recognise when their role needs to evolve, while remaining firmly present as a parent.</p></div>
{CAR}
<figure class="pull pp rv"><blockquote>Every bedtime story, every boundary, every hug: they are all acts of leadership in disguise.</blockquote><figcaption>Dr. Ann</figcaption></figure>
<div class="process rv" aria-labelledby="process-title">
<div class="process-intro"><p class="eyebrow">The coaching process</p><h3 class="h2" id="process-title">How coaching works</h3><p>Five steps, taken at your pace. Every coaching relationship begins with a conversation, and the last step leads back into the next.</p><a class="pill pp" href="contact.html?topic=parent-coaching">Book a ParentPoint conversation</a></div>
<ol class="flow">{''.join(f'<li><span class="n" aria-hidden="true">{i:02d}</span><div><h4>{t}</h4><p>{d}</p></div></li>' for i, (t, d) in enumerate(STEPS_P, 1))}</ol>
</div>
</div></section>

<section class="sec" id="pp-outcomes" aria-labelledby="leave-title"><div class="w"><div class="split top">
<div class="rv"><p class="eyebrow">Outcomes</p><h2 class="h2" id="leave-title">What parents may leave with</h2><p class="soft" style="margin-top:18px">ParentPoint Coaching focuses on areas within the parent&rsquo;s sphere of influence. Parents may leave coaching with:</p><ul class="ticks pp cols">{''.join(f'<li>{c}</li>' for c in LEAVE)}</ul></div>
<div class="rv"><h3 class="h3">Who is coaching for?</h3><p class="soft" style="margin-top:12px">ParentPoint Coaching is for parents who are willing to reflect, not parents who are expected to have all the answers. It may be appropriate for parents and caregivers at different stages of the parenting journey, from navigating the early years to parenting adolescents, emerging adults and adult children.</p>
<div class="notice" style="margin-top:28px"><h3>Coaching, counselling and therapy are different</h3><p>ParentPoint Coaching is designed to support reflection, learning, decision-making and forward movement around parenting. It is not psychotherapy, family therapy, mental-health treatment, crisis intervention or a substitute for appropriate medical, psychological, safeguarding or legal support.</p><p style="margin:0">Where needs arise that fall outside the scope of coaching, parents may be encouraged to seek support from an appropriately qualified professional.</p></div></div>
</div></div></section>

<section class="sec bg-pp" id="pp-coach" aria-labelledby="yc-title"><div class="w"><div class="split w57">
<figure class="fig rv" style="max-width:420px"><div class="arch"><img src="ann-marie-smith.webp" width="640" height="800" loading="lazy" alt="{PORTRAIT_ALT}"></div></figure>
<div class="rv"><p class="eyebrow">Your coach</p><h2 class="h2" id="yc-title">Dr. Ann Marie Smith</h2>
<p class="lede" style="margin-top:18px">For Dr. Ann Marie Smith, parenting is both personal and professional.</p>
<p class="soft">A parent herself, she is a trained parent coach, leadership development specialist and researcher whose doctoral work explored the lived experiences of Jamaican parents and the knowledge and competencies they draw upon in raising their children.</p>
<p class="soft">Her approach brings together coaching, research, reflection and practical experience, grounded in a simple belief: parents grow alongside their children.</p>
<div class="acts"><a class="pill pp" href="contact.html?topic=parent-coaching">Book a ParentPoint conversation</a><a class="tl" href="meet.html">Read Dr. Smith&rsquo;s full bio</a></div></div>
</div></div></section>

<section class="sec" id="pp-voices" aria-labelledby="voices-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Testimonials</p><h2 class="h2" id="voices-title">From parents</h2></div>
<div class="quotes rv">
<figure class="quote pp"><blockquote>To be honest, I thought parenting help was for parents who were really struggling, not for someone like me. However, some issues arose, and I turned to Ann Marie for help. Working with her revealed subtle patterns that were actually causing issues in my relationship with my son. She helped uncover and solve challenges I didn&rsquo;t even know were fixable. This experience has been truly life changing.</blockquote><figcaption><b>Dagrie Johnson-Frank</b>ParentPoint coaching client</figcaption></figure>
<figure class="quote pp"><blockquote>Her guidance helped us navigate some of our most challenging parenting moments with confidence and grace. She didn&rsquo;t just offer advice: she listened, she cared, and she provided practical tools tailored to our unique family dynamics. Because of her support, we communicate better, understand each other more deeply, and have created a more loving, peaceful home environment.</blockquote><figcaption><b>Leezo Wallace</b>Senior Director, Sandals Resorts</figcaption></figure>
</div></div></section>

<section class="sec bg-white" id="pp-articles" aria-labelledby="art-title"><div class="w">
<div class="sec-head row rv"><div><p class="eyebrow">Learning &amp; resources</p><h2 class="h2" id="art-title">Articles and videos</h2><p class="lede">Ideas for the moments that shape parenting: communication, relationships and boundaries, technology, changing developmental needs and the parent&rsquo;s own growth.</p></div><a class="pill o" href="journal.html#library">Open the full library</a></div>
<div class="lib rv">
<article><div class="cover r"><em>Article &middot; PDF</em>{RING}</div><div class="body"><h3>Parenting as Public Infrastructure</h3><p>Private work, public stakes. Drawing on her research with Jamaican parents, Dr. Smith argues that how we support parents shapes the society we become.</p><a class="go" href="parenting-as-public-infrastructure.pdf" target="_blank" rel="noopener">Download PDF (4 pages)</a></div></article>
<article><div class="cover"><em>Article</em>{RING}</div><div class="body"><h3>Raising With Intention</h3><p>Why parents need coaching skills too. Parenting is not only a role; it is a practice.</p><a class="go" href="article-raising-with-intention.html">Read article</a></div></article>
<article><div class="cover"><em>Guide &middot; PDF</em>{RING}</div><div class="body"><h3>When Might Coaching Help?</h3><p>A reflection checklist for parents: moments when space to think may help more than another parenting tip.</p><a class="go" href="when-might-coaching-help.pdf" target="_blank" rel="noopener">Download PDF (1 page)</a></div></article>
<article><div class="cover v"><em>Video</em><s>Sample</s>{PLAY.replace('<svg ', '<svg class="playmark" ', 1)}{RING}</div><div class="body"><h3>Parenting Is Something We Learn</h3><p>A talk on how parents grow alongside their children, and why parenting is a practice.</p><span class="go off">Video to be added</span></div></article>
</div>
<p class="note">The item marked Sample is a placeholder until the video is added.</p>
</div></section>

<section class="sec" id="pp-work" aria-labelledby="work-title"><div class="w"><div class="split">
<div class="rv"><p class="eyebrow">Work with ParentPoint</p><h2 class="h2" id="work-title">For organisations, Parent Teacher Associations and communities</h2>
<p class="lede" style="margin-top:20px">Supporting parents strengthens the environments in which children grow. ParentPoint works with organisations and communities that want to strengthen the support available to parents and families.</p>
<p class="soft">Our approach is collaborative. We begin by understanding the parents, context and need, then design an appropriate response. This may include:</p>
<ul class="ticks pp"><li>Parent conversations and workshops</li><li>PTA and school-based parent engagement</li><li>Speaking engagements</li><li>Practical parenting resources and conversation guides</li><li>Research-informed programmes and learning experiences</li></ul>
<div class="acts"><a class="pill pp" href="contact.html?topic=parentpoint-organisations">Bring ParentPoint to your organisation</a></div></div>
<div class="rv">{photo_ph('Dr. Ann leading a parent workshop or PTA session: parents seated, engaged, ideally in a school hall or community space.', '4/3')}<figure class="pull pp" style="margin-top:28px"><blockquote>To parent well is to plant seeds in soil you may never see fully bloom, but the harvest changes the world.</blockquote><figcaption>Dr. Ann</figcaption></figure></div>
</div></div></section>

{cta(h='Every parent deserves space to think.', p='Whether you&rsquo;re facing a particular challenge or simply want to parent more intentionally, a first conversation is a good place to start.', a1=('Book a ParentPoint conversation', 'contact.html?topic=parent-coaching'), a2=('Bring ParentPoint to your organisation', 'contact.html?topic=parentpoint-organisations')).replace('class="pill lt"', 'class="pill pp"').replace('class="pill pp" href="contact.html?topic=parentpoint', 'class="pill ol" href="contact.html?topic=parentpoint')}'''
page('parentpoint.html', 'ParentPoint', 'ParentPoint, a WAYPOINT practice: parent coaching, learning and resources that help parents find direction and move forward.', 'pp', ppg, 'pp-page', f'<script>\n{CARJS}\n</script>')

# ================================================================ MEET DR. ANN
meet = f'''<section class="hero" aria-labelledby="meet-title"><div class="w"><div>
<p class="eyebrow">Meet the Founder</p>
<h1 class="h1" id="meet-title">Dr. Ann Marie Smith</h1>
<p class="tagline">Founder and Principal, WAYPOINT</p>
<p class="lede">Ann Marie believes that some of our most consequential work begins when we create enough space to ask better questions.</p>
<div class="acts"><a class="pill" href="contact.html">Start a conversation</a><a class="pill o" href="contact.html?topic=speaking">Speaking enquiries</a></div>
<ul class="chips" aria-label="Roles"><li>Executive coach</li><li>Leadership development specialist</li><li>Facilitator</li><li>Parent coach</li><li>Researcher</li></ul></div>
<figure class="hero-media" style="margin:0"><div class="arch"><img src="ann-marie-smith-white.webp" width="800" height="1000" alt="{HERO_ALT}" fetchpriority="high"></div></figure>
</div></section>

<section class="sec" id="bio" aria-labelledby="bio-title"><div class="w"><div class="split top w75">
<div class="prose rv"><h2 class="h2" id="bio-title" style="margin-bottom:24px">Her story</h2>
<p class="big">Across leadership, organisations and parenting, her work is grounded in a simple idea: when people pause long enough to understand where they are, reconnect with what matters and see their circumstances differently, they are better able to make deliberate choices about what comes next.</p>
<p>That belief sits at the heart of WAYPOINT, the leadership, learning and parent development platform she founded around the philosophy Find Direction. Move Forward.</p>
<p>A leadership development specialist, executive coach, facilitator and researcher, Ann Marie has spent much of her professional life exploring how people navigate responsibility, change and complexity. She is particularly interested in the spaces between knowing and doing: how leaders translate insight into practice, how organisations build the capability to change, and how people adapt when familiar ways of working no longer fit the circumstances in front of them.</p>
<p>Her work has taken her across Jamaica and the Caribbean and into Sub-Saharan Africa and the Indo-Pacific. She has designed and facilitated leadership development experiences for senior leaders, supported executive and peer coaching, led action-learning processes, and advised on organisational and public-sector development.</p>
<h3>From leadership to parenting</h3>
<p>Ann Marie&rsquo;s interest in how people learn and adapt also led her into another consequential arena: parenting.</p>
<p>Her doctoral research explored the lived experiences of Jamaican parents and the knowledge and competencies they construct as they navigate the changing demands of raising children. The research reinforced something she had come to believe through both scholarship and her own experience as a parent: parenting is not a fixed set of techniques. It is an evolving practice that requires reflection, adaptation, relationship and learning.</p>
<p>That work now informs <a href="parentpoint.html">ParentPoint</a>, a WAYPOINT practice, which brings together coaching, courses, research, articles, videos and conversations to help parents navigate the parenting journey with greater confidence, intention and connection.</p>
<h3>Research and writing</h3>
<p>Ann Marie is a published researcher and writer. Her scholarship and public writing explore questions of leadership, organisational effectiveness, parenting and human development, with a particular interest in translating research and experience into ideas that people can use. Through <a href="journal.html">WAYPOINT | The Journal</a>, she continues to write and develop practical frameworks, tools and conversations around the moments that shape how we lead, live and parent.</p>
<p>She sees learning less as the accumulation of credentials than as an ongoing practice: the willingness to remain curious, question assumptions and continue adapting as circumstances change.</p></div>
<aside class="rv" style="position:sticky;top:110px">{video_ph('Dr. Ann in conversation: a short interview on her journey from leadership development to parenting research.', '4/5')}</aside>
</div></div></section>

<section class="sec bg-tint" id="credentials" aria-labelledby="cred-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Credentials</p><h2 class="h2" id="cred-title">Qualifications and experience</h2></div>
<div class="creds">
<div class="cred rv"><h3>Qualifications</h3><ul><li>Doctor of Education in Educational Leadership</li><li>Master of Science in Development Studies</li><li>B.Sc. International Relations</li></ul></div>
<div class="cred rv"><h3>Where the work has gone</h3><ul>{''.join(f'<li>{r}</li>' for r in REGIONS)}</ul></div>
<div class="cred wide rv"><h3>Specialised training</h3><ul><li>Executive coaching</li><li>Parent coaching</li><li>Action learning</li><li>Leadership development</li><li>Artificial intelligence</li><li>Project management</li><li>Teacher education</li><li>Gender justice</li></ul></div>
<div class="cred wide rv"><h3>Organisations</h3><ul>{''.join(f'<li>{o}</li>' for o in ORGS)}</ul></div>
</div></div></section>

<section class="sec bg-white" aria-labelledby="gal-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">In practice</p><h2 class="h2" id="gal-title">Dr. Ann at work</h2><p class="lede">From preparing the room to leading the conversation: a glimpse of the range of her work.</p></div>
<div class="grid3 rv"><figure class="gal"><div class="frame"><img src="ann-preparing.webp" width="800" height="1000" loading="lazy" alt="Dr. Ann Marie Smith arranging workbooks on a green table before a training session while participants gather." style="object-position:50% 50%"></div><figcaption><b>Preparing</b>Setting the room before a leadership programme</figcaption></figure><figure class="gal"><div class="frame"><img src="ann-facilitating.webp" width="1200" height="1027" loading="lazy" alt="Dr. Ann Marie Smith facilitating a leadership session beside a flip chart while two leaders listen." style="object-position:50% 50%"></div><figcaption><b>Facilitating</b>Guiding leaders through a working session</figcaption></figure><figure class="gal"><div class="frame"><img src="ann-speaking.webp" width="800" height="1000" loading="lazy" alt="Dr. Ann Marie Smith speaking beside a podium in front of a presentation screen." style="object-position:50% 50%"></div><figcaption><b>Speaking</b>Presenting to leaders and professional audiences</figcaption></figure></div>
</div></section>

<section class="sec" aria-labelledby="w-title"><div class="w">
<div class="sec-head row rv"><div><p class="eyebrow">Selected writing</p><h2 class="h2" id="w-title">From The Journal</h2></div><a class="pill o" href="journal.html">All articles</a></div>
<div class="posts rv"><a class="pp" href="https://www.jamaicaobserver.com/2026/10/19/parenting-public-infrastructure/" target="_blank" rel="noopener"><small>Parenting &middot; Jamaica Observer</small><b>Parenting as Public Infrastructure: Private Work, Public Stakes</b><span>Published in the Jamaica Observer &#8599;</span></a><a href="article-ethics-ai.html"><small>Leadership</small><b>Ethics at the Speed of AI: The leadership imperative</b><span>AI moves at lightning speed, but ethics moves at human speed.</span></a><a class="pp" href="article-raising-with-intention.html"><small>Parenting</small><b>Raising With Intention</b><span>Why parents need coaching skills too</span></a></div>
</div></section>

{cta(h='Whatever you&rsquo;re navigating, start with a conversation.', p='Coaching, leadership development, speaking or parenting support: tell Dr. Ann what you&rsquo;re working through.', a2=('Make a speaking enquiry', 'contact.html?topic=speaking')).replace('class="pill pp"', 'class="pill ol"')}'''
page('meet.html', 'Meet Dr. Ann Marie Smith', 'Dr. Ann Marie Smith, Founder and Principal of WAYPOINT: executive coach, leadership development specialist, parent coach and researcher.', 'meet', meet)

# ================================================================ CONTACT
TOPICS = [('', 'Choose one'), ('coaching', 'Executive or personal coaching (The Compass)'), ('leadership-development', 'Leadership development for a team or organisation'), ('consulting', 'Organisational consulting'), ('circle', 'Peer learning (The Circle)'), ('reset', 'Retreats and convenings (RESET)'), ('speaking', 'Speaking (The Viewpoint)'), ('parent-coaching', 'ParentPoint coaching for myself or my family'), ('parentpoint-organisations', 'ParentPoint for a school, PTA or organisation'), ('other', 'Something else')]
contact = f'''<section class="hero" aria-labelledby="c-title"><div class="w"><div>
<p class="eyebrow">Contact</p>
<h1 class="h1" id="c-title">Start a conversation</h1>
<p class="lede">The next step doesn&rsquo;t have to be a big one. Book a time with Dr. Ann directly, or send a short note about what you&rsquo;re working through.</p>
<div class="acts"><a class="pill" href="#book">Book a time</a><a class="tl" href="#form-title">Send a message</a></div></div>
<div class="hero-media" style="width:min(100%,460px)"><div class="quote-card">{RING_THIN}<p class="q" style="font-size:26px">What happens next</p><ol class="steps" style="grid-template-columns:1fr;gap:10px;margin-top:18px;position:relative"><li style="padding:16px 18px;border:0;background:var(--sage2)"><h3 style="font-size:19px;margin:0">You send a short note</h3></li><li style="padding:16px 18px;border:0;background:var(--sage2)"><h3 style="font-size:19px;margin:0">We reply to arrange a first conversation</h3></li><li style="padding:16px 18px;border:0;background:var(--sage2)"><h3 style="font-size:19px;margin:0">Together we decide on the right next step</h3></li></ol></div></div>
</div></section>

<section class="sec bg-white" id="book" aria-labelledby="book-title"><div class="w">
<div class="sec-head rv"><p class="eyebrow">Schedule</p><h2 class="h2" id="book-title">Book a time with Dr. Ann</h2><p class="lede">Choose the conversation that suits you and pick a time in Dr. Ann&rsquo;s calendar. You&rsquo;ll get a confirmation by email.</p></div>
<div class="book rv">
<a class="slot" href="https://cal.com/ann-marie-smith-rnjvr2/15min" target="_blank" rel="noopener"><span class="mins"><b>15</b>min</span><span class="slot-body"><span class="kind">Introductory call</span><h3>A quick hello</h3><p>A short call to introduce yourself, ask a question or check whether WAYPOINT or ParentPoint is the right fit.</p><span class="go">Choose a time<span class="sr-only"> for a 15-minute call (opens Cal.com in a new tab)</span></span></span></a>
<a class="slot feat" href="https://cal.com/ann-marie-smith-rnjvr2/30min" target="_blank" rel="noopener"><span class="mins"><b>30</b>min</span><span class="slot-body"><span class="kind">Discovery conversation</span><h3>Talk it through</h3><p>Time to share what you&rsquo;re navigating, as a leader, an organisation or a parent, and explore what kind of support would help.</p><span class="go">Choose a time<span class="sr-only"> for a 30-minute conversation (opens Cal.com in a new tab)</span></span></span></a>
</div>
<p class="note">Booking opens Cal.com in a new tab. Prefer to write first? <a href="#form-title">Send a message</a> instead.</p>
</div></section>

<section class="sec" aria-labelledby="form-title"><div class="w"><div class="contact-grid">
<div class="card rv"><h2 class="h3" id="form-title">Send a message</h2><p class="soft" style="margin-top:8px">Fields marked * are required.</p>
<form class="form" id="contact-form" novalidate>
<div class="field"><label for="c-name">Your name *</label><input id="c-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="c-email">Email address *</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="c-org">Organisation (optional)</label><input id="c-org" name="organisation" type="text" autocomplete="organization"></div>
<div class="field"><label for="c-topic">I&rsquo;m interested in</label><select id="c-topic" name="topic">{''.join(f'<option value="{v}">{t}</option>' for v, t in TOPICS)}</select></div>
<div class="field full"><label for="c-msg">What would you like to talk about? *</label><textarea id="c-msg" name="message" required></textarea></div>
<button class="pill" type="submit">Send message</button></form>
<p class="note" id="contact-note" aria-live="polite">We&rsquo;ll only use your details to reply to you.</p></div>
<div class="side">
<div class="card rv"><span class="kind">Leaders and organisations</span><h3>Coaching, development and advisory</h3><p>For The Compass, The Circle, RESET, leadership programmes and organisational consulting.</p><a class="tl" href="leadership.html">Explore leadership</a></div>
<div class="card pp rv"><span class="kind pp">Parents and communities</span><h3>ParentPoint</h3><p>For parent coaching, and for schools, PTAs, churches and workplaces that want to support parents.</p><a class="tl" href="parentpoint.html">Explore ParentPoint</a></div>
<div class="card rv"><span class="kind">Speaking</span><h3>The Viewpoint</h3><p>For keynotes, panels and conference sessions, include the date, audience and theme if you know them.</p></div>
</div>
</div></div></section>'''
page('contact.html', 'Contact WAYPOINT', 'Start a conversation with WAYPOINT about coaching, leadership development, speaking or ParentPoint.', 'contact', contact)

# ================================================================ site.js
SITEJS = r'''/* WAYPOINT v4 shared behaviour */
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

'''
open(OUT + 'site.js', 'w').write(SITEJS)
open(OUT + 'signup.js', 'w').write('/* Newsletter signup (homepage) */\n' + MAILCHIMP + '\n')
for f in ('chrome.css', 'site.css'):
    shutil.copy(HERE + f, OUT + f)

# ================================================================ reused pages: Journal, Field Guide, articles
def strip_blocks(css, starts):
    """Remove every block that begins with one of `starts`, matching braces."""
    for s in starts:
        while True:
            i = css.find(s)
            if i < 0: break
            j = css.index('{', i); depth = 0; k = j
            while True:
                if css[k] == '{': depth += 1
                elif css[k] == '}':
                    depth -= 1
                    if depth == 0: break
                k += 1
            css = css[:i] + css[k + 1:]
    return css

LINKS = [('href="./#contact"', 'href="contact.html"'), ('href="about.html#about-founder"', 'href="meet.html"'),
         ('href="parentpoint.html#pp-book"', 'href="contact.html?topic=parent-coaching"'),
         ('href="about.html#about-why"', 'href="about.html#story"'), ('href="about.html#about-approach"', 'href="about.html#approach"'),
         ('href="about.html#about-what"', 'href="about.html#what"'), ('Founder &amp; Director of Practice', 'Founder and Principal')]
JOURNAL_PDF = [
 ('<span class="cover-type">Research brief</span>\n              <span class="cover-title">How Jamaican Parents Learn to Parent</span>', '<span class="cover-type">Article</span>\n              <span class="cover-title">Parenting as Public Infrastructure</span>'),
 ('<p class="spot-label">Latest resource</p>', '<p class="spot-label">Latest writing</p>'),
 ('<h2 id="spot-title" data-stop>How Jamaican Parents Learn to Parent</h2>', '<h2 id="spot-title" data-stop>Parenting as Public Infrastructure</h2>'),
 ('<p class="spot-dek">A research brief from Dr. Smith&rsquo;s doctoral study</p>', '<p class="spot-dek">Private work, public stakes</p>'),
 ('<span>Research brief &middot; PDF &middot; 12 pages</span><span class="sample-tag">Sample</span>', '<span>Article &middot; PDF &middot; 4 pages</span>'),
 ('<p class="spot-text">Where parents&rsquo; knowledge comes from, how it changes, and what happens when inherited parenting no longer fits the child in front of them.</p>\n            <p class="spot-note">This is a sample resource to show the layout. It is not yet published.</p>', '<p class="spot-text">Drawing on her research into how Jamaican parents learn to parent, Dr. Smith argues that parenting works like the public infrastructure we do not see, and that how we support parents shapes the society we become.</p>'),
 ('<details class="dl">\n                <summary class="btn btn-sm">Download</summary>\n                <ul class="dl-menu"><li><button type="button" data-sample-note="file">Full brief (PDF)</button></li><li><button type="button" data-sample-note="file">Two-page summary (PDF)</button></li></ul>\n              </details>', '<a class="btn btn-sm" href="parenting-as-public-infrastructure.pdf" target="_blank" rel="noopener">Download PDF</a>'),
 ('<div class="lib-card is-sample" data-type="resource" data-topic="parenting" data-search="when might coaching help?', '<div class="lib-card" data-type="resource" data-topic="parenting" data-search="when might coaching help?'),
 ('<span>Guide &middot; PDF &middot; 4 pages</span><span class="sample-tag">Sample</span></span>\n              <h3>When Might Coaching Help?', '<span>Guide &middot; PDF &middot; 1 page</span></span>\n              <h3>When Might Coaching Help?'),
 ('<p>Eleven moments when space to think may help more than another parenting tip.</p>', '<p>Moments when space to think may help more than another parenting tip.</p>'),
 ('<details class="dl">\n                <summary class="btn btn-sm">Download</summary>\n                <ul class="dl-menu"><li><button type="button" data-sample-note="file">Guide (PDF)</button></li></ul>\n              </details>', '<a class="btn btn-sm" href="when-might-coaching-help.pdf" target="_blank" rel="noopener">Download PDF</a>'),
]
REUSED = {'journal.html': 'journal', 'fieldguide.html': 'journal'}
for f in sorted(os.listdir(SRC)):
    if f.startswith('article-'): REUSED[f] = 'journal'
for f, active in REUSED.items():
    h = rd(SRC + f)
    a, b = h.index('<style>') + 7, h.index('</style>')
    css = strip_blocks(h[a:b], ['@media (prefers-color-scheme: dark)', ':root[data-theme="dark"]'])
    h = h[:a] + css + h[b:]
    h = h.replace('</head>', '<meta name="color-scheme" content="light"><link rel="stylesheet" href="chrome.css">\n</head>', 1)
    h = re.sub(r'<header class="site-header">.*?</header>', header(active).replace('href="#main"', 'href="#top"'), h, count=1, flags=re.S)
    h = re.sub(r'<footer class="site-footer">.*?</footer>', footer(), h, count=1, flags=re.S)
    h = re.sub(r"\(function \(\) \{\s*var toggle = document.getElementById\('menu-toggle'\);.*?\n\}\)\(\);", '', h, count=1, flags=re.S)
    h = h.replace('</body>', '<script src="site.js"></script>\n</body>', 1) if 'site.js' not in h else h
    for x, y in LINKS: h = h.replace(x, y)
    if f == 'journal.html':
        for x, y in JOURNAL_PDF:
            assert h.count(x) == 1, x[:70]
            h = h.replace(x, y)
    for bad in ('prefers-color-scheme', 'menu-toggle'):
        if bad in h: print('LEFT', f, bad, [h[m.start()-80:m.start()+60] for m in re.finditer(re.escape(bad), h)][:3])
    open(OUT + f, 'w', encoding='utf-8').write(h)

# ---- every "Book a ..." / "Start a conversation" button opens the Cal.com booking page ----
for f in os.listdir(OUT):
    if not f.endswith('.html'): continue
    h = rd(OUT + f)
    h2 = re.sub(r'(<a [^>]*)href="contact\.html(?:\?[^"#]*)?"([^>]*>\s*(?:Book a |Start a conversation))', r'\1href="https://cal.com/ann-marie-smith-rnjvr2" target="_blank" rel="noopener"\2', h)
    if h2 != h: open(OUT + f, 'w', encoding='utf-8').write(h2)

for img in ['ann-marie-smith.webp', 'ann-marie-smith-white.webp', 'waypoint-ribbon.webp', 'waypoint-valley-1600.webp', 'waypoint-valley-900.webp', 'ann-speaking.webp', 'ann-preparing.webp', 'ann-facilitating.webp', 'ann-strategy-workshop.webp', 'ann-group-session.webp', 'parenting-as-public-infrastructure.pdf', 'when-might-coaching-help.pdf']:
    shutil.copy(SRC + img, OUT + img)
print('built', sorted(os.listdir(OUT)))

# ---- dist/: the Cloudflare copy (homepage wrapped in a full document, plus noindex headers) ----
DIST = ROOT + 'dist/'
shutil.rmtree(DIST, ignore_errors=True)
shutil.copytree(OUT, DIST)
for f in os.listdir(HERE + 'static'):
    shutil.copy(HERE + 'static/' + f, DIST + f)
s = rd(DIST + 'index.html'); i = s.index('<a class="wp-skip"')
open(DIST + 'index.html', 'w', encoding='utf-8').write('<!doctype html>\n<html lang="en"><head>' + s[:i] + '</head><body>\n' + s[i:] + '\n</body></html>')
print('dist ready:', len(os.listdir(DIST)), 'files')

# ---- worker.js: serves dist/ from inside the Worker (one upload, signed with the API token) ----
TYPES = {'.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
         '.webp': 'image/webp', '.pdf': 'application/pdf', '.txt': 'text/plain; charset=utf-8'}
files = sorted(f for f in os.listdir(DIST) if os.path.splitext(f)[1] in TYPES)
imports = '\n'.join(f'import f{i} from "./dist/{f}";' for i, f in enumerate(files))
table = ',\n'.join(f'  "/{f}": [f{i}, "{TYPES[os.path.splitext(f)[1]]}"]' for i, f in enumerate(files))
open(ROOT + 'worker.js', 'w').write(f'''// Generated by build/build.py. Do not edit by hand.
{imports}
const FILES = {{
{table}
}};
export default {{
  async fetch(request) {{
    const url = new URL(request.url);
    let p = decodeURIComponent(url.pathname);
    if (p.endsWith("/")) p += "index.html";
    if (p.endsWith("/index.html") && p !== "/index.html") p = "/index.html";
    if (p.endsWith(".html") && p !== "/index.html" && FILES[p] && url.pathname.endsWith(".html")) {{ /* keep .html links working */ }}
    let hit = FILES[p] || FILES[p + ".html"];
    const status = hit ? 200 : 404;
    if (!hit) hit = [`<!doctype html><meta charset=utf-8><title>Page not found</title><p style="font-family:sans-serif;padding:40px">Page not found. <a href="/">Go to the WAYPOINT homepage</a></p>`, "text/html; charset=utf-8"];
    const isPage = hit[1].startsWith("text/html");
    return new Response(hit[0], {{ status, headers: {{
      "content-type": hit[1],
      "x-robots-tag": "noindex, nofollow",
      "cache-control": isPage ? "no-cache" : "public, max-age=3600"
    }} }});
  }}
}};
''')
print('worker.js ready:', len(files), 'files')
