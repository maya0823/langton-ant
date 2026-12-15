# Langton's Ant

A small program that runs Langton's ant for a given number of steps and prints the grid.

The ant starts on a white cell facing up. On a white cell it turns right, flips the cell to black, and moves forward. On a black cell it turns left, flips the cell to white, and moves forward. The pattern builds up over time and eventually settles into a highway.

## What you can learn

- How a simple local rule can produce complex global behavior.
- Using a dictionary as a sparse grid so memory stays low.
- Basic terminal visualization of a 2D cellular automaton.

## Learning from mistakes

- Direction wrapping with modulo is easy to get wrong at first. Test the four cases by hand.
- Large step counts produce big grids. The code warns and truncates the printout instead of flooding the terminal.

## How to run / usage

```
python3 langton_ant.py 100
python3 langton_ant.py 11000
python3 langton_ant.py 50 --max-size 40
```

Requires Python 3. No external packages.

## Brief notes

The ant is placed at the origin. The printed grid is cropped to the bounding box of all cells the ant has visited. Black cells are `#`, white cells are `.`.

## License

MIT
