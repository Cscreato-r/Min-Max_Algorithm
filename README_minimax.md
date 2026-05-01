# Minimax Algorithm

## Description
This program implements the Minimax algorithm, which is used in decision-making and game theory. It assumes two players:

- Maximizer (tries to maximize score)
- Minimizer (tries to minimize score)

The algorithm explores all possible moves and selects the optimal one.

## How It Works
- The game is represented as a complete binary tree.
- Leaf nodes contain utility values.
- The algorithm recursively evaluates nodes from bottom to top.

## Code Structure
- `minimax()` -> recursive function for decision making
- Input:
  - depth
  - node index
  - is_max (boolean)
  - values (leaf nodes)
  - max_depth

## Example
```python
values = [3, 5, 6, 9, 1, 2, 0, -1]
```

## Output
```text
Minimax Result: 5
```

## How to Run
```bash
python minimax.py
```

## Applications
- Tic Tac Toe
- Chess (basic version)
- Decision making problems

## Limitations
- Very slow for large trees
- Explores all possibilities (no pruning)
