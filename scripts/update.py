"""Refresh the profile README: open source table and the contribution-grid agent."""
import datetime, json, os, re, sys, urllib.request

USER = "MSR327"
SKIP = {"Himani4646/CToPromela"}  # repos to leave out of the table
TITLES = {  # friendlier names; anything not listed uses the pull request title
    "Farama-Foundation/Gymnasium#1958": "Type fixes across the built-in environments",
    "Farama-Foundation/Gymnasium#1961": "`step(actions=...)` crash on vector environments",
    "Farama-Foundation/Gymnasium#1962": "Type warnings on custom reset bounds",
    "Farama-Foundation/HighwayEnv#890": "Merge rewards follow the lane count",
    "Farama-Foundation/HighwayEnv#891": "Lane 0 and ego vehicle handling",
}


def get(url, token=None):
    headers = {"User-Agent": "profile-readme"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return r.read().decode()


def pull_requests():
    q = f"author:{USER}+type:pr+is:public+-user:{USER}"
    url = f"https://api.github.com/search/issues?q={q}&per_page=100&sort=created&order=asc"
    return json.loads(get(url, os.environ.get("GITHUB_TOKEN")))["items"]


def table(items):
    rows, merged, review = [], 0, 0
    for pr in items:
        repo = pr["repository_url"].split("/repos/")[1]
        done = pr["pull_request"].get("merged_at")
        if repo in SKIP or (pr["state"] == "closed" and not done):
            continue
        merged += bool(done)
        review += not done
        title = TITLES.get(f"{repo}#{pr['number']}") or re.sub(r"[|\[\]<>]", " ", pr["title"])
        rows.append((not done, f"| [{repo.split('/')[1]}](https://github.com/{repo}) "
                     f"| [{title}]({pr['html_url']}) | {'✅ Merged' if done else '👀 In review'} |"))
    rows.sort(key=lambda r: r[0])  # merged first
    head = [f"**{merged} merged · {review} in review**", "", "| Project | Contribution | Status |", "|---|---|---|"]
    return "\n".join(head + [r for _, r in rows])


def contributions():
    """Levels 0-4 for each day of the last year, oldest first."""
    days = {}
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", get(f"https://github.com/users/{USER}/contributions")):
        date = re.search(r'data-date="([\d-]+)"', tag)
        level = re.search(r'data-level="(\d)"', tag)
        if date and level:
            days[date[1]] = int(level[1])
    return sorted(days.items())


def agent_svg(days, dark):
    bg, empty, border = ("#0d1117", "#161b22", "#30363d") if dark else ("#ffffff", "#ebedf0", "#d1d9e0")
    greens = ["#0e4429", "#006d32", "#26a641", "#39d353"] if dark else ["#9be9a8", "#40c463", "#30a14e", "#216e39"]
    agent = "#58a6ff" if dark else "#0969da"
    offset = (datetime.date.fromisoformat(days[0][0]).weekday() + 1) % 7  # Sunday = 0
    cells = [((i + offset) // 7, (i + offset) % 7, lv) for i, (_, lv) in enumerate(days)]
    pos = lambda c, r: (13 + c * 16, 13 + r * 16)
    # The agent sweeps week by week, alternating direction, visiting only active days.
    path = sorted((c for c in cells if c[2]), key=lambda c: (c[0], c[1] if c[0] % 2 == 0 else -c[1]))
    points = [pos(0, 0)] + [pos(c, r) for c, r, _ in path]
    dist = [0]
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        dist.append(dist[-1] + abs(x2 - x1) + abs(y2 - y1))
    total = dist[-1] or 1
    pct = [round(92 * d / total, 2) for d in dist]
    seconds = max(8, round(total / 110))
    css, rects = [], []
    move = "".join(f"{p}%{{transform:translate({x}px,{y}px)}}" for p, (x, y) in zip(pct, points))
    last = points[-1]
    css.append(f"@keyframes go{{{move}100%{{transform:translate({last[0]}px,{last[1]}px)}}}}")
    css.append(f".ag{{animation:go {seconds}s linear infinite}}")
    eaten = {(c, r): pct[i + 1] for i, (c, r, _) in enumerate(path)}
    for n, (c, r, lv) in enumerate(cells):
        x, y = pos(c, r)
        fill = greens[lv - 1] if lv else empty
        cls = ""
        if lv:
            p = eaten[(c, r)]
            css.append(f"@keyframes e{n}{{0%,{p}%{{fill:{fill}}}{p + 0.3}%,97%{{fill:{empty}}}100%{{fill:{fill}}}}}"
                       f".e{n}{{animation:e{n} {seconds}s linear infinite}}")
            cls = f' class="e{n}"'
        rects.append(f'<rect{cls} x="{x}" y="{y}" width="12" height="12" rx="3" fill="{fill}"/>')
    width, height = 13 * 2 + (cells[-1][0] + 1) * 16 - 4, 13 * 2 + 7 * 16 - 4
    body = "".join(rects)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'role="img" aria-label="An agent collecting my contributions from the last year">'
            f'<style>{"".join(css)}</style>'
            f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="10" fill="{bg}" stroke="{border}"/>{body}'
            f'<g class="ag"><rect x="-1" y="-1" width="14" height="14" rx="4" fill="{agent}"/>'
            f'<circle cx="3" cy="5" r="1.5" fill="{bg}"/><circle cx="9" cy="5" r="1.5" fill="{bg}"/></g></svg>')


def main():
    with open("README.md", encoding="utf-8") as f:
        text = f.read()
    block = f"<!-- oss:start -->\n{table(pull_requests())}\n<!-- oss:end -->"
    text = re.sub(r"<!-- oss:start -->.*?<!-- oss:end -->", lambda _: block, text, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(text)
    days = contributions()
    if len(days) < 300:
        sys.exit("contribution page changed; keeping the old graphic")
    for name, dark in (("dark", True), ("light", False)):
        with open(f"assets/agent-{name}.svg", "w", encoding="utf-8") as f:
            f.write(agent_svg(days, dark))


if __name__ == "__main__":
    main()
