import random

# The eight ways to win: three rows, three columns, two diagonals.
WINS = [(0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)]


def winner(board):
    """Return 'X', 'O', 'draw', or None if the game is still going."""
    for a, b, c in WINS:
        if board[a] != '.' and board[a] == board[b] == board[c]:
            return board[a]

    return 'draw' if '.' not in board else None


def moves(board):
    """Every empty square, as a list of positions."""
    return [i for i, c in enumerate(board) if c == '.']


def play(board, pos, mark):
    """Return a NEW board with mark placed at pos."""
    return board[:pos] + mark + board[pos+1:]


def show(board):
    for r in range(0, 9, 3):
        print(' | '.join(board[r:r+3]))

        # Q-learning parameters
ALPHA = 0.3       # Learning rate
GAMMA = 0.9       # Discount factor
EPSILON = 0.2     # Exploration rate

Q = {}            # Board string -> {position: value}


def grow(board):
    """Get this board's row of the Q-table, creating it the first time we see it."""
    if board not in Q:
        Q[board] = {m: 0.0 for m in moves(board)}
    return Q[board]


def choose(board, rng):
    """Pick a move: explore at random, or take the best one we know about."""
    row = grow(board)

    if rng.random() < EPSILON:
        return rng.choice(moves(board))

    return max(row, key=row.get)


def update(board, action, reward, next_board, rng):
    """Apply the Q-learning rule."""

    if next_board is None:
        future = 0.0
    else:
        future = max(grow(next_board).values())

    Q[board][action] += ALPHA * (
        reward + GAMMA * future - Q[board][action]
    )

    # Rewards for game outcomes
REWARD_WIN = 1.0
REWARD_LOSS = -1.0
REWARD_DRAW = 0.0


def train_game(rng):
    """Play one game: AI is X, random opponent is O."""

    board = "........."
    history = []

    # Continue until the game ends
    while winner(board) is None:

        # AI makes its move as X
        action = choose(board, rng)
        history.append((board, action))
        board = play(board, action, 'X')

        if winner(board) is not None:
            break

        # Random opponent makes its move as O
        opponent_action = rng.choice(moves(board))
        board = play(board, opponent_action, 'O')

    # Determine the final reward
    result = winner(board)

    if result == 'X':
        final_reward = REWARD_WIN
    elif result == 'O':
        final_reward = REWARD_LOSS
    else:
        final_reward = REWARD_DRAW

    # Update the AI's moves in reverse order
    for i in range(len(history) - 1, -1, -1):

        state, action = history[i]

        if i == len(history) - 1:
            next_state = None
            reward = final_reward
        else:
            next_state = history[i + 1][0]
            reward = 0.0

        update(state, action, reward, next_state, rng)

    return result

def evaluate(n, rng, epsilon=0.0):
    """Evaluate the AI without updating its Q-table."""

    wins = 0
    draws = 0
    losses = 0

    for _ in range(n):
        board = "........."

        while winner(board) is None:

            # AI plays X
            legal = moves(board)

            if rng.random() < epsilon:
                action = rng.choice(legal)
            else:
                row = Q.get(board)
                action = max(row, key=row.get) if row else legal[0]

            board = play(board, action, 'X')

            if winner(board) is not None:
                break

            # Random opponent plays O
            opponent_action = rng.choice(moves(board))
            board = play(board, opponent_action, 'O')

        result = winner(board)

        if result == 'X':
            wins += 1
        elif result == 'O':
            losses += 1
        else:
            draws += 1

    print(f"Games played: {n}")
    print(f"Wins: {wins} ({wins/n*100:.2f}%)")
    print(f"Draws: {draws} ({draws/n*100:.2f}%)")
    print(f"Losses: {losses} ({losses/n*100:.2f}%)")

    return wins, draws, losses

# Baseline test before training
rng = random.Random(42)

Q = {}

print("\n=== BASELINE BEFORE TRAINING ===")
evaluate(1000, rng, epsilon=1.0)

# ==========================================
# PART 3.2 - TRAIN THE AI
# ==========================================

print("\n=== STARTING AI TRAINING ===")

# Start with a fresh Q-table
Q = {}

# Use the professor's exploration rate
EPSILON = 0.2

training_results = []

# Train for 50,000 games
for episode in range(1, 50001):

    train_game(rng)

    # Evaluate every 5,000 games
    if episode % 5000 == 0:

        print(f"\n=== RESULTS AFTER {episode:,} GAMES ===")

        wins, draws, losses = evaluate(
            1000, rng, epsilon=0.0
        )

        training_results.append(
            (episode, wins, draws, losses)
        )


# Print final training summary
print("\n=== TRAINING SUMMARY ===")
print("Games | Win Rate | Draw Rate | Loss Rate")

for games, wins, draws, losses in training_results:

    print(
        f"{games:>5,} | "
        f"{wins/10:>7.2f}% | "
        f"{draws/10:>9.2f}% | "
        f"{losses/10:>9.2f}%"
    )

# ==========================================
# PART 4 - BEAT IT
# ==========================================

def play_human_games(n, rng):
    """Play games against the trained AI."""

    global EPSILON
    EPSILON = 0.0

    ai_wins = 0
    human_wins = 0
    draws = 0

    print("\n=== HUMAN VS AI ===")
    print("You are O. The AI is X.")
    print("Enter a position from 0 to 8.")

    print("\nPosition guide:")
    print("0 | 1 | 2")
    print("3 | 4 | 5")
    print("6 | 7 | 8")

    for game in range(1, n + 1):

        board = "........."

        print(f"\n=== GAME {game} ===")

        while winner(board) is None:

            # AI plays X
            action = choose(board, rng)
            board = play(board, action, 'X')

            print("\nAI move:")
            show(board)

            if winner(board) is not None:
                break

            # Human plays O
            while True:
                try:
                    human_action = int(input("\nYour move (0-8): "))

                    if human_action not in moves(board):
                        print("That position is unavailable.")
                        continue

                    break

                except ValueError:
                    print("Please enter a number from 0 to 8.")

            board = play(board, human_action, 'O')

            print("\nYour move:")
            show(board)

        result = winner(board)

        if result == 'X':
            ai_wins += 1
            print("\nAI wins!")

        elif result == 'O':
            human_wins += 1
            print("\nYou win!")

        else:
            draws += 1
            print("\nIt's a draw!")

    print("\n=== HUMAN VS AI RESULTS ===")
    print(f"AI wins: {ai_wins}")
    print(f"Your wins: {human_wins}")
    print(f"Draws: {draws}")
    print(f"Games played: {n}")

    return ai_wins, human_wins, draws


# ==========================================
# PART 4.2 - COUNT LEARNED POSITIONS
# ==========================================

print(f"\nPositions in the Q-table: {len(Q):,}")


# ==========================================
# PART 4.1 - PLAY AGAINST THE AI
# ==========================================

play_human_games(5, rng)