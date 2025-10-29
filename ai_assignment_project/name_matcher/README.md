
# Name Matcher

Simple name-matching system using Python's standard library (`difflib.SequenceMatcher`).

## Features
- Contains a sample list of 30+ names.
- Finds best match and ranked list of matches with similarity scores.
- Zero external dependencies.

## How to run
```bash
cd name_matcher
python3 main.py           # interactive mode
python3 main.py -n Gita   # single query
```

## Use as a module
```py
from name_matcher import main as nm
best, top = nm.find_matches("Gita", top_k=5)
print(best, top)
```

