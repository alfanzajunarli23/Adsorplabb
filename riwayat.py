# riwayat.py
# File ini mengurus penyimpanan dan pembacaan riwayat di file CSV.

# ---------------------------------------------------------------
# KONSEP BARU
# 1. import os
#    Sama seperti "import math", tapi isinya alat untuk urusan file.
#    os.path.exists("riwayat.csv") bernilai True kalau file-nya sudah ada.
#    Kita pakai ini supaya tidak perlu try/except.
# 2. import time
#    Sama seperti "import math". time.strftime(...) memberi teks tanggal
#    dan jam sekarang.
# 3. import pandas as pd
#    pandas = alat membuat tabel. pd.DataFrame(list, columns=judul)
#    artinya: ubah list-of-list menjadi tabel bernama kolom.
# 4. to_csv / read_csv
#    to_csv = simpan tabel jadi file teks .csv. read_csv = baca kembali.
# 5. pd.concat([tabel_a, tabel_b])
#    Seperti list.extend(): menyambung dua tabel jadi satu.
# ---------------------------------------------------------------

import os
import time
import pandas as pd

# Variabel global (huruf besar = nilai tetap) agar nama file tidak diketik berulang
NAMA_FILE_RIWAYAT = "riwayat.csv"
NAMA_KOLOM = ["Waktu", "Fitur", "Detail", "Efisiensi (%)", "Qe (mg/g)"]


def tambah_waktu(daftar_baris):
    # Semua baris dari satu klik tombol diberi waktu yang sama
    waktu_sekarang = time.strftime("%Y-%m-%d %H:%M:%S")
    daftar_lengkap = []
    for baris in daftar_baris:
        # [waktu] + baris = menyambung dua list, hasilnya satu list baru
        daftar_lengkap.append([waktu_sekarang] + baris)
    return daftar_lengkap


def baca_riwayat():
    # Kalau file belum ada, kembalikan tabel kosong yang sudah punya judul kolom
    if os.path.exists(NAMA_FILE_RIWAYAT):
        return pd.read_csv(NAMA_FILE_RIWAYAT)
    else:
        return pd.DataFrame([], columns=NAMA_KOLOM)


def simpan_riwayat(daftar_baris_baru):
    # daftar_baris_baru contoh: [["Efisiensi", "C0=100, Ce=20", 80.0, "-"]]
    daftar_lengkap = tambah_waktu(daftar_baris_baru)
    tabel_baru = pd.DataFrame(daftar_lengkap, columns=NAMA_KOLOM)
    if os.path.exists(NAMA_FILE_RIWAYAT):
        # File sudah ada: sambung tabel lama dengan tabel baru
        tabel_lama = pd.read_csv(NAMA_FILE_RIWAYAT)
        tabel_gabungan = pd.concat([tabel_lama, tabel_baru], ignore_index=True)
    else:
        # File belum ada: tabel baru langsung jadi isi file
        tabel_gabungan = tabel_baru
    # index=False agar nomor baris otomatis tidak ikut tersimpan
    tabel_gabungan.to_csv(NAMA_FILE_RIWAYAT, index=False)


# ============================================================
# Penjelasan baris demi baris
# ============================================================
# 1. [waktu_sekarang] + baris
#    Tanda + pada list = menyambung. Hasilnya: waktu jadi kolom pertama.
#
# 2. pd.DataFrame(daftar_lengkap, columns=NAMA_KOLOM)
#    Mengubah list-of-list (list yang isinya list) menjadi tabel.
#    Satu list kecil = satu baris tabel.
#
# 3. if os.path.exists(...)
#    Kalau file riwayat sudah ada, kita baca dulu lalu sambung dengan data
#    baru. Kalau tidak, data lama tidak akan hilang tertimpa.
#
# 4. ignore_index=True
#    Supaya nomor baris di tabel gabungan urut lagi (0, 1, 2, ...).
#
# 5. to_csv(..., index=False)
#    Menyimpan tabel ke file. Tanpa index=False akan muncul kolom nomor
#    tambahan yang tidak kita perlukan.
