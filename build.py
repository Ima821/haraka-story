# Writes index.html: The Haraka Story, one black and white story that runs left to right. The copy and running order are Ima's: never reword or add claims.
# One idea per screen. Photos run the full height of the screen. Handwriting only for the team's own quotes. Earlier rounds: v1, v2, round3, round4.
from PIL import Image
def I(n,alt='',c='',x=''):
    w,h=Image.open(f'assets/img/{n}.webp').size
    return f'<img src="assets/img/{n}.webp" width="{w}" height="{h}" alt="{alt}" class="{c}" loading="lazy" decoding="async" draggable="false" {x}>'
V=lambda f:f'<video src="assets/video/{f}.mp4" muted loop playsinline preload="metadata" aria-hidden="true"></video>'
fr=lambda n,alt='',c='':f'<div class="fr {c}">{I(n,alt,"","data-in")}</div>'
P=[]
def b(id,c,body,ch=None,tone=None):
    a=f' data-ch="{ch[0]}" data-bg="{ch[1]}" data-fg="{ch[2]}" data-ac="{ch[3]}"' if ch else ''
    if tone:a+=f' data-bg="{tone[0]}" data-fg="{tone[1]}" data-ac="{tone[2]}"'
    P.append(f'<section id="{id}" class="b {c}{" first" if ch and id!="top" else ""}"{a}>{body}</section>')
INK,PAPER,OR='#0c0a09','#f6f5f2','#ed660c'
# the story is black and white; Bondy is the one part in colour, in its own campaign colours
BONDY,BONDY_DEEP=('#d9b8ff','#3d1580','#3d1580'),('#260b55','#f6f5f2','#fe82e0')
DARK,LIGHT=(INK,PAPER,OR),(PAPER,INK,'#ed660c')
CAP='''<div class="cap"><p>A story of belief, intention, and execution.<br>A celebration of great work, &amp; even greater people.</p><p>A tribute<br>2024–2026</p><p>Financial inclusion,<br>emerging markets</p></div>'''
TEAM=[('will','Will','Co-founder &amp; CEO','A leader who turned a belief into a company. He didn’t just build Haraka — he articulated its soul.','Making finance accessible from Wall Street to every street'),
('jessica','Jessica','Co-founder &amp; COO','Haraka’s backbone and real life superwoman. From operations, to product, to customer success…she made it work excellently.','Yep, we can do it guys. Everything is achievable.'),
('dawson','Dawson','Co-founder &amp; CTO','A systems-driven builder. Dawson owned the technical infrastructure and made it seamless for the team and end users.','My purpose is to program and lead socially impactful teams.'),
('ima','Ima','Founding designer','Haraka’s resident designer. A product-designer who came in and owned everything design — product, brand, social media marketing, website development. A one-woman powerhouse.','Everything is <span class="nb">figureout-able.</span>'),
('michael','Michael','Fullstack engineer','A full-stack engineer versed in lean start up processes. Keen on details and <span class="nb">solution-driven.</span>','Ever positive, collaborative and inquisitive'),
('edwin','Edwin','Finance lead','An excellence driven finance lead. A force in the finance books.','No delayed payments thanks to Edwin!')]
PROJ=[('grameen','Grameen','In Ghana, we partnered with Grameen Foundation to pilot reputation-based lending for women-led village savings groups — using social reputation and local stablecoin rails to move money where banks won’t go.'),
('gates','Gates Foundation','In Kenya, we’re working with the Gates Foundation to build credit scoring that doesn’t require traditional collateral — using peer vouching, past transactions, and alternative data to unlock microloans for last-mile entrepreneurs who’ve always been creditworthy but never had a way to prove it.')]
hk=['market','phones','waterfall','boat','sofa','booklets']
Q=[('I’m not into complicated finance apps. Bondy is simple and I like it. I log in, see my money working for me, that’s it. Everything just makes sense.','Wambiri O.','Nairobi, Kenya','Entrepreneur','kenya','Kenya','10K+ Users'),
('I love Bondy! I’m not doing anything extra, but the amount keeps increasing a little every day. It just feels better than seeing the same number all the time.','Kofi D.','Ghana','Entrepreneur','ghana','Ghana','Pilot Completed'),
('I used to keep checking the dollar rate all the time. It was stressful honestly. Now I don’t really think about it. Bondy just tells me when to swap. Way easier.','Victor','Lagos, Pilot','Freelancer','nigeria','Nigeria','Launched MVP')]
M=[x[:3] for x in [('57%','of Africans don’t have a bank account',57,'x'),('1 in 5','81% account ownership — 1 in 5 still excluded (Ghana)',20,'x up'),('90%','account ownership — but mobile, informal barriers remain (Kenya)',90,''),('37%','of Nigerian adults are unbanked (~49 million people)',37,'x up')]]
# the campaign grid runs edge to edge under the timeline; the Bondy film plays inside it
WALL=f'''<div class="wall"><div class="t t1"><p>EARN.<br>CONVERT.<br>SPEND.{I('barcode')}</p></div>
<div class="t t2">{I('arrows')}<p>OPEN A USD<br>ACCOUNT FROM<br>ANYWHERE</p>{I('apps','Bondy app: balance and deposit screens')}</div>
<div class="t t3">{V('bondy').replace('<video','<video poster="assets/img/bondy-poster.jpg"')}</div>
<div class="t t4">{I('globes')}{I('woman','Woman in round sunglasses, from the Bondy campaign')}</div>
<div class="t t5">{I('globe')}<p>JOIN OVER<br>10,000 USERS<br>GLOBALLY</p><svg viewBox="0 0 200 28" aria-hidden="true"><path d="M18 14H182" stroke="#fff" stroke-width="2"/><path d="M18 0q2 12 14 14q-12 2-14 14q-2-12-14-14q12-2 14-14zM182 0q2 12 14 14q-12 2-14 14q-2-12-14-14q12-2 14-14z" fill="#fff"/></svg></div>
<div class="t t6">{I('earn','Bondy app: Earn 10% on your USD')}</div>
<div class="t t7">{I('hands','Bondy app held in two hands: Make smarter FX swaps')}</div></div>'''

