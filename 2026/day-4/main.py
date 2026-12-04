"""
r g b r g b r g b r

We can use the barcode printer at most once
here ... so, just check for all group
lengths but with constraints

                0 1 2 3 4 5 6 7
For example, in o ? ? v ? ? ? y, these are the
restrictions on positions :

- o : {1}
- v : {3}
- y : {9}

And during pattern expansion, we can get the
indices for each char ?

So, say pattern was : "ovy" => pattern length
= n = 3 => This is the offset. Say, starting
point for that char was "st", positions at
which it can occur :

positions(char) = [st, st + n, st + 2n, ...]

For patterns like these : "ovoy", we need a
union of positions for the repeating chars :

0 1 2 3   4 5 6 7   8 9 10 11 . . .
[o v o y] [o v o y] [o v o y] . . .

- "o" occurs at {0, 2, 4, 6, 8, 10, . . .}
Pattern index : {0, 1, 2, 3, 0, 1, . . .}

Hmm, if 2 positions have different
remainders, they can contain different
characters and if two positions have the same
remainder, they must contain the same
character ... unless one or both are "?" ...

So, just count based on remainders instead of
buckets for congruence stuff ... idk
"""

def min_pattern_len(s):
    for k in range(1, len(s) + 1):
        pat, flag = [None] * k, True
        for i, ch in enumerate(s):
            if ch == "?":
                continue
            j = i % k
            if (
                pat[j] is not None and pat[j] != ch
            ):
                flag = False
                break
            pat[j] = ch
        if flag:
            return k

    # Worst case scenario, just take the whole
    # input as pattern ?
    return len(s)


def part1(inp) :
    ans = 0

    for line in inp :
        if (
            (line.count("?") == len(line)) or
            (line.count("?") == len(line) - 1)
        ) :
            ans += 1
            continue

        ans += min_pattern_len(line)

    print("ans : ", ans)

def part2(inp) :
    inp = "".join(inp)
    ans = min_pattern_len(inp)
    print("ans : ", ans)

if __name__ == "__main__":
    with open("in.txt") as f:
        inp = f.read().split()

    part2(inp)
