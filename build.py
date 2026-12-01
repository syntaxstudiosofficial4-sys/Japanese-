import base64, math, random, sys, pathlib
B = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); IMGD = sys.argv[3]; ED = sys.argv[4]; OTHER = sys.argv[5]
random.seed(7)

def seig():
    s = ''
    for r, op in ((28, 1), (21, 1), (14, 1), (7, 1)):
        s += f'<circle r="{r}" fill="{"#ECE4D6" if r==28 else "none"}" stroke="#B82E35" stroke-opacity=".55" stroke-width="1.4"/>'
    return s

def blossom():
    s = ''.join(f'<ellipse cx="0" cy="-8" rx="5.6" ry="8.6" transform="rotate({a})" fill="#EDD3CB" stroke="#D8B6AC" stroke-width=".8"/>' for a in range(0, 360, 72))
    return s + '<circle r="2.6" fill="#B82E35"/>'

def blooms():
    pts = [(1140,150,1),(1188,140,.8),(1236,158,1.1),(1298,150,.9),(1338,244,1.1),(1372,214,.8),(1212,94,.9),(1258,112,.7),(1420,134,1),(1470,112,.85),(1522,92,1.05),(1384,170,.75),(1560,196,.9),(1548,140,.7),(1160,170,.6)]
    s = ''.join(f'<use href="#bl" transform="translate({x} {y}) scale({k}) rotate({random.randint(0,70)})"/>' for x,y,k in pts)
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#C9737A"/>' for x,y in [(1120,140),(1270,176),(1404,196),(1500,130),(1330,262)])
    return s

def pagoda(cx, base, w0=124, n=5, gap=34):
    s = f'<rect x="{cx-76}" y="{base}" width="152" height="8"/>'
    eave0 = base - 20
    s += f'<rect x="{cx-w0*.3}" y="{eave0+3}" width="{w0*.6}" height="{base-eave0-3}"/>'
    for i in range(n):
        w = w0 - i*16; y = eave0 - i*gap
        s += (f'<path d="M{cx-w/2-14} {y} Q{cx-w/2} {y-5} {cx-w*.3} {y-14} L{cx+w*.3} {y-14} '
              f'Q{cx+w/2} {y-5} {cx+w/2+14} {y} L{cx+w/2} {y+3} L{cx-w/2} {y+3}Z"/>')
        if i < n-1:
            wn = w0 - (i+1)*16
            s += f'<rect x="{cx-wn*.26}" y="{y-gap+3}" width="{wn*.52}" height="{gap-17}"/>'
    top = eave0 - (n-1)*gap - 14
    s += f'<rect x="{cx-1.8}" y="{top-62}" width="3.6" height="62"/>'
    s += ''.join(f'<rect x="{cx-6}" y="{top-14-k*9}" width="12" height="2.4"/>' for k in range(5))
    return s

def city():
    s = '<g>'
    x = 0
    while x < 1600:
        w = random.randint(40, 110); h = random.randint(90, 330)
        s += f'<rect x="{x}" y="{400-h}" width="{w}" height="{h}" fill="#2A2926"/>'
        for wy in range(400-h+14, 392, 16):
            for wx in range(x+8, x+w-10, 13):
                r = random.random()
                if r < .12: s += f'<rect x="{wx}" y="{wy}" width="5" height="7" fill="#EDE6DA" opacity=".55"/>'
                elif r < .145: s += f'<rect x="{wx}" y="{wy}" width="5" height="7" fill="#D0444A"/>'
        x += w + random.randint(4, 18)
    # broadcast tower
    s += '<path d="M1180 400 L1222 120 L1264 400 M1196 300 H1248 M1206 220 H1238 M1222 120 V60" stroke="#D0444A" stroke-width="3" fill="none" opacity=".8"/>'
    s += '<path d="M0 399 H1600" stroke="#D0444A" stroke-width="1.5"/></g>'
    return s

