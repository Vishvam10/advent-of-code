
from __future__ import annotations

import json


class Node:
    def __init__(
        self,
        name: str,
        x: int | None = None,
        y: int | None = None,
        between_a: str | None = None,
        between_b: str | None = None,
        from_a: str | None = None,
        from_a_dist_diff: tuple[int, int] | None = None
    ) -> None:
        self.name = name
        self.x = x
        self.y = y
        self.between_a = between_a
        self.between_b = between_b
        self.from_a = from_a
        self.from_a_dist_diff = from_a_dist_diff

    def __repr__(self) -> str:
        return json.dumps({
            "name": self.name,
            "x": self.x,
            "y": self.y,
            "between_a": self.between_a,
            "between_b": self.between_b,
            "from_a": self.from_a,
            "from_a_dist_diff": self.from_a_dist_diff
        }, indent=2)

    @property
    def position(self) -> tuple[int, int] | None:
        if self.x is not None and self.y is not None:
            return (self.x, self.y)
        return None

    @property
    def between_nodes(self) -> tuple[str, str] | None:
        if self.between_a is not None and self.between_b is not None:
            return (self.between_a, self.between_b)
        return None

    @property
    def from_node(self) -> tuple[str, tuple[int, int]] | None:
        if self.from_a is not None and self.from_a_dist_diff is not None:
            return (self.from_a, self.from_a_dist_diff)
        return None


def solve(
    node_name: str,
    mp: dict[str, Node]
) -> tuple[int, int]:

    node = mp[node_name]

    pos = node.position
    if pos is not None:
        return pos

    if node.between_nodes is not None:
        a, b = node.between_nodes
        ax, ay = solve(a, mp)
        bx, by = solve(b, mp)

        node.x = (ax + bx) // 2
        node.y = (ay + by) // 2

    if node.from_node is not None:
        from_a, dist_diff = node.from_node
        x, y = solve(from_a, mp)

        node.x = x + dist_diff[0]
        node.y = y + dist_diff[1]

    pos = node.position
    assert pos is not None
    return pos


def part1(mp: dict[str, Node]):
    START = "SHOVEL"
    print(solve(START, mp))

# TODO : Is it some form of system of linear equation stuff ?
# Tried inferring positions from relationships but I'm not able
# to get the co-ordinates of X (or many other intermediate nodes)
def part2(mp : dict[str, Node]) :
    pass

def parse_input(inp: list[str]):

    def parse_coords(coord: str) -> tuple[int, int]:
        a = coord.split(",")
        return (int(a[0]), int(a[1]))

    mp = {}

    for line in inp:
        # A is between B and C
        # We know A and C, we need to find B
        # appears_in[B] = [bet(A, C)]
        # PTKD is -219,+131 from QF

        if "is at" in line:
            name, rem = line.split("is at")
            pos = parse_coords(rem.strip())
            node = Node(name.strip(), pos[0], pos[1])

            mp[name.strip()] = node

        elif "is between" in line:
            name, rem = line.split("is between")
            a_name, b_name = map(str.strip, rem.split("and"))

            node = Node(
                name.strip(),
                between_a=a_name,
                between_b=b_name
            )

            mp[name.strip()] = node

        elif "is" in line and "from" in line:
            name, rem = line.split("is")
            diff, from_name = rem.split("from")
            diff = parse_coords(diff.strip())

            node = Node(
                name.strip(),
                from_a=from_name.strip(),
                from_a_dist_diff=diff
            )

            mp[name.strip()] = node

    return mp


if __name__ == "__main__":
    with open("in.txt") as f:
        mp = parse_input(f.read().strip().split("\n"))

    part1(mp)
