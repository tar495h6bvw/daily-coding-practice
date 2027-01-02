"""Day 29: Intersection of two arrays.

Return the unique values that appear in both lists, sorted ascending.
"""


def intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    return sorted(set(nums1) & set(nums2))


if __name__ == "__main__":
    assert intersection([1, 2, 2, 1], [2, 2]) == [2]
    assert intersection([4, 9, 5], [9, 4, 9, 8, 4]) == [4, 9]
    assert intersection([1, 3], [2, 4]) == []
    assert intersection([], [1]) == []
    print("All tests passed.")
