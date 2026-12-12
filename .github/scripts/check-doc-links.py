"""Check Markdown file paths, GitHub-style heading anchors, and HTTP links."""

import re
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
DESTINATION = r"<([^>]+)>|([^\s)]+)"
LINK = re.compile(r"\]\((?:" + DESTINATION + r")")
REFERENCE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s+(?:" + DESTINATION + r")")
AUTOLINK = re.compile(r"<(https?://[^>\s]+)>")
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$")
INLINE_CODE = re.compile(r"(`+).*?\1(?!`)")


def markdown_lines(path):
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = FENCE.match(line)
        if match:
            marker, suffix = match.groups()
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not suffix.strip():
                fence = None
            continue
        if fence is None:
            yield number, line


@cache
def anchors(path):
    result = set()
    counts = Counter()
    for _, line in markdown_lines(path):
        match = HEADING.match(line)
        if not match:
            continue
        title = LINK.sub("]", match[1]).replace("&amp;", "&").lower()
        base = "".join(c for c in title if c.isalnum() or c in " _-").replace(" ", "-")
        slug = base
        while slug in result:
            counts[base] += 1
            slug = f"{base}-{counts[base]}"
        result.add(slug)
    return result


def check_http(url):
    try:
        with urlopen(Request(url, headers={"User-Agent": "tili-doc-link-check"}), timeout=12):
            return None, None
    except HTTPError as error:
        if error.code in {401, 403, 429} or error.code >= 500:
            return "warning", f"HTTP {error.code} prevented verification"
        return "error", f"HTTP {error.code}"
    except (URLError, TimeoutError) as error:
        return "warning", f"network prevented verification ({error})"


def main():
    files = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "*.md"], cwd=ROOT, text=True
    ).split("\0")
    errors = []
    remote = defaultdict(set)
    local_count = 0
    for name in filter(None, files):
        source = ROOT / name
        for number, line in markdown_lines(source):
            text = INLINE_CODE.sub("", line)
            links = set()
            for pattern in (LINK, REFERENCE, AUTOLINK):
                links.update(next(group for group in match.groups() if group) for match in pattern.finditer(text))
            for link in sorted(links):
                location = f"{name}:{number}"
                url = urlsplit(link)
                if url.scheme in {"https", "http"}:
                    remote[url._replace(fragment="").geturl()].add(location)
                elif not url.scheme and not url.netloc:
                    local_count += 1
                    path = unquote(url.path)
                    target = source.parent / path if path else source
                    if path.startswith("/"):
                        target = ROOT / path.lstrip("/")
                    target = target.resolve()
                    if not target.is_relative_to(ROOT) or not target.exists():
                        errors.append(f"{location}: missing path {link}")
                    elif url.fragment and target.suffix.lower() == ".md" and unquote(url.fragment) not in anchors(target):
                        errors.append(f"{location}: missing heading {link}")
    with ThreadPoolExecutor(max_workers=8) as executor:
        for url, (level, message) in zip(remote, executor.map(check_http, remote)):
            if message is None:
                continue
            detail = f"{', '.join(sorted(remote[url]))}: {url}: {message}"
            if level == "error":
                errors.append(detail)
            else:
                print(f"Warning: {detail}")
    print(f"Checked {local_count} local references and {len(remote)} unique HTTP targets.")
    for error in errors:
        print(f"Error: {error}")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
