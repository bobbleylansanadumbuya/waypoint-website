"""Direction 3, revision 2: Dr. Smith's seven amendments."""
import base64

V2 = '/home/user/waypoint-directions/v2/'
POR = 'data:image/webp;base64,' + base64.b64encode(open('/home/user/ann-marie-smith.webp', 'rb').read()).decode()
RING = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M36.3 80.2A35 35 0 1 1 63.7 80.2" fill="none" stroke="currentColor" stroke-width="5.2"/><circle cx="50" cy="71" r="5.4" fill="var(--gold)"/></svg>'

# Illustrations for the four offerings: flat scenes, brand colours plus a Caribbean sea and sky for the pop.
ILL = {
'compass': '''<svg viewBox="0 0 320 180" role="img" aria-label="A brass compass on a sea-blue background">
<rect width="320" height="180" fill="#BFE0DA"/><circle cx="270" cy="34" r="60" fill="#9FD0C8"/><circle cx="40" cy="170" r="70" fill="#9FD0C8"/>
<circle cx="160" cy="92" r="66" fill="#033F35"/><circle cx="160" cy="92" r="56" fill="#F6ECCF"/>
<g stroke="#033F35" stroke-width="2" stroke-linecap="round"><path d="M160 42v10M160 132v10M110 92h10M200 92h10"/><path d="M125 57l6 6M195 57l-6 6M125 127l6-6M195 127l-6-6" stroke-width="1.5"/></g>
<path d="M160 48l12 44h-24z" fill="#C49040"/><path d="M160 136l-12-44h24z" fill="#033F35"/><circle cx="160" cy="92" r="6" fill="#F6ECCF" stroke="#033F35" stroke-width="2"/>
<g font-family="Jost,sans-serif" font-size="11" font-weight="500" fill="#033F35" text-anchor="middle"><text x="160" y="40" dy="-6" fill="#033F35">N</text></g></svg>''',
'circle': '''<svg viewBox="0 0 320 180" role="img" aria-label="Six people seated around a round table, seen from above">
<rect width="320" height="180" fill="#F3D9A0"/><circle cx="30" cy="20" r="46" fill="#EBC982"/><circle cx="300" cy="170" r="56" fill="#EBC982"/>
<circle cx="160" cy="90" r="44" fill="#033F35"/><circle cx="160" cy="90" r="44" fill="none" stroke="#C49040" stroke-width="3" stroke-dasharray="4 7"/>
<g fill="#FDFDFB"><rect x="148" y="78" width="24" height="18" rx="2" transform="rotate(-8 160 87)"/></g>
<g>
<circle cx="160" cy="30" r="13" fill="#6B3F2A"/><circle cx="160" cy="150" r="13" fill="#8C5A3C"/>
<circle cx="106" cy="58" r="13" fill="#A8714B"/><circle cx="214" cy="58" r="13" fill="#5A3322"/>
<circle cx="106" cy="122" r="13" fill="#5A3322"/><circle cx="214" cy="122" r="13" fill="#A8714B"/></g>
<g fill="#2F7F73"><path d="M147 30a13 13 0 0 1 26 0v6h-26z" opacity="0"/></g>
<g fill="#C49040"><circle cx="160" cy="30" r="5" fill="#E2CB9F"/></g></svg>''',
'reset': '''<svg viewBox="0 0 320 180" role="img" aria-label="Sunrise over hills and still water">
<rect width="320" height="180" fill="#F7C98B"/><rect y="0" width="320" height="70" fill="#F9DDB0"/>
<circle cx="200" cy="96" r="36" fill="#E9A23B"/><circle cx="200" cy="96" r="48" fill="#E9A23B" opacity=".25"/>
<path d="M0 104c40-26 80-34 128-22s82 14 120 0 54-14 72-10v56H0z" fill="#2F7F73"/>
<path d="M0 118c50-16 100-18 160-8s110 10 160-4v74H0z" fill="#033F35"/>
<rect y="128" width="320" height="52" fill="#5FA79B"/>
<g stroke="#F9DDB0" stroke-width="3" stroke-linecap="round" opacity=".8"><path d="M178 140h44M188 152h24M170 164h60"/></g>
<path d="M40 128l30-20 30 20z" fill="#E2CB9F"/><rect x="60" y="128" width="20" height="10" fill="#E2CB9F"/></svg>''',
'viewpoint': '''<svg viewBox="0 0 320 180" role="img" aria-label="A microphone on a stage under a spotlight, with an audience">
<rect width="320" height="180" fill="#1F5B50"/><path d="M160 0L250 130H70z" fill="#F3D9A0" opacity=".35"/>
<ellipse cx="160" cy="130" rx="92" ry="14" fill="#F3D9A0" opacity=".55"/>
<rect x="155" y="74" width="10" height="56" rx="3" fill="#E2CB9F"/><rect x="146" y="40" width="28" height="44" rx="14" fill="#C49040"/>
<g stroke="#033F35" stroke-width="2" opacity=".5"><path d="M150 52h20M150 60h20M150 68h20"/></g>
<rect x="138" y="128" width="44" height="5" rx="2" fill="#E2CB9F"/>
<g fill="#033F35"><circle cx="40" cy="170" r="16"/><circle cx="88" cy="174" r="16"/><circle cx="136" cy="176" r="16"/><circle cx="184" cy="176" r="16"/><circle cx="232" cy="174" r="16"/><circle cx="280" cy="170" r="16"/></g></svg>''',
}

