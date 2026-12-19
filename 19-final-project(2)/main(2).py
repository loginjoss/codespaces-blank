DATA_PATH = "expenses.txt"


def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            result = []
            for line in file:
                text = line.strip()
                if text:
                    result.append(int(text))
            return result
    except FileNotFoundError:
        return []


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(f"{amount}\n")


def total(expenses):
    return sum(expenses)


def main():
    expenses = load(DATA_PATH)
    if not expenses:
        expenses = [100, 250, 50]
        save(DATA_PATH, expenses)

    reloaded = load(DATA_PATH)
    print(total(reloaded))


if __name__ == "__main__":
    main()