def land():
    s = ('<defs><linearGradient id="lsky" x1="0" y1="0" x2="0" y2="1"><stop offset=".4" class="sky1"/><stop offset="1" class="sky2"/></linearGradient>'
         '<pattern id="seig2" width="60" height="30" patternUnits="userSpaceOnUse"><use href="#sc" x="0" y="0"/><use href="#sc" x="60" y="0"/><use href="#sc" x="30" y="15"/><use href="#sc" x="0" y="30"/><use href="#sc" x="60" y="30"/></pattern>'
         '<pattern id="jaali" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M18 2 L34 18 L18 34 L2 18Z" fill="none" stroke="#C9782B" stroke-opacity=".6" stroke-width="1.3"/><circle cx="18" cy="18" r="4" fill="none" stroke="#C9782B" stroke-opacity=".6"/></pattern></defs>'
         '<rect width="1600" height="900" fill="url(#lsky)"/>'
         '<circle cx="800" cy="700" r="170" fill="#B82E35" opacity=".92"/>'
         # Japan left
         '<path d="M90 760 C220 690 330 600 400 548 Q430 526 460 548 C530 600 640 690 760 760Z" fill="#A69B87" opacity=".7"/>'
         '<path class="snow" d="M400 548 Q430 526 460 548 L478 566 L462 560 L450 576 L438 562 L424 580 L412 562 L398 574 L388 560 L372 566Z"/>'
         f'<g fill="#20201E" opacity=".85">{pagoda(640, 760, 84, 4, 26)}</g>'
         # India right
         '<g fill="#A69B87" opacity=".8"><path fill-rule="evenodd" d="M980 760 V640 H974 V630 H992 V610 H1062 V630 H1080 V640 H1074 V760Z M1010 760 V680 A17 17 0 0 1 1044 680 V760Z"/>'
         '<rect x="1160" y="680" width="120" height="80"/><path d="M1166 680 C1162 630 1200 606 1220 584 C1240 606 1278 630 1274 680Z"/><rect x="1219" y="560" width="2" height="26"/>'
         '<rect x="1130" y="640" width="10" height="120"/><rect x="1300" y="640" width="10" height="120"/><circle cx="1135" cy="638" r="7"/><circle cx="1305" cy="638" r="7"/></g>'
         '<path d="M0 760 C300 740 500 770 800 756 C1100 742 1300 772 1600 750 V900 H0Z" fill="#D8B6AC" opacity=".55"/>'
         '<rect y="790" width="1600" height="110" class="lake"/>'
         '<g fill="#B82E35" opacity=".45"><rect x="690" y="806" width="220" height="4"/><rect x="720" y="820" width="160" height="4"/><rect x="750" y="834" width="100" height="3"/></g>'
         '<rect y="850" width="800" height="50" fill="url(#seig2)" opacity=".6"/><rect x="800" y="850" width="800" height="50" fill="url(#jaali)" opacity=".9"/>'
         '<path d="M800 850 V900" stroke="#B82E35" stroke-width="2"/>')
    return s

def datauri(p):
    return 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode()

css = (B/'style.css').read_text(); body = (B/'body.html').read_text(); js = (B/'app.js').read_text()
PH = ED == 'phone'
def unwrap_media(c):
    import re
    out=[]; i=0
    for m in re.finditer(r'@media\s*\(max-width:\s*(\d+)px\)\s*\{', c):
        st=m.end(); d=1; j=st
        while d:
            if c[j]=='{': d+=1
            elif c[j]=='}': d-=1
            j+=1
        if int(m.group(1))<=900: out.append((int(m.group(1)), c[st:j-1]))
    out.sort(key=lambda x:-x[0])
    return '\n'.join(x[1] for x in out)
