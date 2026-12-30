"""Đoán kết quả từng dòng trước khi chạy, rồi sửa và thử tiếp."""

import heapq
from bisect import bisect_left, bisect_right
from collections import deque

# Nhiều tiêu chí: điểm giảm dần, tên tăng dần
people = [("An", 8), ("Chi", 9), ("Binh", 9)]
print(sorted(people, key=lambda person: (-person[1], person[0])))
print([3, 1, 2].sort())  # vì sao lại ra thế này?

# heapq là min-heap; muốn max-heap thì đổi dấu
heap = [5, 1, 4]
heapq.heapify(heap)
heapq.heappush(heap, 0)
print(heapq.heappop(heap), heap[0])
print(heapq.nlargest(2, [5, 1, 4]))

# Vị trí chèn vào mảng đã sort
nums = [1, 2, 2, 2, 3]
print(bisect_left(nums, 2), bisect_right(nums, 2), bisect_left(nums, 9))

# Queue cho BFS: list.pop(0) là O(n), deque.popleft() là O(1)
queue = deque([1, 2, 3])
queue.append(4)
print(queue.popleft(), queue)

# Thử thêm: dùng bisect đếm số lần xuất hiện của 2 trong nums.
