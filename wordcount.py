import sys


def count_words(text):
    if not text:
        return 0
    return len(text.split())


def main():
    if len(sys.argv) < 2:
        print("Usage: python wordcount.py <file>")
        sys.exit(1)
    with open(sys.argv[1]) as f:
        text = f.read()
    print(count_words(text))


if __name__ == "__main__":
    main()
