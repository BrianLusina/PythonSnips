def longest_common_prefix(s: str, t: str) -> int:
    # Get the lengths of both strings
    s_len, t_len = len(s), len(t)

    # Initialize pointers for both strings, s and t
    s_pointer, t_pointer = 0, 0

    # Flag to track if we have already used our one removal allowed
    removal_used = False

    # Iterate through both strings
    while s_pointer < s_len and t_pointer < t_len:
        # Check if characters at both positions match
        if s[s_pointer] != t[t_pointer]:
            # If characters don't match and we have already used our one allowed removal
            if removal_used:
                # We can't continue
                break
            # Use our one allowed removal, skip character in s
            removal_used = True
        else:
            # characters match, advance pointer in t
            t_pointer += 1
        # always advance pointer in s
        s_pointer += 1

    # Return the length of the matched prefix
    return t_pointer


def longest_common_prefix_2(s: str, t: str) -> int:
    # Store the string lengths.
    s_length = len(s)
    t_length = len(t)
    min_length = min(s_length, t_length)

    # Find the first mismatch without deleting a character.
    common_length = 0
    while common_length < min_length and s[common_length] == t[common_length]:
        common_length += 1

    # Return the existing prefix when one string is fully matched.
    if common_length == min_length:
        return common_length

    # Store shifted suffix matching lengths after each possible deletion.
    shifted_lengths = [0] * (min_length + 1)

    # Compare s[index + 1:] with t[index:] from right to left.
    for index in range(min_length - 1, -1, -1):
        if index + 1 < s_length and s[index + 1] == t[index]:
            shifted_lengths[index] = 1 + shifted_lengths[index + 1]

    # Keep the best result from no deletion or one valid deletion.
    best_length = common_length
    for index in range(common_length + 1):
        best_length = max(best_length, index + shifted_lengths[index])

    # Return the maximum common prefix length.
    return best_length
