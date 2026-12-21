"""Animate only the days with contributions in the generated calendar."""
from math import dist
from pathlib import Path
import xml.etree.ElementTree as ET

def animate(path, palette):
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    root = ET.parse(path).getroot()
    targets = []
    for cell in root.findall("{*}rect"):
        if cell.get("width") != "12" or int(cell.get("y")) > 200:
            continue
        if cell.get("fill") != palette[0]:
            targets.append((cell, (int(cell.get("x"))+6, int(cell.get("y"))+6)))
    if not targets:
        return
    # Spend more time crossing gaps, with a minimum interval per pickup.
    last = (40, 148)
    elapsed = 0
    stops = []
    for _, point in targets + [(None, (870, 148))]:
        elapsed += 0.27 + dist(last, point)/132
        stops.append((elapsed, point))
        last = point
    period = elapsed + 3
    frames = ["0%{transform:translate(40px,148px);opacity:0}",
              "1%{transform:translate(40px,148px);opacity:1}"]
    for t,(x,y) in stops:
        frames.append(f"{100*(t+.3)/period:.4f}%{{transform:translate({x}px,{y}px);opacity:1}}")
    frames.append(f"{100*(elapsed+.6)/period:.4f}%,100%{{transform:translate(870px,148px);opacity:0}}")
    style=ET.SubElement(root,"style")
    css="@keyframes run{"+"".join(frames)+"}"
    css+="@keyframes step{50%{transform:translateY(-3px)}}"
    rules=f".bot{{animation:run {period:.4f}s linear infinite}}.foot{{animation:step .32s steps(1) infinite}}"
    for i,(cell,_) in enumerate(targets):
        t=100*(stops[i][0]+.3)/period
        cell.set("class",f"tile{i}")
        css+=f"@keyframes eat{i}{{0%,{t:.4f}%{{opacity:1}}{t+10/period:.4f}%,{100-160/period:.4f}%{{opacity:.19}}{100-100/period:.4f}%,100%{{opacity:1}}}}"
        rules+=f".tile{i}{{animation:eat{i} {period:.4f}s linear infinite}}"
    style.text=css+"@media(prefers-reduced-motion:no-preference){"+rules+"}"
    root.append(ET.fromstring("""<g class="bot" opacity="0">
    <path fill="#ffcb46" stroke="#582900" stroke-width="1.5" d="M-10 -6H-6V-9H-1V-12H2V-9H6V-6H10V6H6V9H-6V6H-10Z"/>
    <path fill="#fff4a8" d="M-6 -8H6V-6H-6Z"/>
    <rect x="-6" y="-4" width="14" height="9" rx="2" fill="#07172c"/>
    <path fill="#6affff" d="M-3 -2H0V2H-3ZM4 -2H7V2H4Z"/>
    <path class="foot" fill="#ff9724" d="M-8 7H-3V12H-8Z"/>
    <path class="foot" style="animation-delay:-.16s" fill="#ff9724" d="M3 7H8V12H3Z"/>
    <path fill="#ffca46" d="M-16 -3H-13V0H-16ZM-22 2H-19V5H-22Z"/>
    </g>"""))
    ET.ElementTree(root).write(path,encoding="utf-8")
