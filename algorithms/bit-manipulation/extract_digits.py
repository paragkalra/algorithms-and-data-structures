def extract_digits(n: int):
    digits = []
    while n > 0:
        digit = n % 10
        n //= 10
        digits.insert(0, digit)
    return digits


if __name__ == "__main__":
    print(extract_digits(12345))
    print(extract_digits(98354321))
