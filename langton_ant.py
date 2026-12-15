#!/usr/bin/env python3
"""
Langton's ant simulator.
Pure Python, stdlib only.
"""

import argparse
import sys

# Directions: 0=up, 1=right, 2=down, 3=left
DX = [0, 1, 0, -1]
DY = [-1, 0, 1, 0]

def simulate(steps, size=None):
    # Use a dict for sparse grid: (x, y) -> color (0 white, 1 black)
    grid = {}
    x, y = 0, 0
    direction = 0  # start facing up
    min_x = max_x = min_y = max_y = 0

    for _ in range(steps):
        color = grid.get((x, y), 0)
        if color == 0:
            # White: turn right, flip to black
            direction = (direction + 1) % 4
            grid[(x, y)] = 1
        else:
            # Black: turn left, flip to white
            direction = (direction - 1) % 4
            grid[(x, y)] = 0

        # Move forward
        x += DX[direction]
        y += DY[direction]
        min_x = min(min_x, x)
        max_x = max(max_x, x)
        min_y = min(min_y, y)
        max_y = max(max_y, y)

    # Determine bounds
    width = max_x - min_x + 1
    height = max_y - min_y + 1

    # Optional size limit for display
    if size is not None:
        # Center the view or just clip; for simplicity print full if small enough
        pass

    # Build string representation
    lines = []
    for row in range(min_y, max_y + 1):
        line = []
        for col in range(min_x, max_x + 1):
            c = grid.get((col, row), 0)
            line.append('#' if c == 1 else '.')
        lines.append(''.join(line))

    return '\n'.join(lines), len(grid), (width, height)

def main():
    parser = argparse.ArgumentParser(
        description="Simulate Langton's ant and print the resulting grid."
    )
    parser.add_argument(
        "steps",
        type=int,
        help="Number of steps to simulate"
    )
    parser.add_argument(
        "--max-size",
        type=int,
        default=80,
        help="Warn if grid exceeds this width or height (default 80)"
    )
    args = parser.parse_args()

    if args.steps < 0:
        print("Steps must be non-negative.", file=sys.stderr)
        sys.exit(1)

    grid_str, black_cells, (width, height) = simulate(args.steps)

    print(f"After {args.steps} steps:")
    print(f"Grid size: {width} x {height}")
    print(f"Black cells: {black_cells}")
    print()
    if width > args.max_size or height > args.max_size:
        print(f"Grid is large ({width}x{height}). Showing first {args.max_size} chars of each line.")
        for line in grid_str.splitlines():
            print(line[:args.max_size])
    else:
        print(grid_str)

if __name__ == "__main__":
    main()
