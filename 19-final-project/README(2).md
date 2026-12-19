# Expense register

## Purpose of the program
A command-line Python application for recording and viewing expenses in cents, persisting data to `expenses.txt`, and validating user input.

## Requirements and acceptance criteria
- Interactive menu supporting adding an expense (`1`), showing the total (`2`), and exiting (`0`).
- Input validation via `amount(text)` so only positive integers are accepted; invalid, zero, or negative inputs return `None`, print `Invalid amount`, and do not save to disk.
- Persistent storage via `load(path)` and `save(path, expenses)` using `expenses.txt` (ignored in Git via `.gitignore`).
- Total calculation via `total(expenses)` returning `0` for an empty list.

## Increment plan
1. Implement `total(expenses)` and the basic CLI menu.
2. Add file persistence with `load(path)` and `save(path, expenses)` and ignore `expenses.txt` in Git.
3. Add `amount(text)` validation and guard against saving invalid entries.
4. Add unit assertions and temporary file tests in `test_main.py`.
5. Complete `README.md` and submit final evidence.

## How to run
From the `19-final-project` directory:

```bash
python3 main.py
