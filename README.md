# Regex-to-DFA Visualizer

**Author:** Teriyana Mack  
**Course:** CS 6041 – Theory of Computation  
**University:** Kennesaw State University  
**Semester:** Fall 2026

## Project Overview

This project is a Python-based visualizer that demonstrates how regular expressions are converted into nondeterministic finite automata (NFAs), deterministic finite automata (DFAs), and minimized DFAs. The purpose of this project is to make the automata construction process easier to understand and allow users to test whether strings are accepted or rejected.

## Features

- Regular expression parsing
- Thompson's construction
- NFA-to-DFA conversion
- DFA minimization
- Automata equivalence checking
- String acceptance and rejection testing
- Automata visualization

## Project Files

| File | Description |
|---|---|
| main.py | Main application entry point |
| regex_parser.py | Parses regular expressions |
| nfa.py | NFA representation |
| dfa.py | DFA representation and conversion |
| minimization.py | DFA minimization |
| equivalence.py | Automata equivalence checking |
| visualizer.py | Automata visualization |
| test_automata.py | Automated testing |
| test_results.txt | Saved testing results |

## How to Run

1. Download or clone the repository.
2. Open the project folder in PyCharm.
3. Configure a Python interpreter.
4. Open the terminal and run:

`python main.py`

## Testing

To run the automated tests, enter:

`python test_automata.py`

The automated tests check string acceptance and rejection and compare the behavior of the original and minimized DFAs.

## Results

The automated tests passed successfully. The original and minimized DFAs produced matching acceptance and rejection results for the tested strings.

## Limitations

The project focuses on basic regular expression operations, including union, concatenation, Kleene star, and parentheses. Advanced regular expression features are outside the scope of this project.

## References

- Thompson, K. (1968). Regular Expression Search Algorithm. Communications of the ACM, 11(6), 419–422.
- Sipser, M. (2013). Introduction to the Theory of Computation. Third Edition.