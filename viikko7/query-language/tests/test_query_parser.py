import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from query_builder import QueryBuilder
from query_parser import QueryParseError, parse
from player import Player
from statistics import Statistics


class _InMemoryReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class QueryBuilderCompatibilityTests(unittest.TestCase):
    def test_chained_methods_and_one_of_match_expected_players(self):
        players = [
            Player("One", "PHI", 5, 20),
            Player("Two", "EDM", 20, 35),
            Player("Three", "PHI", 4, 20),
        ]
        query = QueryBuilder().one_of(
            QueryBuilder().plays_in("PHI").has_at_least(5, "goals"),
            QueryBuilder().plays_in("EDM").has_at_least(50, "points"),
        )

        matcher = query.build()
        self.assertEqual(
            [players[0], players[1]],
            [player for player in players if matcher.test(player)],
        )


class QueryParserTests(unittest.TestCase):
    def test_atoms_and_boundaries(self):
        player = Player("Boundary", "PHI", 10, 5)
        self.assertTrue(parse("team = PHI").test(player))
        self.assertTrue(parse("goals >= 10").test(player))
        self.assertFalse(parse("goals >= 11").test(player))
        self.assertTrue(parse("assists < 6").test(player))
        self.assertFalse(parse("assists < 5").test(player))
        self.assertTrue(parse("points >= 15").test(player))

    def test_and_has_precedence_over_or(self):
        query = parse(
            "team = PHI and assists >= 10 or team = EDM and points >= 50"
        )
        player_with_too_few_points = Player("PHI", "PHI", 2, 10)
        self.assertTrue(query.test(player_with_too_few_points))

    def test_or_branch_does_not_require_conditions_from_another_branch(self):
        query = parse(
            "team = PHI and assists >= 10 or team = EDM and points >= 50"
        )
        flyer_with_fewer_than_50_points = Player("Flyer", "PHI", 2, 10)

        self.assertTrue(query.test(flyer_with_fewer_than_50_points))

    def test_malformed_trailing_and_invalid_queries_report_one_based_offsets(self):
        cases = [
            ("team = PHI @", 12),
            ("team = PHI and", 15),
            ("team = PHI or", 14),
            ("goals >=", 9),
            ("team = PHI goals >= 1", 12),
            ("goals > 1", 7),
            ("goals = 1", 7),
            ("unknown >= 1", 1),
            ("team >= 1", 6),
            ("goals >= -1", 10),
            ("goals >= ²", 10),
        ]
        for source, expected_offset in cases:
            with self.subTest(source=source):
                with self.assertRaises(QueryParseError) as raised:
                    parse(source)
                self.assertEqual(expected_offset, raised.exception.offset)
                self.assertIn(f"offset {expected_offset}", str(raised.exception))

    def test_empty_query_is_a_syntax_error_at_end_of_input(self):
        with self.assertRaises(QueryParseError) as raised:
            parse("")
        self.assertEqual(1, raised.exception.offset)

    def test_examples_match_equivalent_builder_expressions_in_statistics(self):
        players = [
            Player("NYR at lower bound", "NYR", 10, 2),
            Player("NYR inside range", "NYR", 19, 2),
            Player("NYR below range", "NYR", 9, 20),
            Player("NYR at upper bound", "NYR", 20, 2),
            Player("Flyer", "PHI", 3, 12),
            Player("Flyer too many goals", "PHI", 10, 12),
            Player("Oiler", "EDM", 26, 74),
            Player("Oiler below threshold", "EDM", 20, 29),
            Player("Other", "BOS", 40, 20),
        ]
        stats = Statistics(_InMemoryReader(players))
        examples = [
            (
                "team = NYR and goals >= 10 and goals < 20",
                QueryBuilder()
                .plays_in("NYR")
                .has_at_least(10, "goals")
                .has_fewer_than(20, "goals"),
                ["NYR at lower bound", "NYR inside range"],
            ),
            (
                (
                    "team = PHI and assists >= 10 and goals < 10 "
                    "or team = EDM and points >= 50"
                ),
                QueryBuilder().one_of(
                    QueryBuilder()
                    .plays_in("PHI")
                    .has_at_least(10, "assists")
                    .has_fewer_than(10, "goals"),
                    QueryBuilder().plays_in("EDM").has_at_least(50, "points"),
                ),
                ["Flyer", "Oiler"],
            ),
        ]

        for source, equivalent, expected_names in examples:
            with self.subTest(source=source):
                parsed_matches = stats.matches(parse(source))
                builder_matches = stats.matches(equivalent.build())
                self.assertEqual(builder_matches, parsed_matches)
                self.assertEqual(
                    expected_names,
                    [player.name for player in parsed_matches],
                )


if __name__ == "__main__":
    unittest.main()
