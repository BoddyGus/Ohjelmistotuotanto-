import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

import mcp_server
from player import Player


class FakeStatistics:
    def __init__(self):
        self.players = [
            Player("Player One", "NYR", 12, 8),
            Player("Player Two", "NYR", 5, 9),
            Player("Player Three", "EDM", 20, 30),
        ]

    def top_scorers(self, how_many):
        return sorted(self.players, key=lambda player: player.points, reverse=True)[
            :how_many
        ]

    def team(self, team):
        return [player for player in self.players if player.team == team]

    def matches(self, matcher):
        return [player for player in self.players if matcher.test(player)]


@pytest.fixture
def fake_stats(monkeypatch, tmp_path):
    monkeypatch.setattr(mcp_server, "_statistics", lambda: FakeStatistics())
    monkeypatch.setattr(mcp_server, "LOG_FILE", tmp_path / "mcp.log")
    return FakeStatistics()


def test_top_scorers_validates_count_and_returns_ranked_players(fake_stats):
    result = mcp_server.top_scorers(2)
    assert len(result) == 2
    assert result[0].startswith("Player Three")
    for count in (0, 101):
        with pytest.raises(ValueError):
            mcp_server.top_scorers(count)


def test_team_players_normalizes_team_code_and_rejects_bad_codes(fake_stats):
    result = mcp_server.team_players(" nyr ")
    assert len(result) == 2
    assert all("NYR" in player for player in result)
    with pytest.raises(ValueError):
        mcp_server.team_players("New York")


def test_query_players_uses_query_language_and_logs_tool_calls(fake_stats):
    result = mcp_server.query_players("team = NYR and goals >= 10")
    assert len(result) == 1
    assert result[0].startswith("Player One")
    assert "query_players" in mcp_server.LOG_FILE.read_text(encoding="utf-8")


def test_query_players_surfaces_invalid_query(fake_stats):
    with pytest.raises(ValueError):
        mcp_server.query_players("unknown >= 3")
