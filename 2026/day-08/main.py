def part1(inp : list[str]):
    seed = "X" + inp[0].split(":")[1].strip()
    password_start = int(inp[1].split(":")[1].strip())
    password_len = int(inp[2].split(":")[1].strip())

    s, i, ans = seed, 0, 0
    while(True) :
        s += s[i : 2 * i :][::-1]
        i += 1
        if(len(s) >= password_start + password_len) :
            ans = s[password_start : password_start + password_len]
            print("ans : ", ans)
            break
    
# TODO : Ahhhh
def part2(inp : list[str]):
    seed = "X" + inp[0].split(":")[1].strip()
    password_start = int(inp[1].split(":")[1].strip()) + 100_000_000_000_000
    password_len = int(inp[2].split(":")[1].strip())

    # At nth step, the total length of the string = seed_len + (n * (n + 1)) / 2
    # So, to get a min of password_start + password_len. n is around 10^7 for 
    # the given example ... Recursion maybe idk ...


    # abcde --> abcde[a] ---> abcde[a][cb] ---> abcde[a][cb][edc] 
    # ---> abcde[1a][2cb][3edc][4caed[1]]
    # ---> abcde[1a][2cb][3edc][4caed[1]][5ebcae[1][2][3]]
    # ---> abcde[1a][2cb][3edc][4caed[1]][5ebcae[1][2][3]][6cdebca[1][2][3]]
    # ---> abcde
    #       [1a]
    #       [2cb]
    #       [3edc]
    #       [4caed[1]]
    #       [5ebcae[1][2][3]]
    #       [6cdebca[1][2][3]]
    #       [7accdebc[2][3][4]] <--- need info on group 2, 3 and 4

if __name__ == "__main__":
    with open("in.txt", "r") as f:
        inp = f.read().strip().split("\n")
    
    part2(inp)
