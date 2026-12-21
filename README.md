# Artificial Intelligence | Informatics Engineering [@IPVC/ESTG](https://www.ipvc.pt/estg/)

**Course:** Artificial Intelligence  
**Teachers:** [Luís Teófilo](mailto:luisteofilo@estg.ipvc.pt) and [Jorge Ribeiro](mailto:jribeiro@estg.ipvc.pt)

---

## Project Overview

This project was developed as part of the Artificial Intelligence course during the Informatics Engineering degree at [IPVC/ESTG](https://www.ipvc.pt/estg/).

The main objective of this assignment (TP1) was to develop intelligent strategies for three different games, applying artificial intelligence algorithms and search techniques to create competitive game-playing agents.

The project uses a Python-based framework, provided by the teachers, which allows the creation of artificial players and the execution of game simulations and competitions within a Docker environment.

### Assignment Objectives

The assignment focused on developing strategies for the following games:

- **Connect Four:** Implement a strategy capable of evaluating possible moves and anticipating the opponent's actions.
- **Limit Texas Hold'em Poker:** Develop a decision-making strategy for selecting actions during a poker game.
- **Minesweeper:** Implement a strategy to analyse possible moves and select the most favourable action.

The evaluation was competition-based, meaning that players were ranked according to their performance against other students' implementations.

### Rules and Requirements

- Python was the required programming language.
- The provided code structure had to be maintained.
- Only additions of artificial players were considered for evaluation.
- Up to two submissions were allowed per game.
- Additional functionalities and improvements were valued.
- Plagiarism resulted in a grade of zero and possible disciplinary procedures.

---

## Implemented AI Players

Three custom artificial players were developed, each using a different approach to decision-making and problem-solving.

### 1. Connect Four — Minimax with Alpha-Beta Pruning

**Player:** `connect4_21644_v1`

**Algorithm:** Minimax with Alpha-Beta Pruning

The Connect Four player uses the Minimax algorithm to evaluate possible moves and select the one with the highest expected score.

The algorithm considers two perspectives:

- **Maximizing player:** Attempts to find the move that maximizes its score.
- **Minimizing player:** Simulates the opponent's decisions, assuming they will choose moves that minimize the player's score.

Alpha-Beta Pruning is used to reduce the number of game states that need to be evaluated, skipping branches that cannot influence the final decision.

The search is performed with a depth of 3, and game outcomes are evaluated using the following scoring system:

| Game outcome | Score |
|---|---:|
| Win | +1000 |
| Loss | -1000 |
| Draw | 0 |

This approach allows the player to anticipate the opponent's responses and make decisions based on the possible outcomes of future moves.

### 2. Minesweeper — Depth-First Search (DFS)

**Player:** `minesweeper_21644_v1`

**Algorithm:** Depth-First Search (DFS) approach

The Minesweeper player uses a search-based approach to analyse the available actions and identify the most favourable move.

For each possible action, the player:

1. Creates a copy of the current game state.
2. Applies the selected action to the copied state.
3. Evaluates the resulting game state.
4. Compares the score with the other possible actions.
5. Selects the action with the highest evaluation.

The evaluation function assigns a score based on the game result:

- **Win:** +1
- **Other outcomes:** -1

By analysing the resulting states before choosing an action, the player attempts to select the most favourable move available.

### 3. Limit Texas Hold'em Poker — Counterfactual Regret Minimization (CFR)

**Player:** `hlpoker_21644_v1`

**Algorithm:** Counterfactual Regret Minimization (CFR)

The Poker player implements the Counterfactual Regret Minimization algorithm, a strategy-learning technique commonly used in imperfect-information games.

CFR works by analysing possible actions and calculating the regret associated with not choosing each action in previous iterations.

The implementation includes:

- **Information Sets:** Represent the information available to a player when making a decision.
- **Regret Tracking:** Keeps track of the cumulative regret associated with each possible action.
- **Strategy Calculation:** Uses positive accumulated regrets to determine the probability of selecting each action.
- **Average Strategy:** Calculates an average strategy based on the strategies followed throughout the training process.

The training process uses 100,000 iterations and considers two possible actions:

- Pass
- Bet

The resulting strategy is based on the accumulated regrets and the average probability of selecting each action.

---

## Technologies and Concepts

| Technology / Concept | Application |
|---|---|
| Python | Development of the artificial players |
| Docker | Execution environment |
| Minimax | Connect Four decision-making |
| Alpha-Beta Pruning | Optimisation of the Minimax search |
| Depth-First Search | Minesweeper action exploration |
| Counterfactual Regret Minimization | Poker strategy learning |

---

## Project Structure and Environment Setup

The project uses the base code provided by the teachers to create games and run agent competitions in Python, using Docker.

### How to Set Up the Environment

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/).
2. Build the Docker image by running the following command in the project's root folder:

```bash
docker-compose build
```

### How to Create a Player

To create an artificial player, add a new player class to the `players` folder of the corresponding game.

The class must inherit from the base player class provided for that game. Players are automatically detected by the simulation framework.

### How to Run a Competition

After building the Docker image, run a competition using:

```bash
docker compose run --rm ai-competition <flags>
```

---

## Game Simulation Tool Documentation

The simulation tool supports several flags to configure competitions.

### Available Flags

#### `--game`

Specifies the game to simulate.

- **Required:** Yes
- **Usage:** `--game <GAME_TYPE>`

Examples:

```bash
--game hlpoker
--game connect4
--game minesweeper
```

#### `--seat-permutation`

Indicates whether player positions should be exchanged during the simulation.

- **Required:** No
- **Default:** `True`

Examples:

```bash
--seat-permutation
--no-seat-permutation
```

#### `--num-iterations`

Sets the number of iterations for each game.

- **Required:** No
- **Default:** `10000`

Example:

```bash
--num-iterations 10
```

#### `--player`

Adds a player to the simulation. Each player requires a name and a player class.

- **Required:** Yes (at least two players)
- **Usage:** `--player <NAME> <NAME_PLAYER_CLASS>`

Example:

```bash
--player "Random" RandomConnect4Player
--player "Rita" connect4_21644_v1
```

The available player classes depend on the selected game and are read from its `players` folder.

---

## Running the Implemented Players

### Minesweeper

```bash
docker compose run ai-competition --game minesweeper --player "Safe" PlaySafeMinesweeperPlayer --player "Random" RandomMinesweeperPlayer --player "Rita" minesweeper_21644_v1
```

### Connect Four

```bash
docker compose run ai-competition --game connect4 --player "Random" RandomConnect4Player --player "Greedy" GreedyConnect4Player --player "Rita" connect4_21644_v1
```

### Limit Texas Hold'em Poker

```bash
docker compose run ai-competition --game hlpoker --player "Random" RandomHLPokerPlayer --player "Call" AlwaysCallHLPokerPlayer --player "Raise" AlwaysRaiseHLPokerPlayer --player "Fold" AlwaysFoldHLPokerPlayer --player "Rita" hlpoker_21644_v1
```

---

## Conclusion

This project provided practical experience in applying artificial intelligence techniques to different types of games.

By developing three independent artificial players, it explored different approaches to decision-making, search algorithms and strategy optimisation:

- Minimax with Alpha-Beta Pruning for adversarial decision-making in Connect Four.
- Search-based action evaluation for Minesweeper.
- Counterfactual Regret Minimization for strategy development in Poker.

The project also provided experience working with an existing Python framework, extending its functionality and testing artificial intelligence strategies through simulated competitions.