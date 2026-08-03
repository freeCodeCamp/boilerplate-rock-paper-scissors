# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago.
# It is not a very good player so you will need to change the code to pass the challenge.
from RPS_game import mrugesh, quincy


def player(prev_play, opponent_history=[], my_history=[], play_order=[{
               "RR": 0, "RP": 0, "RS": 0, "PR": 0, "PP": 0, "PS": 0, "SR": 0, "SP": 0, "SS": 0, }],
                scores=[{"quincy": 0, "kris": 0, "abbey": 0,"mrugesh": 0}], predictions={}):

    """
    quincy: plays r p p s r in a loop
    mrugesh: opposite of most frequent, starts with r
    kris: starts with r, plays opposite of what you played last
    abbey: markov chain, looks at history to see what is most likely to be played next, starts with p
    """
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()

        play_order[0] = {
            "RR": 0, "RP": 0, "RS": 0,
            "PR": 0, "PP": 0, "PS": 0,
            "SR": 0, "SP": 0, "SS": 0
        }

        scores[0] = {
            "quincy": 0,
            "kris": 0,
            "abbey": 0,
            "mrugesh": 0
        }

        predictions.clear()

    if prev_play:
        for opponent in predictions:
            if predictions[opponent] == prev_play:
                scores[0][opponent] += 1

    if prev_play:
        opponent_history.append(prev_play)

    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}

    # quincy
    count = len(opponent_history)
    quincy_choices = ["R", "R", "P", "P", "S"]
    quincy_move = quincy_choices[(count + 1) % 5]

    # kris
    if my_history:
        kris_move = ideal_response[my_history[-1]]
    else:
        kris_move = "P"

    # mrugesh
    last_ten = my_history[-10:]
    if not last_ten:
        most_frequent = "R"
    else:
        most_frequent = max(set(last_ten), key=last_ten.count)

    mrugesh_move = ideal_response[most_frequent]

    # abbey
    if not prev_play:
        prev_play = 'R'

    last_two = "".join(my_history[-2:])
    if len(last_two) == 2:
        play_order[0][last_two] += 1

    potential_plays = [
        prev_play + "R",
        prev_play + "P",
        prev_play + "S",
    ]

    sub_order = {
        k: play_order[0][k]
        for k in potential_plays if k in play_order[0]
    }

    prediction = max(sub_order, key=sub_order.get)[-1:]
    abbey_move = ideal_response[prediction]

    likely_opponent = max(scores[0], key=scores[0].get)

    predictions["quincy"] = quincy_move
    predictions["kris"] = kris_move
    predictions["mrugesh"] = mrugesh_move
    predictions["abbey"] = abbey_move

    move = ideal_response[predictions[likely_opponent]]
    my_history.append(move)

    return move


