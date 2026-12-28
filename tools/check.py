"""The one-command check (the pre-commit hook runs it): dump hash, every test, the script checks, and a fresh build
compared with the original disc (tools/disc_check.py).

The steps don't depend on each other, so they run at the same time; output is printed per step, in order.
Exit 1 if any step fails. A clone without the dump skips the steps that need it; a wrong dump still fails.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    steps = []
    if any((ROOT / "rom").glob("*.bin")):
        steps.append(["tools/check_rom.py"])
        steps.append(["tools/batches.py", "lint"])  # reads the window layout from the disc
        steps.append(["tools/disc_check.py"])  # builds build/; the only step that writes there
    else:
        print("no dump in rom/: hash check, script lint and disc check skipped")
    steps.append(["-m", "pytest", "-q", "tests"])
    running = [(" ".join(step), subprocess.Popen([sys.executable, "-X", "utf8", *step], cwd=ROOT, encoding="utf-8",
                                                 stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                                 stderr=subprocess.STDOUT)) for step in steps]
    failed = []
    for name, proc in running:
        out, _ = proc.communicate()
        print(f"== {name}\n{out}", end="", flush=True)
        if proc.returncode:
            failed.append(name)
    print("check: " + (f"FAILED ({'; '.join(failed)})" if failed else "ok"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
