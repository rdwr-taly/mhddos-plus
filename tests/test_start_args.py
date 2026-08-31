"""Tests for MhddosManager._format_start_args cookie plumbing (SR3, R3).

start.py accepts an optional per-phase cookie at argv[8] (when no DEBUG flag is
present). The manager must forward the sub-task's "Cookie" there, and keep the
argument optional when no cookie is configured.
"""

from __future__ import annotations

from main import MhddosManager

_BASE = {
    "Method": "GET",
    "Target URL": "http://victim.example/",
    "Type": "0",
    "Threads": "100",
    "Proxy List File": "proxies.txt",
    "RPC": "10",
    "Duration (seconds)": "60",
}


def test_cookie_passed_as_eighth_positional() -> None:
    args = MhddosManager()._format_start_args({**_BASE, "Cookie": "sessionid=abc123"})
    # The 7 base args become start.py's argv[1..7]; the cookie is the 8th
    # positional (argv[8]) -> index 7 in the returned list.
    assert len(args) == 8
    assert args[7] == "sessionid=abc123"


def test_no_cookie_key_stays_optional() -> None:
    # No "Cookie" -> 7 args, nothing appended so start.py never sets a cookie.
    assert len(MhddosManager()._format_start_args(_BASE)) == 7


def test_empty_cookie_stays_optional() -> None:
    # An empty cookie must not occupy argv[8] (start.py would read "" as the
    # cookie); it stays optional exactly like an absent one.
    assert len(MhddosManager()._format_start_args({**_BASE, "Cookie": ""})) == 7
