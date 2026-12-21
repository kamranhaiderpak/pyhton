import math


def idw(grid):
    # work on a copy so the original grid stays the same
    new_grid = [row[:] for row in grid]

    # go through the grid once and save the cells that have a value,
    # I need their position later to get the distance
    known = []
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] is not None:
                known.append((r, c, grid[r][c]))

    # if the whole grid is None there is nothing to calculate from,
    # so just give it back with the None values
    if len(known) == 0:
        return new_grid

    # go through the grid again, this time to fill the empty cells
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] is None:
                weight_sum = 0
                value_sum = 0

                # every known cell has some effect on the empty one
                for kr, kc, value in known:
                    # straight line distance between the two cells
                    d = math.sqrt((r - kr) ** 2 + (c - kc) ** 2)

                    # power is 2, so near cells count much more than far ones
                    w = 1 / d ** 2

                    # add up both parts of the IDW formula
                    weight_sum += w
                    value_sum += w * value

                # weighted average = estimated value for this cell
                new_grid[r][c] = value_sum / weight_sum

    return new_grid


example_input = [
    [1.0, None, 3.0],
    [None, None, 2.0],
    [4.0, 5.0, None]
]

result = idw(example_input)

# print one row per line so it looks like a grid
for row in result:
    print(row)

# the example in the instructions gives 7.05 / 2.95 = 2.39 for this cell
print("row 0, col 1:", round(result[0][1], 2))

# look in each row to be sure no None is left
for row in result:
    if None in row:
        print("there is still a None in", row)

# no None in this grid, so it should come back the same
print(idw([[1, 2], [3, 4]]))

# only None in this grid, so it stays None
print(idw([[None, None], [None, None]]))