A=[('sofa','The Haraka team in matching shirts on a sofa'),('market','Two teammates in Haraka shirts talking with someone at a market stall'),('phones','Three men looking at phones together'),('boat','Jessica and Ima on a boat in life jackets'),('booklets','A group in a living room holding up booklets'),('dinner','The team at dinner'),('wheel','Spinning the Haraka prize wheel'),('waterfall','The team in front of a waterfall')]
def man(m):
    n,nm,role,line,quote=m
    return f'<article class="man">{fr("x-"+n,nm)}<div><h3>{nm}</h3><p class="role">{role}</p><p class="line">{line}</p><p class="hand">“{quote}”</p></div></article>'
tint=lambda *a:' '.join(f'<span data-c="{c}">{t}</span>' for c,t in a)
PINK,LIME,LILAC='#fe82e0','#c8f26a','#d9b8ff'

b('top','hero',f'<div class="crew" data-crew>{"".join(fr("x-"+x[0],x[1]).replace(chr(32)+"loading="+chr(34)+"lazy"+chr(34),"") for x in TEAM)}</div><h1 class="fit" data-max="330">The Haraka Story</h1>{CAP}',('01 Belief',)+DARK)
# the belief is the light from the intro: it is the full stop
b('belief','mid','<h2 class="xl big">Every great<br>story begins<br>with a <em class="nb">belief<span class="dot">.</span></em></h2>')
b('everyone','flush','<div class="scr"><p class="lead">Ours was simple.</p><h2 class="xl">Financial inclusion<br>should belong to<br><em>everyone</em></h2></div><div class="faces">'+''.join(fr(f'x-f{i}','','w' if i in (1,5) else '') for i in (3,1,6,4,7,2,8,5))+'</div>')
b('but','mid','<h2 class="fit" data-max="330">But it didn’t<span class="stop">.</span></h2>')
b('gap','row','<div class="bil"><p class="huge">1.3</p><div><p class="xl">Billion</p><p class="lead">Adults live outside the<br>formal financial system.<br>(World Bank Findex 2025)</p></div></div><dl class="bars">'+''.join(f'<div class="{c}" style="--v:{v}"><i data-grow></i><div><dt>{n}</dt><dd>{t}</dd></div></div>' for (n,t,v),c in zip(M,('x','x up','','x up')))+'</dl>')
b('access','flush',f'{fr("x-door","Hands and an eye in the narrow gap between two heavy doors","door")}<h2 class="xl">The technology<br>existed. <em>The<br>access didn’t.</em></h2>')

b('birth','title','<h2><span class="over">The birth of</span><span class="fit hk" data-max="900" data-m="22" role="img" aria-label="Haraka">'+''.join(f'<span aria-hidden="true" data-k="{i}" style="background-image:url(assets/img/{hk[i]}.webp)">{c}</span>' for i,c in enumerate('HARAKA'))+'</span></h2>',('02 Haraka',)+LIGHT)
b('pioneers','flush team',f'<h2 class="xl by">Pioneered by</h2>{man(TEAM[0])}<p class="xl and">&amp;</p>{man(TEAM[1])}')
b('mission','mid',f'<h2 class="xl long" data-fill>{tint((INK,"Haraka set out to make ¦ financial systems feel |"),("#ed660c","less exclusive, | less complex, | and more human."))}</h2>')

