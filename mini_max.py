def minimax(depth, node_index, is_max, values, max_depth):
    if depth == max_depth:
        return values[node_index]

    if is_max:
        best = -1000
        for i in range(2):
            val = minimax(depth + 1, node_index * 2 + i, False, values, max_depth)
            best = max(best, val)
        return best
    else:
        best = 1000
        for i in range(2):
            val = minimax(depth + 1, node_index * 2 + i, True, values, max_depth)
            best = min(best, val)
        return best


# Testcase
values = [3, 5, 6, 9, 1, 2, 0, -1]
result = minimax(0, 0, True, values, 3)
print("Minimax Result:", result)
