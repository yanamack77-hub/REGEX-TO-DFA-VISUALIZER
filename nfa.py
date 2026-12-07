# Name: Teriyana Mack
# Course: CS 6041 - Theory of Computation
# Project: Regex-to-DFA Visualizer
# Description: NFA structure and epsilon closure

class NFA:
    def __init__(self):
        self.states = set()
        self.alphabet = set()
        self.transitions = {}
        self.start_state = None
        self.accept_states = set()

    def add_state(self, state):
        self.states.add(state)

    def add_transition(self, start, symbol, end):
        self.states.update([start, end])

        if symbol != "ε":
            self.alphabet.add(symbol)

        key = (start, symbol)

        if key not in self.transitions:
            self.transitions[key] = set()

        self.transitions[key].add(end)

    # Find all states reachable using epsilon transitions.
    def epsilon_closure(self, states):
        closure = set(states)
        stack = list(states)

        while stack:
            current = stack.pop()

            for state in self.transitions.get((current, "ε"), set()):
                if state not in closure:
                    closure.add(state)
                    stack.append(state)

        return closure

    # Find states reachable using an input symbol.
    def move(self, states, symbol):
        result = set()

        for state in states:
            result.update(
                self.transitions.get((state, symbol), set())
            )

        return result