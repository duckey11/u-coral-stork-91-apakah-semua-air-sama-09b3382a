#!/usr/bin/env python3
"""Entry make.fun: Apakah semua air sama? (u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Menulis satu baris jawaban ke <MAKEFUN_OUTPUT_DIR>/entry.txt, tanpa newline
di akhir, deterministik.
"""

import os

ENTRY = (
    "Tidak, hujan jatuh gratis ke gentengmu tapi air galon diantar ke pintu "
    "seharga Rp20 ribu, padahal sama-sama H2O yang beda gengsi doang"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
