import csv
import json
import runpy
import sys
from datetime import datetime

import pytest

import track

SCHEDULE = """session,stage,kind,problem_ids,minutes
1,0,learn,PY1,30
2,1 Easy,new,1,45
3,1 Easy,redo,1,30
4,1 Easy,mix,1;2,60
5,1 Easy,new,3,60
6,1 Easy,test,2,45
"""
CONFIG = {"start_date": "2026-12-29", "rest_weekdays": ["Sunday"], "days_off": []}
PROBLEMS = "id,title,topic\n1,One,Arrays\n2,Two,Trees\n3,Three,Graphs\n"
BLANK = "def solve():\n    ...\n\n\ndef test_solve():\n    assert solve() == 1\n"
SOLVED = BLANK.replace("...", "return 1  # tiếng Việt")


@pytest.fixture(autouse=True)
def repo(tmp_path, monkeypatch):
    for folder in ("plan", "problems/a", "templates"):
        (tmp_path / folder).mkdir(parents=True)
    (tmp_path / "plan/schedule.csv").write_text(SCHEDULE, encoding="utf-8")
    (tmp_path / "plan/problems.csv").write_text(PROBLEMS, encoding="utf-8")
    (tmp_path / "plan/config.json").write_text(json.dumps(CONFIG), encoding="utf-8")
    (tmp_path / "pytest.ini").write_text("[pytest]\npython_files = p*.py\n", encoding="utf-8")
    for name in ("p0001_one.py", "p0002_two.py", "p0003_three.py", "p0099_not_planned.py"):
        (tmp_path / "problems/a" / name).write_text(BLANK, encoding="utf-8")
        (tmp_path / "templates" / name).write_text(BLANK, encoding="utf-8")
    monkeypatch.setattr(track, "ROOT", tmp_path)
    return tmp_path


@pytest.fixture
def at(monkeypatch):
    def set_day(day):
        monkeypatch.setattr(track, "now", lambda: datetime.fromisoformat(f"{day} 08:30:00"))

    set_day("2026-12-29")
    return set_day


@pytest.fixture
def passing(monkeypatch):
    monkeypatch.setattr(track, "tests_pass", lambda path: True)


@pytest.fixture
def run(at, capsys):
    def call(*argv):
        track.main([str(arg) for arg in argv])
        return capsys.readouterr().out

    return call


def progress(repo):
    with (repo / "progress.csv").open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def configure(repo, **changes):
    (repo / "plan/config.json").write_text(json.dumps(CONFIG | changes), encoding="utf-8")


def finish(run, *pids):
    for pid in pids:
        run("done", pid, "solo", 10, "note")


# study days


def test_original_days_cross_new_year_and_sunday(repo):
    days = track.study_days(CONFIG, track.date(2026, 12, 29))
    assert [str(next(days)) for _ in range(6)] == [
        "2026-12-29", "2026-12-30", "2026-12-31", "2027-01-01", "2027-01-02", "2027-01-04",
    ]


def test_tet_break_is_skipped(run, at, repo):
    configure(repo, start_date="2027-02-03", days_off=[f"2027-02-{day:02}" for day in range(4, 11)])
    at("2027-02-03")
    assert "dự kiến xong: 2027-02-16" in run("stats")
    finish(run, "PY1")
    assert "Buổi kế, ngày 2027-02-11" in run("today")
    at("2027-02-07")
    out = run("today")
    assert "trễ 0 buổi" in out and "không có buổi nào" in out and "ngày 2027-02-11" in out
    at("2027-02-12")
    assert "trễ 1 buổi" in run("today")


def test_late_sessions_slide(run, at, passing):
    assert "dự kiến xong: 2027-01-04" in run("stats")
    at("2027-01-01")  # three study days missed
    out = run("today")
    assert "trễ 3 buổi" in out and "Buổi 1: learn" in out and "Buổi kế" not in out
    out = run("stats")
    assert "Số buổi trễ: 3" in out and "dự kiến xong: 2027-01-07" in out
    finish(run, "PY1")  # one session done, session 2 was planned for 12-30
    out = run("today")
    assert "trễ 2 buổi" in out and "Buổi kế, ngày 2027-01-02" in out
    assert "dự kiến xong: 2027-01-07" in run("stats")
    finish(run, 1)
    assert "trễ 1 buổi" in run("today")


def test_sunday_moves_to_monday_without_extra_delay(run, at):
    at("2027-01-03")
    out = run("today")
    assert "trễ 5 buổi" in out and "không có buổi nào" in out and "ngày 2027-01-04" in out
    at("2027-01-04")
    assert "trễ 5 buổi" in run("today")


