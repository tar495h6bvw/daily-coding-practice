"""Day 25: Single Number.

Every element appears twice except one. Find the single one.
XOR-ing all numbers cancels the pairs (x ^ x = 0, x ^ 0 = x),
leaving the unpaired value. O(n) time, O(1) extra space.
"""


def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result


if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([1]) == 1
    assert single_number([0, 1, 0]) == 1
    assert single_number([-1, -1, -2]) == -2
    assert single_number([7, 3, 5, 3, 5, 7, 9]) == 9
    print("All tests passed.")
