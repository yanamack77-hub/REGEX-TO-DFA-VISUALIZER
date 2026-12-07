
# Name: Teriyana Mack
# Course: CS 6041 - Theory of Computation
# Semester: Fall 2026
# Project: Regex-to-DFA Visualizer
# File: test_automata.py

from regex_parser import regex_to_nfa
from dfa import subset_construction
from minimization import minimize_dfa
from equivalence import check_equivalence


# Regular expressions and expected string results.
test_cases = {
    "a*b": {
        "b": True,
        "ab": True,
        "aab": True,
        "aaab": True,
        "a": False,
        "ba": False,
        "": False
    },

    "a|b": {
        "a": True,
        "b": True,
        "ab": False,
        "aa": False,
        "": False
    },

    "ab": {
        "ab": True,
        "a": False,
        "b": False,
        "ba": False,
        "": False
    },

    "(a|b)*": {
        "": True,
        "a": True,
        "ab": True,
        "baba": True,
        "bbbb": True
    },

    "(ab)*": {
        "": True,
        "ab": True,
        "abab": True,
        "a": False,
        "ba": False,
        "aba": False
    },

    "(a|b)*abb": {
        "abb": True,
        "aabb": True,
        "babb": True,
        "abababb": True,
        "ab": False,
        "aba": False,
        "": False
    },

    "a(b|a)*": {
        "a": True,
        "ab": True,
        "aa": True,
        "abba": True,
        "b": False,
        "ba": False,
        "": False
    },

    "a|ε": {
        "": True,
        "a": True,
        "aa": False,
        "aaa": False,
        "aaaa": False,
        "aaaaa": False,
        "aaaaaa": False
    }
}


print("REGEX-TO-DFA VISUALIZER TEST")
print("=" * 60)
print("Author: Teriyana Mack")
print("Course: CS 6041 - Theory of Computation")
print("Semester: Fall 2026")
print("Testing the complete regex-to-DFA conversion process.")

total_tests = 0
passed_tests = 0
equivalent_cases = 0
summary = []


# Test each regular expression.
for regex, test_strings in test_cases.items():

    print("\n" + "=" * 60)
    print("Regular Expression:", regex)
    print("=" * 60)

    # Convert the regular expression to an NFA.
    nfa = regex_to_nfa(regex)

    # Convert the NFA to a DFA.
    dfa = subset_construction(nfa)

    # Minimize the DFA.
    minimized = minimize_dfa(dfa)

    original_count = len(dfa.states)
    minimized_count = len(minimized.states)

    removed = original_count - minimized_count
    reduction = (removed / original_count) * 100

    print("\nNFA Construction")
    print("Number of NFA states:", len(nfa.states))

    print("\nOriginal DFA")
    print("States:", sorted(dfa.states))
    print("Number of states:", original_count)
    print("Start state:", dfa.start_state)
    print("Accept states:", sorted(dfa.accept_states))

    print("\nMinimized DFA")
    print("States:", sorted(minimized.states))
    print("Number of states:", minimized_count)
    print("Start state:", minimized.start_state)
    print("Accept states:", sorted(minimized.accept_states))

    print("\nMinimization Results")
    print("States removed:", removed)
    print(f"State reduction: {reduction:.2f}%")

    # Verify that minimization preserves the language.
    equivalent, counterexample = check_equivalence(
        dfa, minimized
    )

    print("\nEquivalence Verification")

    if equivalent:
        equivalent_cases += 1
        print("The DFAs are equivalent.")
        print("The symmetric difference is empty.")
    else:
        print("The DFAs are not equivalent.")
        print("Counterexample:", repr(counterexample))

    print("\nString Testing")
    print("-" * 60)

    case_passed = 0

    for text, expected in test_strings.items():

        original_result = dfa.accepts(text)
        minimized_result = minimized.accepts(text)

        passed = (
            original_result == expected
            and minimized_result == expected
        )

        total_tests += 1

        if passed:
            passed_tests += 1
            case_passed += 1
            status = "PASS"
        else:
            status = "FAIL"

        print(
            repr(text),
            "| Expected:", expected,
            "| Original:", original_result,
            "| Minimized:", minimized_result,
            "|", status
        )

    print("\nTests passed:",
          case_passed, "/", len(test_strings))

    summary.append((
        regex,
        len(nfa.states),
        original_count,
        minimized_count,
        reduction,
        equivalent
    ))


# Test invalid regular expressions.
print("\n" + "=" * 60)
print("INVALID REGULAR EXPRESSION TESTING")
print("=" * 60)

invalid_expressions = [
    "",
    "(ab",
    "a|",
    "*a",
    "a)",
    "a+b"
]

invalid_passed = 0

for regex in invalid_expressions:
    try:
        regex_to_nfa(regex)
        print(repr(regex), "| FAIL: Invalid input accepted")

    except ValueError as error:
        invalid_passed += 1
        print(repr(regex), "| PASS:", str(error))


# Display the final experimental results.
print("\n" + "=" * 60)
print("FINAL TESTING SUMMARY")
print("=" * 60)

for regex, nfa_count, original, minimized, reduction, equivalent in summary:
    print(
        f"{regex}: "
        f"NFA={nfa_count}, "
        f"DFA={original}, "
        f"Minimized={minimized}, "
        f"Reduction={reduction:.2f}%, "
        f"Equivalent={equivalent}"
    )

print("\nValid regular expressions tested:", len(test_cases))
print("Equivalent DFA pairs:", equivalent_cases)
print("Total string tests:", total_tests)
print("String tests passed:", passed_tests)
print("String tests failed:", total_tests - passed_tests)
print(f"String test pass rate: {passed_tests / total_tests * 100:.2f}%")

print("\nInvalid expressions tested:", len(invalid_expressions))
print("Invalid expressions correctly rejected:", invalid_passed)

if (
    passed_tests == total_tests
    and equivalent_cases == len(test_cases)
    and invalid_passed == len(invalid_expressions)
):
    print("\nAll tests passed.")
else:
    print("\nSome tests failed.")
    raise AssertionError("Testing failed.")
