from src.bfs import bfs_shortest_word_ladder
from src.dictionary import load_dictionary

DEFAULT_DICTIONARY = "data/kamus_indonesia.txt"

def read_input(label: str, default: str | None = None) -> str:
    """Membaca input dari pengguna."""
    if default is None:
        return input(f"{label}: ").strip().lower()

    value = input(f"{label} [{default}]: ").strip()
    return value if value else default

def main() -> None:
    print("Pencarian Transformasi Kata Terpendek dengan BFS")
    print("-" * 52)

    dictionary_path = read_input("File kamus", DEFAULT_DICTIONARY)

    try:
        words = load_dictionary(dictionary_path)
    except FileNotFoundError:
        print(f"File kamus tidak ditemukan: {dictionary_path}")
        return

    print(f"Kamus dimuat: {len(words)} kata")
    print()

    start = read_input("Kata awal")
    target = read_input("Kata tujuan")

    if len(start) != len(target):
        print()
        print("Pencarian gagal.")
        print("Kata awal dan kata tujuan harus memiliki panjang yang sama.")
        return

    if start not in words:
        print()
        print(f"Pencarian gagal. Kata awal '{start}' tidak ada di kamus.")
        return

    if target not in words:
        print()
        print(f"Pencarian gagal. Kata tujuan '{target}' tidak ada di kamus.")
        return

    result = bfs_shortest_word_ladder(words, start, target)

    print()
    print("Hasil pencarian")
    print("-" * 52)

    if result.found:
        print(f"Path                : {' -> '.join(result.path)}")
        print(f"Jumlah transformasi : {result.steps}")
        print(f"Jumlah kata path    : {len(result.path)}")
    else:
        print("Path                : tidak ditemukan")
        print("Jumlah transformasi : -")
        print("Jumlah kata path    : -")

    print(f"Node dikunjungi     : {result.visited_nodes}")
    print(f"Waktu eksekusi      : {result.execution_time_ms:.4f} ms")

if __name__ == "__main__":
    main()