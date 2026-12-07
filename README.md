# Regex-to-DFA Visualizer

**Author:** Teriyana Mack  
**Course:** CS 6041 – Theory of Computation  
**University:** Kennesaw State University  
**Semester:** Fall 2026

## Project Overview

This project uses Python to demonstrate how a regular expression is converted into an NFA, a DFA, and a minimized DFA. Users can visualize each automaton and enter strings to see whether they are accepted or rejected.

## Features

- Regular expression parsing
- Thompson's construction
- NFA-to-DFA conversion
- DFA minimization
- DFA equivalence checking
- String testing
- Automata visualization

The program supports union (`|`), concatenation, Kleene star (`*`), parentheses, and the empty string (`ε`).

## Project Files

| File | Description |
|---|---|
| main.py | Runs the application |
| regex_parser.py | Parses regular expressions |
| nfa.py | NFA representation |
| dfa.py | DFA representation and conversion |
| minimization.py | Minimizes the DFA |
| equivalence.py | Checks DFA equivalence |
| visualizer.py | Displays the automata |
| test_automata.py | Tests the program |
| test_results.txt | Saved test results |
| requirements.txt | Required Python packages |
| README.md | Project instructions |

## How to Run

Download or clone the repository and open the project folder. Make sure Python 3 and Tkinter are installed.

Install the required packages:

`python -m pip install -r requirements.txt`

Run the program:

`python main.py`

Enter a regular expression to generate the automata. You can then enter a string to check whether it is accepted or rejected.

## Example

Regular expression: `(a|b)*abb`

This expression accepts strings over {a, b} that end in `abb`.

| String | Result |
|---|---|
| abb | Accepted |
| aabb | Accepted |
| babb | Accepted |
| ab | Rejected |
| aba | Rejected |

## Testing and Results

To run the automated tests:

`python test_automata.py`

The following results were obtained:

- 8 regular expressions tested
- 49 out of 49 string tests passed
- 8 out of 8 DFA equivalence checks passed
- 6 out of 6 invalid expressions correctly rejected
- Overall DFA state reduction: 25%
- Largest state reduction: 66.67%

The symmetric-difference product construction is used to verify that the original and minimized DFAs recognize the same language. String testing is used as an additional check.

Full results can be found in `test_results.txt`.

## Limitations

The program only supports basic regular expression operations. Advanced features such as character classes and backreferences are not supported. Runtime performance was not measured.

## References

1. Thompson, K. (1968). Regular Expression Search Algorithm. *Communications of the ACM*, 11(6), 419–422.
2. Rabin, M. O., & Scott, D. (1959). Finite Automata and Their Decision Problems. *IBM Journal of Research and Development*, 3(2), 114–125.
3. Hopcroft, J. E. (1971). An n log n Algorithm for Minimizing States in a Finite Automaton. *Theory of Machines and Computations*, 189–196.
4. Sipser, M. (2013). *Introduction to the Theory of Computation* (3rd ed.).