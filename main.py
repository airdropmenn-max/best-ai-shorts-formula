"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the final 279-character formula to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the driver sets it).
Stdlib only. No trailing newline: the gate counts characters.
"""

import os

TEXT = (
    "H0-2s: alarm 06:00 CU, 'AI farmed a testnet?' loop$?. "
    "C: word-by-word Anton white bottom; $ yellow=proof. "
    "R: 0-5 $moved; 2:00 buy,3:30 sell,5:00 stake; "
    "16-22 fail: gas fee; rehook 'broke'; 23-30 $ now+Q tomorrow. "
    "T: Runway, 11Labs Adam .7, CapCut auto-cap. "
    "Next: same H/C/R new Q"
)


def main():
    # Gate self-check: sealed scorer needs UTF-8, 1-280 chars, not whitespace.
    assert TEXT == TEXT.strip(), "entry must not start/end with whitespace"
    assert 1 <= len(TEXT) <= 280, f"entry length {len(TEXT)} outside 1-280"
    TEXT.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to {path}")


if __name__ == "__main__":
    main()
