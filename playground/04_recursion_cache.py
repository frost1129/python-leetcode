"""Đoán kết quả từng dòng trước khi chạy, rồi sửa và thử tiếp."""

import sys
from functools import cache
from itertools import accumulate, combinations, pairwise, permutations


def add(item, bucket=[]):  # bẫy: default chỉ được tạo một lần
    bucket.append(item)
    return bucket


print(add(1), add(2))


# Backtracking: vì sao phải lưu path[:] thay vì path?
def subsets(nums):
    result, path = [], []

    def walk(start):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            walk(i + 1)
            path.pop()

    walk(0)
    return result


print(subsets([1, 2, 3]))

calls = 0


@cache  # xóa dòng này rồi chạy lại, xem calls
def fib(n):
    global calls
    calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(25), "calls:", calls)


# Gán biến của hàm ngoài cần nonlocal; bỏ dòng nonlocal thì sao?
def counter():
    total = 0

    def step():
        nonlocal total
        total += 1
        return total

    step()
    return step()


print(counter(), "recursion limit:", sys.getrecursionlimit())
print(list(combinations([1, 2, 3], 2)), len(list(permutations([1, 2, 3]))))
print(list(accumulate([1, 2, 3, 4])), list(pairwise([1, 2, 3])))
