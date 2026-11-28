
class TennisGame:
    LOVE = 0
    FIFTEEN = 1
    THIRTY = 2
    FORTY = 3

    POINT_NAMES = {
        LOVE: "Love",
        FIFTEEN: "Fifteen",
        THIRTY: "Thirty",
        FORTY: "Forty"
    }

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        if self._is_tied():
            return self._get_tied_score()

        if self._has_winner_or_advantage():
            return self._get_advantage_or_winner_score()

        return self._get_regular_score()

    def _is_tied(self):
        return self.player1_score == self.player2_score

    def _get_tied_score(self):
        if self.player1_score >= self.FORTY:
            return "Deuce"

        point_name = self.POINT_NAMES[self.player1_score]
        return f"{point_name}-All"

    def _has_winner_or_advantage(self):
        return (
            self.player1_score >= self.FORTY + 1
            or self.player2_score >= self.FORTY + 1
        )

    def _get_advantage_or_winner_score(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return f"Advantage {self.player1_name}"

        if score_difference == -1:
            return f"Advantage {self.player2_name}"

        if score_difference >= 2:
            return f"Win for {self.player1_name}"

        return f"Win for {self.player2_name}"

    def _get_regular_score(self):
        player1_points = self.POINT_NAMES[self.player1_score]
        player2_points = self.POINT_NAMES[self.player2_score]

        return f"{player1_points}-{player2_points}"
