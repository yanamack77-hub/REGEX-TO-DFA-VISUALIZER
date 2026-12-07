# Regex-to-DFA Visualizer

**Author:** Teriyana Mack  
**Course:** CS 6041 – Theory of Computation  
**University:** Kennesaw State University  
**Semester:** Fall 2026

## Project Overview

This project is a Python-based visualizer that demonstrates how regular expressions are converted into nondeterministic finite automata (NFAs), deterministic finite automata (DFAs), and minimized DFAs. The purpose of this project is to make the automata construction process easier to understand and allow users to test whether strings are accepted or rejected.

In addition to converting regular expressions, the program demonstrates how DFA minimization reduces the number of states while preserving the recognized language.

## Features

- Regular expression parsing
- Thompson's NFA construction
- NFA-to-DFA conversion using subset construction
- DFA minimization using partition refinement
- Language equivalence checking using the symmetric-difference product construction
- Counterexample detection for non-equivalent DFAs
- String acceptance and rejection testing
- Automata visualization
- Invalid regular expression handling

## Supported Regular Expression Operations

| Operation | Symbol | Example |
|---|---|---|
| Union | `\|` | `a\|b` |
| Concatenation | Implicit | `ab` |
| Kleene star | `*` | `a*` |
| Grouping | `( )` | `(ab)*` |
| Empty string | `ε` | `a\|ε` |

## Project Files

| File | Description |
|---|---|
| main.py | Main application entry point |
| regex_parser.py | Parses regular expressions and constructs NFAs |
| nfa.py | NFA representation |
| dfa.py | DFA representation and subset construction |
| minimization.py | DFA minimization |
| equivalence.py | Language equivalence checking and counterexample detection |
| visualizer.py | Automata visualization |
| test_automata.py | Automated testing |
| test_results.txt | Saved experimental results |
| requirements.txt | Required Python packages |
| README.md | Project documentation and execution instructions |

## How to Run

1. Download or clone the repository.
2. Open the project folder in PyCharm or another Python IDE.
3. Configure a Python 3 interpreter with Tkinter support.
4. Install the required dependencies:

   `python -m pip install -r requirements.txt`

5. Launch the application:

   `python main.py`

6. Enter a regular expression and generate the corresponding NFA, DFA, and minimized DFA.
7. Enter a string to test whether it is accepted or rejected.

## Example

Regular expression: `(a|b)*abb`

This expression represents all strings over the alphabet {a, b} that end in `abb`.

| Input string | Expected result |
|---|---|
| abb | Accepted |
| aabb | Accepted |
| babb | Accepted |
| abababb | Accepted |
| ab | Rejected |
| aba | Rejected |
| ε | Rejected |

## Testing

Run the automated tests using:

`python test_automata.py`

The automated tests compare the acceptance results of the original and minimized DFAs against expected results. The tests also verify language equivalence and check whether invalid regular expressions are correctly rejected.

## Experimental Results

| Regular expression | NFA states | DFA states | Minimized states | Reduction |
|---|---:|---:|---:|---:|
| a*b | 6 | 4 | 3 | 25.00% |
| a\|b | 6 | 4 | 3 | 25.00% |
| ab | 4 | 4 | 4 | 0.00% |
| (a\|b)* | 8 | 3 | 1 | 66.67% |
| (ab)* | 6 | 4 | 3 | 25.00% |
| (a\|b)*abb | 14 | 5 | 4 | 20.00% |
| a(b\|a)* | 10 | 5 | 3 | 40.00% |
| a\|ε | 6 | 3 | 3 | 0.00% |
| **Total** | **60** | **32** | **24** | **25.00%** |

### Testing Summary

- Valid regular expressions tested: 8
- String tests passed: 49 out of 49
- String test pass rate: 100%
- DFA equivalence checks passed: 8 out of 8
- Invalid expressions correctly rejected: 6 out of 6
- Regular expressions with reduced DFA state counts: 6 out of 8
- Overall DFA state reduction: 25%
- Maximum individual state reduction: 66.67%

The complete experimental results are included in `test_results.txt`.

## Language Equivalence Verification

Two DFAs are equivalent if and only if they recognize the same language.

The program verifies equivalence by constructing and exploring the product automaton corresponding to the symmetric difference of the two languages. A product state is accepting if exactly one of its component states is accepting.

If an accepting product state is reachable from the initial product state, the two DFAs are not equivalent, and a counterexample can be returned. If no accepting product state is reachable, the symmetric difference is empty, and the two DFAs recognize the same language.

String testing provides additional empirical validation but does not, by itself, establish language equivalence.

## Limitations

The project focuses on basic regular expression operations, including union, concatenation, Kleene star, parentheses, and the empty string. Advanced regular expression features, such as character classes, backreferences, and lookahead assertions, are outside the scope of this project.

Subset construction can produce an exponential number of DFA states in the worst case. Therefore, larger regular expressions may require additional processing time and produce more complex visualizations.

The experiments focus on correctness, language preservation, and state reduction rather than runtime performance. Passing the selected test cases does not establish correctness for every possible regular expression.

## References

1. Thompson, K. (1968). Regular Expression Search Algorithm. *Communications of the ACM*, 11(6), 419–422.

2. Rabin, M. O., & Scott, D. (1959). Finite Automata and Their Decision Problems. *IBM Journal of Research and Development*, 3(2), 114–125.

3. Hopcroft, J. E. (1971). An n log n Algorithm for Minimizing States in a Finite Automaton. In *Theory of Machines and Computations*, 189–196.

4. Sipser, M. (2013). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning.