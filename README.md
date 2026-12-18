# python-practice

My personal Python practice repository. Each folder is one exercise or small project I build while learning, so you can follow my progress from the first scripts onward.

I'm learning Python through online courses and with the help of AI tools, which I use as a mentor to get feedback and guidance. I write and test the code myself. The goal is to build a steady habit of writing code, not to publish perfect code, so early exercises are simple on purpose and I improve them as I learn.

**Status:** work in progress, updated as I learn.

## Projects

| # | Project | What it does | Concepts practiced |
|---|---------|--------------|--------------------|
| 01 | [cash-machine](./01-cash-machine) | Console ATM with a PIN, a menu, balance, deposits and withdrawals | `while` loops, `if/elif/else`, `input()`, input validation, constants, boolean flags, counters, f-strings |
| 02 | [collatz-hypothesis](./02-collatz-hypothesis) | Prints every step of the Collatz sequence for a number and counts the steps until it reaches 1 | `while` loops, `%` and `//`, input validation, counters |
| 03 | [guess-the-number](./03-guess-the-number) | Console game where you guess a random secret number from 1 to 100 in up to 7 attempts, with higher/lower hints. Invalid input doesn't use up attempts, but 3 in a row end the game. When a round ends you can play again, with the counters and the number reset | `while` loops with compound conditions, nested loops, `if/elif/else`, `continue`, `random.randint()`, input validation (`strip()`, `isdigit()`, range checks), constants, boolean flags, counters, f-strings |
| 04 | [bubble-sort](./04-bubble-sort) | Sorts a list with bubble sort and prints it after each pass. Each pass compares one pair fewer than the last, and the loop stops after a pass with no swaps | `while` with a boolean flag, `for` with `range()`, list indexing, swapping two values in one line, counters |
| 05 | [grade-report](./05-grade-report) | Asks for the name and grade of 5 students, then prints the list, a ranking from highest to lowest, a pass/fail count, the group average, the students at or above the average, and the highest and lowest grades with who got them (ties included) | parallel lists, `append()`, `for` with `range()` and `len()`, `float()`, finding max/min with a variable, `", ".join()`, input validation, accumulator, f-string number formatting, list copies with `[:]`, bubble sort on parallel lists, stable ordering for ties, counters, constants, filtering into a new list, comparing floats with `round()` |

More exercises will be added as I learn new topics.

## Repository structure

```
python-practice/
├── README.md
├── 01-cash-machine/
│   ├── README.md
│   └── cash_machine.py
├── 02-collatz-hypothesis/
│   └── collatz_hypothesis.py
├── 03-guess-the-number/
│   └── guess_the_number.py
├── 04-bubble-sort/
│   └── bubble_sort.py
└── 05-grade-report/
    └── grade_report.py
```

## How to run an exercise

1. Install [Python 3](https://www.python.org/downloads/).
2. Clone the repository:
   ```
   git clone https://github.com/lyrusdev/python-practice.git
   ```
3. Go into an exercise folder and run it. For example:
   ```
   cd python-practice/01-cash-machine
   python cash_machine.py
   ```

## Learning path

- [x] Variables, `input()`, `if/else`
- [x] `while` and `for` loops
- [x] Validating user input without crashing the program
- [x] Lists: indexing, methods and sorting
- [ ] Tuples and dictionaries
- [ ] Functions
- [ ] Error handling with `try/except`
- [ ] Working with files
- [ ] Modules and libraries

I'm still exploring which area of Python to focus on (backend, data analysis or automation), so this list will change.

## Conventions

- One folder per exercise, numbered in the order I build them.
- File, folder and variable names in English, using `snake_case` for code.
- Small, frequent commits with a message that says what changed.

## Notes

This repository is for practice. Some code, like the demo PIN in the cash machine, is hardcoded for learning purposes only. Real projects should never store credentials in the source code.

The program interface (menus and messages) is in Spanish.
