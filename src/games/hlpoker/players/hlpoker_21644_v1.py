from random import shuffle
from games.hlpoker.card import Rank
from random import random
from games.state import State
from games.hlpoker.action import HLPokerAction
from games.hlpoker.player import HLPokerPlayer
from games.hlpoker.state import HLPokerState
from games.hlpoker.round import Round


# Counterfactual Regret Minimization (CFR)

class CfrHLPokerTrainer:
    PASS = 0
    BET = 1
    NUM_ACTIONS = 2

    class Node:
        def __init__(self, info_set):
            self.__info_set = info_set
            self.__regret_sum = [0.0] * CfrHLPokerTrainer.NUM_ACTIONS
            self.__strategy = [0.0] * CfrHLPokerTrainer.NUM_ACTIONS
            self.__strategy_sum = [0.0] * CfrHLPokerTrainer.NUM_ACTIONS

        def get_strategy(self, realization_weight):
            normalizing_sum = 0.0
            # analisa todos os movimentos
            for a in range(0, CfrHLPokerTrainer.NUM_ACTIONS):
                self.__strategy[a] = self.__regret_sum[a] if self.__regret_sum[a] > 0 else 0
                #Se o arrependimento acumulado for positivo, atribui esse valor a self.__strategy[a]. Netativo atribui 0
                normalizing_sum += self.__strategy[a]

            # percorre todas as ações possíveis
            for a in range(0, CfrHLPokerTrainer.NUM_ACTIONS):
                if normalizing_sum > 0:
                    self.__strategy[a] /= normalizing_sum
                else:
                    self.__strategy[a] = 1.0 / CfrHLPokerTrainer.NUM_ACTIONS
                self.__strategy_sum[a] += realization_weight * self.__strategy[a]
            return self.__strategy

        def get_average_strategy(self):
            avg_strategy = [0.0] * CfrHLPokerTrainer.NUM_ACTIONS
            normalizing_sum = 0.0

            for a in range(0,
                           CfrHLPokerTrainer.NUM_ACTIONS):
                normalizing_sum += self.__strategy_sum[a]

            for a in range(0, CfrHLPokerTrainer.NUM_ACTIONS):
                if normalizing_sum > 0:
                    avg_strategy[a] = self.__strategy_sum[a] / normalizing_sum
                else:
                    avg_strategy[a] = 1.0 / CfrHLPokerTrainer.NUM_ACTIONS
            return avg_strategy

        def add_regret_sum(self, a, val):
            self.__regret_sum[a] += val

        def __str__(self):
            return f"{self.__info_set}: {str(self.get_average_strategy())}"

    def __init__(self):
        self._node_map = {}

    def compare_ranks(self, rank1, rank2):
        return rank1.value - rank2.value

    # treinar o modelo
    def train(self, iterations):
        cards = [Rank.Jack, Rank.Queen, Rank.King]
        util = 0.0
        for i in range(0, iterations):  # cada iteração é um jogo jogado
            shuffle(cards)
            util += self.cfr(cards, "", 1.0, 1.0)
        print(f"Average game value: {util / iterations}")
        for n in self._node_map:
            print(self._node_map[n])

    def cfr(self, cards, history, p0, p1):
        plays = len(history)
        player = plays % 2
        opponent = 1 - player

        if plays > 1:
            terminal_pass = history[plays - 1] == 'p'  # passar
            double_bet = history[plays - 2:plays] == "bb"  # dupla aposta (ultimas 2 jogadas)
            is_player_card_higher = self.compare_ranks(cards[player], cards[opponent])  # compara cartas dos jogadores

            if terminal_pass:
                if history == "pp":  # se foram feitos dois passes consecutivos
                    return 1 if is_player_card_higher else -1  # o jogador com a maior cartas ganha
                else:
                    return 1
            elif double_bet:  # se houve dupla aposta
                return 2 if is_player_card_higher else -2  # jogador com a maior cartas ganha

        # pelo histórico de ações, a função decide se o jogo continua ou não e retorna a utilidade do jogo quando este termina.
        info_set = f"{cards[player]}{history}"
        node = self._node_map.get(info_set)
        if node is None:
            node = CfrHLPokerTrainer.Node(info_set)
            self._node_map[info_set] = node

        strategy = node.get_strategy(p0 if player == 0 else p1)  # obtem a estrategia
        util = [0.0] * CfrHLPokerTrainer.NUM_ACTIONS
        node_util = 0.0

        for a in range(0, CfrHLPokerTrainer.NUM_ACTIONS):
            next_history = f"{history}{'p' if a == 0 else 'b'}"

            util[a] = - self.cfr(cards, next_history, p0 * strategy[a], p1) if player == 0 else - self.cfr(cards, next_history, p0, strategy[a])
            node_util += strategy[a] * util[a]

        for a in range(0, CfrHLPokerTrainer.NUM_ACTIONS):
            regret = util[a] - node_util
            node.add_regret_sum(a, (p1 if player == 0 else p0) * regret)

        return node_util

    def get_avg_strategy(self, info_set):
        node = self._node_map.get(info_set)
        return node.get_average_strategy()


#ALGORITMO CFR

class hlpoker_21644_v1(HLPokerPlayer):
    def __init__(self, name):
        super().__init__(name)
        self.__trainer = CfrHLPokerTrainer()
        self.__trainer.train(100000)
        self._node_map = {}

    """
    A função decide a ação (CALL ou RAISE) para o jogador atual, com base no histórico de ações e na posição do jogador.
    """

    def get_action_with_cards(self, state: HLPokerState, private_cards, board_cards):
        info_set = f"{self.get_current_pos()}"

        for action in state.get_sequence():  # percorre a sequência de ações já realizadas
            if action == HLPokerAction.CALL:
                info_set += 'c'
            elif action == HLPokerAction.RAISE:
                info_set += 'r'

        node = self._node_map.get(info_set)
        if node is None:
            node = CfrHLPokerTrainer.Node(info_set)
            self._node_map[info_set] = node

        prob = node.get_average_strategy()[0]

        # Se o número aleatório for menor ou igual à probabilidade, o jogador escolhe a ação "CALL“, caso contrário,
        # escolhe a ação "RAISE".
        return HLPokerAction.CALL if random() <= prob else HLPokerAction.RAISE

    def event_my_action(self, *args):
        if len(args) == 2:
            action, new_state = args
            pos = None
        elif len(args) == 3:
            pos, action, new_state = args
        else:
            raise TypeError(f"event_my_action() takes 2 or 3 positional arguments but {len(args)} were given")
        pass

    def event_end_game(self, final_state: State):
        pass

    def event_new_game(self):
        pass

    def event_new_round(self, round: Round):
        pass

    def event_opponent_action(self, action, new_state):
        pass
