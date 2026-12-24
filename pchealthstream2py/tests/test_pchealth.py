"""The speed figures with a pretended speedtest, and the reader's wait and queue."""

import os
import sys
import threading

import pytest

from pchealthstream2py import pchealth
from pchealthstream2py.pchealth import StatusInfo, StatusInfoReader

PATIENCE_S = 10  # for a loaded machine; nothing waits this long when all is well

SPEEDTEST = """
import sys
print("Ping: 9.5 ms")
if "--no-download" not in sys.argv:
    print("Download: 93.25 Mbit/s")
if "--no-upload" not in sys.argv:
    print("Upload: 12.5 Mbit/s")
"""


@pytest.fixture
def speedtest(tmp_path, monkeypatch):
    def install(source):
        script = tmp_path / "speed test.py"
        script.write_text(source)
        command = f'"{sys.executable}" "{script}"'
        monkeypatch.setattr(StatusInfo, "SPEEDTEST_CMD", command)

    return install


def test_speeds_are_those_that_speedtest_prints(speedtest):
    speedtest(SPEEDTEST)
    assert StatusInfo.network_download_speed() == {"val": 93.25, "unit": "Mbit/s"}
    assert StatusInfo.network_upload_speed() == {"val": 12.5, "unit": "Mbit/s"}


def test_speeds_say_when_speedtest_is_not_installed(monkeypatch):
    monkeypatch.setattr(StatusInfo, "SPEEDTEST_CMD", "no-such-command-anywhere")
    not_installed = {"val": 0.0, "unit": "not installed"}
    assert StatusInfo.network_download_speed() == not_installed
    assert StatusInfo.network_upload_speed() == not_installed


@pytest.mark.parametrize("variable", ["SPEEDTEST_PLACE", "HOME"])
def test_the_command_may_be_anything_that_the_shell_runs(
    speedtest, tmp_path, monkeypatch, variable
):
    speedtest(SPEEDTEST)
    monkeypatch.setenv(variable, sys.executable)
    place = {"HOME": "~"}.get(variable, f"${variable}")
    if os.name == "nt":
        place = f"%{variable}%"
    script = tmp_path / "speed test.py"
    monkeypatch.setattr(StatusInfo, "SPEEDTEST_CMD", f'{place} "{script}"')
    assert StatusInfo.network_download_speed() == {"val": 93.25, "unit": "Mbit/s"}


def test_a_speedtest_that_prints_nothing_is_not_called_missing(speedtest):
    speedtest("")
    assert StatusInfo.network_download_speed() is None


@pytest.fixture
def reading_taken(monkeypatch):
    """Set when a reading was taken; the figures themselves are not taken."""
    taken = threading.Event()
    monkeypatch.setattr(StatusInfo, "all", lambda *args: taken.set())
    return taken


def test_the_reader_stops_without_waiting_for_the_next_reading(reading_taken):
    reader = StatusInfoReader(read_interval_ms=3_600_000)
    reader.open()
    assert reading_taken.wait(PATIENCE_S)
    reader.close()
    reader.join(PATIENCE_S)
    assert not reader.is_alive()


def test_readings_that_nobody_takes_do_not_pile_up_without_limit(
    reading_taken, monkeypatch
):
    monkeypatch.setattr(pchealth, "_MAX_WAITING_READINGS", 3)
    reader = StatusInfoReader(read_interval_ms=1)
    reader.open()
    try:
        for _ in range(10):
            reading_taken.clear()
            assert reading_taken.wait(PATIENCE_S)
    finally:
        reader.close()
    reader.join(PATIENCE_S)
    indices = [index for index, _, _ in iter(reader.read, None)]
    assert len(indices) == 3
    assert indices == list(range(indices[0], indices[0] + 3))  # the newest, in order
    assert indices[0] > 0
