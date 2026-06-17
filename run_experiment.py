from __future__ import annotations
import argparse
import csv
from pathlib import Path
from src.bfs import bfs_shortest_word_ladder
from src.dictionary import load_dictionary

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Menjalankan eksperimen BFS word ladder dari file CSV."
    )
    parser.add_argument(
        "--dictionary",
        required=True,
        help="Path ke file kamus.",
    )
    parser.add_argument(
        "--pairs",
        required=True,
        help="Path ke CSV pasangan kata. Kolom wajib: start,target.",
    )
    parser.add_argument(
        "--output",
        default="experiments/results.csv",
        help="Path output CSV hasil eksperimen.",
    )
    return parser

def read_pairs(path: str | Path) -> list[tuple[str, str]]:
    pairs_path = Path(path)

    if not pairs_path.exists():
        raise FileNotFoundError(f"File pasangan kata tidak ditemukan: {pairs_path}")

    pairs: list[tuple[str, str]] = []

    with pairs_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if "start" not in reader.fieldnames or "target" not in reader.fieldnames:
            raise ValueError("CSV harus memiliki kolom: start,target")

        for row in reader:
            start = row["start"].strip().lower()
            target = row["target"].strip().lower()
            if start and target:
                pairs.append((start, target))

    return pairs

def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    words = load_dictionary(args.dictionary)
    pairs = read_pairs(args.pairs)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "start",
        "target",
        "word_length",
        "found",
        "steps",
        "path",
        "visited_nodes",
        "execution_time_ms",
    ]

    with output_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for start, target in pairs:
            result = bfs_shortest_word_ladder(words, start, target)
            writer.writerow(
                {
                    "start": start,
                    "target": target,
                    "word_length": len(start) if len(start) == len(target) else "-",
                    "found": "yes" if result.found else "no",
                    "steps": result.steps if result.found else "-",
                    "path": " -> ".join(result.path) if result.found else "-",
                    "visited_nodes": result.visited_nodes,
                    "execution_time_ms": f"{result.execution_time_ms:.4f}",
                }
            )

    print(f"Hasil eksperimen disimpan ke: {output_path}")

if __name__ == "__main__":
    main()