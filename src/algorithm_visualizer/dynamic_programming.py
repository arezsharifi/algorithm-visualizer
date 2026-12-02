"""Classic dynamic-programming and sequence algorithms."""

from collections.abc import Sequence


def kadane(values: Sequence[int | float]) -> tuple[int | float, int, int]:
    """Return (maximum_sum, start_index, end_index); end index is inclusive."""
    if not values:
        raise ValueError("kadane requires at least one value")
    best_sum = current_sum = values[0]
    best_start = current_start = best_end = 0
    for index in range(1, len(values)):
        value = values[index]
        if current_sum + value < value:
            current_sum = value
            current_start = index
        else:
            current_sum += value
        if current_sum > best_sum:
            best_sum, best_start, best_end = current_sum, current_start, index
    return best_sum, best_start, best_end


def longest_common_subsequence(first: str, second: str) -> str:
    """Return one longest common subsequence of two strings."""
    rows, cols = len(first), len(second)
    table = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            if first[i - 1] == second[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    result = []
    i, j = rows, cols
    while i and j:
        if first[i - 1] == second[j - 1]:
            result.append(first[i - 1])
            i -= 1
            j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(result))
