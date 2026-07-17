def player(prev_play, opponent_history=[], my_history=[]):

    # Detect a new match and reset our own history
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()

    if prev_play:
        opponent_history.append(prev_play)

    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    # Starting moves
    if len(opponent_history) < 3:
        move = "R"
        my_history.append(move)
        return move

    # Predict using opponent patterns
    n = 5
    counts = {}

    history = "".join(opponent_history)

    if len(history) >= n:
        recent = history[-(n - 1):]

        for i in range(len(history) - n + 1):
            pattern = history[i:i + n]

            if pattern[:-1] == recent:
                next_move = pattern[-1]
                counts[next_move] = counts.get(next_move, 0) + 1

    if counts:
        predicted = max(counts, key=counts.get)
    else:
        # Fallback based on recent opponent moves
        recent_moves = opponent_history[-10:]

        predicted = max(
            ["R", "P", "S"],
            key=recent_moves.count
        )

    move = counter[predicted]
    my_history.append(move)

    return move