from __future__ import annotations

from collections import defaultdict

def differ_by_one_letter(word_a: str, word_b: str) -> bool:
    if len(word_a) != len(word_b):
        return False

    difference_count = 0

    for char_a, char_b in zip(word_a, word_b):
        if char_a != char_b:
            difference_count += 1
            if difference_count > 1:
                return False

    return difference_count == 1

def build_pattern_index(words: set[str]) -> dict[str, list[str]]:
    pattern_index: dict[str, list[str]] = defaultdict(list)

    for word in words:
        for i in range(len(word)):
            pattern = word[:i] + "*" + word[i + 1 :]
            pattern_index[pattern].append(word)

    return dict(pattern_index)

def get_neighbors(word: str, pattern_index: dict[str, list[str]]) -> set[str]:
    neighbors: set[str] = set()

    for i in range(len(word)):
        pattern = word[:i] + "*" + word[i + 1 :]
        for candidate in pattern_index.get(pattern, []):
            if candidate != word:
                neighbors.add(candidate)

    return neighbors