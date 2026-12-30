# Python × LeetCode

Chỗ để vọc Python và luyện lại LeetCode.

- `playground/`: thí nghiệm Python. Đoán kết quả, chạy, rồi sửa để thử tiếp.
- `problems/`: mỗi file là một bài gồm đề tóm tắt, `Solution` để trống và test.
- `plan/`: thứ tự buổi (`schedule.csv`), danh sách bài (`problems.csv`), ngày bắt đầu và ngày nghỉ (`config.json`).
- `track.py`: xem lịch, ghi kết quả vào `progress.csv`, thống kê.
- `templates/`: bản trắng của mọi bài, đừng sửa. `attempts/`: các lần làm cũ.
- `CLAUDE.md`: luật gia sư khi hỏi Claude trong repo này.
- `lc.py`: `ListNode`, `TreeNode` và hàm dựng từ list.

## Cài đặt (đã làm sẵn trên máy này)

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Dùng hằng ngày

```powershell
.venv\Scripts\Activate.ps1

python track.py today                    # hôm nay làm gì, trễ mấy buổi, bài nào đến hạn làm lại
python track.py redo 217                 # bài làm lại: cất bài cũ vào attempts/, lấy bản trắng
pytest -k p0217                          # test bài đang làm
python track.py done 217 solo 25 "cần biết đã gặp chưa -> set"
python track.py stats                    # % buổi, số buổi trễ, ngày dự kiến xong, chủ đề yếu, chuỗi ngày
```

- Mở bài bằng Ctrl+P rồi gõ số bài, ví dụ `p0217`. Buổi redo, mix, test giấu chủ đề nên đừng tìm theo thư mục.
- `done` chạy test trước và chỉ ghi khi test qua. Kết quả ghi thật: `solo` tự làm, `hint` có gợi ý (làm lại sau 7 ngày), `solution` đã xem lời giải (làm lại sau 3 ngày).
- Buổi PY1, PY2, PY3: làm bài trong `00_python` (xem Lộ trình), rồi `python track.py done PY1 solo 30 "ghi chú"`. Lệnh này không chạy test.

Lịch tự trượt theo bạn:

- Lỡ một ngày thì buổi chưa xong chờ sang ngày học kế tiếp, các buổi sau lùi theo. `today` và `stats` cho biết đang trễ mấy buổi.
- Xong buổi hôm nay mà muốn học bù hoặc học trước thì làm luôn buổi kế trong `today`.
- Các buổi phải xong theo thứ tự. Bài không thuộc buổi đang chờ được ghi là làm thêm. Buổi có 2 bài chỉ xong khi `done` cả 2.
- Bài hẹn làm lại do `hint`, `solution` là việc làm thêm, không đẩy lùi lịch.
- Bận thì báo trước: `python track.py off 2027-01-15`. Ngày nghỉ không bị tính trễ. Muốn bỏ ngày nghỉ thì xóa ngày đó trong `days_off` của `plan/config.json`.

Lệnh khác:

```powershell
python -i playground\01_list_string.py   # chạy thí nghiệm rồi ở lại để gõ tiếp
pytest -q --tb=no                        # passed = đã giải, failed = chưa
pytest -k p0217 --pdb                    # dừng tại chỗ sai để soi biến
pytest tests --cov=track --cov-branch    # test của track.py
```

Giải xong thì dán class lên LeetCode để chấm đầy đủ; test ở đây chỉ có vài ca.
Thêm bài mới: tạo `problems/<chủ đề>/p<số 4 chữ số>_<tên>.py` theo mẫu có sẵn, rồi chép bản trắng vào `templates/`.

## Cách luyện một bài

1. Tự nghĩ ít nhất 20 phút, viết cách brute force trước nếu bí.
2. Vẫn bí thì nói với Claude đã thử gì và kẹt ở đâu để nhận gợi ý từng nấc.
3. Test qua thì gõ "chấm" để được nhận xét.
4. Ghi kết quả bằng `done`, kèm dấu hiệu nhận ra pattern.

## Lộ trình

Thứ tự 89 buổi nằm trong `plan/schedule.csv`. File không ghi ngày: `track.py` tự xếp mỗi ngày một buổi theo `plan/config.json`. Xem ngày dự kiến xong bằng `python track.py stats`.

| Chặng | Buổi | Bài mới, theo thứ tự |
|---|---|---|
| 0 Python | 1 đến 3 | PY1, PY2, PY3 |
| 1 Easy | 4 đến 21 | 217, 242, 1, 125, 121, 20, 704, 206, 21 |
| 2 Medium | 22 đến 46 | 141, 49, 347, 238, 167, 15, 3, 424, 155, 739, 74, 875 |
| 3 Tree | 47 đến 64 | 226, 104, 100, 543, 110, 102, 199, 1448, 98 |
| 4 Heap, Graph, DP | 65 đến 89 | 703, 1046, 215, 200, 695, 133, 994, 207, 417, 70, 198, 322 |

Mỗi buổi PY làm 2 bài cho mỗi chủ đề trong `problems/00_python/`. Nên chừa 217, 242, 128 vì ba bài này có trong lịch.

| Buổi | Chủ đề | Gợi ý |
|---|---|---|
| PY1 | list, dict | 1470, 283 và 383, 387 |
| PY2 | set, enumerate | 349, 36 và 2942, 2089 |
| PY3 | zip, sort(key) | 1768, 867 và 2418, 1636 |

Bài ngoài lịch, làm thêm khi rảnh: 33, 19, 78, 39 và phần Python cơ bản dưới đây.

### Python cơ bản

Nằm trong `problems/00_python/`. Chạy cả chủ đề bằng đường dẫn, ví dụ `pytest problems\00_python\5_zip`.

| Chủ đề | Có sẵn (dễ đến khó) |
|---|---|
| list | 1470, 283, 118, 189 |
| dict | 242, 383, 387, 560 |
| set | 217, 349, 36, 128 |
| enumerate | 2942, 2089, 219, 599 |
| zip | 1768, 867, 14, 205 |
| sort(key) | 2418, 1636, 56, 179 |
