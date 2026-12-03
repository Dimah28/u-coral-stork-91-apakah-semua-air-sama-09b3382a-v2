"""Entry untuk bounty make.fun "Apakah semua air sama?".

Menulis satu baris jawaban ke entry.txt di dalam folder output
($MAKEFUN_OUTPUT_DIR, default /output), setelah melewati gate validasi.
"""

import os
import sys

ANSWER = (
    # Angka konkret Rp5.000 bikin kontras kelasnya terasa nyata, bukan sekadar klaim abstrak.
    "Sama - yang beda cuma siapa yang minum: orang kaya minum "
    "'premium', saya minum galon isi ulang Rp5.000."
)

MAX_LENGTH = 140
FINAL_PUNCTUATION = (".", "!", "?")


def fail(reason):
    print(f"error: {reason}", file=sys.stderr)
    sys.exit(1)


def main():
    # Gate 1: jawaban tidak boleh kosong.
    if not ANSWER:
        fail("jawaban kosong")

    # Gate 2: jawaban harus satu baris (tanpa newline atau carriage return).
    if "\n" in ANSWER or "\r" in ANSWER:
        fail("jawaban harus satu baris (mengandung newline atau carriage return)")

    # Gate 3: panjang maksimal 140 karakter.
    if len(ANSWER) > MAX_LENGTH:
        fail(
            f"jawaban terlalu panjang: {len(ANSWER)} karakter "
            f"(maksimal {MAX_LENGTH})"
        )

    # Gate 4: diakhiri tanda baca akhir kalimat (. ! ?).
    if not ANSWER.endswith(FINAL_PUNCTUATION):
        fail("jawaban harus diakhiri tanda baca akhir kalimat (. ! ?)")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ANSWER + "\n")

    print(f"wrote {output_path} ({len(ANSWER)} karakter)")


if __name__ == "__main__":
    main()