def test_studying_ahead_keeps_original_days(run, at, passing):
    finish(run, "PY1", 1, 1)
    out = run("today")
    assert "trễ 0 buổi" in out and "Buổi kế, ngày 2027-01-01" in out
    assert "Buổi 1:" in out and "Buổi 3:" in out
    assert "dự kiến xong: 2027-01-04" in run("stats")
    at("2026-12-31")
    assert "không có buổi nào" in run("today")


def test_before_start_date(run, at):
    at("2026-12-20")
    out = run("today")
    assert "trễ 0 buổi" in out and "Buổi kế, ngày 2026-12-29" in out


def test_everything_finished(run, at, passing):
    finish(run, "PY1", 1, 1, 1, 2, 3, 2)
    at("2027-01-05")
    assert "Đã xong toàn bộ lịch" in run("today")
    out = run("stats")
    assert "6/6 (100%)" in out and "Số buổi trễ: 0" in out and "Ngày đã xong: 2026-12-29" in out
    assert "làm thêm" in run("done", 2, "solo", 10, "note")


# today


def test_today_shows_topic_only_for_new(run, passing):
    out = run("today")
    assert "[ ] PY1" in out and "00_python" in out
    finish(run, "PY1")
    assert "[ ] 1  One  [Arrays]" in run("today")
    finish(run, 1)
    upcoming = run("today").split("Buổi kế")[1]
    assert "[ ] 1  One" in upcoming and "Arrays" not in upcoming
    finish(run, 1)
    upcoming = run("today").split("Buổi kế")[1]
    assert "2  Two" in upcoming and "Trees" not in upcoming


def test_two_problem_session_needs_both(run, at, repo, passing):
    finish(run, "PY1", 1, 1)
    at("2027-01-01")
    assert "Buổi 4 còn: 1" in run("done", 2, "solo", 10, "note")
    assert "làm thêm" in run("done", 2, "solo", 10, "note")
    out = run("today")
    assert "[x] 2  Two" in out and "[ ] 1  One" in out and "Buổi kế" not in out
    at("2027-01-02")
    assert "trễ 1 buổi" in run("today")
    assert "Xong buổi 4" in run("done", 1, "solo", 10, "note")
    assert [entry["session"] for entry in progress(repo)] == ["1", "2", "3", "4", "", "4"]


@pytest.mark.parametrize("result, early, due", [("solution", "2026-12-31", "2027-01-01"), ("hint", "2027-01-04", "2027-01-05")])
def test_retry_is_extra_work(run, at, passing, result, early, due):
    assert f"Hẹn làm lại: {due}" in run("done", 99, result, 10, "note")
    at(early)
    assert "Làm thêm" not in run("today")
    at(due)
    before = run("today")
    assert "[ ] 99  not planned" in before.split("Làm thêm")[1]
    finish(run, 99)
    after = run("today")
    assert "Làm thêm" not in after
    assert after.splitlines()[0] == before.splitlines()[0]  # the main schedule did not move
    assert "Buổi 1: learn" in after


def test_retry_not_listed_twice(run, at, passing):
    finish(run, "PY1")
    run("done", 1, "solution", 10, "note")
    at("2027-01-04")
    out = run("today")
    assert "Buổi 3: redo" in out and "Làm thêm" not in out


# redo


def test_redo_keeps_attempt_and_restores_blank(run, repo):
    current = repo / "problems/a/p0001_one.py"
    current.write_text(SOLVED, encoding="utf-8")
    run("redo", "0001")
    assert (repo / "attempts/1_20261229_083000.py").read_text(encoding="utf-8") == SOLVED
    assert current.read_text(encoding="utf-8") == BLANK


def test_redo_never_overwrites_attempt(run, repo):
    current = repo / "problems/a/p0001_one.py"
    current.write_text(SOLVED, encoding="utf-8")
    run("redo", 1)
    current.write_text(SOLVED + "# second", encoding="utf-8")
    with pytest.raises(SystemExit, match="đã tồn tại"):
        run("redo", 1)
    assert "second" not in (repo / "attempts/1_20261229_083000.py").read_text(encoding="utf-8")
    assert "second" in current.read_text(encoding="utf-8")


def test_redo_refuses_blank_unknown_and_missing_template(run, repo):
    with pytest.raises(SystemExit, match="bản trắng"):
        run("redo", 1)
    for pid in ("PY1", 555):
        with pytest.raises(SystemExit, match="Không tìm thấy"):
            run("redo", pid)
    current = repo / "problems/a/p0001_one.py"
    current.write_text(SOLVED, encoding="utf-8")
    (repo / "templates/p0001_one.py").unlink()
    with pytest.raises(SystemExit, match="Không tìm thấy"):
        run("redo", 1)
    assert current.read_text(encoding="utf-8") == SOLVED


