from dfa import DFA


def minimize_dfa(dfa):
    # Separate accepting and nonaccepting states.
    accepting = set(dfa.accept_states)
    nonaccepting = dfa.states - accepting

    partitions = [
        group for group in [accepting, nonaccepting]
        if group
    ]

    while True:
        new_partitions = []

        group_map = {}

        for index, group in enumerate(partitions):
            for state in group:
                group_map[state] = index

        # Split groups based on their transitions.
        for group in partitions:
            divided_groups = {}

            for state in sorted(group):
                signature = tuple(
                    group_map[dfa.transitions[(state, symbol)]]
                    for symbol in sorted(dfa.alphabet)
                )

                if signature not in divided_groups:
                    divided_groups[signature] = set()

                divided_groups[signature].add(state)

            new_partitions.extend(divided_groups.values())

        # Stop when no more groups can be divided.
        if new_partitions == partitions:
            break

        partitions = new_partitions

    minimized = DFA()
    minimized.alphabet = set(dfa.alphabet)

    state_map = {}

    # Create a new state for each group.
    for index, group in enumerate(partitions):
        name = "M" + str(index)

        minimized.states.add(name)
        minimized.state_subsets[name] = frozenset(group)

        for state in group:
            state_map[state] = name

        if group & dfa.accept_states:
            minimized.accept_states.add(name)

    minimized.start_state = state_map[dfa.start_state]

    # Build transitions for the minimized DFA.
    for group in partitions:
        representative = sorted(group)[0]
        new_state = state_map[representative]

        for symbol in sorted(dfa.alphabet):
            destination = dfa.transitions[
                (representative, symbol)
            ]

            minimized.transitions[(new_state, symbol)] = (
                state_map[destination]
            )

    return minimized