# Rock Paper Scissors bot for freeCodeCamp
op_hist = []
my_hist = []
transitions = {1: {}, 2: {}, 3: {}}

def _add_transition(n, seq, nxt):
    if seq not in transitions[n]:
        transitions[n][seq] = {"R": 0, "P": 0, "S": 0}
    transitions[n][seq][nxt] += 1

def _predict_from_ngram(n):
    if len(op_hist) < n:
        return None
    key = "".join(op_hist[-n:])
    table = transitions[n].get(key)
    if not table:
        return None
    return max(table, key=table.get)

def _most_frequent_overall():
    if not op_hist:
        return None
    counts = {"R": 0, "P": 0, "S": 0}

    for m in op_hist:
        counts[m] += 1
    return max(counts, key=counts.get)

def _counter(m):
    return {"R": "P", "P": "S", "S": "R"}[m]

def player(prev_play, opponent_history=[]):
    global op_hist, my_hist, transitions

    if prev_play in ["R", "P", "S"]:
        if op_hist:
            _add_transition(1, op_hist[-1], prev_play)
        if len(op_hist) >= 2:
            _add_transition(2, "".join(op_hist[-2:]), prev_play)
        if len(op_hist) >= 3:
            _add_transition(3, "".join(op_hist[-3:]), prev_play)
        op_hist.append(prev_play)

    predicted = None
    for n in (3, 2, 1):
        predicted = _predict_from_ngram(n)
        if predicted:
            break
    if not predicted:
        predicted = _most_frequent_overall()
    if not predicted:
        predicted = "R"

    if len(op_hist) >= 3 and op_hist[-1] == op_hist[-2] == op_hist[-3]:
        predicted = op_hist[-1]

    move = _counter(predicted)
    my_hist.append(move)
    return move
