def amount(text):
    try:
        n = int(text)
        if n > 0:
            return n
    except ValueError:
        pass
    return None


print(amount("0"), amount("-5"), amount("250"))
