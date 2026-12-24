"""Refresh the profile README: the open source table and the game strip above it."""
import json, os, re, urllib.request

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
    return "\n".join(head + [r for _, r in rows]), merged


def game_svg(merged, dark):
    """A pixel runner that jumps over a bug. One loop is 5 seconds."""
    text, ground, blue, eye, red = (("#9198a1", "#3d444d", "#58a6ff", "#0d1117", "#f85149") if dark
                                    else ("#59636e", "#d1d9e0", "#0969da", "#ffffff", "#cf222e"))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 110" role="img" aria-label="A pixel character jumping over a bug. PRs merged: {merged}">
<style>
.hero{{animation:jump 5s infinite}}
.bug{{animation:bug 5s linear infinite}}
.dash{{animation:dash 5s linear infinite}}
.l{{animation:leg .5s steps(1) infinite}}
.r{{animation:leg .5s steps(1) -.25s infinite}}
@keyframes jump{{0%,52%,76%,100%{{transform:translateY(0)}}52%{{animation-timing-function:cubic-bezier(.33,.67,.67,1)}}64%{{transform:translateY(-46px);animation-timing-function:cubic-bezier(.33,0,.67,.33)}}}}
@keyframes bug{{from{{transform:translateX(610px)}}to{{transform:translateX(-50px)}}}}
@keyframes dash{{to{{transform:translateX(-660px)}}}}
@keyframes leg{{0%{{transform:translateY(0)}}50%{{transform:translateY(-4px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation-play-state:paused!important}}.bug{{animation:none;transform:translateX(330px)}}}}
</style>
<path class="dash" d="M0 100H1320" stroke="{ground}" stroke-width="3" stroke-dasharray="32 12"/>
<text x="588" y="26" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="18" fill="{text}">PRs merged: {merged}</text>
<g class="hero" fill="{blue}" shape-rendering="crispEdges"><path d="M176 50h24v18h-24zM172 70h32v16h-32z"/><path d="M191 55h5v5h-5z" fill="{eye}"/><path class="l" d="M176 88h8v10h-8z"/><path class="r" d="M192 88h8v10h-8z"/></g>
<g class="bug" fill="{red}" shape-rendering="crispEdges"><path d="M6 83h22v12H6zM1 93h5v5H1zM14 93h5v5h-5zM28 93h5v5h-5zM0 78h5v5H0z"/></g>
</svg>
'''


def main():
    with open("README.md", encoding="utf-8") as f:
        text = f.read()
    rows, merged = table(pull_requests())
    block = f"<!-- oss:start -->\n{rows}\n<!-- oss:end -->"
    text = re.sub(r"<!-- oss:start -->.*?<!-- oss:end -->", lambda _: block, text, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(text)
    for name, dark in (("dark", True), ("light", False)):
        with open(f"assets/game-{name}.svg", "w", encoding="utf-8") as f:
            f.write(game_svg(merged, dark))


if __name__ == "__main__":
    main()
