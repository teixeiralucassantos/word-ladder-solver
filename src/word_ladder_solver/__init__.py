"""Shortest word-transformation path via breadth-first search, built from scratch."""

from .ladder import neighbors_one_letter_apart, shortest_transformation

__version__ = "0.1.0"

__all__ = ["shortest_transformation", "neighbors_one_letter_apart"]
