"""Flask UI and JSON API for the existing rock-paper-scissors game classes."""

from uuid import uuid4

from flask import Flask, jsonify, render_template, request

from pelitehdas import luo_peli


def create_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")
    games = {}

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.post("/api/games")
    def new_game():
        payload = request.get_json(silent=True) or {}
        mode = payload.get("mode")
        if mode not in ("a", "b", "c"):
            return jsonify(error="Valitse kelvollinen pelimuoto."), 400

        game = luo_peli(mode)
        game_id = str(uuid4())
        games[game_id] = game
        return jsonify(game_id=game_id, mode=mode, **game.tila()), 201

    @app.post("/api/games/<game_id>/moves")
    def play_move(game_id):
        game = games.get(game_id)
        if game is None:
            return jsonify(error="Peliä ei löydy. Aloita uusi peli."), 404

        payload = request.get_json(silent=True) or {}
        first_move = payload.get("first_move")
        second_move = payload.get("second_move")
        if not isinstance(first_move, str):
            return jsonify(error="Valitse ensimmäisen pelaajan siirto."), 400
        if game.ihmispelaaja_toisena and not isinstance(second_move, str):
            return jsonify(error="Valitse toisen pelaajan siirto."), 400

        result = game.pelaa_siirto(first_move, second_move)
        if not result["valid"]:
            return jsonify(result), 400
        return jsonify(result)

    return app


app = create_app()


if __name__ == "__main__":
    # Port 5000 is reserved by macOS, so use 8000 and never enable the debugger.
    app.run(host="127.0.0.1", port=8000, debug=False)
