"""Đoán kết quả từng dòng trước khi chạy, rồi sửa và thử tiếp."""

a = [10, 20, 30, 40, 50]
print(a[-2:], a[::-1], a[1:4:2])
print(a[10:])  # slice ngoài phạm vi có lỗi không? Còn a[10]?

# Gán không copy
b = a
c = a[:]
b.append(60)
print(len(a), len(c))

# Bẫy ma trận: hàng nào bị đổi?
bad = [[0] * 3] * 2
good = [[0] * 3 for _ in range(2)]
bad[0][0] = good[0][0] = 1
print(bad, good)

# Chuỗi là bất biến: gom vào list rồi join, đừng += trong vòng lặp dài
chars = list("hello")
chars[0] = "J"
print("".join(chars), ord("c") - ord("a"), chr(ord("a") + 2))

for i, (x, y) in enumerate(zip("abc", [1, 2, 3])):
    print(i, x, y)

# Chia số âm: // và int(/) khác nhau
print(-7 // 2, int(-7 / 2), -7 % 3)

# Thử thêm: xoay list sang phải k bước chỉ bằng slicing.
