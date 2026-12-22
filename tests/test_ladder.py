import random

from word_ladder_solver import neighbors_one_letter_apart, shortest_transformation


def _is_valid_ladder(path, word_list, start, end):
    if path is None:
        return True
    if path[0] != start or path[-1] != end:
        return False
    for word in path[1:]:
        if word not in word_list:
            return False
    for a, b in zip(path, path[1:]):
        if len(a) != len(b):
            return False
        if sum(1 for x, y in zip(a, b) if x != y) != 1:
            return False
    return True


class TestNeighborsOneLetterApart:
    def test_finds_every_single_letter_variant_present_in_the_word_set(self):
        word_set = {"hot", "dot", "lot", "cot", "cat"}
        assert set(neighbors_one_letter_apart("hot", word_set)) == {"dot", "lot", "cot"}

    def test_a_word_with_no_neighbors_in_the_set_returns_empty(self):
        assert neighbors_one_letter_apart("xyz", {"abc"}) == []


class TestShortestTransformation:
    def test_the_classic_textbook_example(self):
        path = shortest_transformation("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
        assert path == ["hit", "hot", "dot", "dog", "cog"]

    def test_returns_none_when_the_end_word_is_not_in_the_word_list(self):
        assert shortest_transformation("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) is None

    def test_a_start_word_equal_to_the_end_word_returns_a_single_element_path(self):
        assert shortest_transformation("same", "same", ["same"]) == ["same"]

    def test_a_direct_one_letter_transformation_returns_a_two_element_path(self):
        assert shortest_transformation("a", "c", ["a", "b", "c"]) == ["a", "c"]

    def test_returns_none_when_no_path_exists(self):
        assert shortest_transformation("hit", "cog", ["xyz", "abc"]) is None


class TestRandomStressValidity:
    def test_many_random_vocabularies_produce_valid_ladders_or_correctly_report_none(self):
        """The core correctness property: whatever path is
        returned must genuinely start at the start word, end at the
        end word, use only words from the given list, and change
        exactly one letter at each step - checked across many
        randomly generated small vocabularies rather than just the
        one textbook example."""
        rng = random.Random(1)
        for _ in range(200):
            length = rng.randint(2, 4)
            vocab = list({"".join(rng.choices("ab", k=length)) for _ in range(rng.randint(2, 8))})
            if len(vocab) < 2:
                continue
            start, end = rng.sample(vocab, 2)
            path = shortest_transformation(start, end, vocab)
            assert _is_valid_ladder(path, vocab, start, end)
