"""Rebuild everything from the scan: the symbol transcription, the figure, and every test in the report.
Usage:  python run_all.py            (all steps; several minutes)
        python run_all.py read       (only the steps whose name contains 'read')
Each step's printed output is saved in results/logs/."""
import os, shutil, subprocess, sys, time
ROOT = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(ROOT, "src"); RES = os.path.join(ROOT, "results"); LOG = os.path.join(RES, "logs")
SCAN = os.path.join("..", "data", "la_ronciere_1934_plate_scan.png")
STEPS = [  # name, script and arguments, what it produces
 ("01_segment",         ["seg.py", SCAN],        "binarise the scan, find the 17 lines and the ink blobs"),
 ("02_glyphs",          ["glyphs.py", "1"],      "group blobs into glyphs"),
 ("03_fix_glyphs",      ["sym.py"],              "apply the three grouping corrections made by eye"),
 ("04_read",            ["read.py"],             "classify each glyph's shape; align with the reference letters"),
 ("05_dot_check",       ["dots.py"],             "flag glyphs whose dot reading is doubtful (contact sheets in src/out/)"),
 ("06_transcription",   ["final.py"],            "symbol transcription CSV, spacing statistics"),
 ("07_figure",          ["grid.py"],             "the symbol grid figure"),
 ("10_blind_attack",    ["labuse.py", "7"],      "blind attack on the re-enciphered text"),
 ("11_repair_real",     ["repair.py", "real"],   "geometry-aware repair of the text"),
 ("12_repair_controls", ["repair.py", "control"],"the same on corrupted ordinary French"),
 ("13_calibration",     ["calib.py"],            "readability threshold against shuffled text"),
 ("14_residue_tests",   ["tests.py"],            "is the unreadable residue a message of its own?"),
 ("15_alternative_keys",["keys.py"],             "768 rotated, mirrored and refilled keys"),
 ("16_frequencies",     ["freq.py"],             "symbol frequencies, read part against unread part"),
 ("17_reordering",      ["scramble.py"],         "reversal, block re-ordering, anagrams"),
 ("18_numbers_pointers",["refs.py"],             "letters as numbers, pointers, grid references, running keys"),
 ("19_selection_rules", ["selection.py"],        "906 letter-selection rules"),
 ("20_location_search", ["hunt.py"],             "reading checks, treasure vocabulary, digit runs"),
 ("21_word_search",     ["mend.py"],             "candidate words for the unread stretches"),
 ("22_sounds_like",     ["ear.py"],              "the same with by-ear spellings and period words"),
 ("23_context_guesses", ["guess.py"],            "context guesses checked against the drawn symbols"),
 ("24_phonetic_lines",  ["phon.py"],             "line-by-line French-likeness (phonetic matcher)"),
]
def main():
    want = sys.argv[1:]; os.makedirs(LOG, exist_ok=True); os.makedirs(os.path.join(SRC, "out"), exist_ok=True)
    failed = []
    for name, cmd, what in STEPS:
        if want and not any(w in name for w in want): continue
        t = time.time(); print(f"{name:22s} {what} ...", end=" ", flush=True)
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")   # so accented letters survive on Windows
        r = subprocess.run([sys.executable] + cmd, cwd=SRC, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
        with open(os.path.join(LOG, name + ".txt"), "w", encoding="utf-8") as f:
            f.write(r.stdout); f.write(("\n--- stderr ---\n" + r.stderr) if r.returncode else "")
        print(("ok" if r.returncode == 0 else "FAILED") + f"  ({time.time() - t:.0f}s)")
        if r.returncode: failed.append(name)
    for f in (os.path.join("out", "La Buse symbol transcription.csv"), "La Buse symbol grid.png"):
        p = os.path.join(SRC, f); f = os.path.basename(f)
        if os.path.exists(p): shutil.copy(p, os.path.join(RES, f))
    print("\nResults are in results/ and results/logs/." + (f"  Failed steps: {', '.join(failed)}" if failed else ""))
    sys.exit(1 if failed else 0)
if __name__ == "__main__":
    main()
