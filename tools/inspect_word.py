#!/usr/bin/env python3
"""Inspect Yoshogu words: stress placement, syllabification, and root decomposition."""

from __future__ import annotations

import sys

from yoshogu_lib import (
    build_maps,
    check_orthography,
    compose_roots,
    decompose_word,
    load_lexicon,
    syllabify_and_stress,
)


def format_stress(sylls: list[str], stress_idx: int) -> str:
    """Format syllables with primary stress uppercased."""
    return "-".join(s.upper() if i == stress_idx else s for i, s in enumerate(sylls))


def inspect_word(raw_word: str) -> int:
    word = raw_word.strip().lower()
    lexicon = load_lexicon()
    all_words, single_roots = build_maps(lexicon)

    ortho_errs = check_orthography(word)
    sylls, stress_idx = syllabify_and_stress(word, single_roots)
    decomps = decompose_word(word, single_roots)

    print(f"Word       : {word}")
    print(f"Orthography: {'OK' if not ortho_errs else '; '.join(ortho_errs)}")
    print(f"Syllables  : {sylls}")
    print(f"Stress     : {format_stress(sylls, stress_idx)}")

    if word in all_words:
        entry = all_words[word]
        print(f"Lexicon    : {entry['kanji']} [{entry['category']}] ({'/'.join(entry['pos'])})")
        print(f"Meaning EN : {entry['en']}")
        print(f"Meaning JA : {entry['ja']}")
        if entry.get("original_reading"):
            print(f"Origin     : {entry['original_reading']} [{entry.get('source', '')}]")
        if entry.get("roots"):
            root_details = [f"{r}({single_roots[r]['kanji']})" for r in entry["roots"]]
            print(f"Roots      : {' + '.join(root_details)}")
    elif decomps:
        print("Lexicon    : (Not registered as fixed entry, valid root decomposition found)")
        for seq in decomps[:3]:
            canonical = compose_roots(seq)
            root_details = [f"{r}({single_roots[r]['kanji']}: {single_roots[r]['en']})" for r in seq]
            print(f"  Candidate: {canonical} = {' + '.join(root_details)}")
    else:
        print("Lexicon    : Unknown word (not registered and cannot decompose into current roots)")
    return 0


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 tools/inspect_word.py <word> [<word2> ...]")
        return 1
    for i, arg in enumerate(sys.argv[1:]):
        if i > 0:
            print("-" * 50)
        inspect_word(arg)
    return 0


if __name__ == "__main__":
    sys.exit(main())
