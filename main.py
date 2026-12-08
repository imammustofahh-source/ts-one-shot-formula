import os
from pathlib import Path

ENTRY = 'Build [APP] for [USER] doing [CORE JOB] in TypeScript (strict). Stack: [framework/runtime], [DB/API]. Rules: no any, as-casts, ts-ignore, or non-null assertions; model states as discriminated unions; validate all external input at the boundary (zod); every async path handles errors with typed results—no silent catch, no floating promises. Ship vertical slices: schema→logic→UI, with unit tests for logic and one end-to-end test of the core job. Done means proof, pasted in your reply: tsc --noEmit, lint, tests, and production build all pass, and you ran the app and exercised the core flow; list files changed, assumptions, and anything unverified. If a requirement is ambiguous, pick the smallest reversible option, note it, and keep building—never stub, mock, or TODO a core path.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
