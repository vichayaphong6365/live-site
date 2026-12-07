#!/usr/bin/env python
"""Internal duplicate-content check between our own articles.

    python tools/dup_check.py            # TH + EN, all posts
    python tools/dup_check.py --th       # Thai only

Thai has no word boundaries, so Thai is compared with character shingles;
English with word shingles. Reports containment (share of the shorter text
that also appears in the other) above the threshold.
"""

import argparse
import itertools
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"
THRESHOLD = 0.05  # 5% of the shorter article repeated elsewhere = worth a look


def plain(html: str) -> str:
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S)
    return re.sub(r"<[^>]+>", " ", html)


def th_shingles(text: str, n: int = 16) -> set:
    t = re.sub(r"[\s\u00a0]+", "", text)
    t = re.sub(r"[^\u0e00-\u0e7fa-zA-Z0-9]", "", t)
    return {t[i:i + n] for i in range(max(0, len(t) - n + 1))}


def en_shingles(text: str, n: int = 8) -> set:
    words = re.findall(r"[a-z0-9']+", text.lower())
    return {" ".join(words[i:i + n]) for i in range(max(0, len(words) - n + 1))}


def load(kind):
    docs = {}
    for f in sorted(POSTS.glob("*.%s.html" % kind)):
        docs[f.stem.rsplit(".", 1)[0]] = plain(f.read_text(encoding="utf-8"))
    return docs


def compare(docs, shingle_fn, label):
    names = list(docs)
    sets = {k: shingle_fn(v) for k, v in docs.items()}
    rows = []
    for a, b in itertools.combinations(names, 2):
        A, B = sets[a], sets[b]
        if not A or not B:
            continue
        inter = len(A & B)
        contain = inter / min(len(A), len(B))
        if contain >= THRESHOLD:
            sample = sorted(A & B)[0]
            rows.append((contain, a, b, sample))
    rows.sort(reverse=True)
    print("== %s ==" % label)
    if not rows:
        print("  no pair above %.0f%%" % (THRESHOLD * 100))
    for contain, a, b, sample in rows[:12]:
        print("  %5.1f%%  %s  <->  %s" % (contain * 100, a, b))
        print("          e.g. %s" % sample[:80].replace("\n", " "))
    print()
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--th", action="store_true")
    ap.add_argument("--en", action="store_true")
    args = ap.parse_args()
    do_th = args.th or not args.en
    do_en = args.en or not args.th

    if do_th:
        compare(load("th"), th_shingles, "Thai (16-char shingles)")
    if do_en:
        compare(load("en"), en_shingles, "English (8-word shingles)")


if __name__ == "__main__":
    main()
