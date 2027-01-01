"""Day 28: contains duplicate."""


def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([]) is False
    assert contains_duplicate([7, 7]) is True
    assert contains_duplicate([-1, 0, 1]) is False
    assert contains_duplicate([5, 6, 7, 8, 5]) is True
    print("All tests passed.")
