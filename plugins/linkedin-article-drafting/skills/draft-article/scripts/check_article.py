#!/usr/bin/env python3
"""Mechanical checks for an article's HTML. Usage: check_article.py article.html

FAIL lines must be fixed. REVIEW lines need a judgement.
Exit code 1 if anything failed.
"""
import html
import re
import sys

BANNED = ["passionate", "results-driven", "dynamic", "leverage", "synergy", "cutting-edge",
          "innovative", "game-changing", "seamless", "robust", "holistic", "unlock",
          "empower", "journey", "world-class"]
HIS_WORDS = ["incidentally", "delve deeper", "figured it out", "diligent"]
REVIEW_PHRASES = ["leading", "best", "legal services", "legal opinion", "law practice",
                  "here is where", "in today's", "it's not just", "it is not just",
                  "moreover", "furthermore", "crucial", "pivotal", "landscape"]
SIGN_OFF = [
    "AI can act. A person still has to answer for it.",
    "Oscar Ogbodo is a Nigeria-qualified lawyer and the founder of Lexamor Partners Ltd",
    "subscribe to Counsel in the Loop. My contact details are on my profile.",
    "This article is general information. It is not legal advice on your situation.",
]


def text_of(fragment):
    fragment = re.sub(r"</(h\d|p|li|ul|ol|div)>|<br\s*/?>", "\n", fragment)
    return html.unescape(re.sub(r"<[^>]+>", "", fragment))


def main(path):
    raw = open(path, encoding="utf-8").read()
    text = text_of(raw)
    body = re.split(r"<h3[^>]*>\s*Sources\s*</h3>", raw)[0]
    body_text = text_of(body)
    low = body_text.lower()
    fails, reviews = [], []

    h1 = [text_of(x).strip() for x in re.findall(r"<h1[^>]*>(.*?)</h1>", raw, re.S)]
    h2 = [text_of(x).strip() for x in re.findall(r"<h2[^>]*>(.*?)</h2>", raw, re.S)]
    if len(h1) != 1:
        fails.append("Need exactly one h1 title")
    if len(h2) < 4:
        fails.append("Fewer than four h2 headings")
    for h in h2:
        if h.endswith("?"):
            fails.append("Question heading: " + h)
    if "Over to you" not in h2:
        fails.append("Missing 'Over to you'")
    if "Keep counsel in the loop" not in h2:
        fails.append("Missing 'Keep counsel in the loop'")
    if "at a glance" not in low:
        fails.append("Missing 'At a glance'")
    if body == raw:
        fails.append("Missing 'Sources' h3")
    elif "<a " not in raw[len(body):]:
        fails.append("Sources have no links")
    for line in SIGN_OFF:
        if line not in text:
            fails.append("Sign-off line missing or changed: " + line)
    for ch, name in (("—", "em dash"), ("–", "en dash")):
        if ch in body_text:
            fails.append("Contains an " + name)
    if re.search("[‘’“”]", body_text):
        fails.append("Curly quotation marks")
    for word in BANNED:
        if re.search(r"\b" + re.escape(word) + r"\w{0,2}\b", low):
            fails.append("Banned word: " + word)
    if "google.com/url" in raw:
        fails.append("Gmail redirect link; use the original address")
    if re.search(r"\[(add|check|todo|insert)\b", low):
        fails.append("Placeholder left in the article")

    used = sum(len(re.findall(r"\b" + re.escape(w), low)) for w in HIS_WORDS)
    if used > 2:
        reviews.append("Oscar's signature words used %d times (limit 2)" % used)
    for phrase in REVIEW_PHRASES:
        if re.search(r"\b" + re.escape(phrase) + r"\b", low):
            reviews.append("Check use of: " + phrase)
    if re.search(r"\bthe commission\b", low):
        reviews.append("'the Commission': make sure it cannot mean two bodies")
    words = len(body_text.split())
    if not 1000 <= words <= 1450:
        reviews.append("Length %d words including sign-off (usual range 1,050 to 1,350)" % words)

    print("Title:", h1[0] if h1 else "none")
    print("Words before Sources:", words)
    for f in fails:
        print("FAIL", f)
    for r in reviews:
        print("REVIEW", r)
    if not fails:
        print("PASS: no mechanical failures")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
