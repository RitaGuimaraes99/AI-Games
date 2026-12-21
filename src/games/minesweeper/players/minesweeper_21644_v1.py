from games.minesweeper.player import MinesweeperPlayer
from games.minesweeper.result import MinesweeperResult
from games.minesweeper.state import MinesweeperState
from games.minesweeper.action import MinesweeperAction
import random


class minesweeper_21644_v1(MinesweeperPlayer):
    def __init__(self, name):
        super().__init__(name)

    def get_action(self, state: MinesweeperState):
        return self.choose_action(state)

    # faz pesquisa em profundidade para encontrar a melhor jogada
    def choose_action(self, state: MinesweeperState):
        best_action = self.dfs(state)
        return best_action

    def dfs(self, state: MinesweeperState):
        if state.is_finished():
            return None

        possible_actions = state.get_possible_actions()

        best_action = None
        best_score = float('-inf')

        for action in possible_actions:
            new_state = state.clone()
            new_state.update(action)

            # Avaliar o novo estado
            score = self.evaluate(new_state)

            # Atualizar a melhor ação com base na pontuação
            if score > best_score:
                best_action = action
                best_score = score

        return best_action

    # retorna 1 se o jogador atual ganhou e -1 caso contrário
    def evaluate(self, state: MinesweeperState):
        return 1 if state.get_result(self.get_player_index()) == MinesweeperResult.WIN.value else -1

    def get_player_index(self):
        return 0

    def event_action(self, pos: int, action: MinesweeperAction, new_state: MinesweeperState):
        pass

    def event_end_game(self, result: MinesweeperResult):
        pass