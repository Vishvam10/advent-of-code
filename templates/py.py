# For redirection
# input = sys.stdin.read
# inp = list(map(int, input().split()))

def main(inp):
    return inp


if __name__ == "__main__":
    with open("in.txt", "r") as f:
        inp = list(map(int, f.read().split()))

    main(inp)
