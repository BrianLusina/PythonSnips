def cycle_length_queries(n: int, queries: list[list[int]]) -> list[int]:
    """
    Calculate cycle lengths for pairs of nodes in a complete binary tree.

    Args:
        n: The height of the binary tree
        queries: List of node pairs [a, b] to find cycle length between

    Returns:
        List of cycle lengths for each query
    """
    result = []

    for node_a, node_b in queries:
        # Initialize the cycle length counter, it starts at 1 for the additional edge between node a and b
        cycle_length = 1

        # Move both nodes up the tree until they meet their common ancestor
        while node_a != node_b:
            if node_a > node_b:
                # Move the larger node up the tree to its parent(right shift is equivalent to division by 2)
                node_a >>= 1
            else:
                node_b >>= 1
            # Increment the cycle length for each step taken
            cycle_length += 1

        # Add the computed cycle length for node a and b to the result list
        result.append(cycle_length)

    return result
