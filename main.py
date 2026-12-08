#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR
(default /output when unset).
"""

# Output: entry.txt — the one-shot TypeScript prompt formula.
# Deterministic: fixed text, no timestamps or randomness.

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] \u2014 [FEATURES] \u2014 "
    "in one pass, zero-bug on first delivery. Non-negotiable: strict mode on; "
    "no `any`, `// @ts-ignore`, `as unknown`, or `!` assertions \u2014 type "
    "every value or narrow it with a guard. Handle every error explicitly: "
    "fallible calls return Result<T, E> or throw a typed error caught at the "
    "boundary; never swallow, log-and-continue, or leave a TODO/stub. Ship "
    "tests: unit tests for every pure function and error path, plus one "
    "end-to-end happy path. Verify before calling it done: run "
    "`tsc --noEmit`, `eslint --max-warnings 0`, and the full test suite \u2014 "
    "all green, zero warnings. Show proof: the exact commands, their output, "
    "and the files changed. If any check fails, fix it and re-run the whole "
    "loop; never claim done on a partial pass. Reuse: fill in [APP] and "
    "[FEATURES] only \u2014 everything else stays fixed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
