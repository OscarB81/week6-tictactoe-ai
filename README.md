# Tic-Tac-Toe AI — Q-Learning Project

**Name:** Oscar l. Bustos IV

## Part 1 — Game Engine

**1. Why does `play()` build a new string instead of changing the old one?**

Python strings are immutable, meaning they cannot be modified after they are created. Creating a new string also preserves previous board states because the Q-table uses board strings as dictionary keys.

**2. What do the different return values from `winner()` mean?**

- `'X'`: Player X wins.
- `'O'`: Player O wins.
- `'draw'`: The board is full and neither player has won.
- `None`: The game is still in progress.

**3. How many squares does `moves()` return on an empty board, and after four turns?**

An empty board has nine available squares. After four turns, five squares remain available because each turn fills one square.

## Part 3.1 — Baseline Before Training

Before training, my AI played 1,000 games against a random opponent.

| Result | Games | Percentage |
|---|---:|---:|
| Wins | 567 | 56.70% |
| Draws | 121 | 12.10% |
| Losses | 312 | 31.20% |

The AI achieved a 56.70% win rate before training, which is close to the approximately 57% expected in the assignment. This demonstrates that the first player (X) has an advantage against a random opponent because it gets the first opportunity to establish winning combinations. Random opponents can also leave winning opportunities unblocked.

## Part 3.2 — Training and Results

The AI was trained against a random opponent for 50,000 games. Its performance was evaluated every 5,000 games using 1,000 evaluation games with exploration turned off.

| Training Games | Win Rate | Draw Rate | Loss Rate |
|---:|---:|---:|---:|
| 5,000 | 96.10% | 2.30% | 1.60% |
| 10,000 | 97.40% | 2.60% | 0.00% |
| 15,000 | 98.30% | 1.70% | 0.00% |
| 20,000 | 98.90% | 1.10% | 0.00% |
| 25,000 | 99.00% | 1.00% | 0.00% |
| 30,000 | 99.60% | 0.40% | 0.00% |
| 35,000 | 98.50% | 1.30% | 0.20% |
| 40,000 | 98.50% | 1.10% | 0.40% |
| 45,000 | 97.90% | 1.00% | 1.10% |
| 50,000 | 99.50% | 0.50% | 0.00% |

After 50,000 training games, the AI achieved a 99.50% win rate against a random opponent. It won 995 games, drew 5 games, and lost none during the final evaluation.

## Part 3.3 — Reading the Learning Curve

Most of the improvement occurred during the first 5,000 training games, when the AI's win rate increased from 56.70% before training to 96.10%. The remaining training produced smaller improvements. Between 10,000 and 50,000 games, the win rate increased from 97.40% to 99.50%, an improvement of only 2.10 percentage points.

This demonstrates diminishing returns. The AI learned many effective strategies early in training, while the additional games helped refine its decisions. The small fluctuations in later results also show that performance does not improve perfectly consistently because the opponent and training process involve randomness.

## Part 4.1 — Playing Against the AI

I played five games against my trained Tic-Tac-Toe AI, with the AI playing as X and myself playing as O.

| Result | Games |
|---|---:|
| AI Wins | 5 |
| Human Wins | 0 |
| Draws | 0 |

The AI won all five games. Although I attempted different moves and strategies, I was unable to defeat it.

## Part 4.2 — Learned Positions

My Q-table contained 1,989 learned board positions out of the 5,478 legal Tic-Tac-Toe positions.

This means 3,489 legal positions were not encountered during training. The AI only learns from the board configurations it encounters while playing its training games. Even 50,000 games against a random opponent do not guarantee that every possible position will be visited.

## Part 4.3 — Explaining the Gap

My AI achieved a 99.50% win rate against a random opponent and also won all five games against me. Although my results differ from the example in the assignment, they demonstrate that the AI learned an effective strategy against the opponents I tested.

However, the AI did not learn all 5,478 legal positions. It only encountered 1,989 unique positions during training. This means its knowledge is limited to the situations it experienced rather than every possible game configuration.

This connects to overfitting and poor generalization in machine learning. A model can perform extremely well on the data it was trained on but struggle when introduced to unfamiliar situations. For example, an image classifier might correctly identify shirts and coats in its training images but fail when presented with different images or environments. The common failure is learning patterns that do not generalize reliably to new situations.

However, playing only five games against a human is a limited test and does not prove that the AI can handle every possible strategy. Since it only encountered 1,989 of the 5,478 legal positions during training, it may still struggle with unfamiliar board configurations.