# done


def test_done_runs_real_tests(run, repo):
    with pytest.raises(SystemExit, match="Test chưa qua"):
        run("done", 1, "solo", 20, "note")
    assert not (repo / "progress.csv").exists()
    (repo / "problems/a/p0001_one.py").write_text(SOLVED, encoding="utf-8")
    finish(run, "PY1")
    run("done", 1, "solo", 20, "tra cứu, đếm")
    assert progress(repo)[1] == {
        "date": "2026-12-29", "id": "1", "result": "solo", "minutes": "20", "pattern": "tra cứu, đếm", "session": "2",
    }


def test_done_py(run, repo):
    run("done", "py1", "solo", 30, "slicing")
    assert (progress(repo)[0]["id"], progress(repo)[0]["session"]) == ("PY1", "1")
    assert "làm thêm" in run("done", "PY2", "solo", 30, "set")
    with pytest.raises(SystemExit, match="solo"):
        run("done", "PY3", "hint", 30, "zip")


@pytest.mark.parametrize("argv", [(1, "solo", 20), (1, "solo", 20, "  "), (1, "easy", 20, "x"), (1, "solo", 0, "x"), ("abc", "solo", 20, "x"), ("PY", "solo", 20, "x")])
def test_done_rejects_bad_input(run, repo, passing, argv):
    with pytest.raises(SystemExit):
        run("done", *argv)
    assert not (repo / "progress.csv").exists()


def test_only_next_session_gets_credit(run, repo, passing):
    run("done", 3, "solo", 20, "x")  # belongs to session 5, too early
    finish(run, "PY1", 1)
    run("done", 2, "solo", 20, "x")
    assert [entry["session"] for entry in progress(repo)] == ["", "1", "2", ""]
    assert "Buổi 3: redo" in run("today").split("Buổi kế")[1]


# stats


def test_stats_empty(run):
    out = run("stats")
    assert "0/6 (0%)" in out and "Số buổi trễ: 0" in out and "chưa có" in out and "liên tiếp: 0" in out


def test_stats_topics(run, passing):
    run("done", 1, "hint", 20, "x")
    run("done", 2, "solution", 20, "x")
    run("done", 3, "solo", 20, "x")
    run("done", 99, "solution", 20, "x")
    finish(run, "PY1")
    out = run("stats")
    assert "1/6 (17%)" in out
    assert "Arrays: 0/1/0" in out and "Trees: 0/0/1" in out and "Ngoài lịch: 0/0/1" in out
    assert "yếu nhất: Trees, Arrays\n" in out


def test_streak_skips_sunday_and_days_off(run, at, repo, passing):
    configure(repo, days_off=["2027-01-01"])
    for day in ("2026-12-30", "2026-12-31", "2027-01-02"):
        at(day)
        finish(run, 99)
    at("2027-01-04")  # Monday, not practiced yet
    assert "liên tiếp: 3" in run("stats")
    finish(run, 99)
    assert "liên tiếp: 4" in run("stats")


def test_streak_from_first_day(run, at, passing):
    for day in ("2026-12-29", "2026-12-30"):
        at(day)
        finish(run, 99)
    assert "liên tiếp: 2" in run("stats")


# off


def test_off_moves_the_schedule(run, at, repo):
    run("off", "2026-12-30")
    assert json.loads((repo / "plan/config.json").read_text(encoding="utf-8")) == CONFIG | {"days_off": ["2026-12-30"]}
    assert "dự kiến xong: 2027-01-05" in run("stats")
    at("2026-12-31")
    assert "trễ 1 buổi" in run("today")  # only 12-29 was missed


def test_off_rejects_rest_days_and_bad_dates(run, repo):
    run("off", "2026-12-30")
    before = (repo / "plan/config.json").read_bytes()
    for day in ("2026-12-30", "2027-01-03"):
        with pytest.raises(SystemExit, match="ngày nghỉ"):
            run("off", day)
    with pytest.raises(SystemExit):
        run("off", "30/12")
    assert (repo / "plan/config.json").read_bytes() == before


# entry point


def test_now_is_current_time():
    assert abs((datetime.now() - track.now()).total_seconds()) < 5


def test_script_entry_point(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["track.py", "-h"])
    with pytest.raises(SystemExit) as stop:
        runpy.run_path(track.__file__, run_name="__main__")
    assert stop.value.code == 0
    assert "today" in capsys.readouterr().out
