"""Build, gate and package one release (the skill's references/pipeline.md §Release). Never publishes.

    python -X utf8 tools/release.py --version 1.0 [--force]

Adapted from the skill's assets/release.py for the single raw PS1 track.
Verify reviews, disc contents, smoke run, QA and playtests, then reapply and audit the patch.
"""
import argparse, filecmp, glob, hashlib, os, re, shutil, subprocess, sys, tempfile, zipfile, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = [sys.executable, "-X", "utf8"]

# ---- CONFIG: this game's files and commands (paths from the repo root) ----
GAME = "Blade_Maker_EN"
ORIGINAL = "rom/Blade Maker (Japan).bin"
BUILT = "build/blade_maker_en.bin"
ZIP_README = "docs/release/README.md"
XDELTA = "xdelta3"
MAX_CARRY_MB = 16
STEPS = {
    "build": PY + ["tools/translate_check.py"],  # builds and checks the review digests and art
    # check.py rebuilds and verifies every byte against the allowed writes, including EXE and overlays.
    # This excludes compiled debug code and scans decompressed scripts too. Warp and viewer are external Lua.
    "tests": PY + ["tools/check.py"],
    "smoke": PY + ["{scripts}/emu.py", "build/blade_maker_en.cue", "--out", "work/qa/release-smoke",
                   "--route", "tools/routes/boot.txt", "--smoke"],
    "jp_left": PY + ["{scripts}/jp_left.py", "build/stage/tree/SLPS_017.95", "--sjis",
                     "--known", "docs/jp_exe_known.txt"],
    "textcover": PY + ["tools/qa_check.py"],  # disc hashes, logs and text_cover.py -> textcover.py
    "boxes": PY + ["tools/boxes.py", "build/widths.tsv", "docs/boxes.tsv"],
}


def images():
    """[(original, built)]: one pair, or one per disc when ORIGINAL and BUILT are lists (guardian: 2 discs)."""
    orig, built = ([x] if isinstance(x, str) else list(x) for x in (ORIGINAL, BUILT))
    if len(orig) != len(built) or any(Path(p).suffix.lower() == ".cue" for p in orig + built):
        sys.exit("CONFIG: ORIGINAL and BUILT need one image per disc, in the same order (the .bin, never the .cue)")
    return list(zip(orig, built))


def sums(path):
    """(size, CRC32, SHA-1) read in chunks: disc images are 700 MB each."""
    crc, sha = 0, hashlib.sha1()
    with open(ROOT / path, "rb") as f:
        while chunk := f.read(1 << 24):
            crc, _ = zlib.crc32(chunk, crc), sha.update(chunk)
    return (ROOT / path).stat().st_size, f"{crc:08X}", sha.hexdigest()


def run(name, scripts):
    cmd = STEPS[name]
    r = subprocess.run([str(c).replace("{scripts}", scripts) for c in cmd], cwd=ROOT)
    return r.returncode and f"exit {r.returncode}"


def tour(scripts):
    mans = sorted(glob.glob(str(ROOT / "work/qa/**/manifest.tsv"), recursive=True))  # manifest.tsv.retired is skipped
    if not (ROOT / "work/qa/manifest.tsv.build").is_file():
        return "missing visual tour build record"
    story = ROOT / "work/qa/story/manifest.tsv"
    # translate_check.py already regenerates the chapter files and checks their reviews.
    if not story.is_file():
        return "missing story manifest"
    for m in mans:
        rec = Path(m + ".build")  # tybo's named a frozen copy of the tour ROM, so the gate passed every later build
        named = rec.exists() and (Path(m).parent / rec.read_text(encoding="utf-8").rstrip("\n").split("\t", 1)[-1]).resolve()
        ok = {p for _, b in images() for p in ((ROOT / b).resolve(), (ROOT / b).resolve().with_suffix(".cue"))}
        if named and named not in ok:
            return f"{os.path.relpath(rec, ROOT)} names {named.name}, not {BUILT}: re-run qa_gate.py init --build <BUILT>"
        if subprocess.run(PY + [f"{scripts}/qa_gate.py", "check", m, str(Path(m).parent / "verdicts")], cwd=ROOT).returncode:
            return f"qa_gate.py check fails on {os.path.relpath(m, ROOT)}"
    scope = subprocess.run(PY + [f"{scripts}/qa_gate.py", "scope", "work/qa/manifest.tsv"],
                           cwd=ROOT, stdout=subprocess.PIPE, text=True, encoding="utf-8")
    if scope.returncode or scope.stdout.strip():
        return f"check the tour scope: {scope.stdout}"


def pages(scripts):
    sys.path.insert(0, os.path.join(scripts, "hooks"))
    from guard_bash import page_shots
    return page_shots(ROOT)


