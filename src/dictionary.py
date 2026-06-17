from __future__ import annotations
import re
from pathlib import Path

_WORD_PATTERN = re.compile(r"^[a-z]+$")

def normalize_word(word: str) -> str:
    return word.strip().lower()

def is_valid_word(word: str) -> bool:
    """Memeriksa apakah kata hanya berisi huruf a-z."""
    return bool(_WORD_PATTERN.fullmatch(word))

def load_dictionary(path: str | Path) -> set[str]:
    dictionary_path = Path(path)

    if not dictionary_path.exists():
        raise FileNotFoundError(f"File kamus tidak ditemukan: {dictionary_path}")

    words: set[str] = set()

    with dictionary_path.open("r", encoding="utf-8") as file:
        for line in file:
            word = normalize_word(line)
            if word and is_valid_word(word):
                words.add(word)

    return words

def filter_words_by_length(words: set[str], length: int) -> set[str]:
    return {word for word in words if len(word) == length}