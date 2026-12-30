"""Đoán kết quả từng dòng trước khi chạy, rồi sửa và thử tiếp."""

from collections import Counter, defaultdict
from timeit import timeit

count = Counter("mississippi")
print(count.most_common(2), count["z"])
print(Counter("listen") == Counter("silent"))

groups = defaultdict(list)
for word in ["apple", "ant", "bee"]:
    groups[word[0]].append(word)
print(dict(groups))
groups["x"]  # chỉ đọc thôi, nhưng key có được tạo không?
print("x" in groups)

# Key phải hashable: tuple được, list thì sao?
seen = {(0, 1)}
print((0, 1) in seen)
print({1, 2, 3} & {2, 3, 4}, {1, 2} | {3}, {1, 2} - {2})

# Tìm trong list là O(n), trong set là O(1)
n = 100_000
numbers = list(range(n))
number_set = set(numbers)
print("list", timeit(lambda: n - 1 in numbers, number=100))
print("set ", timeit(lambda: n - 1 in number_set, number=100))

# Thử thêm: tăng n gấp 10, hai con số trên đổi thế nào?
