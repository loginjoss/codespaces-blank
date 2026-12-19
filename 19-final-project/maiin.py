def amount(text):
    try:
        n = int(text)
        if n > 0:
            return n
    except ValueError:
        pass
    return None


def main():
    print(amount("0"), amount("-5"), amount("250"))


if __name__ == "__main__":
    main()
