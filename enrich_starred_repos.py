import os
import re
import base64
import json
import time
import requests

TOKEN = os.environ.get("GITHUB_TOKEN")
HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github+json",
}
CACHE_FILE = "readme_cache.json"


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
        page += 1
    return repos


def fetch_readme_text(owner, repo):
    try:
        resp = requests.get(
            f"https://api.github.com/repos/{owner}/{repo}/readme",
            headers=HEADERS,
            timeout=15,
        )
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        raw = base64.b64decode(resp.json()["content"]).decode("utf-8", errors="replace")
        return raw
    except Exception:
        return None


BADGE_RE = re.compile(r"!\[.*?\]\(.*?\)")
EMPTY_LINK_RE = re.compile(r"\[\s*\]\([^)]*\)")  # bare [](...) badge links
LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
HTML_TAG_RE = re.compile(r"<[^>]+>")
SHIELD_RE = re.compile(r"https?://img\.shields\.io[^\s)]*")


def extract_summary(text, max_chars=350):
    if not text:
        return None

    lines = text.splitlines()
    paragraphs = []
    current = []

    for line in lines:
        # Strip badges and HTML
        line = BADGE_RE.sub("", line)
        line = EMPTY_LINK_RE.sub("", line)
        line = HTML_TAG_RE.sub("", line)
        line = SHIELD_RE.sub("", line)
        # Collapse inline links to their label text
        line = LINK_RE.sub(r"\1", line)
        line = line.strip()

        # Skip pure heading lines
        if re.match(r"^#{1,6}\s", line):
            if current:
                paragraphs.append(" ".join(current))
                current = []
            continue

        # Skip lines that look like table rows or horizontal rules
        if re.match(r"^[-|=]{3,}$", line):
            continue

        # Skip lines made entirely of punctuation/symbols (badge debris)
        if line and re.match(r"^[\s\W]+$", line):
            continue

        if line:
            current.append(line)
        else:
            if current:
                paragraphs.append(" ".join(current))
                current = []

    if current:
        paragraphs.append(" ".join(current))

    # Find the first paragraph with enough real words
    for para in paragraphs:
        words = para.split()
        if len(words) >= 6:
            summary = para
            if len(summary) > max_chars:
                # Truncate at sentence boundary if possible
                cut = summary[:max_chars]
                last_dot = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
                if last_dot > max_chars // 2:
                    summary = summary[: last_dot + 1]
                else:
                    summary = cut.rstrip() + "…"
            return summary

    return None


def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE) as f:
            return json.load(f)
    return {}


def save_cache(cache):
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f, indent=2)


def build_markdown(repos, summaries):
    grouped = {}
    for r in repos:
        lang = r.get("language") or "Other"
        grouped.setdefault(lang, []).append({
            "full_name": r["full_name"],
            "description": r.get("description") or "",
            "stars": r["stargazers_count"],
            "url": r["html_url"],
            "summary": summaries.get(r["full_name"]),
        })

    for lang in grouped:
        grouped[lang].sort(key=lambda x: x["full_name"].lower())

    sorted_langs = sorted(grouped.keys(), key=lambda x: (x == "Other", x.lower()))

    total = sum(len(v) for v in grouped.values())
    lines = [
        "# Starred GitHub Repositories\n",
        f"_Total: {total} repositories_\n",
    ]

    for lang in sorted_langs:
        lines.append(f"\n## {lang}\n")
        for repo in grouped[lang]:
            desc = f" — {repo['description']}" if repo["description"] else ""
            lines.append(f"- [{repo['full_name']}]({repo['url']}){desc} ⭐ {repo['stars']:,}")
            if repo["summary"]:
                lines.append(f"  > {repo['summary']}")

    return "\n".join(lines) + "\n"


def main():
    if not TOKEN:
        raise SystemExit("GITHUB_TOKEN environment variable not set.")

    print("Fetching starred repositories...")
    repos = fetch_all_starred()
    print(f"Total: {len(repos)} repos\n")

    cache = load_cache()
    total = len(repos)

    for i, r in enumerate(repos, 1):
        full_name = r["full_name"]
        if full_name in cache:
            print(f"[{i}/{total}] {full_name} (cached)")
            continue

        owner, repo = full_name.split("/", 1)
        text = fetch_readme_text(owner, repo)
        summary = extract_summary(text)
        cache[full_name] = summary
        status = "ok" if summary else "no summary"
        print(f"[{i}/{total}] {full_name} — {status}")

        # Save progress every 10 repos
        if i % 10 == 0:
            save_cache(cache)

        # Be polite to the API
        time.sleep(0.3)

    save_cache(cache)
    print("\nBuilding markdown...")
    md = build_markdown(repos, cache)
    out = "starred-repos.md"
    with open(out, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"Written: {out}")


if __name__ == "__main__":
    main()
