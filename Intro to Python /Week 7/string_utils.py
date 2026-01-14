DEFAULT_TEXT = "python"

def make_palindrome(text):
    return text + text[::-1]

if __name__ == "__main__":
    print("DEFAULT TEXT:", DEFAULT_TEXT)
    print("Palindrome:", make_palindrome(DEFAULT_TEXT))

    samples = ["abc", "hello", "race"]
    for s in samples:
        print(f"{s} -> {make_palindrome(s)}")