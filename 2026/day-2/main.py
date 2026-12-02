from collections import Counter
from itertools import permutations

mp = {
    "r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5
}
inv_map = {v : k for k, v in mp.items()}

def part1(inp):
    cur, ans = 0, 0
    for ch in inp :
        if mp[ch] > cur :
            ans += (mp[ch] - cur)
        else :
            # right side + left side
            ans += (6 - cur) + (mp[ch])
        cur = mp[ch]

    # print("ans : ", ans)
    return ans

# There is definitely a better solution than this
def part2(inp) :

    ans, max_score = [], -1

    # for (i, perm) in enumerate(permutations(inp)) :
    #     perm = "".join(list(perm))
    #     score = part1(perm)
    #     if(score >= max_score) :
    #         ans = [perm, score]
    #         max_score = score

    # Are groups better ?

    freq = Counter(inp)

    # [r...][o...][y...][g...][b...][v...]
    groups = [0, 1, 2, 3, 4, 5]

    for perm in permutations(groups) :
        cur = ""
        for ele_ind in perm :
            ele = inv_map[ele_ind]
            cur += (ele * freq[ele])
        score = part1(cur)
        if(score >= max_score) :
            ans = [cur, score]
            max_score = score

    print("ans : ", ans)

if __name__ == "__main__":
    with open("in.txt", "r") as f:
        inp = f.read().strip()

    part2(inp)
