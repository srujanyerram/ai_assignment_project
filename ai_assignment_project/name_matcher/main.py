
#!/usr/bin/env python3

"""
Name Matcher - simple CLI and module to find similar names from a list using SequenceMatcher.
Runs with Python 3 (no extra dependencies).
Usage:
  python main.py
  or import as a module:
    from name_matcher import matcher
    matcher.find_matches("Gita")
"""

from difflib import SequenceMatcher, get_close_matches
import argparse
import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "names_list.json")

def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower(), b.lower()).ratio() * 100

def find_matches(query: str, top_k: int = 10):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        names = json.load(f)
    scores = [(name, round(similarity(query, name), 2)) for name in names]
    scores.sort(key=lambda x: x[1], reverse=True)
    best = scores[0]
    return best, scores[:top_k]

def interactive():
    print("Name Matcher CLI (type 'exit' to quit)")
    while True:
        q = input("Enter name: ").strip()
        if not q or q.lower() in ("exit", "quit"):
            print("Goodbye!")
            break
        best, top = find_matches(q, top_k=10)
        print(f"Best match: {best[0]} (Score: {best[1]})")
        print("Top matches:")
        for i, (n, s) in enumerate(top, 1):
            print(f" {i}. {n} - {s}")
        print("-" * 30)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Name Matcher")
    parser.add_argument("--name", "-n", help="Name to search for. If omitted, starts interactive mode.")
    parser.add_argument("--top", "-k", type=int, default=10, help="Number of top matches to show.")
    args = parser.parse_args()
    if args.name:
        best, top = find_matches(args.name, top_k=args.top)
        print(f"Best match: {best[0]} (Score: {best[1]})")
        print("Top matches:")
        for i, (n, s) in enumerate(top, 1):
            print(f" {i}. {n} - {s}")
    else:
        interactive()
