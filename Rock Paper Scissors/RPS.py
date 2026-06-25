import random

def player(prev_play, history=[], patterns={}):

    # reset for new match
    if prev_play == "":
        history.clear()
        patterns.clear()

    # save opponent move
    if prev_play:
        history.append(prev_play)

    # play random at start
    if len(history) < 4:
        return random.choice(["R", "P", "S"])

    # get previous 3 moves
    key = "".join(history[-4:-1])

    # create key if needed
    if key not in patterns:
        patterns[key] = []

    # save next move
    patterns[key].append(history[-1])

    # last 3 moves
    last = "".join(history[-3:])

    # predict next move
    if last in patterns:
        prediction = max(set(patterns[last]), key=patterns[last].count)
    else:
        prediction = random.choice(["R", "P", "S"])

    # counter moves
    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    return counter[prediction]