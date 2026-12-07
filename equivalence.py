from collections import deque


def check_equivalence(dfa1, dfa2):
    alphabet = dfa1.alphabet | dfa2.alphabet

    start = (dfa1.start_state, dfa2.start_state)

    queue = deque([(start, "")])
    visited = {start}

    while queue:
        (state1, state2), text = queue.popleft()

        accept1 = state1 in dfa1.accept_states
        accept2 = state2 in dfa2.accept_states

        # A product state is accepting when exactly
        # one of the two DFA states is accepting.
        if accept1 != accept2:
            return False, text

        for symbol in sorted(alphabet):
            next1 = dfa1.transitions.get((state1, symbol))
            next2 = dfa2.transitions.get((state2, symbol))

            next_pair = (next1, next2)

            if next_pair not in visited:
                visited.add(next_pair)
                queue.append((next_pair, text + symbol))

    # No accepting product state was reachable.
    return True, None