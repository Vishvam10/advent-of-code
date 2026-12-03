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
    ...
}

Maybe conv is not
needed ... just a bunch of offsets ?

For side length "sl", at (x, y), check whether ALL OF
these pos have #, if so increment ?

(x, y), (x + sl, y), (x, y + sl), (x + sl, y + sl)

And do for all side lenghts ...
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

def part1(inp):
    nRows, nCols = len(inp), len(inp[0])
    ans = 0
    for sl in range(2, 143) :
        ans += get_squares(inp, nRows, nCols, sl)
    print("ans : ", ans)

# Can we do for rot in rotations, do part 1 ... ? Or is it
# some manhattan distance stuff per index ...
def part2(inp) :
    pass



if __name__ == "__main__":
    with open("in.txt") as f:
        inp = [
            [1 if c == '#' else 0 for c in line.strip()]
            for line in f if line.strip()
        ]

    part1(inp)