def polish(_):
    for name in ("docs/polish.md", "docs/bugs.md"):  # play.py --export files the playtester's bugs in the second
        p = ROOT / name
        if not p.is_file():
            return f"missing {name}"
        left = re.findall(r"(?m)^\s*[-*]\s*\[ \].*$", p.read_text(encoding="utf-8"))
        if left:
            return f"{len(left)} unticked in {name}, first: {left[0].strip()}"


def playtests(_):
    report = (ROOT / "docs/bugs.md").read_text(encoding="utf-8")
    if sums(BUILT)[2] not in report:
        return "chapter playtests required on this build"
    chapters = re.findall(r"^## (\d\d) ", (ROOT / "docs/synopsis.md").read_text(encoding="utf-8"), re.M)
    played = re.findall(r"^\| (\d\d) \| \S+ \| (\d{4}) \| .+ \|$", report, re.M)
    if not chapters or [ch for ch, step in played if int(step)] != chapters:
        return "docs/bugs.md needs a route and last step for every chapter in docs/synopsis.md"


def readme(scripts):
    sys.path.insert(0, os.path.join(scripts, "hooks"))
    from guard_bash import PLACEHOLDER
    for name in {"README.md", ZIP_README}:
        if not (ROOT / name).exists():
            return f"no {name}"
        left = sorted(set(PLACEHOLDER.findall((ROOT / name).read_text(encoding="utf-8"))))
        if left:
            return f"{name} still has template placeholders: {' '.join(f'<{x}>' for x in left[:8])}"
    page = (ROOT / "README.md").read_text(encoding="utf-8")
    for path in (ORIGINAL, BUILT):
        size, crc, sha = sums(path)
        if not all(field in page for field in (Path(path).name, f"{size:,}", crc, sha)):
            return f"README.md needs current disc details for {path}"


def patch_kind(orig, built):
    orig, built = ROOT / orig, ROOT / built  # an expanded build (e.g. a GBA grown past 16 MiB) needs xdelta too
    big = max(orig.stat().st_size, built.stat().st_size) > 16 << 20
    return "xdelta" if orig.suffix.lower() in (".iso", ".bin", ".img", ".cso", ".nds") or big else "bps"


def xdelta():  # Windows resolves a relative exe against the caller's cwd, not ROOT
    local = [ROOT / XDELTA] + sorted((ROOT / "tools/xdelta3").glob("xdelta3*"))
    exe = next((str(p) for p in local if p.is_file()), None) or shutil.which(XDELTA)
    if not exe:
        sys.exit(f"release stopped at patch: no {XDELTA}: run fetch_emu.py xdelta3, or set XDELTA")
    return exe


def make_patch(scripts, orig, built, out):
    pins = (ROOT / "rom.sha1").read_text(encoding="utf-8").splitlines() if (ROOT / "rom.sha1").exists() else []
    want = {l.split()[0].lower() for l in pins if l.strip() and not l.startswith("#")}  # one line per disc
    if want and sums(orig)[2] not in want:
        return f"{orig} is not a dump rom.sha1 pins"
    kind, orig, built = patch_kind(orig, built), ROOT / orig, ROOT / built
    if kind == "bps":
        cmd = PY + [f"{scripts}/bps.py", "make", str(orig), str(built), str(out)]
    else:  # -B: by default xdelta only matches within 64 MB, and a disc patch came out 994 MB instead of 8 MB
        # -W, -I: one big target window and no cap on matches, or blocks the original holds elsewhere go in the patch and
        # patchaudit.py refuses it. -C (coarser index) halves the memory of a disc: 2.6 GB instead of 5.6 GB for 547 MB.
        # -A=: no header, which otherwise names both files with their full local path, user name included
        size = max(orig.stat().st_size, 1 << 20)
        cmd = [xdelta(), "-f", "-e", "-9", "-A=", "-B", str(size), "-W", str(min(size, 1 << 26)), "-I", "0",
               *(["-C", "16,8,4,128,16,64,128"] if size > 400 << 20 else []), "-s", str(orig), str(built), str(out)]
    return subprocess.run(cmd, cwd=ROOT).returncode and "patch tool failed"


def reapply(scripts, orig, built, patch):
    with tempfile.TemporaryDirectory() as tmp:
        clean, out = Path(tmp, "clean" + Path(orig).suffix), Path(tmp, "out")
        shutil.copy(ROOT / orig, clean)
        if patch.suffix == ".bps":
            cmd = PY + [f"{scripts}/bps.py", "apply", str(clean), str(patch), str(out)]
        else:
            cmd = [xdelta(), "-f", "-d", "-B", str(max(clean.stat().st_size, 1 << 20)), "-s", str(clean), str(patch), str(out)]
        if subprocess.run(cmd, cwd=ROOT).returncode:
            return "applying the patch failed"
        if not filecmp.cmp(out, ROOT / built, shallow=False):
            return "the patch applied to a clean original does not reproduce the build"


