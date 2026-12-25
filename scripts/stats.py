"""Draws assets/stats.svg and assets/languages.svg from public GitHub data."""
import json, os, urllib.request

USER = "NAS-24"
SKIP = {"HTML", "CSS", "Jupyter Notebook", "ShaderLab"}

def get(url):
    head = {"User-Agent": USER}
    if os.getenv("GITHUB_TOKEN"):
        head["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=head)))

def card(path, title, rows):
    body = ""
    for i, (label, value, share) in enumerate(rows):
        y = 70 + i * 30
        body += f'<text x="24" y="{y}">{label}</text><text x="396" y="{y}" text-anchor="end" fill="#C9A9FF">{value}</text>'
        if share is not None:
            body += f'<rect x="140" y="{y-10}" width="{max(4, 200*share):.0f}" height="10" rx="5" fill="#8B5CF6"><animate attributeName="width" from="0" to="{max(4, 200*share):.0f}" dur="1s"/></rect>'
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 220" width="420" height="220" font-family="Consolas,Menlo,monospace" font-size="14" fill="#A78BFA"><rect width="420" height="220" rx="12" fill="#0D0221"/><text x="24" y="36" font-size="18" fill="#C9A9FF">{title}</text>{body}</svg>')

repos = [r for r in get(f"https://api.github.com/users/{USER}/repos?per_page=100") if not r["fork"]]
merged = get(f"https://api.github.com/search/issues?q=author:{USER}+type:pr+is:merged")["total_count"]
langs = {}
for r in repos:
    for name, size in get(r["languages_url"]).items():
        if name not in SKIP:
            langs[name] = langs.get(name, 0) + size
total = sum(langs.values())
os.makedirs("assets", exist_ok=True)
card("assets/stats.svg", "GitHub at a glance", [
    ("Original public repos", len(repos), None),
    ("Merged pull requests", merged, None),
    ("Stars on own repos", sum(r["stargazers_count"] for r in repos), None),
])
card("assets/languages.svg", "Languages by code size", [
    (n, f"{s/total:.0%}", s/total) for n, s in sorted(langs.items(), key=lambda x: -x[1])[:5]
])
