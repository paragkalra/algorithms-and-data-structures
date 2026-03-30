# Find if a string is alphanumeric without using built-in functions


def is_alphanumeric1(s: str) -> bool:
    for c in s:
        if not (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9')):
            return False
    return True


print(is_alphanumeric1("Hello World"))
print(is_alphanumeric1("HelloWorld"))

def is_alphanumeric2(s: str) -> bool:
    for c in s:
        if not ('A' <= c <= 'Z' or 'a' <= c <= 'z' or '0' <= c <= '9'):
            return False
    return True

print(is_alphanumeric2("Hello World"))
print(is_alphanumeric2("HelloWorld"))