def audit(scripts, orig, built, patch):
    """patchaudit.py: no original data in the patch, verbatim or moved and re-encrypted; no plain PSP EBOOT."""
    cmd = PY + [f"{scripts}/patchaudit.py", str(ROOT / orig), str(patch), "--built", str(ROOT / built),
                "--max-carry", str(MAX_CARRY_MB)] + (["--xdelta", xdelta()] if patch.suffix == ".xdelta" else [])
    return subprocess.run(cmd, cwd=ROOT).returncode and "the patch carries original data (patchaudit.py above)"


def make_zip(patches, zpath, version):
    """The README goes in with {VERSION}, {BASE} and {PATCHED} (size, CRC32, SHA-1; one line per disc) filled in:
    hand-typed values went stale (tybo's README gave the 4 MiB patched ROM as 2,097,152 bytes for three releases)."""
    def ids(i):
        many = len(images()) > 1
        return "\n".join((f"{Path(p[i]).name}: " if many else "") + "{:,} bytes, CRC32 {}, SHA-1 {}".format(*sums(p[i]))
                         for p in images())
    text = (ROOT / ZIP_README).read_text(encoding="utf-8")
    text = text.replace("{VERSION}", version).replace("{BASE}", ids(0)).replace("{PATCHED}", ids(1))
    # gloria's {BASE_SHA1} shipped raw; yggdra's own release.py filled @PATCH@ tokens, which would ship raw here
    if left := sorted(set(re.findall(r"\{[A-Z][A-Z0-9_]*\}|@[A-Z][A-Z0-9_]*@", text))):
        sys.exit(f"release stopped at zip: {ZIP_README} has {' '.join(left)}; only {{VERSION}} {{BASE}} {{PATCHED}} are filled")
    # Verify the archive before replacing a previously verified zip on a harness re-run.
    with tempfile.TemporaryDirectory(dir=zpath.parent) as folder:
        candidate = Path(folder) / zpath.name
        members = {p.name: p.read_bytes() for p in patches}
        members[Path(ZIP_README).name] = text.encode("utf-8")
        with zipfile.ZipFile(candidate, "w", zipfile.ZIP_STORED) as z:
            for name, body in members.items():
                z.writestr(name, body)
        with zipfile.ZipFile(candidate) as z:
            if z.namelist() != list(members) or any(z.read(k) != v for k, v in members.items()):
                sys.exit("release stopped at zip: archive differs from the verified patch or README")
        candidate.replace(zpath)
    print(f"{zpath.relative_to(ROOT).as_posix()}: {' + '.join(p.name for p in patches)} + {Path(ZIP_README).name}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", required=True, help="X.Y, used in the file names")
    ap.add_argument("--force", action="store_true", help="overwrite this version's existing release files")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"[0-9]+\.[0-9]+", a.version):
        ap.error("expected a version like 1.0")
    out_dir = ROOT / "release"
    stem = f"{GAME}_v{a.version}"
    existing = [p for x in ("xdelta", "zip") if (p := out_dir / f"{stem}.{x}").exists()]
    if existing and not a.force:
        sys.exit(f"{', '.join(p.name for p in existing)} already exist: pick a new --version, or --force to overwrite")
    sys.path.insert(0, str(ROOT / "tools"))
    from skill import SCRIPTS
    scripts = SCRIPTS.replace("\\", "/")

    chain = [(n, lambda s, n=n: run(n, s)) for n in ("build", "tests", "smoke", "jp_left")]
    chain += [("qa_gate", tour), ("page_shots", pages)]
    chain += [(n, lambda s, n=n: run(n, s)) for n in ("textcover", "boxes")]
    chain += [("polish", polish), ("playtests", playtests), ("readme", readme)]
    for name, step in chain:
        print(f"== {name}", flush=True)
        err = step(scripts)
        if err:
            sys.exit(f"release stopped at {name}: {err}")

    out_dir.mkdir(exist_ok=True)
    pairs, patches = images(), []
    for n, (orig, built) in enumerate(pairs, 1):  # one patch per disc: release/<GAME>_v1.0_Disc2.xdelta
        patch = out_dir / f"{stem}{f'_Disc{n}' if len(pairs) > 1 else ''}.{patch_kind(orig, built)}"
        for name, step in [("patch", lambda: make_patch(scripts, orig, built, patch)),
                           ("re-apply", lambda: reapply(scripts, orig, built, patch)),
                           ("audit", lambda: audit(scripts, orig, built, patch))]:
            print(f"== {name} {built}", flush=True)
            err = step()
            if err:
                sys.exit(f"release stopped at {name}: {err}")
        patches.append(patch)
    make_zip(patches, out_dir / f"{stem}.zip", a.version)


if __name__ == "__main__":
    main()
