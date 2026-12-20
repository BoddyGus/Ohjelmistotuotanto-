# Project guidance

- This is a Python project managed with uv. Run Python commands through `uv run`.
- Reuse the game classes and game rules in `src/`; do not reimplement the game logic in the web layer.
- Do not use port 5000; it is reserved on macOS. The web app runs on port 8000.
- Keep the Flask development debugger disabled.
- Run `uv run pytest` after code changes. Robot Framework browser tests can run against `uv run python src/web_app.py`.
