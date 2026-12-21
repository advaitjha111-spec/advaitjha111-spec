from pathlib import Path
import re
import xml.etree.ElementTree as ET

readme=Path("README.md").read_text(encoding="utf8")
for link in re.findall(r'(?:src|srcset)="([^"]+)"',readme):
    if link.startswith("https://komarev.com/ghpvc/?username=advaitjha111-spec&amp;"):
        continue
    if link == "https://leetcard.jacoblin.cool/Advaitjha_08?theme=dark&amp;ext=heatmap":
        continue
    assert Path(link).is_file(),link
for path in Path("assets").rglob("*.svg"):
    root=ET.parse(path).getroot()
    assert not any(e.tag.endswith("}script") for e in root.iter()),path
assert readme.count("<details>")==readme.count("</details>")==7
assert readme.count("| [**")==3
assert "Ambition" not in readme
assert sum(p.stat().st_size for p in Path("assets").rglob("*") if p.is_file())<8000000
print("Validated README and local assets")

assert Path("assets/Advait-Jha-Resume.pdf").is_file()
