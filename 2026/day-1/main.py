from collections import Counter


def part1(inp) :
    ans = 1
    mp = Counter(inp)
    for k, v in mp.most_common(3):
        ans *= k
    print("ans : ", ans)


def part2(inp):
    mp = Counter(inp)
    ans = 1
    for k, _ in mp.most_common()[:-2:-1]:
        ans *= k
    print("ans : ", ans)


if __name__ == "__main__":
    with open("in.txt", "r") as f:
        inp = list(map(int, f.read().split()))

    part2(inp)
