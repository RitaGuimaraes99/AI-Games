from games.minesweeper.player import MinesweeperPlayer
from games.minesweeper.result import MinesweeperResult
from games.minesweeper.state import MinesweeperState
from games.minesweeper.action import MinesweeperAction

from src.games.state import State


class DPLLMinesweeperPlayer(MinesweeperPlayer):
    def __init__(self, name):
        super().__init__(name)
        self.safe_cells = set()
        self.unsafe_cells = set()
        self.clauses = set()
        self.current_player = None

    def get_action(self, state: MinesweeperState):
        # Prioritize safe cells if available
        if self.safe_cells:
            return next(action for action in state.get_possible_actions() if action in self.safe_cells)

        # Analyze clauses for potential safe actions
        for clause in self.clauses:
            unrevealed_neighbors = [neighbor for neighbor in clause if
                                    state.validate_action(MinesweeperAction(*neighbor))]
            if len(unrevealed_neighbors) == 1:
                return unrevealed_neighbors[0]

        # Fallback to random exploration if no safe or clause-based options
        return next(State.get_possible_actions())

    def event_result(self, pos: int, result: MinesweeperResult):
        # Update knowledge base based on revealed information
        if result == MinesweeperResult.LOSE:
            return  # No point in updating after losing

        revealed_row, revealed_col = divmod(pos, State.get_num_cols())
        revealed_value = State.get_grid()[revealed_row][revealed_col]

        # Update safe/unsafe cells based on revealed value
        neighbors = self.get_neighbors(State, revealed_row, revealed_col)
        unrevealed_neighbors = [neighbor for neighbor in neighbors if
                                State.validate_action(MinesweeperAction(*neighbor))]
        num_unrevealed_neighbors = len(unrevealed_neighbors)

        if revealed_value == num_unrevealed_neighbors:
            self.safe_cells.update(unrevealed_neighbors)
        elif revealed_value < num_unrevealed_neighbors:
            self.unsafe_cells.update(unrevealed_neighbors)

        # Update clauses based on revealed information
        self.clauses = self.update_clauses(State, revealed_row, revealed_col, revealed_value, self.current_player)

    def get_neighbors(self, State, row, col):
        neighbors = []
        for r in range(max(0, row - 1), min(State.get_num_rows(), row + 2)):
            for c in range(max(0, col - 1), min(State.get_num_cols(), col + 2)):
                if (r, c) != (row, col):
                    neighbors.append((r, c))
        return neighbors

    def update_clauses(self, State, revealed_row, revealed_col, revealed_value, current_player):
        updated_clauses = set()
        for clause in self.clauses:
            # Remove clauses containing the revealed cell (safe)
            if (revealed_row, revealed_col) in clause:
                continue

            # Update clauses with unrevealed neighbors of the revealed cell
            unrevealed_neighbors = [n for n in clause if State.validate_action(MinesweeperAction(*n))]
            if len(unrevealed_neighbors) == 1:
                updated_clauses.add(unrevealed_neighbors[0])
            elif len(unrevealed_neighbors) > 1:
                # If unsafe cell is revealed, negate other neighbor in the clause
                if revealed_value < len(unrevealed_neighbors):
                    updated_clauses.add(tuple(neighbor for neighbor in clause if neighbor != unrevealed_neighbors[0]))
            else:
                # Clause becomes irrelevant with no unrevealed neighbors
                continue

    def event_action(self, pos: int, action, new_state: State):
        self.current_player = new_state.get_acting_player()  # Update current player

    def event_end_game(self, final_state: State):
        # Handle end of game (e.g., cleanup, logging, etc.)
        pass
