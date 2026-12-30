"""Day 26: merge two sorted lists."""


def merge_two_sorted_lists(a: list[int], b: list[int]) -> list[int]:
    merged: list[int] = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])
    merged.extend(b[j:])
    return merged


if __name__ == "__main__":
    assert merge_two_sorted_lists([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert merge_two_sorted_lists([], [1, 2]) == [1, 2]
    assert merge_two_sorted_lists([1, 2], []) == [1, 2]
    assert merge_two_sorted_lists([], []) == []
    assert merge_two_sorted_lists([1, 1, 2], [1, 3]) == [1, 1, 1, 2, 3]
    assert merge_two_sorted_lists([-3, 0], [-1, 2]) == [-3, -1, 0, 2]
    print("All tests passed.")
