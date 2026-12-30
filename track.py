"""Practice tracker for plan/schedule.csv. Run `python track.py -h` for the commands."""

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from itertools import islice, takewhile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RETRY_DAYS = {"solution": 3, "hint": 7}
WEIGHT = {"solo": 0, "hint": 1, "solution": 2}
PY_SESSIONS = {
    "PY1": "list (gợi ý 1470, 283), dict (gợi ý 383, 387)",
    "PY2": "set (gợi ý 349, 36), enumerate (gợi ý 2942, 2089)",
    "PY3": "zip (gợi ý 1768, 867), sort(key) (gợi ý 2418, 1636)",
}
# session is empty for extra practice
FIELDS = ["date", "id", "result", "minutes", "pattern", "session"]


def now():
    return datetime.now()


def read_csv(name):
    path = ROOT / name
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def read_config():
    return json.loads((ROOT / "plan/config.json").read_text(encoding="utf-8-sig"))


def study_days(config, start):
    """Yield every study day from start on, skipping rest weekdays and days off."""
    while True:
        if start.strftime("%A") not in config["rest_weekdays"] and str(start) not in config["days_off"]:
            yield start
        start += timedelta(1)


def load():
    """Return (sessions, progress). Each session gets "left" (ids to do) and "last" (last entry date)."""
    sessions, progress = read_csv("plan/schedule.csv"), read_csv("progress.csv")
    for session in sessions:
        entries = [entry for entry in progress if entry["session"] == session["session"]]
        finished = {entry["id"] for entry in entries}
        session["left"] = [pid for pid in session["problem_ids"].split(";") if pid not in finished]
        session["last"] = max((entry["date"] for entry in entries), default="")
    return sessions, progress


def upcoming(sessions):
    """The first unfinished session. Only this one can receive credit, so sessions finish in order."""
    return next((session for session in sessions if session["left"]), None)


def forecast(sessions, today):
    """Return (day of the next session, sessions behind, finish day)."""
    index = next((i for i, session in enumerate(sessions) if session["left"]), None)
    if index is None:
        return None, 0, max(date.fromisoformat(session["last"]) for session in sessions)
    config = read_config()
    original = next(islice(study_days(config, date.fromisoformat(config["start_date"])), index, None))
    behind = sum(1 for _ in takewhile(lambda day: day < today, study_days(config, original)))
    studied_today = any(session["last"] == str(today) and not session["left"] for session in sessions)
    start = max(today + timedelta(studied_today), original)
    next_day = next(study_days(config, start))
    finish = next(islice(study_days(config, start), len(sessions) - index - 1, None))
    return next_day, behind, finish


def retry_dates(progress):
    """Map problem id to its retry date, judged by the latest result only."""
    latest = {entry["id"]: entry for entry in progress}
    return {
        pid: date.fromisoformat(entry["date"]) + timedelta(RETRY_DAYS[entry["result"]])
        for pid, entry in latest.items()
        if entry["result"] in RETRY_DAYS
    }


def problem_file(folder, pid):
    found = [] if pid in PY_SESSIONS else list((ROOT / folder).rglob(f"p{int(pid):04d}_*.py"))
    if not found:
        raise SystemExit(f"Không tìm thấy bài {pid} trong {folder}/.")
    return found[0]


def unused(path):
    if path.exists():
        raise SystemExit(f"{path.name} đã tồn tại, đợi một giây rồi chạy lại.")
    return path


def cmd_today(args):
    sessions, progress = load()
    problems = {problem["id"]: problem for problem in read_csv("plan/problems.csv")}
    today = now().date()

    def label(pid, show_topic=False):
        if pid in PY_SESSIONS:
            return f"{pid}  Mỗi chủ đề 2 bài trong problems/00_python: {PY_SESSIONS[pid]}"
        if pid not in problems:
            return f"{pid}  {problem_file('problems', pid).stem[6:].replace('_', ' ')}"
        topic = f"  [{problems[pid]['topic']}]" if show_topic else ""
        return f"{pid}  {problems[pid]['title']}{topic}"

    def show(session):
        print(f"  Buổi {session['session']}: {session['kind']}, {session['minutes']} phút")
        for pid in session["problem_ids"].split(";"):
            mark = " " if pid in session["left"] else "x"
            print(f"    [{mark}] {label(pid, session['kind'] == 'new')}")

    session = upcoming(sessions)
    next_day, behind, _ = forecast(sessions, today)
    finished = [s for s in sessions if s["last"] == str(today) and not s["left"]]
    due = [
        pid
        for pid, day in retry_dates(progress).items()
        if day <= today and not (session and pid in session["left"])
    ]

    print(f"Hôm nay {today}, trễ {behind} buổi")
    for done_session in finished:
        show(done_session)
    if session is None:
        print("Đã xong toàn bộ lịch.")
    else:
        if next_day != today:
            if not finished:
                print("  Hôm nay không có buổi nào.")
            print(f"Buổi kế, ngày {next_day} (có thể học luôn hôm nay)")
        show(session)
    if due:
        print("Làm thêm: bài đến hạn làm lại, không ảnh hưởng lịch chính")
        for pid in due:
            print(f"    [ ] {label(pid)}")
    if due or (session and session["kind"] in ("redo", "mix", "test")):
        print("Làm lại bài cũ thì chạy `python track.py redo <id>` trước để có bản trắng.")


