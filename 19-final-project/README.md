# Expense register

## Purpose of the program
A simple command-line Python application to record, view, and summarize personal expenses.

## Requirements and acceptance criteria
- Add an expense with amount, category, and optional note.
- Reject invalid or negative amounts with a clear error message.
- List recorded expenses and calculate the total spent.
- Persist data in a file (e.g., JSON or CSV) and handle missing files gracefully.

## Increment plan
1. Create the project plan in `README.md`.
2. Implement core add/list/total functions in memory with unit tests (`assert`).
3. Add file saving/loading with `try`/`except FileNotFoundError`.
4. Add CLI input handling and final code quality cleanup.

## How to run
From the repository root:
```bash
python3 19-final-project/main.py