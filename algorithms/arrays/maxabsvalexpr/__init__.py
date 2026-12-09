from math import inf
from itertools import pairwise


def max_abs_val_expr(arr1: list[int], arr2: list[int]) -> int:
    # Direction coefficients for handling absolute value cases
    # Each pair represents coefficients for arr1[i] and arr2[i]
    # The 4 cases handle all combinations when removing absolute values
    direction_coefficients = (1, -1, -1, 1, 1)
    result = -inf

    # Iterate through the pairs of coefficients using pairwise
    # This gives us (1, -1), (-1, -1), (-1, 1), (1, 1)
    for coeff_arr1, coeff_arr2 in pairwise(direction_coefficients):
        max_value = -inf
        min_value = inf

        # Process each index and corresponding values from both arrays
        for index, (value1, value2) in enumerate(zip(arr1, arr2)):
            # Calculate the expression for current coefficients
            current_expression = coeff_arr1 * value1 + coeff_arr2 * value2 + index

            # Track maximum and minimum values for this coefficient combination
            max_value = max(current_expression, max_value)
            min_value = min(current_expression, min_value)

            # update the global maximum with the difference. The difference represents the maximum absolute value expression
            result = max(result, max_value - min_value)

    return result


def max_abs_val_expr2(arr1, arr2):
    # Initialize the four transformed expressions.
    first_value = arr1[0] + arr2[0]
    second_value = arr1[0] + arr2[0]
    third_value = arr1[0] - arr2[0]
    fourth_value = arr1[0] - arr2[0]

    # Track minimum and maximum values for each transformation.
    first_min = first_max = first_value
    second_min = second_max = second_value
    third_min = third_max = third_value
    fourth_min = fourth_max = fourth_value

    # Process every index using the four sign combinations.
    for i in range(1, len(arr1)):
        first_value = arr1[i] + arr2[i] + i
        second_value = arr1[i] + arr2[i] - i
        third_value = arr1[i] - arr2[i] + i
        fourth_value = arr1[i] - arr2[i] - i

        # Update the range for each transformation.
        first_min = min(first_min, first_value)
        first_max = max(first_max, first_value)
        second_min = min(second_min, second_value)
        second_max = max(second_max, second_value)
        third_min = min(third_min, third_value)
        third_max = max(third_max, third_value)
        fourth_min = min(fourth_min, fourth_value)
        fourth_max = max(fourth_max, fourth_value)

    # Return the largest transformed range.
    return max(
        first_max - first_min,
        second_max - second_min,
        third_max - third_min,
        fourth_max - fourth_min,
    )
