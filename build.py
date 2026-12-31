"""Writes the three pages. Run: python3 build.py"""
import json
B='https://fitness-made-simplified.github.io/fitness-tools/'
COACH='https://fitness-made-simplified.github.io/Transform/'
def page(path,title,desc,og,body,ld,cur='',js=''):
    r='../../' if path else './'
    a=lambda k:' aria-current="page"' if cur==k else ''
    html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{B+path}">
<meta name="theme-color" content="#12343b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Fitness Made Simplified">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{B+path}">
<meta property="og:image" content="{B}assets/img/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{r}assets/img/logo-64.png">
<link rel="apple-touch-icon" href="{r}assets/img/logo-192.png">
<link rel="preload" href="{r}assets/fonts/anton-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{r}"><img src="{r}assets/img/logo-192.png" alt="" width="44" height="44"><span>Fitness Made<br>Simplified</span></a>
<nav aria-label="Main"><a href="{r}tools/waist-to-height/"{a('tool')}>Checker</a><a href="{r}videos/skinny-fat/"{a('film')}>Film</a><a href="{COACH}">Coaching</a></nav>
</div></header>
<main id="main">
{body.replace('@/',r)}
</main>
<footer class="foot"><div class="wrap">
<a href="{COACH}">Coaching with Sushant</a><a href="https://www.instagram.com/fitnessmadesimplified/">Instagram</a><a href="https://www.facebook.com/share/1GWK3fsjpJ/">Facebook</a><a href="https://rumble.com/c/c-8002382">Rumble</a><a href="https://www.dailymotion.com/Fitnessmadesimplified">Dailymotion</a>
<p>This site is general education, not medical advice. If something worries you, or you have a health condition, speak to a doctor before you change your training or food.</p>
</div></footer>
{f'<script src="{r}assets/js/{js}"></script>' if js else ''}
</body>
</html>
'''
    open((path or '')+'index.html','w').write(html)

ORG={"@type":"Person","name":"Sushant","jobTitle":"Physiotherapist and online fitness coach","url":COACH}
home='''<div class="dark hero"><div class="wrap">
<h1>Jack asks. Mr.&nbsp;Simplified answers.</h1>
<p>Free fitness checks and short cartoon films for busy people. No sign-up, no jargon.</p>
<div class="strip">
<div class="panel scene jack"><img src="@/assets/img/jack-shrug.webp" width="549" height="760" alt="Jack in a red T-shirt, shrugging with a gym bag on his shoulder"><div class="bubble">My weight is normal. So why does my belly stick out?</div></div>
<div class="panel scene coach"><img src="@/assets/img/coach-explain.webp" width="415" height="760" alt="Mr. Simplified, the coach, explaining with a marker in his hand"><div class="bubble">Forget the scale for a minute, Jack. Grab a tape measure.</div></div>
</div>
<div class="btns" style="margin-top:22px"><a class="btn" href="@/tools/waist-to-height/">Check my waist</a><a class="btn alt" href="@/videos/skinny-fat/">Watch the film</a></div>
</div></div>
<section><div class="wrap"><h2>Two places to start</h2>
<div class="duo">
<article class="panel card"><div class="art tape"><svg viewBox="0 0 400 260" aria-hidden="true"><ellipse cx="200" cy="122" rx="126" ry="88" fill="#a81c26" stroke="#0b1d21" stroke-width="5"/><path d="M152 203A126 88 0 1 1 248 203" fill="none" stroke="#0b1d21" stroke-width="20" stroke-linecap="round"/><path d="M152 203A126 88 0 1 1 248 203" fill="none" stroke="#ffc43d" stroke-width="12" stroke-linecap="round"/><image href="@/assets/img/tenant-sofa.webp" x="142" y="144" width="116" height="105"/></svg></div>
<div class="txt"><h3>Waist-to-height checker</h3><p>Two numbers, 30 seconds. See if a string half your height would meet around your waist, or leave a gap.</p><a class="btn" href="@/tools/waist-to-height/">Open the checker</a></div></article>
<article class="panel card"><div class="art film"><img src="@/assets/img/skinny-fat-film.webp" width="672" height="378" alt="Film cover: Jack and Mr. Simplified beside a large envelope, with the words 1 secret number"></div>
<div class="txt"><h3>Film: how to fix skinny fat</h3><p>Jack tries a 7-day juice detox. The scale drops, the belly stays. Then his coach hands him a closed envelope. 5 minutes.</p><a class="btn" href="@/videos/skinny-fat/">Watch the film</a></div></article>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><h2>Meet the cast</h2>
<div class="cast">
<div class="panel"><div class="pic y"><img src="@/assets/img/jack-flex.webp" loading="lazy" alt="Jack flexing and staring at his own arm in shock" style="height:300px;left:50%;margin-left:-52px;top:12px"></div><div class="say"><h3>Jack</h3><p>Works long hours, trains when he can, and asks the questions most of us are too shy to ask.</p></div></div>
<div class="panel"><div class="pic t"><img src="@/assets/img/coach-wait.webp" loading="lazy" alt="Mr. Simplified holding up a palm to say wait" style="height:330px;left:50%;margin-left:-80px;top:12px"></div><div class="say"><h3>Mr. Simplified</h3><p>The coach. Explains one thing at a time, and never sells a detox.</p></div></div>
<div class="panel"><div class="pic r"><img src="@/assets/img/tenant-run.webp" loading="lazy" alt="The Tenant, a yellow blob, running away with a suitcase" style="width:112px;left:50%;margin-left:-56px;top:30px" class="ten"></div><div class="say"><h3>The Tenant</h3><p>Belly fat with a sofa and no plans to leave. The jokes are about him, never about Jack.</p></div></div>
</div></div></section>
<section class="bio"><div class="wrap"><div><h2>Who is behind it</h2><p style="margin-top:14px">I am Sushant, a physiotherapist and coach. I have been coaching since 2008, and I now train clients online. I make these checks and films to answer the questions I hear most.</p><a class="btn" href="'''+COACH+'''">See online coaching</a></div>
<ul><li>Bachelor of Physiotherapy (BPT)</li><li>ACE Certified Personal Trainer</li><li>ACE Nutrition Specialist</li><li>Fitness manager and trainer, 2008 to 2020</li></ul></div></section>'''
page('','Free Fitness Tools and Cartoon Films | Fitness Made Simplified','Free waist-to-height ratio checker and short cartoon fitness films with Jack and Mr. Simplified. Made by a physiotherapist and coach. No sign-up.','og-home.jpg',home,{"@context":"https://schema.org","@type":"WebSite","name":"Fitness Made Simplified: free tools","url":B,"publisher":ORG})

tool='''<div class="dark page-head"><div class="wrap"><h1>Waist-to-height ratio checker</h1><p>Keep your waist under half your height. That is the whole rule. Add two numbers to see where you are.</p></div></div>
<section><div class="wrap">
<div class="tool">
<form class="panel form" id="f" novalidate>
<fieldset><legend>Units</legend><div class="seg"><label><input type="radio" name="unit" value="cm" checked>Metric (cm)</label><label><input type="radio" name="unit" value="in">Feet, inches</label></div></fieldset>
<fieldset><legend>Your height</legend>
<div class="num" id="hcm"><input id="h" inputmode="decimal" autocomplete="off" aria-label="Height in centimetres" placeholder="175"><span>cm</span></div>
<div class="row" id="hft" hidden><div class="num"><input id="ft" inputmode="numeric" autocomplete="off" aria-label="Height, feet" placeholder="5"><span>ft</span></div><div class="num"><input id="inch" inputmode="decimal" autocomplete="off" aria-label="Height, inches" placeholder="9"><span>in</span></div></div></fieldset>
<fieldset><label class="lab" for="w">Your waist, just above the belly button</label><div class="num"><input id="w" inputmode="decimal" autocomplete="off"><span id="wu">cm</span></div></fieldset>
<p class="err" id="err" role="alert"></p>
<button class="btn">Wrap the string</button>
<p class="priv">Your numbers stay on this device. Nothing is sent or saved.</p>
</form>
<div class="panel result" id="result" aria-live="polite">
<div class="stage idle" id="idle"><div class="bubble">Breathe out first, Jack. The string knows.</div><img src="@/assets/img/jack-belly.webp" alt="Jack sitting down, looking at his belly in surprise"></div>
<div class="stage" id="live" hidden>
<svg viewBox="0 0 320 290" role="img" aria-label="Your waist seen from above, with a string half your height wrapped around it">
<ellipse cx="160" cy="124" rx="122" ry="90" fill="#a81c26"/><ellipse cx="160" cy="118" rx="62" ry="40" fill="#8a1720"/>
<path class="string" pathLength="100" d="M160 214A122 90 0 1 1 160.1 214" fill="none" stroke="#0b1d21" stroke-width="19" style="stroke-dasharray:0 200"/>
<path class="string" pathLength="100" d="M160 214A122 90 0 1 1 160.1 214" fill="none" stroke="#ffc43d" stroke-width="12" style="stroke-dasharray:0 200"/>
<path id="tails" fill="none" stroke="#0b1d21" stroke-width="15" stroke-linecap="round"/><path id="tails2" fill="none" stroke="#ffc43d" stroke-width="9" stroke-linecap="round"/>
<image id="sofa" href="@/assets/img/tenant-sofa.webp"/>
<circle id="ka" r="10" fill="#ffc43d" stroke="#0b1d21" stroke-width="4"/><circle id="kb" r="10" fill="#ffc43d" stroke="#0b1d21" stroke-width="4"/>
<text x="160" y="124" text-anchor="middle" fill="#fff" font-family="Poppins,sans-serif" font-weight="700" font-size="14">your waist</text>
</svg><img class="runner" id="runner" hidden src="@/assets/img/tenant-run.webp" alt="The Tenant running away with his suitcase"></div>
<div class="read" id="read" hidden><h2 id="title"></h2><p id="body"></p>
<div class="scale"><div class="bar"><i></i><i></i><i></i><i></i><span class="pin" id="pin"></span></div><div class="ticks"><span><b>Under 0.40</b>no label</span><span><b>0.40 to 0.49</b>healthy</span><span><b>0.50 to 0.59</b>increased</span><span><b>0.60 and up</b>high</span></div></div>
<div class="facts"><div><b id="half"></b>half your height</div><div><b id="diff"></b><span id="diffl"></span></div></div>
<div class="btns"><a class="btn" href="@/videos/skinny-fat/" target="_top">See what helps</a><button class="btn alt" id="share" type="button">Share the checker</button></div></div>
</div></div></div></section>
<section class="extra" style="padding-top:0"><div class="wrap"><h2>How to measure your waist</h2>
<ol class="steps"><li>Find the bottom of your ribs and the top of your hips.</li><li>Put the tape halfway between them, just above your belly button.</li><li>Breathe out normally. No holding, no pulling in.</li><li>Keep the tape snug, not tight, and read the number.</li></ol>
<h3 style="margin:34px 0 8px">No tape measure?</h3><p>Cut a string to your height and fold it in half. Breathe out and wrap it around your waist. If the ends meet, your waist is under or about half your height. If there is a gap, it is over.</p>
</div></section>
<section class="extra" style="padding-top:0"><div class="wrap"><div class="note"><h3 style="margin-bottom:8px">When not to use this</h3><p>This guide is for adults with a BMI under 35. It does not work in pregnancy or for young children. A hard, painful or fast-growing belly needs a doctor, not a tape measure.</p></div>
<p class="small" style="margin-top:22px">Ranges and measuring method: <a href="https://www.nice.org.uk/guidance/NG246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity">NICE guideline NG246</a> and the <a href="https://www.bhf.org.uk/informationsupport/heart-matters-magazine/medical/measuring-your-waist">British Heart Foundation</a>.</p></div></section>'''
page('tools/waist-to-height/','Waist-to-Height Ratio Calculator (cm and inches) | Free Check','Is your waist under half your height? Free waist-to-height ratio calculator in cm or feet and inches, with NICE ranges and how to measure. No sign-up.','og-checker.jpg',tool,{"@context":"https://schema.org","@type":"WebApplication","name":"Waist-to-height ratio checker","url":B+"tools/waist-to-height/","applicationCategory":"HealthApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"author":ORG},'tool','waist.js')

CH=[(0,'The photo: 40 seconds without breathing'),(14,'What is skinny fat?'),(29,'The juice detox mistake'),(63,'The string test you can do at home'),(89,'There is a gap. Is it just me?'),(113,'Why belly fat stays, a look inside'),(141,'Skinny fat workout at home: 5 moves'),(163,'How much protein do you need?'),(187,'Eat more or eat less?'),(208,'Sleep, cardio and crunches'),(249,'How long until you see change?'),(271,'The number in the envelope'),(295,'Your turn: did your string meet?')]
P='https://geo.dailymotion.com/player.html?video=xc91ro6'
chap=''.join(f'<li><a href="https://www.dailymotion.com/video/xc91ro6?start={s}" data-t="{s}"><b>{s//60}:{s%60:02d}</b><span>{t}</span></a></li>' for s,t in CH)
film=f'''<div class="dark page-head"><div class="wrap"><h1>How to fix skinny fat</h1><p>Thin arms, thin legs, and a belly that will not leave. Jack has it. Here is what his coach did about it, in 5 minutes.</p></div></div>
<section><div class="wrap"><div class="film-grid">
<div><div class="panel player"><iframe id="v" src="{P}" title="How to Fix Skinny Fat: The Secret Number Jack Was Not Allowed to See" allow="autoplay; fullscreen; picture-in-picture; web-share" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
<p class="under">Player not loading? <a href="https://www.dailymotion.com/video/xc91ro6">Watch on Dailymotion</a>.</p></div>
<div class="panel"><h2 style="font-size:1.4rem;padding:14px;border-bottom:var(--line)">Jump to a scene</h2><ol class="chap">{chap}</ol></div>
</div></div></section>
<div class="dark"><section><div class="wrap test"><div class="pic"><img src="@/assets/img/tenant-sofa.webp" loading="lazy" width="760" height="689" style="width:auto" alt="The Tenant, a smug yellow blob, relaxing on a blue sofa"></div>
<div><h2>Do you have a tenant?</h2><p style="margin-top:12px">You can be a normal weight and still carry too much around the middle. In one study of British adults, about 1 in 3 men and 1 in 7 women with a BMI of 25 or less did.</p><a class="btn" href="@/tools/waist-to-height/">Check my waist</a></div></div></section></div>
<section><div class="wrap"><h2>The plan, short version</h2>
<div class="fix">
<div class="panel"><div class="art y"><img src="@/assets/img/jack-squat.webp" loading="lazy" style="height:300px;top:12px" alt="Jack squatting with a dumbbell held at his chest"></div><div class="txt"><h3>Lift 3 days a week</h3><p>Skinny fat is mostly missing muscle. Strength training at home gives your body a reason to build it.</p></div></div>
<div class="panel"><div class="art t"><img src="@/assets/img/jack-eat.webp" loading="lazy" style="height:270px;top:12px" alt="Jack happily eating chicken, rice and greens"></div><div class="txt"><h3>Eat enough protein</h3><p>Aim for about 1.6 g per kg of body weight a day. At 70 kg (154 lb), that is about 112 g.</p></div></div>
<div class="panel"><div class="art r"><img src="@/assets/img/coach-wait.webp" loading="lazy" style="height:400px;top:12px" alt="Mr. Simplified holding up his palm"></div><div class="txt"><h3>Skip the crash diet</h3><p>Eat very little without training and some of what you lose is muscle. You get smaller, with the same shape.</p></div></div>
<div class="panel"><div class="art y"><img src="@/assets/img/jack-sleep.webp" loading="lazy" style="height:236px;top:0" alt="Jack asleep, hugging a dumbbell"></div><div class="txt"><h3>Protect your sleep</h3><p>Training is the order. Sleep is when it gets delivered. Give it the same place in your diary.</p></div></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="note"><h3 style="margin-bottom:8px">Check with a doctor first</h3><p>Do this if you are underweight, pregnant or have kidney disease, or your belly is hard, painful or growing fast.</p></div>
<h3 style="margin:32px 0 10px">Sources</h3><ul class="small"><li><a href="https://nice.org.uk/news/articles/keep-the-size-of-your-waist-to-less-than-half-of-your-height-nice--recommends">NICE: keep your waist under half your height</a></li><li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC6444829">Waist-to-height ratio in British adults aged 19 to 64</a></li><li><a href="https://link.springer.com/article/10.1007/s00421-026-06209-6">Protein intake for muscle, European Journal of Applied Physiology</a></li><li><a href="https://health.clevelandclinic.org/body-recomposition">Cleveland Clinic: building muscle while losing fat</a></li></ul></div></section>
<script>document.querySelectorAll('.chap a').forEach(function(a,i,all){{a.addEventListener('click',function(e){{e.preventDefault();all.forEach(function(x){{x.removeAttribute('aria-current')}});a.setAttribute('aria-current','true');var v=document.getElementById('v');v.src='{P}&startTime='+a.dataset.t;v.scrollIntoView({{block:'center'}})}})}})</script>'''
page('videos/skinny-fat/','How to Fix Skinny Fat: 5-Minute Cartoon Film and Simple Plan','Skinny arms and legs but a big belly? Watch Jack fix skinny fat with a string test, home strength training, protein and sleep. Free 5-minute film.','og-film.jpg',film,{"@context":"https://schema.org","@type":"VideoObject","name":"How to Fix Skinny Fat: The Secret Number Jack Was Not Allowed to See","description":"A cartoon fitness film about skinny fat: a string test, strength training at home, protein, sleep and why a juice detox does not work.","thumbnailUrl":[B+"assets/img/og-film.jpg"],"uploadDate":"2026-12-28T09:30:41Z","duration":"PT5M6S","embedUrl":P,"author":ORG},'film')

open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{B+p}</loc><lastmod>2026-12-31</lastmod></url>\n' for p in('','tools/waist-to-height/','videos/skinny-fat/'))+'</urlset>\n')
