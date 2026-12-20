# AdsorpLab

Aplikasi web sederhana (Python + Streamlit) untuk menentukan seberapa efektif
suatu adsorben menyerap zat (adsorbat) dan membandingkan beberapa adsorben.
Dibuat sebagai tugas project semester 3, Nanoteknologi Pangan.

## Fitur
1. **Kalkulator Efisiensi**: %Efisiensi = (C0 - Ce) / C0 x 100
2. **Kalkulator Kapasitas (Qe)**: Qe = (C0 - Ce) x V / m
3. **Perbandingan Adsorben**: tabel editable, grafik batang efisiensi dan Qe, kesimpulan adsorben terbaik
4. **Riwayat**: semua hasil tersimpan di `riwayat.csv`, bisa diunduh

Keterangan: C0 = konsentrasi awal (mg/L), Ce = konsentrasi akhir (mg/L),
V = volume larutan (L), m = massa adsorben (gram).

## Struktur
```
adsorplab/
├── app.py            # tampilan dan menu sidebar
├── perhitungan.py    # rumus dan validasi
├── riwayat.py        # simpan dan baca riwayat CSV
├── data_contoh/      # data contoh perbandingan adsorben
├── requirements.txt
├── README.md
└── .gitignore
```

## Cara instal
1. Pasang Python 3.9 atau lebih baru.
2. Buka terminal di folder `adsorplab`, lalu:
```
pip install -r requirements.txt
```

## Cara menjalankan
Jalankan dari DALAM folder `adsorplab`:
```
streamlit run app.py
```
Browser akan terbuka di http://localhost:8501.

## Catatan
- Di Streamlit Community Cloud, `riwayat.csv` bersifat sementara (bisa hilang
  saat aplikasi restart). Gunakan tombol Download CSV untuk menyimpan salinan.
