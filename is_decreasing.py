# Author: Ayush Rajbhandari
# GitHub username: AyushRajbhandari
# Date: 6-20-26
# Description: Defines an is_decreasing function that recursively
#              checks if a list of numbers is in strictly decreasing order

def is_decreasing(num_list):
    """
    Recursively checks if a list of numbers is strictly decreasing.
    """
    # Base case: If the list is reduced to 1 or 0 elements, the remaining sequence has no violations, so it is decreasing.
    if len(num_list) <= 1:
        return True

    # Check if the decreasing rule works. If the first element is less than or equal to the second, return False.
    if num_list[0] <= num_list[1]:
        return False

    # Recursive step: Call the function again to remove the first element that we just checked.
    return is_decreasing(num_list[1:])

