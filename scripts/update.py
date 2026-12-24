"""Refresh the profile README: the open source table."""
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
    return "\n".join(head + [r for _, r in rows])


def main():
    with open("README.md", encoding="utf-8") as f:
        text = f.read()
    block = f"<!-- oss:start -->\n{table(pull_requests())}\n<!-- oss:end -->"
    text = re.sub(r"<!-- oss:start -->.*?<!-- oss:end -->", lambda _: block, text, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
