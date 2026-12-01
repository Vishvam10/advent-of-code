import sys
from collections import Counter


def main() :
    inp = list(map(int, sys.stdin.read().split()))
    ans, n = 1, 3
    mp = Counter(inp)

    # Part 1
    for k, v in mp.most_common(n) :
        ans *= k
    print(ans)

    # Part 2
    ans = 1
    for k, v in mp.most_common()[:-n-1:-1] :
        print(k, v)
        ans *= k
    print(ans)



if __name__ == "__main__" :
    main()
