from math import inf
from games.connect4.player import Connect4Player
from games.connect4.result import Connect4Result
from games.connect4.state import Connect4State
from games.state import State


class connect4_21644_v1(Connect4Player):
    def __init__(self, name):
        super().__init__(name)

    """
    Comparar scores nas jogadas
    """
    def get_action(self, state: Connect4State):
        best_score = -inf # Menor valor possível
        best_action = None

        # itera sobre todas as ações possíveis no state atual
        for action in state.get_possible_actions():
            new_state = state.clone()
            new_state.update(action)

            score = self.minimax(new_state, 3, -inf, inf, False)

            if score > best_score:
                best_score = score
                best_action = action # melhor jogada
        return best_action

    """
    Minimax com cortes alfa-beta
    """
    def minimax(self, state: Connect4State, depth, alpha, beta, maximizing_player):
        if depth == 0 or state.is_finished():
            return self.score(state.get_result(self.get_current_pos()))

        if maximizing_player: # jogador a maximizar
            max_score = -inf

            for action in state.get_possible_actions():
                new_state = state.clone()
                new_state.update(action)
                score = self.minimax(new_state, depth - 1, alpha, beta, False)
                max_score = max(max_score, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
            return max_score
        else:
            min_score = inf
            for action in state.get_possible_actions():
                new_state = state.clone()
                new_state.update(action)
                score = self.minimax(new_state, depth - 1, alpha, beta, True)
                min_score = min(min_score, score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
            return min_score

    def score(self, result):
        if result == Connect4Result.WIN.value:
            return 1000
        elif result == Connect4Result.LOOSE.value:
            return -1000
        elif result == Connect4Result.DRAW.value:
            return 0
        return 0

    def event_action(self, pos: int, action, new_state: State):
        pass

    def event_end_game(self, final_state: State):
        pass