def cmd_redo(args):
    template = problem_file("templates", args.id)
    current = problem_file("problems", args.id)
    if current.read_bytes() == template.read_bytes():
        raise SystemExit(f"Bài {args.id} đang là bản trắng, không có gì để lưu.")
    folder = ROOT / "attempts"
    folder.mkdir(exist_ok=True)
    attempt = unused(folder / f"{args.id}_{now():%Y%m%d_%H%M%S}.py")
    current.rename(attempt)
    shutil.copyfile(template, current)
    print(f"Đã lưu bài cũ vào attempts/{attempt.name}. {current.name} đã về bản trắng.")


def tests_pass(path):
    command = [sys.executable, "-m", "pytest", "-q", str(path)]
    return subprocess.run(command, cwd=ROOT, env={**os.environ, "PYTHONUTF8": "1"}).returncode == 0


def cmd_done(args):
    if not args.pattern.strip():
        raise SystemExit("Phải ghi dấu hiệu nhận ra pattern.")
    if args.id in PY_SESSIONS:
        if args.result != "solo":
            raise SystemExit("Buổi PY chỉ ghi solo.")
    elif not tests_pass(problem_file("problems", args.id)):
        raise SystemExit("Test chưa qua (hoặc không chạy được), chưa ghi gì vào progress.csv.")

    sessions, _ = load()
    today = now().date()
    session = upcoming(sessions)
    number = session["session"] if session and args.id in session["left"] else ""

    path = ROOT / "progress.csv"
    is_new = not path.exists()
    with path.open("a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        if is_new:
            writer.writerow(FIELDS)
        writer.writerow([today, args.id, args.result, args.minutes, args.pattern.strip(), number])
    print(f"Đã ghi {args.id}: {args.result}, {args.minutes} phút.")
    if not number:
        print("Tính là làm thêm, không tính vào buổi nào của lịch.")
    elif session["left"] == [args.id]:
        print(f"Xong buổi {number}.")
    else:
        print(f"Buổi {number} còn: {', '.join(pid for pid in session['left'] if pid != args.id)}.")
    if args.result in RETRY_DAYS:
        print(f"Hẹn làm lại: {today + timedelta(RETRY_DAYS[args.result])}.")


def cmd_stats(args):
    sessions, progress = load()
    today = now().date()
    finished = sum(not session["left"] for session in sessions)
    print(f"Buổi đã xong: {finished}/{len(sessions)} ({finished / len(sessions):.0%})")
    _, behind, finish = forecast(sessions, today)
    print(f"Số buổi trễ: {behind}")
    print(f"Ngày {'dự kiến xong' if upcoming(sessions) else 'đã xong'}: {finish}")

    topics = {problem["id"]: problem["topic"] for problem in read_csv("plan/problems.csv")}
    latest = {entry["id"]: entry["result"] for entry in progress if entry["id"] not in PY_SESSIONS}
    by_topic = defaultdict(Counter)
    for pid, result in latest.items():
        by_topic[topics.get(pid, "Ngoài lịch")][result] += 1
    print("Kết quả gần nhất của mỗi bài (solo/hint/solution)")
    for topic, count in by_topic.items():
        print(f"  {topic}: {count['solo']}/{count['hint']}/{count['solution']}")

    score = {
        topic: sum(WEIGHT[result] * n for result, n in count.items()) / count.total()
        for topic, count in by_topic.items()
        if topic != "Ngoài lịch"
    }
    weak = sorted((topic for topic in score if score[topic]), key=lambda topic: -score[topic])[:3]
    print("Chủ đề yếu nhất:", ", ".join(weak) or "chưa có")

    practiced = {entry["date"] for entry in progress}
    config = read_config()
    planned = takewhile(lambda day: day <= today, study_days(config, date.fromisoformat(config["start_date"])))
    streak = 0
    for day in reversed(list(planned)):
        if str(day) in practiced:
            streak += 1
        elif day != today:  # today is not over yet
            break
    print(f"Số ngày luyện liên tiếp: {streak}")


def cmd_off(args):
    config = read_config()
    if next(study_days(config, args.day)) != args.day:
        raise SystemExit(f"{args.day} vốn đã là ngày nghỉ.")
    config["days_off"] = sorted([*config["days_off"], str(args.day)])
    text = json.dumps(config, ensure_ascii=False, indent=2) + "\n"
    (ROOT / "plan/config.json").write_text(text, encoding="utf-8")
    print(f"Đã thêm ngày nghỉ {args.day}.")


def problem_id(text):
    return text.upper() if text.upper() in PY_SESSIONS else str(int(text))


def positive(text):
    if int(text) < 1:
        raise ValueError
    return int(text)


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", line_buffering=True)
    parser = argparse.ArgumentParser(description="Theo dõi lịch luyện LeetCode")
    commands = parser.add_subparsers(required=True, metavar="lệnh")

    def command(name, run, text):
        sub = commands.add_parser(name, help=text)
        sub.set_defaults(run=run)
        return sub

    command("today", cmd_today, "buổi hôm nay hoặc buổi kế, bài đến hạn làm lại")
    redo = command("redo", cmd_redo, "lưu bài cũ vào attempts/ và lấy lại bản trắng")
    redo.add_argument("id", type=problem_id)
    done = command("done", cmd_done, "chạy test rồi ghi kết quả")
    done.add_argument("id", type=problem_id)
    done.add_argument("result", choices=WEIGHT)
    done.add_argument("minutes", type=positive)
    done.add_argument("pattern", help="dấu hiệu nhận ra pattern")
    command("stats", cmd_stats, "thống kê")
    off = command("off", cmd_off, "thêm một ngày nghỉ")
    off.add_argument("day", type=date.fromisoformat, metavar="YYYY-MM-DD")
    args = parser.parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    main()
