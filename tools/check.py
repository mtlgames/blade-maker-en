"""The one-command check (the pre-commit hook runs it): dump hash, script lint, a fresh build compared with the
original disc (tools/disc_check.py), every box filled by the English (tools/screens.py) and every test.

    python -X utf8 tools/check.py             the phase 7 check: needs the dump; a skipped test fails it
    python -X utf8 tools/check.py --no-dump   the tests a clone without the dump can run; certifies nothing
                                              (the pre-commit hook passes it when BLADE_NO_DUMP=1)

The steps after the dump's hash don't depend on each other, so they run at the same time; output is printed per step,
in order. Exit 1 if any step fails.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DUMP = ROOT / "rom/Blade Maker (Japan).bin"


def start(step):
    return subprocess.Popen([sys.executable, "-X", "utf8", *step], cwd=ROOT, encoding="utf-8",
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def finish(step, proc):
    """Print the step's output; whether it passed."""
    out, _ = proc.communicate()
    name = " ".join(step)
    print(f"== {name}\n{out}", end="", flush=True)
    return proc.returncode, out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--no-dump", action="store_true", help="tests only, for a clone without the dump")
    limited = parser.parse_args().no_dump  # only the argument: the phase check must not depend on the environment
    tests = ["-m", "pytest", "-q", "-rs", "tests"]
    if limited:
        code, _ = finish(tests, start(tests))
        print("limited check (no dump): " + ("FAILED" if code else "tests ok; this is not the phase check"))
        return 1 if code else 0
    if not DUMP.is_file():
        print(f"check: FAILED: no dump at {DUMP.relative_to(ROOT).as_posix()} (--no-dump runs the tests alone)")
        return 1
    # first: check the hash and unpack work/disc, which the steps below all read
    first = ["-c", "import sys; sys.path.append('tools'); import check_rom, extract; check_rom.check(); "
             "extract.sources()"]
    if finish(first, start(first))[0]:
        print("check: FAILED (the dump)")
        return 1
    steps = [["tools/batches.py", "lint"], ["tools/disc_check.py"],  # disc_check is the only one that writes build/
             ["tools/screens.py"], tests]
    running = [(step, start(step)) for step in steps]
    failed = []
    for step, proc in running:
        code, out = finish(step, proc)
        if code or step is tests and re.search(r"\b\d+ skipped\b", out):
            failed.append(" ".join(step))
    print("check: " + (f"FAILED ({'; '.join(failed)})" if failed else "ok"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
