# Handoff: python-leetcode

Cập nhật: 2026-12-29

## Mục tiêu

Môi trường để vọc Python và luyện lại LeetCode theo lịch trượt 89 buổi, bắt đầu 2026-12-29. Nếu học đều thì xong 2027-04-17.

## Trạng thái

- Repo nằm ở `C:\WorkHere\Free\python-leetcode`, nhánh `main`, **chưa commit gì**.
- `.venv` dùng Python 3.14, có pytest và pytest-cov.
- 70 bài đều để trống. `pytest` báo 73 failed vì bài 155 có 4 test. Đây là chủ ý: failed = chưa giải.
- `progress.csv` và `attempts/` chưa có, `track.py` tự tạo khi dùng lần đầu.

## Các phần

| Phần | Nội dung |
|---|---|
| `playground/` | 4 file thí nghiệm Python |
| `problems/` | 70 bài: đủ 45 bài trong lịch, 25 bài ngoài lịch |
| `templates/` | Bản trắng của 70 bài, để phẳng, pytest không quét |
| `plan/` | `schedule.csv` (thứ tự buổi), `problems.csv` (tên và chủ đề), `config.json` (ngày bắt đầu, ngày nghỉ) |
| `track.py` | `today`, `redo`, `done`, `stats`, `off` |
| `tests/` | Test của `track.py`, coverage 100% cả dòng lẫn nhánh |
| `CLAUDE.md` | Luật gia sư |
| `.vscode/settings.json` | Pytest, tắt gợi ý AI inline cho Python |

## Quy ước

- Mỗi bài một file `p<số 4 chữ số>_<tên>.py`, tên không trùng nhau: docstring (đề, link), class, test. Bài 155 và 703 dùng tên class của LeetCode thay cho `Solution`.
- Thêm bài mới thì chép cả bản trắng vào `templates/`.
- Bài trong `00_python` có dòng "Luyện:" gợi ý công cụ Python.
- Bài cho trả kết quả theo thứ tự tùy ý thì test sort trước khi so sánh.
- Không để lời giải mẫu trong repo.

## Cách track.py tính

- **Ngày học:** ngày không thuộc `rest_weekdays` và `days_off` trong `plan/config.json`. Ngày của từng buổi được tính khi chạy, không lưu ở đâu.
- **Ngày gốc** của buổi thứ n là ngày học thứ n kể từ `start_date`.
- **Buổi kế** là buổi chưa xong đầu tiên, rơi vào hôm nay hoặc ngày gốc, lấy ngày muộn hơn. Hôm nay đã xong một buổi thì tính từ ngày mai. Các buổi sau xếp mỗi ngày học một buổi.
- **Số buổi trễ** là số ngày học từ ngày gốc của buổi kế đến hết hôm qua.
- **Mã session:** cột `session` trong `progress.csv` là buổi được tính, để trống là làm thêm. Chỉ buổi kế được nhận bài, nên các buổi luôn xong theo thứ tự.
- **Hẹn làm lại** và `stats` theo chủ đề dùng kết quả gần nhất của mỗi bài. Điểm yếu: hint 1, solution 2, chia cho số bài đã làm; chủ đề toàn solo không bị coi là yếu.
- **`off`** dời cả ngày gốc, nên ngày nghỉ (kể cả thêm sau) không bị tính trễ.
- Khi đã có `progress.csv`, đừng đổi mã `session` trong `schedule.csv`.

## Giới hạn

- 24 bài mới có ít nhất 4 ca test, một số bài cũ chỉ có 2 hoặc 3 ca. Không đo tốc độ, vẫn cần nộp lên LeetCode.
- `done` không biết bài đã được làm lại từ bản trắng hay chưa: phải tự chạy `redo` trước.
- `done PY1/PY2/PY3` chỉ ghi nhận, không kiểm tra các bài `00_python` đã làm chưa.
- Cấu hình VS Code chưa mở thử trong VS Code. Cần mở thẳng thư mục `python-leetcode`.

## Tiếp theo

1. Commit lần đầu.
2. Bắt đầu buổi 1 (PY1): `python track.py today`.
