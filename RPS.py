# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.

import random

def player(prev_play, opponent_history=[]):

    if prev_play != "":
        opponent_history.append(prev_play)

    if len(opponent_history) < 3:
        return random.choice(["R","P","S"])

    last_three = "".join(opponent_history[-3:])

    patterns = {
        "RRR":"P",
        "PPP":"S",
        "SSS":"R",
        "RPS":"R",
        "PSR":"P",
        "SRP":"S"
    }

    if last_three in patterns:
        return patterns[last_three]

    counter = {"R":"P","P":"S","S":"R"}

    return counter[prev_play]