def phone_hero():
    rs=random.Random(3)
    pts=[(300,104,1),(340,96,.85),(384,110,1.05),(430,98,.8),(470,82,1),(520,64,.9),(560,56,1),(452,150,.8),(486,180,.95),(410,140,.7),(270,118,.7),(580,110,.85)]
    bl=''.join(f'<use href="#bl" transform="translate({x} {y}) scale({k}) rotate({rs.randint(0,70)})"/>' for x,y,k in pts)
    return ('<rect width="600" height="900" fill="url(#skyG)"/>'
     '<g class="px" data-d=".16"><circle class="sun" cx="330" cy="300" r="165" fill="url(#sunG)" style="transform-origin:330px 300px"/></g>'
     '<g class="px" data-d=".09"><path d="M30 650 C150 575 232 470 292 420 Q322 396 352 420 C412 470 494 575 614 650Z" fill="url(#fujiG)"/>'
     '<path class="snow" d="M292 420 Q322 396 352 420 L374 440 L358 434 L346 452 L334 436 L320 456 L308 438 L296 452 L286 434 L266 442Z"/></g>'
     '<g class="drift"><ellipse class="mist" cx="300" cy="560" rx="380" ry="30" opacity=".8" filter="url(#blur)"/></g>'
     '<g class="px" data-d=".05"><path d="M0 606 C120 580 220 596 330 576 C440 558 520 590 600 570 L600 900 L0 900Z" fill="#D8B6AC" opacity=".55"/>'
     '<path d="M0 640 C150 622 300 638 450 626 C520 620 570 628 600 624 V900H0Z" fill="#A69B87" opacity=".45"/></g>'
     '<g class="px" data-d=".03"><g fill="#A69B87" opacity=".85" transform="translate(-318 133) scale(.6)"><path fill-rule="evenodd" d="M1300 866 V706 H1292 V694 H1315 V668 H1405 V694 H1428 V706 H1420 V866Z M1338 866 V758 A22 22 0 0 1 1382 758 V866Z"/><path d="M1342 668 Q1360 650 1378 668Z"/>'
     '<g opacity=".7"><rect x="1440" y="850" width="170" height="16"/><rect x="1480" y="778" width="80" height="72"/><path d="M1484 778 C1480 722 1508 698 1520 680 C1532 698 1560 722 1556 778Z"/><rect x="1519" y="660" width="2" height="22"/><rect x="1450" y="746" width="8" height="104"/><rect x="1582" y="746" width="8" height="104"/><circle cx="1454" cy="744" r="6"/><circle cx="1586" cy="744" r="6"/></g></g>'
     f'<g class="sil">{pagoda(110, 652, 92, 5, 26)}</g>'
     '<g fill="#B82E35"><rect x="198" y="612" width="5" height="40"/><rect x="230" y="612" width="5" height="40"/><path d="M188 606 Q216 601 245 606 L246 601 Q216 595 187 601Z"/><rect x="193" y="615" width="47" height="4"/></g></g>'
     '<g class="drift2"><ellipse class="mist" cx="420" cy="640" rx="360" ry="24" opacity=".7" filter="url(#blur)"/></g>'
     '<rect class="lake" x="0" y="660" width="600" height="240"/>'
     '<g fill="#B82E35" opacity=".5"><rect x="230" y="678" width="200" height="4"/><rect x="255" y="692" width="150" height="4"/><rect x="280" y="706" width="100" height="3"/><rect x="305" y="718" width="50" height="3"/></g>'
     '<rect x="0" y="790" width="600" height="110" fill="url(#seig)" opacity=".5"/>'
     '<g class="px" data-d="-.05"><path d="M640 40 C560 60 500 104 430 112 C370 118 330 100 270 112" stroke="#20201E" stroke-width="8" fill="none" stroke-linecap="round"/>'
     '<path d="M520 70 C500 120 492 150 486 184 M430 112 C440 130 452 140 454 152" stroke="#20201E" stroke-width="4" fill="none" stroke-linecap="round"/>'+bl+'</g>')
if PH:
    css += '\n/* mobile rules applied unconditionally in the phone edition */\n' + unwrap_media(css) + '\n' + (B/'phone.css').read_text()
    a = body.index('<svg class="hero-art"'); dstart = body.index('<defs>', a); dend = body.index('</defs>', a)+7; e = body.index('</svg>', dend)+6
    body = body[:a] + '<svg class="hero-art" viewBox="0 0 600 900" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Woodblock-style poster: a red sun behind Mount Fuji, a pagoda and torii on the left, India Gate and a domed silhouette on the right, with cherry blossoms above.">' + body[dstart:dend] + phone_hero() + '</svg>' + body[e:]
    body = body.replace('<button class="ib burger"', '<button class="ib" id="bMore" aria-label="View options and settings"><svg><use href="#i-more"/></svg></button>\n    <button class="ib burger"')
    body = body.replace('<div class="vf"', (B/'phone.html').read_text() + '\n<div class="vf"')
    body = body.replace('{{OTHERLABEL}}', 'Open the desktop edition')
else:
    body = body.replace('{{OTHERLABEL}}', 'Open the phone edition')
body = body.replace('{{OTHER}}', OTHER)
body = (body.replace('{{SEIG}}', seig()).replace('{{BLOSSOM}}', blossom()).replace('{{BLOOMS}}', blooms())
        .replace('{{PAGODA}}', pagoda(700, 858)).replace('{{CITY}}', city()).replace('{{LAND}}', land()))
for k in range(1, 14):
    js = js.replace('{{p%d}}' % k, (IMGD[4:]+f'p{k}.jpg') if IMGD.startswith('ext:') else datauri(B/IMGD/f'p{k}.jpg'))
head = '''<!DOCTYPE html>
<html lang="en"'''+(' data-ed="phone"' if PH else '')+'''>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Japan × India'''+(' — Phone Edition' if PH else ' — Two Countries, Many Ways to Live')+'''</title>
<meta name="description" content="An interactive cultural exhibition comparing everyday life in Japan and India.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@400;500;600;700&family=Noto+Serif+JP:wght@400;500;600;700&family=Noto+Serif+Devanagari:wght@400;500;600&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add('js');try{var t=JSON.parse(localStorage.getItem('jxi.theme'));if(t)document.documentElement.dataset.theme=t}catch(e){}</script>
<style>
'''
html = head + css + '\n</style>\n</head>\n<body data-f="all">\n' + body + '\n<script>\n' + js + '\n</script>\n</body>\n</html>\n'
OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(html)
print(len(html)//1024, 'KB')