css = '''
:root{--paper:#FAFAF7;--sage:#DCE6E0;--sage2:#EEF3F0;--ink:#033F35;--soft:#4C5F58;--line:#D5DED9;--white:#FFFFFF;
--gold:#C49040;--brass:#E2CB9F;
/* the two practices: WAYPOINT and leaders are green, ParentPoint and parents are gold, everywhere */
--lead:#033F35;--lead-hover:#0A5446;--lead-tint:#EEF3F0;--lead-ink:#FFFFFF;
--pp:#D4A24C;--pp-hover:#DDB063;--pp-tint:#FBF3E2;--pp-ink:#033F35;--pp-text:#7A5718;
--serif:Newsreader,Georgia,serif;--ui:Jost,system-ui,sans-serif}
*{box-sizing:border-box} html,body{overflow-x:clip}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.65 var(--ui)}
a{color:inherit} :focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.w{max-width:1200px;margin:0 auto;padding:0 max(20px,3vw)}
.navwrap{position:sticky;top:12px;z-index:5;padding:12px max(20px,3vw) 0}
nav{max-width:1160px;margin:0 auto;display:flex;align-items:center;gap:24px;padding:12px 14px 12px 20px;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-radius:16px;box-shadow:0 8px 24px -16px rgba(3,63,53,.45);font-size:15px}
nav .b{display:flex;align-items:center;gap:14px;text-decoration:none;font:500 26px/1 var(--ui);letter-spacing:.24em;margin-right:-.24em;color:var(--ink)}
nav .b svg{width:46px;height:46px;color:var(--ink)}
nav .sp{flex:1} nav a.l{text-decoration:none} nav a.l:hover{color:var(--lead-hover)} nav a.l.pp:hover{color:var(--pp-text)}
.pill{display:inline-flex;align-items:center;padding:14px 26px;border-radius:99px;background:var(--lead);color:var(--lead-ink);text-decoration:none;font:500 16px var(--ui);transition:background-color .2s ease}
.pill:hover{background:var(--lead-hover)} .pill.sm{padding:10px 18px;font-size:14px}
.pill.pp{background:var(--pp);color:var(--pp-ink)} .pill.pp:hover{background:var(--pp-hover)}
.pill.o{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink)} .pill.o:hover{background:var(--sage2)}
.hero{position:relative;overflow:hidden;margin-top:-90px;padding-top:90px}
.hero:before{content:"";position:absolute;right:-22vw;top:-30vw;width:78vw;height:78vw;border-radius:50%;background:var(--sage);z-index:-1}
.hero .w{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:40px;align-items:center;min-height:calc(100vh - 20px);padding-top:40px;padding-bottom:60px}
.hero h1{margin:0;font:400 clamp(42px,5.2vw,68px)/1.06 var(--serif);letter-spacing:-.01em}
.hero p{max-width:38ch;margin:22px 0 0;color:var(--soft)}
.acts{margin-top:30px;display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.acts .tl{margin-left:8px;font-size:15px}
.portrait{margin:0;justify-self:center;width:min(100%,360px)}
.arch{width:100%;aspect-ratio:330/460;border-radius:180px 180px 18px 18px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(3,63,53,.55)}
.arch img{width:100%;height:100%;object-fit:cover;display:block}
.portrait figcaption{margin-top:14px;font-size:15px;color:var(--soft);text-align:center}
.portrait figcaption b{display:block;font:400 20px var(--serif);color:var(--ink)}
section{padding:120px 0}
.why .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:72px;align-items:center}
.why h2,.h2{margin:0;font:400 clamp(32px,3.6vw,46px)/1.12 var(--serif)}
.why p{color:var(--soft);max-width:42ch}
.ask{background:var(--white);border-radius:24px;padding:28px;box-shadow:0 24px 50px -36px rgba(3,63,53,.6)}
.ask .q{display:flex;align-items:center;gap:12px;padding:12px 18px;border-radius:99px;background:var(--sage2);font:400 20px var(--serif)}
.ask .q svg{width:24px;height:24px;color:var(--ink)}
.ask ul{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:10px}
.ask a{display:block;padding:16px 20px 16px 46px;border-radius:16px;border:1px solid var(--line);text-decoration:none;position:relative;transition:border-color .2s ease,background-color .2s ease}
.ask a:before{content:"";position:absolute;left:20px;top:23px;width:12px;height:12px;border-radius:50%;background:var(--dot,var(--soft))}
.ask a.lead{--dot:var(--lead)} .ask a.lead:hover{border-color:var(--lead);background:var(--lead-tint)}
.ask a.pp{--dot:var(--pp)} .ask a.pp:hover{border-color:var(--pp);background:var(--pp-tint)}
.ask a.jr{--dot:var(--sage)} .ask a.jr:before{box-shadow:inset 0 0 0 2px var(--soft)} .ask a.jr:hover{border-color:var(--soft);background:var(--sage2)}
.ask b{display:block;font-weight:500} .ask i{font-style:normal;font-size:15px;color:var(--soft)}
.phil{background:var(--sage2)} .phil .c{text-align:center} .phil .c p{max-width:52ch;margin:18px auto 0;color:var(--soft)}
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:56px}
.duo>div{border-radius:24px;padding:40px;display:flex;flex-direction:column;align-items:flex-start}
.duo h3{margin:0;font:400 32px/1.15 var(--serif)} .duo .t{margin:10px 0 0;font-weight:500} .duo p{color:var(--soft)} .duo .pill{margin-top:auto}
.duo .ld{background:var(--white);border-top:6px solid var(--lead)} .duo .ld .t{color:var(--lead)}
.duo>.pp{background:var(--pp-tint);border-top:6px solid var(--pp)} .duo>.pp .t{color:var(--pp-text)}
.duo .tag{font-size:14px;font-weight:500;margin:0 0 10px} .duo .ld .tag{color:var(--lead)} .duo>.pp .tag{color:var(--pp-text)}
.ways .grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:48px}
.ways .grid a{display:flex;flex-direction:column;min-height:270px;border-radius:22px;background:var(--white);border:1px solid var(--line);text-decoration:none;overflow:hidden;transition:transform .2s ease,box-shadow .2s ease}
.ways .grid a:hover{transform:translateY(-4px);box-shadow:0 24px 40px -30px rgba(3,63,53,.6)}
.ways .ill{display:block;aspect-ratio:16/9;max-width:100%} .ways .ill svg{display:block;width:100%;height:100%}
.ways .txt{display:flex;flex-direction:column;flex:1;padding:22px 24px 26px}
.ways b{font:400 27px/1.15 var(--serif)} .ways small{font-size:14px;color:var(--lead);font-weight:500;margin-top:4px} .ways p{margin:12px 0 0;color:var(--soft);font-size:16px}
.ways .go{margin-top:auto;padding-top:16px;font-size:15px;font-weight:500;color:var(--lead);text-decoration:underline;text-decoration-color:var(--gold);text-underline-offset:5px}
.ways .grid.lr{grid-template-columns:repeat(2,minmax(0,1fr))} .ways .grid.lr a{min-height:150px;padding:28px;background:var(--sage2);border-color:transparent}
.ways .lh{margin:56px 0 0;font:400 22px var(--serif)}
.fd .w{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:64px;align-items:center}
.fdq{aspect-ratio:4/5;border-radius:24px;background:var(--sage);display:flex;flex-direction:column;justify-content:flex-end;padding:36px;color:var(--ink);position:relative;overflow:hidden}
.fdq svg{position:absolute;right:-60px;top:-40px;width:340px;color:var(--ink);opacity:.9}
.fdq p{margin:0;font:400 34px/1.1 var(--serif)} .fdq span{font-size:15px;color:var(--soft)}
.fd .q{margin:0;font:400 30px/1.3 var(--serif)} .fd p{color:var(--soft)} .fd small{display:block;font-weight:500;color:var(--lead);margin-bottom:16px}
.jr .head{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap}
.jr .head p{margin:10px 0 0;color:var(--soft);max-width:48ch}
.jr .grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:40px}
.jr .grid a{padding:28px;border-radius:20px;background:var(--white);border:1px solid var(--line);border-top:5px solid var(--lead);text-decoration:none;min-height:230px;display:flex;flex-direction:column}
.jr .grid a.pp{border-top-color:var(--pp);background:var(--pp-tint)}
.jr small{font-size:13.5px;font-weight:500;color:var(--lead)} .jr a.pp small{color:var(--pp-text)}
.jr b{font:400 24px/1.2 var(--serif);margin-top:10px} .jr span{margin-top:auto;color:var(--soft);font-size:15px;padding-top:16px}
.cv .box{background:var(--lead);color:var(--white);border-radius:32px;padding:clamp(40px,6vw,80px);display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:40px;align-items:center;position:relative;overflow:hidden}
.cv .box:after{content:"";position:absolute;right:-120px;bottom:-160px;width:420px;height:420px;border-radius:50%;border:2px solid rgba(226,203,159,.4)}
.cv h2{margin:0;font:400 clamp(34px,4vw,52px)/1.1 var(--serif)} .cv p{color:#C9D6D0} .cv .acts2{display:flex;flex-wrap:wrap;gap:12px}
.cv .pill.lt{background:var(--white);color:var(--lead)} .cv .pill.lt:hover{background:var(--sage2)}
.cv :focus-visible{outline-color:var(--brass)}
footer{padding:40px 0 60px;font-size:14px;color:var(--soft)} footer .w{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}
@media (prefers-reduced-motion:reduce){ .ways .grid a,.pill,.ask a{transition:none} .ways .grid a:hover{transform:none} }
@media (max-width:1080px){ .ways .grid{grid-template-columns:repeat(2,minmax(0,1fr))} }
@media (max-width:980px){ .hero .w,.why .w,.fd .w,.cv .box{grid-template-columns:1fr} .jr .grid{grid-template-columns:1fr} nav a.l{display:none}
 .portrait{width:min(100%,300px)} }
@media (max-width:560px){ .duo,.ways .grid,.ways .grid.lr{grid-template-columns:1fr}
 nav .b{font-size:20px;gap:10px} nav .b svg{width:36px;height:36px} }
'''

