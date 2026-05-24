import os
import requests

TOKEN = os.environ.get("GITHUB_TOKEN")
HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github+json",
}

def fetch_all_starred():
    repos = []
    page = 1
    while True:
        resp = requests.get(
            "https://api.github.com/user/starred",
            headers=HEADERS,
            params={"per_page": 100, "page": page},
        )
        resp.raise_for_status()
        data = resp.json()
        if not data:
            break
        repos.extend(data)
        print(f"Page {page}: fetched {len(data)} repos (total so far: {len(repos)})")
        page += 1
    return repos

def build_markdown(repos):
    grouped = {}
    for r in repos:
        lang = r.get("language") or "Other"
        grouped.setdefault(lang, []).append({
            "full_name": r["full_name"],
            "description": r.get("description") or "",
            "stars": r["stargazers_count"],
            "url": r["html_url"],
        })

    for lang in grouped:
        grouped[lang].sort(key=lambda x: x["full_name"].lower())

    sorted_langs = sorted(grouped.keys(), key=lambda x: (x == "Other", x.lower()))

    lines = ["# Starred GitHub Repositories\n"]
    lines.append(f"_Total: {len(repos)} repositories_\n")

    for lang in sorted_langs:
        lines.append(f"\n## {lang}\n")
        for repo in grouped[lang]:
            desc = f" — {repo['description']}" if repo["description"] else ""
            lines.append(
                f"- [{repo['full_name']}]({repo['url']}){desc} ⭐ {repo['stars']:,}"
            )

    return "\n".join(lines) + "\n"

def main():
    if not TOKEN:
        raise SystemExit("GITHUB_TOKEN environment variable not set.")
    print("Fetching starred repositories...")
    repos = fetch_all_starred()
    print(f"\nTotal starred repos: {len(repos)}")
    md = build_markdown(repos)
    out_path = os.path.join(os.path.dirname(__file__), "starred-repos.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"\nWrote {out_path}")

if __name__ == "__main__":
    main()
