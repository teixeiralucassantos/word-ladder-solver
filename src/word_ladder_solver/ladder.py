"""Word ladder solving, built from scratch: finds the shortest
sequence of single-letter transformations that turns a start word
into an end word, where every intermediate word must appear in a
given word list. Solved via breadth-first search - BFS explores
every word reachable in k transformations before moving on to
k+1, which is exactly what guarantees the first time the end word
is reached, it's been reached by the shortest possible path."""

from __future__ import annotations

from collections import deque

__all__ = ["shortest_transformation", "neighbors_one_letter_apart"]


def neighbors_one_letter_apart(word: str, word_set: set[str]) -> list[str]:
    """Every word in `word_set` that differs from `word` by
    changing exactly one letter (same length, same positions
    except one)."""
    neighbors = []
    for position in range(len(word)):
        for letter in "abcdefghijklmnopqrstuvwxyz":
            if letter == word[position]:
                continue
            candidate = word[:position] + letter + word[position + 1 :]
            if candidate in word_set:
                neighbors.append(candidate)
    return neighbors


def shortest_transformation(start: str, end: str, word_list: list[str]) -> list[str] | None:
    """The shortest sequence of words, starting at `start` and
    ending at `end`, where each consecutive pair differs by exactly
    one letter and every word after `start` appears in
    `word_list` - or `None` if no such sequence exists.

    `start` itself does not need to be in `word_list`; `end` does,
    since a transformation sequence that never actually reaches a
    word in the allowed list wouldn't be a valid ladder.
    """
    word_set = set(word_list)
    if end not in word_set:
        return None
    if start == end:
        return [start]

    # Each word is only ever enqueued once, the first time it's
    # discovered - since BFS explores shorter paths before longer
    # ones, the first path to reach any given word is guaranteed to
    # be one of the shortest possible paths to it, so there's never
    # a reason to revisit it with a longer path later.
    visited = {start}
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        current = path[-1]

        for neighbor in neighbors_one_letter_apart(current, word_set):
            if neighbor in visited:
                continue
            new_path = path + [neighbor]
            if neighbor == end:
                return new_path
            visited.add(neighbor)
            queue.append(new_path)

    return None
