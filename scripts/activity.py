"""Render a GitHub contribution calendar without external Python packages."""
import subprocess
import json
from pathlib import Path
from datetime import date

query = """{user(login:"advaitjha111-spec"){contributionsCollection{
contributionCalendar{totalContributions weeks{contributionDays{
date weekday contributionCount contributionLevel}}}}}}"""
result = json.loads(subprocess.check_output(["gh","api","graphql","-f","query="+query]))
cal = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [(x, d) for x,w in enumerate(cal["weeks"]) for d in w["contributionDays"]]
counts = [d["contributionCount"] for _,d in days]
if len(days)<360 or sum(counts)!=cal["totalContributions"]:
    raise ValueError("Incomplete calendar. Keeping the previous graph.")
levels=["NONE","FIRST_QUARTILE","SECOND_QUARTILE","THIRD_QUARTILE","FOURTH_QUARTILE"]
for theme in ("light","dark"):
    if theme=="dark":
        palette=["#212830","#033a16","#196c2e","#2ea043","#56d364"]
        fg,bg,line="#f0f6fc","#0d1117","#30363d"
    else:
        palette=["#eff2f5","#aceebb","#4ac26b","#2da44e","#116329"]
        fg,bg,line="#1f2328","#ffffff","#d1d9e0"
    stats=[(sum(counts),"Contributions"),(sum(c>0 for c in counts),"Active days"),(max(counts),"Best day")]
    s=f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 240" font-family="Arial,sans-serif" fill="{fg}">
    <title>GitHub activity from {days[0][1]['date']} through {days[-1][1]['date']}</title>
    <style>@keyframes scan{{0%,100%{{opacity:0}}5%,95%{{opacity:.7}}to{{transform:translateX(780px)}}}}
    @media(prefers-reduced-motion:no-preference){{.scan{{animation:scan 14s linear infinite}}}}</style>
    <rect x="1" y="1" width="898" height="238" rx="14" fill="{bg}" stroke="{line}"/>"""
    for j,(value,label) in enumerate(stats):
        x=150+j*300
        s+=f'<text x="{x}" y="39" text-anchor="middle" font-size="29" font-weight="bold">{value}</text><text x="{x}" y="61" font-size="16" text-anchor="middle">{label}</text>'
    for i,label in enumerate(["Mon","Wed","Fri"]):
        s+=f'<text x="16" y="{123+i*30}" font-size="13">{label}</text>'
    for x,d in days:
        when=date.fromisoformat(d["date"])
        px=58+15*x
        if when.day<=7 and when.weekday()==6 and x<51:
            s+=f'<text x="{px}" y="89" font-size="13">{when:%b}</text>'
        color=palette[levels.index(d["contributionLevel"])]
        s+=f'<rect x="{px}" y="{97+15*d["weekday"]}" width="12" height="12" rx="2" fill="{color}"/>'
    s+='<rect class="scan" x="57" y="95" width="14" height="106" rx="4" opacity="0" fill="none" stroke="#58a6ff" stroke-width="2"/>'
    s+=f'<text x="58" y="223" font-size="13">Through {when:%d %b %Y}</text><text x="700" y="223" font-size="13">Less</text>'
    for i,c in enumerate(palette):
        s+=f'<rect x="{736+16*i}" y="212" width="12" height="12" rx="2" fill="{c}"/>'
    s+='<text x="820" y="223" font-size="13">More</text></svg>'
    Path(f"assets/activity-{theme}.svg").write_text(s+"\n", encoding="utf-8")
