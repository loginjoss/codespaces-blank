from pathlib import Path
from main import amount, load, save, total

assert amount("abc") is None
assert amount("0") is None
assert amount("-5") is None
assert amount("250") == 250

assert total([100, 250]) == 350
assert total([]) == 0

test_file = Path("test_expenses.txt")
save(test_file, [100, 250, 50])
assert load(test_file) == [100, 250, 50]
test_file.unlink(missing_ok=True)

print("OK")
