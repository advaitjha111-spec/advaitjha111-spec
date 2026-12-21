from pathlib import Path
from html import escape
from random import Random

assets = Path(__file__).resolve().parents[1] / "assets"

def svg(name, w, h, title, body, css=""):
    style = f"<style>{css}</style>" if css else ""
    (assets / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<title>{escape(title)}</title>{style}{body}</svg>\n', encoding="utf-8")

motion = """@keyframes tide{50%{transform:translate(36px,-14px) scaleY(1.07)}}
@keyframes drift{50%{transform:translate(6px,-12px);opacity:.35}}
@keyframes breathe{50%{opacity:.55}}
@media(prefers-reduced-motion:no-preference){
.w{transform-origin:600px 100%;animation:tide 12s ease-in-out infinite}
.p{animation:drift 11s ease-in-out infinite}
.g{animation:breathe 10s ease-in-out infinite}}"""

for hero in (True,False):
    rng=Random(42)
    h=260 if hero else 110
    name="header" if hero else "footer"
    title="Advait Jha — AI & ML • Full-Stack • Hackathon Builder" if hero else "Blue waves"
    b="""<defs>
    <radialGradient id="sky" r="85%"><stop stop-color="#08275a"/><stop offset=".8" stop-color="#020b1a"/></radialGradient>
    <linearGradient id="blue" x2="0" y2="1"><stop stop-color="#00caff"/><stop offset=".34" stop-color="#0864ff"/><stop offset="1" stop-color="#021032"/></linearGradient>
    <linearGradient id="rim"><stop stop-color="#007aff"/><stop offset=".19" stop-color="#6ffaff"/><stop offset=".47" stop-color="#1161db"/><stop offset=".78" stop-color="#17edff"/><stop offset="1" stop-color="#286aff"/></linearGradient>
    </defs><rect width="100%" height="100%" fill="url(#sky)"/>"""
    for i in range(82):
        x,y=rng.randrange(1200),rng.randrange(h)
        if hero and 295<x<905 and 38<y<175: continue
        b+=f'<circle class="p" cx="{x}" cy="{y}" r="{rng.choice([.7,1,1.6])}" fill="#89edff" opacity="{rng.choice([.35,.6,.9])}" style="animation-delay:-{i%11}s"/>'
    b+=f'<g transform="translate(0 {h}) scale(1 {.86 if hero else .56})">'
    for i,d in enumerate([
        'M-130 -65 Q40 -245 262 -112 T720 -69 T1350 -148',
        'M-130 -173 C135 22 182 -181 404 -80 S804 -3 1010 -123 S1190 -151 1340 -71',
        'M-130 -54 C65 -226 235 -47 437 -28 S729 -100 935 -59 S1150 -19 1350 -160',
        'M-130 -101 C126 55 208 -128 361 -61 S733 2 962 -84 S1165 -17 1350 -64',
        'M-130 -13 C73 -137 250 -25 436 -11 S697 -56 893 -30 S1150 -172 1350 -65']):
        b+=f'<g class="w" style="animation-duration:{10+i*1.5}s;animation-delay:-{i*3}s"><path d="{d} V60 H-130Z" fill="url(#blue)" opacity=".32"/>'
        for j in range(8):
            b+=f'<path d="{d}" transform="translate(0 {j*3})" fill="none" stroke="url(#rim)" stroke-width="{1.6 if j==0 else .6}" opacity="{.88 if j==0 else .24}"/>'
        b+=f'<path class="g" d="{d}" fill="none" stroke="#00baff" stroke-width="7" stroke-opacity=".11"/></g>'
    b+='</g>'
    if hero:
        b+="""<g text-anchor="middle" font-family="Segoe UI,Arial,sans-serif">
        <text x="600" y="114" fill="#f0f6fc" font-weight="800" font-size="78" letter-spacing="-3">Advait Jha</text>
        <text x="600" y="157" fill="#bcecff" font-weight="600" font-size="26">AI &amp; ML • Full-Stack • Hackathon Builder</text></g>"""
    svg(name,1200,h,title,b,motion)
    svg(name+"-static",1200,h,title,b)

lines=["Building agentic AI & RAG platforms","Full-Stack Developer • MERN",
       "Exploring Machine Learning","Solving DSA problems in C++","Building ideas at hackathons"]
css="""text{font:600 22px monospace;fill:#00bfff}
@media(prefers-color-scheme:light){text{fill:#0369a1}}
@keyframes blink{50%{opacity:0}}
@media(prefers-reduced-motion:no-preference){
.cursor{animation:blink 1s steps(1) infinite}
"""
b=""
for i,line in enumerate(lines):
    n=len(line)
    x=(500-13*n)/2
    # A 25s cycle gives each phrase 2s to type, 2s to hold and 1s to erase.
    css+=f"""@keyframes type{i}{{0%{{transform:translateX(0);animation-timing-function:steps({n})}}8%,16%{{transform:translateX({13*n}px);animation-timing-function:steps({n})}}20%,100%{{transform:translateX(0)}}}}
    .l{i}{{transform:translateX(0);animation:type{i} 25s linear {5*i}s infinite}}
    @keyframes show{i}{{0%,19.99%{{visibility:visible}}20%,100%{{visibility:hidden}}}}
    .row{i}{{visibility:hidden;animation:show{i} 25s linear {5*i}s infinite}}
    """
    offset=13*n if i==0 else 0
    b+=f"""<g class="row{i}" visibility="{'visible' if not i else 'hidden'}" transform="translate({x} 0)">
    <clipPath id="c{i}"><rect class="l{i}" transform="translate({offset})" x="{-13*n}" y="0" width="{13*n}" height="40"/></clipPath>
    <text clip-path="url(#c{i})" y="27" textLength="{13*n}" lengthAdjust="spacingAndGlyphs">{escape(line)}</text>
    <g class="l{i}" transform="translate({offset})"><rect class="cursor" width="2" y="7" height="24" fill="#00bfff"/></g></g>"""
svg("typing",500,40,lines[0],b,css+"}")

for icon in ["github","express"]:
    path=assets/f"icons/{icon}.svg"
    data=path.read_text().replace("#181616","currentColor")
    if "<style>" not in data:
        data=data.replace('><', '><style>svg{color:#f0f6fc;fill:currentColor}@media(prefers-color-scheme:light){svg{color:#181616}}</style><',1)
    path.write_text(data)
mark=(assets/"icons/github.svg").read_text().split("</style>")[1].split("</svg>")[0]
svg("badges/github",110,32,"GitHub",f'<rect x=".5" y=".5" width="109" height="31" rx="7" fill="#161b22" stroke="#30363d"/><g color="white" transform="translate(13 6) scale(.15625)">{mark}</g><text x="42" y="21" font-family="Arial,sans-serif" font-size="15" font-weight="bold" fill="#f0f6fc">GitHub</text>')
