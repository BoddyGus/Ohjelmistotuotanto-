"""MCP tools for querying NHL players with the week 6 query language."""

from functools import lru_cache
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from player_reader import PlayerReader
from query_parser import parse
from statistics import Statistics


PLAYERS_URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players"
LOG_FILE = Path(__file__).parent.parent / "mcp.log"
mcp = FastMCP("NHL-tilastot")


@lru_cache(maxsize=1)
def _statistics():
    """Fetch the season data only once per server process."""
    return Statistics(PlayerReader(PLAYERS_URL))


def _log(message):
    with LOG_FILE.open("a", encoding="utf-8") as log_file:
        log_file.write(message + "\n")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return up to how_many top scorers from the NHL 2024-25 season.

    how_many must be a positive integer no greater than 100. Results include
    player name, team, goals, assists, and points.
    """
    if not 1 <= how_many <= 100:
        raise ValueError("how_many must be between 1 and 100")
    _log(f"top_scorers(how_many={how_many})")
    return [str(player) for player in _statistics().top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return players for an NHL team, using its three-letter code.

    Example team codes include NYR, EDM, and PHI. Team matching is exact and
    case-sensitive. Each result includes name, team, goals, assists, and points.
    """
    team = team.strip().upper()
    if len(team) != 3 or not team.isalpha():
        raise ValueError("team must be a three-letter NHL team code")
    _log(f"team_players(team={team!r})")
    return [str(player) for player in _statistics().team(team)]


@mcp.tool()
def query_players(query: str) -> list[str]:
    """Return NHL players matching a query-language expression.

    Syntax: team = TEAM, or goals/assists/points >= INTEGER or < INTEGER.
    Comparisons can be joined with lowercase `and` and `or`; `and` has higher
    precedence. Example: `team = NYR and goals >= 10 and goals < 20`.
    Team codes are identifiers without spaces. Numeric values are non-negative
    integers. Parentheses, `not`, and numeric `=` are not supported.
    """
    _log(f"query_players(query={query!r})")
    matcher = parse(query)
    return [str(player) for player in _statistics().matches(matcher)]


if __name__ == "__main__":
    mcp.run()
