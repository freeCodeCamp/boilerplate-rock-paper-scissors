import random

def player(prev_play, opponent_history=[]):

    # Save opponent move
    if prev_play != "":
        opponent_history.append(prev_play)

    # First few rounds → random
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    # Pattern learning
    pattern_counts = {}
    sequence = "".join(opponent_history[-4:])

    for i in range(len(opponent_history) - 4):
        seq = "".join(opponent_history[i:i+4])
        next_move = opponent_history[i+4]

        if seq not in pattern_counts:
            pattern_counts[seq] = {"R":0,"P":0,"S":0}

        pattern_counts[seq][next_move] += 1

    # Predict opponent move
    if sequence in pattern_counts:
        prediction = max(
            pattern_counts[sequence],
            key=pattern_counts[sequence].get
        )
    else:
        prediction = random.choice(["R","P","S"])

    # Counter move
    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    return counter[prediction]
