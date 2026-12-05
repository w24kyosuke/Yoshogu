"""Shared utilities for Yoshogu phonology, orthography, lexicon, and compound analysis."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
LEXICON_PATH = ROOT_DIR / "lexicon" / "lexicon.json"
CORPUS_PATH = ROOT_DIR / "corpus" / "examples.json"

VOWELS = set("aeiou")
ALLOWED_CHARS = set("abcdefghijklmnopqrstuvwxyz-")
FORBIDDEN_SOLO_CHARS = set("qvx")
DIGRAPH_COLLISIONS = {
    ("n", "y"): "ny",
    ("s", "h"): "sh",
    ("c", "h"): "ch",
    ("t", "s"): "ts",
    ("n", "g"): "ng",
}
DIPHTHONGS = {"ai", "ei", "oi", "au", "eu", "ia", "ie", "io", "iu", "ua", "ue", "uo"}


def load_lexicon(path: Path = LEXICON_PATH) -> dict:
    """Load the JSON lexicon file."""
    return json.loads(path.read_text(encoding="utf-8"))


def load_corpus(path: Path = CORPUS_PATH) -> dict:
    """Load the JSON corpus file."""
    return json.loads(path.read_text(encoding="utf-8"))


def build_maps(lexicon: dict) -> tuple[dict[str, dict], dict[str, dict]]:
    """Return (all_words_map, single_root_map)."""
    all_words: dict[str, dict] = {}
    single_roots: dict[str, dict] = {}
    for entry in lexicon.get("entries", []):
        word = entry["word"]
        all_words[word] = entry
        if entry.get("category") in {"function", "primitive"}:
            single_roots[word] = entry
    return all_words, single_roots


def check_orthography(word: str) -> list[str]:
    """Validate Yoshogu 26-letter ASCII + minimal-hyphen orthography rules."""
    errors: list[str] = []
    if not word:
        return ["empty word"]
    bad_chars = set(word) - ALLOWED_CHARS
    if bad_chars:
        errors.append(f"disallowed characters {sorted(bad_chars)} in '{word}'")
    if word.startswith("-") or word.endswith("-") or "--" in word:
        errors.append(f"malformed hyphen placement in '{word}'")
    for ch in FORBIDDEN_SOLO_CHARS:
        if ch in word:
            errors.append(f"forbidden letter '{ch}' in '{word}'")
    for idx, ch in enumerate(word):
        if ch == "c" and (idx + 1 >= len(word) or word[idx + 1] != "h"):
            errors.append(f"standalone 'c' (only 'ch' allowed) in '{word}'")
    for seg in word.split("-"):
        if not any(c in VOWELS for c in seg):
            errors.append(f"segment '{seg}' has no vowel in '{word}'")
    return errors


def needs_hyphen(left_root: str, right_root: str) -> str | None:
    """Return collision reason if joining left_root + right_root without '-' is ambiguous."""
    pair = (left_root[-1], right_root[0])
    if pair in DIGRAPH_COLLISIONS:
        return f"digraph:{DIGRAPH_COLLISIONS[pair]}"
    if left_root[-1] == right_root[0]:
        return f"geminate:{left_root[-1]}{right_root[0]}"
    return None


def compose_roots(roots: list[str]) -> str:
    """Join roots into a Yoshogu compound word, inserting '-' only at digraph-collision boundaries."""
    if not roots:
        return ""
    parts = [roots[0]]
    for nxt in roots[1:]:
        prev = parts[-1]
        if needs_hyphen(prev, nxt):
            parts.append("-")
        parts.append(nxt)
    return "".join(parts)


def _partition_segment(segment: str, single_roots: dict[str, dict]) -> list[list[str]]:
    """Find all valid decompositions of a hyphen-free segment into single roots."""
    memo: dict[int, list[list[str]]] = {}

    def solve(pos: int) -> list[list[str]]:
        if pos == len(segment):
            return [[]]
        if pos in memo:
            return memo[pos]
        results: list[list[str]] = []
        for end in range(pos + 1, len(segment) + 1):
            chunk = segment[pos:end]
            if chunk in single_roots:
                for tail in solve(end):
                    if tail and needs_hyphen(chunk, tail[0]):
                        continue
                    results.append([chunk, *tail])
        memo[pos] = results
        return results

    return solve(0)


def decompose_word(word: str, single_roots: dict[str, dict]) -> list[list[str]]:
    """Decompose a word (possibly hyphenated) into sequences of registered single roots."""
    segments = word.split("-")
    seg_solutions = [_partition_segment(seg, single_roots) for seg in segments]
    if any(not sols for sols in seg_solutions):
        return []

    combined: list[list[str]] = [[]]
    for idx, sols in enumerate(seg_solutions):
        next_combined: list[list[str]] = []
        for prefix in combined:
            for sol in sols:
                if idx > 0 and prefix and not needs_hyphen(prefix[-1], sol[0]):
                    # Hyphen only allowed where boundary causes digraph ambiguity
                    continue
                next_combined.append([*prefix, *sol])
        combined = next_combined
    return combined


def root_syllables(root: str) -> list[str]:
    """Split a single morpheme into syllables using Yoshogu 5-vowel phonology."""
    # Scan vowel nuclei; split hiatus pairs like 'oe' or multi-vowel non-diphthongs.
    syllables: list[str] = []
    i = 0
    n = len(root)
    buf = ""
    while i < n:
        ch = root[i]
        if ch not in VOWELS:
            buf += ch
            i += 1
            continue

        # Vowel nucleus start
        if i + 1 < n and root[i + 1] in VOWELS and root[i : i + 2] in DIPHTHONGS:
            nuc = root[i : i + 2]
            i += 2
        else:
            nuc = ch
            i += 1

        # Attach coda consonants before next vowel (keeping last onset consonant for next syllable)
        cons_start = i
        while i < n and root[i] not in VOWELS:
            i += 1
        coda_and_next_onset = root[cons_start:i]

        if i == n:
            # Word-final coda attaches to current syllable
            syllables.append(buf + nuc + coda_and_next_onset)
            buf = ""
        elif not coda_and_next_onset:
            # Hiatus (another vowel follows immediately)
            syllables.append(buf + nuc)
            buf = ""
        else:
            # Keep last consonant (or digraph onset) for next syllable
            split_at = max(0, len(coda_and_next_onset) - 1)
            if len(coda_and_next_onset) >= 2 and coda_and_next_onset[-2:] in {"sh", "ch", "ny", "ts", "ky", "gy", "hy", "py", "ry", "my", "by", "gw", "kw", "hw"}:
                split_at = len(coda_and_next_onset) - 2
            syllables.append(buf + nuc + coda_and_next_onset[:split_at])
            buf = coda_and_next_onset[split_at:]

    if buf:
        if syllables:
            syllables[-1] += buf
        else:
            syllables.append(buf)
    return syllables


def syllabify_and_stress(word: str, single_roots: dict[str, dict]) -> tuple[list[str], int]:
    """Return (syllables, stressed_syllable_index) under Spanish-aligned stress rules."""
    decomps = decompose_word(word, single_roots)
    if decomps:
        sylls: list[str] = []
        for root in decomps[0]:
            sylls.extend(root_syllables(root))
    else:
        sylls = []
        for seg in word.split("-"):
            sylls.extend(root_syllables(seg))

    if len(sylls) <= 1:
        return sylls, 0

    clean = word.replace("-", "")
    if clean[-1] in VOWELS or clean[-1] in {"n", "s"}:
        stress_idx = len(sylls) - 2
    else:
        stress_idx = len(sylls) - 1
    return sylls, stress_idx


def tokenize_sentence(sentence: str) -> list[str]:
    """Extract lowercase word tokens from a Yoshogu sentence."""
    cleaned = re.sub(r"[,\.\?\!\:\;\(\)\"']", " ", sentence)
    return [tok.lower() for tok in cleaned.split() if tok.strip()]
