const newGameForm = document.querySelector("#new-game-form");
const moveForm = document.querySelector("#move-form");
const gamePanel = document.querySelector("#game");
const message = document.querySelector("#message");
const modeSelect = document.querySelector("#mode");
const secondMove = document.querySelector("#second-move");
const secondLabel = document.querySelector("#second-label");
let gameId = null;
let mode = null;

function showState(state) {
  document.querySelector("#score").textContent = `${state.first_score} - ${state.second_score}`;
  document.querySelector("#draws").textContent = state.draws;
}

newGameForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  mode = modeSelect.value;
  const response = await fetch("/api/games", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ mode }),
  });
  const result = await response.json();
  if (!response.ok) {
    message.textContent = result.error;
    return;
  }
  gameId = result.game_id;
  document.querySelector("#move-button").disabled = false;
  showState(result);
  gamePanel.hidden = false;
  secondMove.hidden = mode !== "a";
  secondLabel.hidden = mode !== "a";
  message.textContent = "Peli alkoi. Valitse siirto.";
});

moveForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!gameId) return;
  const firstMove = document.querySelector("#first-move").value;
  const body = { first_move: firstMove };
  if (mode === "a") body.second_move = secondMove.value;
  const response = await fetch(`/api/games/${gameId}/moves`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const result = await response.json();
  if (!response.ok) {
    message.textContent = result.error;
    return;
  }
  showState(result);
  const choiceNames = { k: "kivi", p: "paperi", s: "sakset" };
  message.textContent = mode === "a"
    ? `Siirrot: ${choiceNames[result.first_move]} – ${choiceNames[result.second_move]}.`
    : `Tietokone valitsi ${choiceNames[result.second_move]}.`;
  if (result.finished) {
    message.textContent += ` Peli päättyi: pelaaja ${result.winner} voitti.`;
    document.querySelector("#move-button").disabled = true;
  }
});
