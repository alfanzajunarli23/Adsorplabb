# perhitungan.py
# File ini HANYA berisi fungsi def dengan return.
# Tidak ada kode Streamlit, supaya rumus mudah dites sendiri.
# Tidak ada konsep baru di file ini: semuanya sudah ada di modul.


def hitung_efisiensi(konsentrasi_awal, konsentrasi_akhir):
    # Selisih = jumlah zat yang berhasil diserap adsorben
    selisih_konsentrasi = konsentrasi_awal - konsentrasi_akhir
    # Dibagi C0 supaya jadi perbandingan, x 100 supaya jadi persen
    efisiensi = selisih_konsentrasi / konsentrasi_awal * 100
    return efisiensi


def hitung_qe(konsentrasi_awal, konsentrasi_akhir, volume_liter, massa_gram):
    # Selisih konsentrasi (mg/L) = zat yang hilang dari larutan
    selisih_konsentrasi = konsentrasi_awal - konsentrasi_akhir
    # Dikali volume (L) agar jadi total massa zat yang terserap (mg)
    massa_terserap = selisih_konsentrasi * volume_liter
    # Dibagi massa adsorben (g) agar jadi kapasitas per gram (mg/g)
    qe = massa_terserap / massa_gram
    return qe


def validasi_efisiensi(konsentrasi_awal, konsentrasi_akhir):
    # Urutan cek: dari kesalahan paling mendasar ke yang paling spesifik
    if konsentrasi_awal <= 0:
        return "C0 harus lebih besar dari 0 mg/L."
    elif konsentrasi_akhir < 0:
        return "Ce tidak boleh negatif."
    elif konsentrasi_akhir > konsentrasi_awal:
        return "Ce tidak boleh lebih besar dari C0."
    else:
        return ""  # teks kosong artinya data sudah benar


def validasi_qe(konsentrasi_awal, konsentrasi_akhir, volume_liter, massa_gram):
    # Pakai ulang validasi C0 dan Ce agar aturan yang sama tidak ditulis dua kali
    pesan_error = validasi_efisiensi(konsentrasi_awal, konsentrasi_akhir)
    if pesan_error != "":
        return pesan_error
    elif volume_liter <= 0:
        return "Volume larutan (V) harus lebih besar dari 0 L."
    elif massa_gram <= 0:
        return "Massa adsorben (m) harus lebih besar dari 0 gram."
    else:
        return ""


def validasi_tabel(daftar_nama, daftar_c0, daftar_ce, daftar_volume, daftar_massa):
    # Tabel kosong tidak bisa dihitung, jadi dihentikan di awal
    if len(daftar_nama) == 0:
        return "Tabel tidak boleh kosong."
    # Periksa tiap baris dengan for dan range seperti di modul
    for i in range(len(daftar_nama)):
        pesan_error = validasi_qe(daftar_c0[i], daftar_ce[i], daftar_volume[i], daftar_massa[i])
        if pesan_error != "":
            # str(i + 1) mengubah angka jadi teks agar bisa digabung dengan +
            return "Baris ke-" + str(i + 1) + " (" + str(daftar_nama[i]) + "): " + pesan_error
    return ""


def cari_indeks_terbaik(daftar_nilai):
    # Anggap data pertama paling besar dulu, lalu bandingkan satu per satu
    indeks_terbaik = 0
    for i in range(len(daftar_nilai)):
        if daftar_nilai[i] > daftar_nilai[indeks_terbaik]:
            indeks_terbaik = i  # simpan posisinya, bukan nilainya, agar nama adsorben bisa dicari
    return indeks_terbaik


# ============================================================
# Penjelasan baris demi baris (untuk presentasi / ditanya dosen)
# ============================================================
# 1. selisih_konsentrasi = konsentrasi_awal - konsentrasi_akhir
#    Ini jumlah zat yang "hilang" dari larutan karena menempel di adsorben.
#
# 2. efisiensi = selisih_konsentrasi / konsentrasi_awal * 100
#    Hasilnya persen: 100 berarti semua zat terserap, 0 berarti tidak ada
#    yang terserap.
#
# 3. qe = massa_terserap / massa_gram
#    C0 dan Ce itu "per liter", jadi dikali V dulu untuk dapat total mg.
#    Lalu dibagi massa adsorben karena kapasitas dihitung per gram adsorben.
#    Satuan akhir: mg/g.
#
# 4. return "" pada fungsi validasi
#    Teks kosong sengaja dipakai sebagai tanda "tidak ada error".
#    Di app.py cukup dicek: if pesan_error != "".
#
# 5. validasi_qe memanggil validasi_efisiensi
#    Fungsi boleh memanggil fungsi lain (materi fungsi), jadi aturan
#    C0 dan Ce cukup ditulis satu kali.
#
# 6. return di dalam for pada validasi_tabel
#    Begitu ada satu baris salah, return langsung menghentikan fungsi
#    (seperti break) dan mengirim pesan errornya.
#
# 7. cari_indeks_terbaik
#    Pola "cari nilai terbesar" dengan for + if. Yang disimpan adalah
#    indeks, karena dari indeks kita bisa mengambil nama adsorbennya.
