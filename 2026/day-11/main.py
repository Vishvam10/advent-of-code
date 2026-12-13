
# ruff : noqa : S102

# I'm pretty sure part 2 will make me parse stuff 😭
def part1(inp):
    ins = ["acc = 2026"]
    for line in inp.splitlines():
        if " if " in line:
            line += " else acc"
        ins.append(line)
    ns = {}
    exec("\n".join(ins), ns)
    print(ns["acc"])



def worker(args):
    start, end, ins = args
    ans = 0

    for x in range(start, end):
        acc = x

        for op, value, cond in ins:
            if cond:
                operator, val = cond
                if operator == "<" and acc >= val:
                    continue
                if operator == ">" and acc <= val:
                    continue

            if op == "+":
                acc += value
            else:
                acc = value - acc

        ans += acc == 2026

    return ans

# TODO : Tried the brute force thing in C++, didn't work
# Need to optimize the instruction execution itself ...
def part2(inp):
    pass

if __name__ == "__main__":
    with open("in.txt") as f:
        inp = f.read().strip()

    print(part2(inp))
