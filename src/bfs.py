from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from time import perf_counter

from .dictionary import filter_words_by_length
from .graph import build_pattern_index, get_neighbors

@dataclass(frozen=True)
class SearchResult:
    found: bool
    path: list[str]
    steps: int
    visited_nodes: int
    execution_time_ms: float


def reconstruct_path(parent: dict[str, str | None], target: str) -> list[str]:
    path: list[str] = []
    current: str | None = target

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path


def bfs_shortest_word_ladder(
    words: set[str],
    start: str,
    target: str,
) -> SearchResult:
    start = start.lower().strip()
    target = target.lower().strip()

    start_time = perf_counter()

    if len(start) != len(target):
        end_time = perf_counter()
        return SearchResult(
            found=False,
            path=[],
            steps=-1,
            visited_nodes=0,
            execution_time_ms=(end_time - start_time) * 1000,
        )

    words_same_length = filter_words_by_length(words, len(start))

    if start not in words_same_length or target not in words_same_length:
        end_time = perf_counter()
        return SearchResult(
            found=False,
            path=[],
            steps=-1,
            visited_nodes=0,
            execution_time_ms=(end_time - start_time) * 1000,
        )

    pattern_index = build_pattern_index(words_same_length)

    queue: deque[str] = deque([start])
    visited: set[str] = {start}
    parent: dict[str, str | None] = {start: None}

    while queue:
        current = queue.popleft()

        if current == target:
            path = reconstruct_path(parent, target)
            end_time = perf_counter()
            return SearchResult(
                found=True,
                path=path,
                steps=len(path) - 1,
                visited_nodes=len(visited),
                execution_time_ms=(end_time - start_time) * 1000,
            )

        for neighbor in get_neighbors(current, pattern_index):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    end_time = perf_counter()
    return SearchResult(
        found=False,
        path=[],
        steps=-1,
        visited_nodes=len(visited),
        execution_time_ms=(end_time - start_time) * 1000,
    )