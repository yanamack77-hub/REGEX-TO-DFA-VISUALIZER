from nfa import NFA
from dfa import subset_construction
from minimization import minimize_dfa
from equivalence import check_equivalence


# Create an NFA for the language a*b.
nfa = NFA()

nfa.start_state = 0
nfa.accept_states = {2}

nfa.add_transition(0, "ε", 1)
nfa.add_transition(1, "a", 1)
nfa.add_transition(1, "b", 2)

# Convert the NFA to a DFA.
dfa = subset_construction(nfa)

# Minimize the DFA.
minimized = minimize_dfa(dfa)

print("REGEX-TO-DFA VISUALIZER TEST")
print("=" * 40)

print("\nOriginal DFA")
print("States:", sorted(dfa.states))
print("Number of states:", len(dfa.states))
print("Start state:", dfa.start_state)
print("Accept states:", sorted(dfa.accept_states))

print("\nMinimized DFA")
print("States:", sorted(minimized.states))
print("Number of states:", len(minimized.states))
print("Start state:", minimized.start_state)
print("Accept states:", sorted(minimized.accept_states))

print("\nStates removed:",
      len(dfa.states) - len(minimized.states))

print("\nEquivalence Verification")

equivalent, counterexample = check_equivalence(
    dfa, minimized
)

if equivalent:
    print("The DFAs are equivalent.")
    print("The symmetric difference is empty.")
else:
    print("The DFAs are not equivalent.")
    print("Counterexample:", repr(counterexample))

print("\nString Testing")
print("-" * 40)

test_strings = {
    "b": True,
    "ab": True,
    "aab": True,
    "aaab": True,
    "a": False,
    "ba": False,
    "": False
}

for text, expected in test_strings.items():
    original_result = dfa.accepts(text)
    minimized_result = minimized.accepts(text)

    assert original_result == expected
    assert minimized_result == expected

    print(
        repr(text),
        "| Original:", original_result,
        "| Minimized:", minimized_result
    )

assert equivalent

print("\nAll tests passed.")