"""Render a GitHub contribution calendar without external Python packages."""
import subprocess
import json
from pathlib import Path
from datetime import date, timedelta

query = """{user(login:"advaitjha111-spec"){createdAt contributionsCollection{
contributionCalendar{totalContributions weeks{contributionDays{
date weekday contributionCount contributionLevel}}}}}}"""
result = json.loads(subprocess.check_output(["gh","api","graphql","-f","query="+query]))
cal = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [(x, d) for x,w in enumerate(cal["weeks"]) for d in w["contributionDays"]]
counts = [d["contributionCount"] for _,d in days]
if len(days)<360 or sum(counts)!=cal["totalContributions"]:
    raise ValueError("Incomplete calendar. Keeping the previous graph.")
# Read earlier years in bounded windows and discard overlapping calendar weeks.
created = date.fromisoformat(result["data"]["user"]["createdAt"][:10])
history = {date.fromisoformat(d["date"]): d["contributionCount"] for _,d in days}
end = min(history) - timedelta(days=1)
while end >= created:
    start = max(created, end - timedelta(days=360))
    window = f'(from:"{start}T00:00:00Z",to:"{end}T23:59:59Z")'
    request = query.replace("contributionsCollection", "contributionsCollection"+window)
    older = json.loads(subprocess.check_output(["gh","api","graphql","-f","query="+request]))
    for week in older["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
        for day in week["contributionDays"]:
            stamp = date.fromisoformat(day["date"])
            if start <= stamp <= end:
                history[stamp] = day["contributionCount"]
    end = start - timedelta(days=1)
today = max(history)
current = longest = total = 0
for offset in range((today-created).days+1):
    stamp = created + timedelta(days=offset)
    count = history[stamp]
    total += count
    if count:
        current += 1
        longest = max(current, longest)
    elif stamp != today:
        current = 0

def duration(n):
    return f"{n} day" if n == 1 else f"{n} days"

print("All-time contributions, longest streak, current streak:", total, longest, current)
levels=["NONE","FIRST_QUARTILE","SECOND_QUARTILE","THIRD_QUARTILE","FOURTH_QUARTILE"]
for theme in ("light","dark"):
    if theme=="dark":
        palette=["#212830","#033a16","#196c2e","#2ea043","#56d364"]
        fg,bg,line="#f0f6fc","#0d1117","#30363d"
    else:
        palette=["#eff2f5","#aceebb","#4ac26b","#2da44e","#116329"]
        fg,bg,line="#1f2328","#ffffff","#d1d9e0"
    stats=[(total,"Total contributions"),(duration(longest),"Longest streak"),(duration(current),"Current streak")]
    s=f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 240" font-family="Arial,sans-serif" fill="{fg}">
    <title>GitHub activity from {created} through {days[-1][1]['date']}</title>
    <style>@keyframes scan{{0%,100%{{opacity:0}}5%,95%{{opacity:.7}}to{{transform:translateX(780px)}}}}
    @media(prefers-reduced-motion:no-preference){{.scan{{animation:scan 14s linear infinite}}}}</style>
    <rect x="1" y="1" width="898" height="238" rx="14" fill="{bg}" stroke="{line}"/>"""
    for j,(value,label) in enumerate(stats):
        x=150+j*300
        s+=f'<text x="{x}" y="39" text-anchor="middle" font-size="29" font-weight="bold">{value}</text><text x="{x}" y="61" font-size="20" text-anchor="middle">{label}</text>'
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
