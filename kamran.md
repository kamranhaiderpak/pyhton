# IDW Interpolation

`idw.py` contains the function `idw(grid)`. It fills every `None` cell in a 2D
list with an Inverse Distance Weighting estimate (power p = 2) and returns a new
grid. The input grid is not changed.

If all cells are `None`, there is no data to estimate from, so they stay `None`.

## How to run

Only Python 3 is needed, no extra packages:

```
python idw.py
```

This prints the filled example grid. The cell at row 0, column 1 should be
about 2.39.
