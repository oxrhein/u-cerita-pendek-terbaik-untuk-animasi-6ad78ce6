"""Cerita Pendek Terbaik untuk Animasi AI.

Judul: "Surat untuk Rumah yang Sudah Tidak Ada"

Entrypoint stdlib-only: menulis satu cerita pendek orisinal ke
$MAKEFUN_OUTPUT_DIR/entry.txt. Cerita maksimal 1000 karakter.

Cerita: Sari, pengantar surat untuk rumah-rumah yang sudah digusur,
suatu pagi menemukan balasan dari ayahnya yang sudah meninggal —
ternyata surat-surat ayahnya pun selama ini ia antar tanpa sadar.
"""

import os

STORY = (
    "Setiap subuh, Sari mengayuh sepedanya menyusuri Jakarta yang masih "
    "berkabut. Di keranjangnya: surat-surat untuk rumah yang sudah tidak "
    "ada \u2014 rumah yang digusur, alamat yang tinggal nama. Orang-orang "
    "tetap menitipkan surat, dan Sari tetap mengantarnya, menyelipkan "
    "amplop di bawah pintu yang sudah rata dengan tanah, atau di pagar "
    "seng yang berkarat.\n\n"
    "'Hari ini ada tiga,' gumamnya, menaruh surat terakhir di bawah batu "
    "bata bekas dapur Bu Ratna.\n\n"
    "Suatu pagi, di depan pintu kosnya yang catnya mengelupas, tergeletak "
    "sebuah amplop. Namanya tertulis dengan huruf yang ia kenal: tulisan "
    "tangan ayahnya, yang meninggal sepuluh tahun lalu.\n\n"
    "Di dalam amplop itu hanya selembar kertas kosong \u2014 kecuali satu "
    "kalimat di pojok bawah: 'Terima kasih sudah mengantar surat-suratku "
    "juga.'\n\n"
    "Sari menatap langit yang mulai oranye. Untuk pertama kalinya, ia "
    "tidak mengayuh ke mana-mana. Ia hanya duduk di ambang pintu, memeluk "
    "amplop itu, dan membiarkan kota bangun tanpanya."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"story length {len(text)} out of range"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