# "Our solution" stands alone in black and white; a little further on, the page turns Bondy's colour and the name rises
b('bondy','pin','<div class="stick"><h2><span class="ours">Our solution</span> <span class="name" role="img" aria-label="Bondy">'+''.join(f'<span aria-hidden="true" style="--i:{i}">{c}</span>' for i,c in enumerate('Bondy'))+'</span></h2></div>',('03 Bondy',)+BONDY)
b('web3','mid',f'<h2 class="xl say" data-fill>{tint((LILAC,"Bondy was our main project"),(PINK,"for achieving financial inclusion"),(LIME,"in emerging markets."))}</h2>',tone=BONDY_DEEP)
b('web2','mid',f'<p class="xl say" data-fill>{tint((PINK,"Built on a web3 infrastructure,"),(LIME,"designed like a web2 experience."))}</p>')
b('campaign','row',WALL)
# one country per screen, on a globe that turns from one to the next
PL='<span class="pl">+</span>'
two=lambda m:'<br>'.join('<span class="fl">'+w.replace('+',PL)+'</span>' for w in m.split(' '))
P.append('<section id="impact" class="b pin" data-bg="#0c0a09" data-fg="#f6f5f2" data-ac="#ed660c"><div class="stick"><canvas id="globe" aria-hidden="true"></canvas><h2 class="xl gt">The impact<br>&amp; scale</h2>'+''.join(f'<article class="ctry {fl}"><div class="flag">{I(fl)}<span>{co}</span></div><h3>{two(m)}</h3><figure><blockquote>{t}</blockquote><figcaption>{n}, {pl}. {j}</figcaption></figure></article>' for t,n,pl,j,fl,co,m in Q)+'</div></section>')
b('projects','row','<h2 class="xl">Other<br>projects</h2>'+''.join(f'<article class="place">{I(g,"","logo")}<p class="role">In partnership with</p><h3>{n}</h3><p class="line">{x}</p></article>' for g,n,x in PROJ))

b('drivers','flush team','<h2 class="xl">Meet the<br>Drivers</h2>'+''.join(map(man,TEAM[2:])),('04 Drivers',)+LIGHT)
b('ogs','col','<div class="two"><h2 class="lg">Celebrating everyone</h2><p class="lead">To the OGs who were a core part<br>of this story at some point.</p></div><div class="og">'+''.join(fr(f'p-og{k}') for k in (4,2,1,5,3))+'</div>')

# the lights gather into the ring, the ring turns, then its lights become Thank YOU! (Ima's choice; the other versions are in round7)
b('moments-title','mid','<h2 class="xl big">The work<br>&amp; The moments</h2>',('05 Moments',)+DARK)
P.append('<section id="moments" class="b pin"><div class="stick"><canvas id="lights" aria-hidden="true"></canvas><div class="ring">'+''.join(f'<div class="ph">{I("m-"+n,al)}</div>' for n,al in A)+'</div><div class="thx"><div><p class="lead">To our partners, advisers, investors <br>&amp; everyone who supported us on this journey</p><h2 class="fit" data-max="520" data-m="44">Thank YOU!</h2></div></div></div>'+f'<i id="thanks" data-ch="06 The end" data-bg="{PAPER}" data-fg="{INK}" data-ac="#ed660c"></i></section>')
# the lights go down, the last call closes to one light, and that light becomes the last page
P.append(f'<section id="end" class="b pin first" data-bg="{INK}" data-fg="{PAPER}" data-ac="{OR}"><div class="stick"><h2 class="xl big">'+' '.join(f'<span>{w}</span>' for w in 'Our story ends here.'.split()).replace('story</span> ','story</span><br>')+f'</h2><div class="call">{"".join(I("call-"+n.lower(),n+" on the last team call, making a finger heart","c-"+n.lower()) for n in ("Michael","Jessica","Dawson","Ima","Will"))}</div><i class="bloom"></i><i class="sun"></i><div class="fin"><h2 class="xl big"><span>The belief</span><br><span><em>lives on</em></span></h2><p class="lead">“Financial inclusion should belong to everyone”</p><p class="credit">WRITTEN, DESIGNED &amp; DEVELOPED BY IMA&nbsp;🫶🏽</p></div></div></section>')
WAVE='<svg viewBox="0 0 480 24" preserveAspectRatio="none" aria-hidden="true"><path d="M0 12'+''.join(' q15 -11 30 0 t30 0' for _ in range(8))+'"/></svg>'
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The Haraka Story, 2024–2026</title><meta name="description" content="A story of belief, intention, and execution. A celebration of great work, &amp; even greater people."><meta name="theme-color" content="{INK}">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="assets/img/touch-icon.png"><link rel="preload" href="assets/fonts/cabinet.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="style.css"><script>document.documentElement.classList.add('js')</script></head><body class="v3">
<div id="intro" role="dialog" aria-label="The Haraka Story"><canvas aria-hidden="true"></canvas><p class="verse"><span>A story of <em>belief,</em></span><br><span>intention,</span> <span>and execution.</span></p><p class="yrs" aria-hidden="true"><span>2024</span><span>2026</span></p><div class="go"><button id="loud" type="button"><span>Play with sound</span><i>{WAVE}</i></button><button id="quiet" type="button"><span>Play without</span><i></i></button></div></div>
<nav id="line" aria-label="Chapters"><canvas aria-hidden="true"></canvas><div class="chs"></div><i class="head" aria-hidden="true"></i></nav>
<main id="reel"><div id="strip">{chr(10).join(P)}</div></main>
<div id="dock"><button id="back" type="button" aria-label="Back to the beginning" title="Back to the beginning"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 17V3.500M4 9.500l6-6 6 6"/></svg></button><button id="sound" type="button" aria-pressed="false" aria-label="Sound off" title="Sound off">{WAVE}</button></div><script src="main.js"></script></body></html>'''

for f in ('index','people'): open(f+'.html','w').write(page)
