#!/usr/bin/env python3
"""Automated consistency validator for Yoshogu lexicon and corpus."""

from __future__ import annotations

import sys
from collections import defaultdict

from yoshogu_lib import (
    build_maps,
    check_orthography,
    compose_roots,
    decompose_word,
    load_corpus,
    load_lexicon,
    tokenize_sentence,
)


def validate_lexicon(lexicon: dict) -> tuple[list[str], list[str]]:
    """Validate lexicon entries for orthography, uniqueness, and compound consistency."""
    errors: list[str] = []
    warnings: list[str] = []
    entries = lexicon.get("entries", [])
    if not entries:
        return ["Lexicon contains no entries."], warnings

    seen_words: dict[str, dict] = {}
    seen_single_kanji: dict[str, list[str]] = defaultdict(list)
    _, single_roots = build_maps(lexicon)

    required_base = {"word", "kanji", "category", "pos", "en", "ja"}
    for idx, entry in enumerate(entries):
        missing = required_base - set(entry.keys())
        if missing:
            errors.append(f"Entry #{idx} missing keys: {sorted(missing)}")
            continue

        word = entry["word"]
        cat = entry["category"]
        errors.extend(check_orthography(word))

        if word in seen_words:
            errors.append(f"Duplicate word '{word}' ({seen_words[word]['kanji']} vs {entry['kanji']})")
        seen_words[word] = entry

        if cat == "compound":
            roots = entry.get("roots")
            if not roots or not isinstance(roots, list) or len(roots) < 2:
                errors.append(f"Compound '{word}' must define a 'roots' list of length >= 2")
                continue
            unknown_roots = [r for r in roots if r not in single_roots]
            if unknown_roots:
                errors.append(f"Compound '{word}' references unknown roots: {unknown_roots}")
                continue
            expected = compose_roots(roots)
            if expected != word:
                errors.append(
                    f"Compound '{word}' does not match canonical root composition '{expected}' from {roots}"
                )
        elif cat == "language_name":
            for meta_key in ("source", "original_reading"):
                if not entry.get(meta_key):
                    errors.append(f"Language name '{word}' ({entry['kanji']}) missing '{meta_key}'")
        else:
            for meta_key in ("source", "original_reading"):
                if not entry.get(meta_key):
                    errors.append(f"Root '{word}' ({entry['kanji']}) missing '{meta_key}'")
            seen_single_kanji[entry["kanji"]].append(word)

    for kanji, words in seen_single_kanji.items():
        if len(words) > 1:
            warnings.append(f"Kanji '{kanji}' has multiple single-morpheme entries: {words}")

    return errors, warnings


def validate_corpus(corpus: dict, lexicon: dict) -> tuple[list[str], list[str]]:
    """Validate corpus sentences against Yoshogu orthography and lexicon."""
    errors: list[str] = []
    warnings: list[str] = []
    all_words, single_roots = build_maps(lexicon)
    examples = corpus.get("examples", [])

    for ex in examples:
        ex_id = ex.get("id", "<unknown>")
        for key in ("id", "yoshogu", "gloss", "en", "ja"):
            if not ex.get(key):
                errors.append(f"Example '{ex_id}' missing '{key}'")
        tokens = tokenize_sentence(ex.get("yoshogu", ""))
        for tok in tokens:
            ortho_errs = check_orthography(tok)
            for err in ortho_errs:
                errors.append(f"[{ex_id}] {err}")
            if tok not in all_words:
                decomps = decompose_word(tok, single_roots)
                if not decomps:
                    errors.append(f"[{ex_id}] Unknown word '{tok}' (not in lexicon and cannot decompose into roots)")
                else:
                    warnings.append(f"[{ex_id}] Ad-hoc compound '{tok}' resolved as {decomps[0]} (consider adding to lexicon)")
    return errors, warnings


def main() -> int:
    lexicon = load_lexicon()
    corpus = load_corpus()

    lex_errors, lex_warnings = validate_lexicon(lexicon)
    corp_errors, corp_warnings = validate_corpus(corpus, lexicon)

    all_errors = lex_errors + corp_errors
    all_warnings = lex_warnings + corp_warnings

    entries = lexicon.get("entries", [])
    n_func = sum(1 for e in entries if e.get("category") == "function")
    n_prim = sum(1 for e in entries if e.get("category") == "primitive")
    n_comp = sum(1 for e in entries if e.get("category") == "compound")
    n_name = sum(1 for e in entries if e.get("category") == "language_name")
    n_ex = len(corpus.get("examples", []))

    print(f"Yoshogu Validator Summary:")
    print(
        f"  Lexicon: {len(entries)} entries "
        f"({n_func} function, {n_prim} primitives, {n_comp} compounds, {n_name} language_name)"
    )
    print(f"  Corpus : {n_ex} examples")

    if all_warnings:
        print("\nWarnings:")
        for w in all_warnings:
            print(f"  [WARN] {w}")

    if all_errors:
        print("\nErrors:")
        for err in all_errors:
            print(f"  [ERR]  {err}")
        return 1

    print("\nStatus: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
