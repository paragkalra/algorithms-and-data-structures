# n is a 32 bit integer
def reverse_bits(n: int):
    result = 0
    for i in range(32):
        bit = (n >> i) & 1
        result += (bit << (31 - i))
    return result


if __name__ == "__main__":
    print(reverse_bits(21) == 2818572288)