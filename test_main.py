"""Tests for the out-of-office line: gate format first, joke second.

The sealed gate wants UTF-8 text of 1-200 characters, not only white
space, in /output/entry.txt. These tests pin exactly that, plus the
single-line shape the judge brief asks for.
"""

import importlib.util
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("main", HERE / "main.py")
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)


def test_line_length_within_gate():
    assert 1 <= len(main.LINE) <= 200


def test_line_is_single_line_and_not_blank():
    assert main.LINE.strip()
    assert "\n" not in main.LINE
    assert "\r" not in main.LINE


def test_line_reads_as_out_of_office():
    assert "Out of office" in main.LINE


def test_main_writes_entry_file(tmp_path=None):
    # The grader provides /output; locally it may not be writable, so
    # only assert the write when the directory can be created.
    try:
        main.main()
    except OSError:
        return
    if os.path.exists("/output/entry.txt"):
        text = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
        assert text == main.LINE
        assert 1 <= len(text) <= 200


if __name__ == "__main__":
    # Runnable without pytest: python3 test_main.py
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_"):
            _fn()
            print(_name, "ok")
    print("all tests passed")
