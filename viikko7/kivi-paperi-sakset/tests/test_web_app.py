import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from web_app import create_app


def test_all_modes_start_and_play_using_the_existing_game_classes():
    client = create_app().test_client()

    for mode in ("a", "b", "c"):
        response = client.post("/api/games", json={"mode": mode})
        assert response.status_code == 201
        game_id = response.json["game_id"]
        move = {"first_move": "k"}
        if mode == "a":
            move["second_move"] = "s"
        result = client.post(f"/api/games/{game_id}/moves", json=move)
        assert result.status_code == 200
        assert (
            result.json["first_score"]
            + result.json["second_score"]
            + result.json["draws"]
            == 1
        )
        assert result.json["second_move"] in ("k", "p", "s")


def test_invalid_mode_move_and_game_are_rejected():
    client = create_app().test_client()
    assert client.post("/api/games", json={"mode": "unknown"}).status_code == 400

    created = client.post("/api/games", json={"mode": "a"}).json
    assert client.post(
        f"/api/games/{created['game_id']}/moves", json={"first_move": "invalid"}
    ).status_code == 400
    assert client.post(
        "/api/games/not-a-game/moves", json={"first_move": "k"}
    ).status_code == 404


def test_match_ends_only_with_three_wins_and_a_two_point_lead():
    client = create_app().test_client()
    created = client.post("/api/games", json={"mode": "a"}).json
    game_id = created["game_id"]
    for first, second in (("k", "s"), ("k", "s"), ("k", "s")):
        result = client.post(
            f"/api/games/{game_id}/moves",
            json={"first_move": first, "second_move": second},
        ).json
    assert result["finished"] is True
    assert result["winner"] == 1
    assert client.post(
        f"/api/games/{game_id}/moves",
        json={"first_move": "k", "second_move": "s"},
    ).status_code == 400


def test_three_to_two_is_not_finished_but_four_to_two_is():
    client = create_app().test_client()
    game_id = client.post("/api/games", json={"mode": "a"}).json["game_id"]
    results = []
    for first, second in (
        ("k", "s"),
        ("s", "k"),
        ("k", "s"),
        ("s", "k"),
        ("k", "s"),
    ):
        results.append(
            client.post(
                f"/api/games/{game_id}/moves",
                json={"first_move": first, "second_move": second},
            ).json
        )
    assert results[-1]["first_score"] == 3
    assert results[-1]["second_score"] == 2
    assert results[-1]["finished"] is False

    final = client.post(
        f"/api/games/{game_id}/moves",
        json={"first_move": "k", "second_move": "s"},
    ).json
    assert final["first_score"] == 4
    assert final["second_score"] == 2
    assert final["finished"] is True
