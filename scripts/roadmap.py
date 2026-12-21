from html import escape
from pathlib import Path

assets = Path(__file__).resolve().parents[1] / "assets"
tracks = [
    ("Foundations", "C++ · DSA · Python · Mathematics", "cplusplus"),
    ("Full-stack engineering", "MERN · TypeScript · Next.js", "react"),
    ("Creative development", "Three.js · WebGL · GSAP · Blender", "blender"),
    ("Artificial intelligence", "Machine learning · PyTorch · NLP", "pytorch"),
    ("Agentic AI", "LLMs · RAG · MCP · AI agents", "huggingface"),
    ("Production engineering", "MLOps · Cloud · CUDA · Kubernetes", "docker")
]

for mobile in (False, True):
    width, step = (360, 66) if mobile else (840, 54)
    height = step * 6 + 16
    x, start = (21, 85) if mobile else (42, 126)
    y0 = step//2+8
    span = 5*step
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" font-family="Segoe UI,Arial,sans-serif">
<title>My learning roadmap · Currently learning C++ data structures and algorithms</title>
<style>
@keyframes travel{{to{{transform:translateY({span}px)}}}}
@keyframes pulse{{50%{{opacity:.25;transform:scale(.76)}}}}
@media(prefers-reduced-motion:no-preference){{
.spark{{animation:travel 9s linear infinite}}
.halo{{animation:pulse 3s ease-in-out infinite}}
}}
</style>
<defs>
<linearGradient id="bg"><stop stop-color="#09254a"/><stop offset=".5" stop-color="#071628"/><stop offset="1" stop-color="#07111f"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#31e6ff"/><stop offset="1" stop-color="#008cff" stop-opacity="0"/></radialGradient>
</defs>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="14" fill="url(#bg)" stroke="#274361"/>
<g transform="translate({x} {y0})">
<path d="M0 0v{span}" stroke="#106abc" stroke-width="6" opacity=".22"/>
<path d="M0 0v{span}" stroke="#47aeff" stroke-width="1.5"/>"""]
    for delay in (0,3,6):
        parts.append(f'<g class="spark" style="animation-delay:-{delay}s"><circle r="9" fill="url(#glow)"/><circle r="2" fill="#adffff"/></g>')
    parts.append('</g>')
    for i,(name,topics,icon) in enumerate(tracks):
        y=y0+i*step
        size=32 if mobile else 36
        mark=(assets/f"icons/{icon}.svg").read_text().split("<svg",1)[1].split(">",1)[1].split("</svg>")[0]
        parts.append(f'<g transform="translate(0 {y})">')
        if i:
            parts.append(f'<path d="M{x+19} {-step/2} H{width-17}" stroke="#20344b"/>')
        else:
            parts.append(f'<g transform="translate({x} 0)"><circle class="halo" r="20" fill="url(#glow)"/></g>')
        parts.append(f"""<circle cx="{x}" r="6" stroke="#55caff" stroke-width="2" fill="{'#75faff' if not i else '#092044'}"/>
        <svg x="{x+19 if mobile else x+26}" y="{-size/2}" width="{size}" height="{size}" viewBox="0 0 128 128">{mark}</svg>
        <text x="{start}" y="{-3 if mobile else 6}" font-size="{16 if mobile else 19}" font-weight="700" fill="#eff6ff">{escape(name)}</text>
        <text x="{start if mobile else 392}" y="{17 if mobile else 6}" font-size="{14 if mobile else 17}" fill="#b4cce5">{escape(topics)}</text>""")
        if not i:
            parts.append(f'<text x="{201 if mobile else 261}" y="{-4 if mobile else 5}" font-size="11" letter-spacing="1" font-weight="700" fill="#52e6ff">LEARNING NOW</text>')
        parts.append('</g>')
    parts.append('</svg>')
    (assets/("roadmap-mobile.svg" if mobile else "roadmap.svg")).write_text("\n".join(parts), encoding="utf8")
