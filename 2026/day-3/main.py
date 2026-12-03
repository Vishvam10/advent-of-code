def part1(inp):
    """
    Convolve with AND with these as masks ? ... Inp has
    a max of side length of 142 ...

    {
        "2" : [
            [1, 1],
            [1, 1]
        ],
        "3" : [
            [1, 0, 1],
            [0, 0, 0],
            [1, 0, 1],
        ],
        "4" : [
            [1, 0, 0, 1],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [1, 0, 0, 1],
        ],
        [
            [0, 1, 0, 1],
            [0, 0, 0, 0],
            [1, 0, 1, 0],
            [0, 0, 0, 0],
        ]
        ...
    }

    Maybe conv is not needed ... just a bunch of offsets ?

    For side length "sl", at (x, y), check whether ALL OF
    these pos have #, if so increment ?

    (x, y), (x + sl, y), (x, y + sl), (x + sl, y + sl)

    And do for all side lengths ...
    """

    def get_squares(mat, nRows, nCols, sl) :
        ans, offset = 0, sl - 1
        for i in range(len(mat)) :
            for j in range(len(mat[0])) :
                if(
                    (i + offset < nRows) and
                    (j + offset < nCols)
                ) :
                    ans += (
                        (mat[i][j]) +
                        (mat[i + offset][j]) +
                        (mat[i][j + offset]) +
                        (mat[i + offset][j + offset])
                    ) == 4
        return ans

    nRows, nCols = len(inp), len(inp[0])
    ans = 0
    for sl in range(2, 143) :
        ans += get_squares(inp, nRows, nCols, sl)
    print("ans : ", ans)

# Can we do for rot in rotations, do part 1 ... ? Or is it
# some manhattan distance stuff per index ...
def part2(inp) :

    """

                        [1] (x1, y1)
                    . . # . .
                    . . . . .
      (x4, y4) [4]  # . . . # [2] (x2, y2)
                    . . . . .
                    . . # . .
                        [3] (x3, y3)


    So, we sorta need to mirror the CHOSEN OFFSET in the
    other directions for the other 3 co-ordinates ...

    P1 : (x, y)
    P2 : (x + a, y + b)
    P3 : (x + a - b, y + b + a)
    P4 : (x - b, y + a)

    Offsets for "x" can be anything from 0 to nRows and for
    THAT point, offsets for "y" needs to be from -nCols to
    nCols because we need to consider both the sides from
    THAT starting point

    """

    def get_squares(mat, nRows, nCols) :
        ans = 0
        for i in range(nRows):
            for j in range(nCols):
                if not mat[i][j]:
                    continue
                for a in range(nRows):
                    for b in range(-nCols, nCols):
                        if a == 0 and b <= 0:
                            continue
                        pts = [
                            (i, j),
                            (i + a, j + b),
                            (i + a - b, j + b + a),
                            (i - b, j + a)
                        ]
                        ans += (
                            all(
                                0 <= x < nRows and
                                0 <= y < nCols
                                for x, y in pts
                            )
                            and (
                                all(mat[x][y] for x, y in pts)
                            )
                        )

        # We double count the squares, so / 2 here
        return ans // 2

    nRows, nCols = len(inp), len(inp[0])
    ans = get_squares(inp, nRows, nCols)

    print("ans : ", ans)

if __name__ == "__main__":
    with open("in.txt") as f:
        inp = [
            [1 if c == '#' else 0 for c in line.strip()]
            for line in f if line.strip()
        ]

    part2(inp)
