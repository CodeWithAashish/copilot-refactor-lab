import pytest
from main import bubble_sort, sum_of_squares


def test_bubble_sort_empty_and_single():
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([42]) == [42]


@pytest.mark.parametrize(
    "input_list, expected",
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([4, 2, 1], [1, 2, 4]),
        ([1, 1, 1], [1, 1, 1]),
        ([5, -1, 3, -1], [-1, -1, 3, 5]),
        ([4, 2, 4], [2, 4, 4]),
    ],
)
def test_bubble_sort_various(input_list, expected):
    #test
    result = bubble_sort(input_list.copy())
    assert isinstance(result, list)
    assert result == expected


def test_bubble_sort_does_not_modify_input_list():
    data = [4, 3, 2, 1]
    copy = data.copy()
    bubble_sort(copy)
    assert data == [4, 3, 2, 1]


def test_sum_of_squares():
    assert sum_of_squares([1, 2, 3, 4, 5]) == 55
    assert sum_of_squares([]) == 0
    assert sum_of_squares([-2, 3]) == 13