CH = [('lead', 'I&rsquo;m looking for greater clarity in my leadership.', 'Explore Leadership &amp; Organisational Practice'),
      ('pp', 'I&rsquo;m navigating a parenting challenge or transition.', 'Explore ParentPoint'),
      ('jr', 'I&rsquo;m looking for fresh ideas and perspectives.', 'Explore The Journal')]
WAYS = [('compass', 'The Compass', 'Coaching', 'Individual coaching for greater clarity, perspective and direction.', 'Book a coaching conversation'),
        ('circle', 'The Circle', 'Peer learning', 'Facilitated learning experiences that bring people together to exchange insights and learn from one another.', 'Explore The Circle'),
        ('reset', 'RESET', 'Retreats &amp; experiences', 'Immersive experiences designed to create space for reflection, renewal and purposeful action.', 'Explore RESET'),
        ('viewpoint', 'The Viewpoint', 'Speaking', 'Thought-provoking presentations and conversations that challenge assumptions and inspire fresh perspectives.', 'Enquire about speaking')]
POSTS = [('pp', 'Parenting', 'Parenting as Public Infrastructure: Private Work, Public Stakes', 'Published in the Jamaica Observer'),
         ('pp', 'Parenting', 'Who Teaches Us How to Parent?', 'Why raising children also requires us to develop ourselves'),
         ('', 'Leadership', 'What Suffering Teaches That Success Cannot', 'Some lessons are learned in loss')]

