# Name: Teriyana Mack
# Course: CS 6041 - Theory of Computation
# Project: Regex-to-DFA Visualizer
# Description: DFA and subset construction

from collections import deque


class DFA:
    def __init__(self):
        self.states = set()
        self.alphabet = set()
        self.transitions = {}
        self.start_state = None
        self.accept_states = set()
        self.state_subsets = {}

    def accepts(self, text):
        current = self.start_state

        for symbol in text:
            if (current, symbol) not in self.transitions:
                return False

            current = self.transitions[(current, symbol)]

        return current in self.accept_states

    def trace(self, text):
        current = self.start_state
        path = [current]

        for symbol in text:
            if (current, symbol) not in self.transitions:
                return path, False

            current = self.transitions[(current, symbol)]
            path.append(current)

        return path, current in self.accept_states


def subset_construction(nfa):
    dfa = DFA()
    dfa.alphabet = set(nfa.alphabet)

    # The first DFA state is the epsilon closure
    # of the NFA's starting state.
    start = frozenset(
        nfa.epsilon_closure({nfa.start_state})
    )

    state_map = {start: "D0"}
    queue = deque([start])

    dfa.start_state = "D0"
    dfa.states.add("D0")

    while queue:
        current = queue.popleft()
        current_name = state_map[current]

        dfa.state_subsets[current_name] = current

        # A DFA state is accepting if its subset
        # contains an accepting NFA state.
        if current & nfa.accept_states:
            dfa.accept_states.add(current_name)

        for symbol in sorted(dfa.alphabet):
            next_states = nfa.move(current, symbol)

            next_subset = frozenset(
                nfa.epsilon_closure(next_states)
            )

            if next_subset not in state_map:
                name = "D" + str(len(state_map))
                state_map[next_subset] = name
                dfa.states.add(name)
                queue.append(next_subset)

            dfa.transitions[(current_name, symbol)] = (
                state_map[next_subset]
            )

    return dfa