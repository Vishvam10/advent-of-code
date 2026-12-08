from collections import deque


def part1(inp):

    def process(instructions: list[str]):
        val = 0
        for ins in instructions:
            ins = ins[1:-1]
            if ins == "oct":
                val = int(oct(val)[2:])
            elif ins == "bksp":
                val //= 10
            elif ins[0] == "*":
                val *= int(ins[1:])
            elif ins[0] == "/":
                val //= int(ins[1:])
            elif "->" in ins:
                a, b = ins.split("->")
                val = int(str(val).replace(a, b))
            else:
                if val == 0:
                    val = int(ins)
                else:
                    val = int(str(val) + ins)
        return val

    s = set()

    def solve(cur, depth):
        if depth == 3:
            return

        for button in inp:
            # Pick
            cur.append(button)

            val = process(cur)
            s.add(val)

            solve(cur, depth + 1)

            # Dont
            cur.pop()

    solve([], 0)
    ans = sum(s)
    print("ans : ", ans)


def part2(inp):

    def process(val, instruction):
        ins = instruction[1:-1]
        if ins == "oct":
            new_val = int(oct(val)[2:])
        elif ins == "bksp":
            new_val = val // 10
        elif ins[0] == "*":
            new_val = val * int(ins[1:])
        elif ins[0] == "/":
            new_val = val // int(ins[1:])
        elif "->" in ins:
            a, b = ins.split("->")
            new_val = int(str(val).replace(a, b))
        else:
            if val == 0:
                new_val = int(ins)
            else:
                new_val = int(str(val) + ins)
        if new_val > 9999:
            return val
        return new_val

    vis = {0}
    q = deque([0])
    # q = [0]

    while q:
        # val = q[0]
        # q = q[1:]
        val = q.popleft()

        for button in inp:
            nxt = process(val, button)

            if nxt not in vis:
                vis.add(nxt)
                q.append(nxt)

    print("ans : ", sum(vis))


if __name__ == "__main__":
    with open("in.txt") as f:
        inp = f.read().strip().split(" ")
    part2(inp)