body = f'''<div class="navwrap"><nav><a class="b" href="#">{RING}WAYPOINT</a><span class="sp"></span>
<a class="l" href="#">About</a><a class="l" href="#">Leadership</a><a class="l pp" href="#">ParentPoint</a><a class="l" href="#">The Journal</a><a class="l" href="#">Meet Dr. Ann</a><a class="pill sm" href="#">Contact</a></nav></div>
<header class="hero"><div class="w"><div>
<h1>Find direction.<br>Move forward.</h1><p>When leadership becomes crowded by demands, complexity and constant movement, WAYPOINT creates space to see clearly what matters and move forward deliberately.</p>
<div class="acts"><a class="pill" href="#">For leaders</a><a class="pill pp" href="#">For parents</a><a class="tl" href="#">Meet Dr. Ann</a></div></div>
<figure class="portrait"><div class="arch"><img src="{POR}" alt="Dr. Ann Marie Smith, smiling, wearing glasses, a deep green jacket and a patterned scarf."></div>
<figcaption><b>Dr. Ann Marie Smith</b>Founder and Principal</figcaption></figure>
</div></header>
<section class="why"><div class="w"><div><h2>Some moments call for more than another answer. They call for direction.</h2><p>Whether you&rsquo;re leading an organisation, navigating change, raising a family or reconsidering what comes next, there are moments when familiar approaches no longer seem sufficient.</p></div>
<div class="ask"><div class="q">{RING}What brings you here today?</div><ul>{''.join(f'<li><a class="{c}" href="#"><b>{a}</b><i>{b}</i></a></li>' for c, a, b in CH)}</ul></div></div></section>
<section class="phil"><div class="w"><div class="c"><h2 class="h2">One philosophy. Different journeys.</h2><p>Leadership and parenting are different journeys, but both call for reflection, sound judgement, adaptability and the courage to move forward.</p></div>
<div class="duo"><div class="ld"><p class="tag">WAYPOINT</p><h3>Leadership &amp; Organisational Practice</h3><p class="t">Lead with clarity. Navigate complexity. Create meaningful impact.</p><p>We work with leaders, teams and organisations to strengthen leadership, navigate change, build capability and translate insight into meaningful action.</p><a class="pill" href="#">Explore leadership</a></div>
<div class="pp"><p class="tag">A WAYPOINT practice</p><h3>ParentPoint</h3><p class="t">Helping parents find direction and move forward.</p><p>ParentPoint brings together coaching, practical learning, research and resources to help parents navigate the parenting journey with greater confidence, intention and connection.</p><a class="pill pp" href="#">Explore ParentPoint</a></div></div></div></section>
<section class="jr"><div class="w"><div class="head"><div><h2 class="h2">From The Journal</h2><p>Ideas, research and reflections to challenge familiar thinking and open new possibilities.</p></div><a class="pill o" href="#">Read all articles</a></div>
<div class="grid">{''.join(f'<a class="{c}" href="#"><small>{k}</small><b>{t}</b><span>{s}</span></a>' for c, k, t, s in POSTS)}</div></div></section>
<section class="ways" style="background:var(--white)"><div class="w"><h2 class="h2">How you can experience WAYPOINT</h2>
<div class="grid">{''.join(f'<a href="#"><span class="ill">{ILL[k]}</span><span class="txt"><b>{n}</b><small>{kind}</small><p>{d}</p><span class="go">{go}</span></span></a>' for k, n, kind, d, go in WAYS)}</div>
<p class="lh">Learn and explore</p><div class="grid lr" style="margin-top:18px"><a href="#"><b>The Field Guide</b><p>Courses, tools and practical learning resources. Coming soon.</p></a><a href="#"><b>The Journal</b><p>Articles, research and perspectives on leadership, organisations and parenting.</p></a></div></div></section>
<section class="fd"><div class="w"><div class="fdq"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M36.3 80.2A35 35 0 1 1 63.7 80.2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="50" cy="71" r="4" fill="var(--gold)"/></svg><p>Dr. Ann Marie Smith</p><span>Founder and Principal</span></div><div><small>Meet the Founder and Principal</small><p class="q">Ann Marie believes that some of our most consequential work begins when we create enough space to ask better questions.</p><p>A leadership development specialist, executive coach, facilitator and researcher, she has worked across Jamaica and the Caribbean, Sub-Saharan Africa and the Indo-Pacific. Her doctoral research on how Jamaican parents learn to parent now informs ParentPoint.</p><a class="pill o" href="#">Meet Dr. Ann</a></div></div></section>
<section class="cv"><div class="w"><div class="box"><div><h2>The next step doesn&rsquo;t have to be a big one.</h2><p>Whether you&rsquo;re exploring leadership development, seeking parenting support or considering a collaboration, we&rsquo;d welcome the opportunity to hear what you&rsquo;re working through.</p></div><div class="acts2"><a class="pill lt" href="#">Start a conversation</a><a class="pill pp" href="#">Talk about parenting support</a></div></div></div></section>
<footer><div class="w"><span>WAYPOINT. Find direction. Move forward.</span><span>ParentPoint is a WAYPOINT practice.</span></div></footer>'''

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>WAYPOINT Homepage Direction 3</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,400&display=swap">
<style>{css}</style></head><body>{body}</body></html>'''
open(V2 + 'dir-3-v2.html', 'w').write(html)
print('ok', len(html))
