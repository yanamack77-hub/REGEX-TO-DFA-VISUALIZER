from nfa import NFA


class RegexParser:
    def __init__(self, expression):
        self.expression = expression
        self.position = 0
        self.nfa = NFA()
        self.state_count = 0

    def new_state(self):
        state = self.state_count
        self.state_count += 1
        self.nfa.add_state(state)
        return state

    def peek(self):
        if self.position < len(self.expression):
            return self.expression[self.position]
        return None

    def parse(self):
        if not self.expression:
            raise ValueError("Enter a regular expression.")

        start, end = self.parse_union()

        if self.position != len(self.expression):
            raise ValueError("Invalid regular expression.")

        self.nfa.start_state = start
        self.nfa.accept_states = {end}

        return self.nfa

    # Handle union.
    def parse_union(self):
        start, end = self.parse_concat()

        while self.peek() == "|":
            self.position += 1
            right_start, right_end = self.parse_concat()

            new_start = self.new_state()
            new_end = self.new_state()

            self.nfa.add_transition(new_start, "ε", start)
            self.nfa.add_transition(new_start, "ε", right_start)
            self.nfa.add_transition(end, "ε", new_end)
            self.nfa.add_transition(right_end, "ε", new_end)

            start, end = new_start, new_end

        return start, end

    # Handle concatenation.
    def parse_concat(self):
        start, end = self.parse_star()

        while self.peek() is not None:
            if self.peek() in ("|", ")"):
                break

            right_start, right_end = self.parse_star()

            self.nfa.add_transition(end, "ε", right_start)

            end = right_end

        return start, end

    # Handle Kleene star.
    def parse_star(self):
        start, end = self.parse_atom()

        while self.peek() == "*":
            self.position += 1

            new_start = self.new_state()
            new_end = self.new_state()

            self.nfa.add_transition(new_start, "ε", start)
            self.nfa.add_transition(new_start, "ε", new_end)
            self.nfa.add_transition(end, "ε", start)
            self.nfa.add_transition(end, "ε", new_end)

            start, end = new_start, new_end

        return start, end

    # Handle symbols and parentheses.
    def parse_atom(self):
        symbol = self.peek()

        if symbol is None:
            raise ValueError("Incomplete regular expression.")

        if symbol == "(":
            self.position += 1

            start, end = self.parse_union()

            if self.peek() != ")":
                raise ValueError("Missing closing parenthesis.")

            self.position += 1
            return start, end

        if not symbol.isalnum() and symbol != "ε":
            raise ValueError("Invalid symbol: " + symbol)

        self.position += 1

        start = self.new_state()
        end = self.new_state()

        self.nfa.add_transition(start, symbol, end)

        return start, end


def regex_to_nfa(expression):
    parser = RegexParser(expression)
    return parser.parse()