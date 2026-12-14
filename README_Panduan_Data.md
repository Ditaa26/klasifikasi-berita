# Klasifikasi Berita Hoaks dan Fakta Menggunakan Neural Network (GRU)

Project Kecerdasan Buatan (TIF701), Topik 6.
Dokumen ini adalah **panduan tahap data**. Bagian model dan evaluasi ditambahkan setelah data selesai.

> Status: DRAFT panduan. Semua angka di bawah berasal dari pemeriksaan file dataset yang diunggah. Hitung ulang di notebook dan pakai angka dari notebook untuk laporan.

---

## 1. Ringkasan Dataset

Dataset berisi berita berbahasa Indonesia dari 4 sumber, masing-masing dalam 3 versi (RAW, Cleaned, Summarized).

| Sumber | Peran | Label | Baris RAW |
|---|---|---|---|
| CNN Indonesia | berita asli | 0 (fakta) | 10.000 |
| Kompas | berita asli | 0 (fakta) | 4.750 |
| Tempo | berita asli | 0 (fakta) | 6.592 |
| TurnBackHoax | hoaks | 1 (hoaks) | 10.384 |

Kolom RAW: `Title`, `Timestamp`, `FullText`, `Tags`, `Author`, `Url`.

**Yang dipakai:** folder `RAW`. Folder `Cleaned` dan `Summarized` tidak dipakai karena format kolomnya berbeda antar sumber dan kamu perlu menunjukkan proses cleaning sendiri (dinilai dosen).

**Sumber:** *Indonesian Fact and Hoax Political News* (pengunggah: linkgish), Kaggle.
Tautan: https://www.kaggle.com/datasets/linkgish/indonesian-fact-and-hoax-political-news
Deskripsi di halaman: berita politik hasil scraping dari CNN, Kompas, Tempo, dan TurnBackHoax. Tanggal berita pada file sekitar tahun 2023.

**Wajib dicatat di laporan:** lisensi dataset (`TODO`: lihat bagian *License* di halaman Kaggle lalu salin persis), tanggal akses, dan cara mengunduhnya (unduh dari tautan di atas, atau lewat Kaggle API/`kagglehub`).

**Catatan etika:** isi berita berasal dari situs media dan hasil scraping, jadi hak ciptanya tetap milik masing-masing media. Pakai hanya untuk keperluan akademik, jangan unggah ulang dataset ke GitHub, dan kutip sumber aslinya di daftar pustaka.

---

## 2. Temuan Awal dan Risiko

Ini bahan utama untuk bagian *data leakage* dan *keterbatasan* di laporan.

### 2.1 Label hoaks tidak murni
Judul TurnBackHoax diawali tag. Isinya tidak semua hoaks:

| Tag judul | Jumlah (kira-kira) | Arti | Tindakan |
|---|---|---|---|
| `[SALAH]`, `[HOAX]`, `[HOAKS]`, `[DISINFORMASI]`, `[MISINFORMASI]`, `[FALSE]`, `[FITNAH]`, `[HASUT]`, `[SCAM]` | 8.776 | hoaks | **Simpan, label 1** |
| `[BENAR]` | 426 | klaimnya benar | **Buang** |
| `[KLARIFIKASI]`, `[EDUKASI]`, `[BERITA]`, `[ACARA]`, `[INFO]`, `[UPDATE]`, dll. | sekitar 600 | bukan hoaks | **Buang** |
| tanpa tag | 533 | tidak jelas | Default: buang (`KEEP_UNTAGGED_TBH = False`) |

Catat jumlah baris yang dibuang dan alasannya di laporan.

### 2.2 Label bocor lewat teks (data leakage)
- `Title` hoaks memuat tag `[SALAH]`, dll.
- `FullText` hoaks sebagian besar adalah **artikel bantahan** (berisi "Hasil Periksa Fakta", "Faktanya", `KATEGORI`, `PENJELASAN`, `REFERENSI`), bukan isi hoaksnya. Model bisa belajar mengenali kata "bantahan", bukan mengenali hoaks.
- Bagian `NARASI` (isi hoaks asli) hanya muncul dengan format `[NARASI]` pada sekitar 11% baris, dan formatnya bervariasi. **Tidak bisa diandalkan sebagai satu-satunya sumber teks.**
- Kolom `Tags` (berisi kata "Hoax"), `Author`, dan `Url` membocorkan label.

### 2.3 Model bisa belajar sumber, bukan hoaks
Semua hoaks dari satu situs, semua fakta dari tiga situs lain. Ciri sumber yang terlihat:
- CNN: `Jakarta, CNN Indonesia --`
- Kompas: `JAKARTA, KOMPAS.com -`
- Tempo: `TEMPO.CO, Jakarta -`

Hapus ciri-ciri ini. Meski begitu, perbedaan gaya tulis antar situs tetap ada. **Tulis ini sebagai keterbatasan** di laporan.

### 2.4 Duplikat dan data kosong
- `FullText` kosong: CNN 370, Kompas 27, TurnBackHoax 2.
- `FullText` duplikat (di luar yang kosong): Tempo 1, TurnBackHoax 16. Duplikat lain muncul setelah teks dibersihkan (lihat `log_cleaning`).

### 2.5 Kelas tidak seimbang
Setelah cleaning: fakta 20.929 vs hoaks 8.715 (rasio sekitar 2,4 : 1, hoaks sekitar 29,4%).

### 2.6 Hasil audit awal (dari notebook, data validation)

Baseline cepat TF-IDF + Logistic Regression, dilatih di train dan dinilai di validation:

| Skenario | Accuracy | F1 (hoaks) | Catatan |
|---|---|---|---|
| A (judul) | 0,950 | 0,917 | Wajar sebagai titik awal |
| B (judul + isi) | 0,995 | 0,992 | Terlalu tinggi, curigai kebocoran gaya/struktur artikel bantahan |

Yang perlu dibahas di laporan:
- **Konfusi topik.** Kata penanda fakta didominasi `politik, dpr, pemilu, partai`, sedangkan kata penanda hoaks `video, foto, akun, whatsapp, covid, corona`. Fakta = berita politik, hoaks = beragam topik. Model sebagian belajar topik dan jenis konten, bukan kebenaran klaim.
- **Skenario B** tetap hampir sempurna meski boilerplate dibuang, karena isi hoaks di dataset ini berupa artikel bantahan yang gaya tulisnya sangat berbeda dari berita biasa.
- Kesimpulan: akurasi tinggi di dataset ini **tidak otomatis berarti model bisa membedakan hoaks di dunia nyata**. Tulis ini di keterbatasan.

---

## 2.7 Batasan ruang lingkup: topik politik

Berita sangat luas, jadi project ini **dibatasi pada berita politik**. Batasan ini diterapkan dengan aturan yang sama untuk kedua kelas:
judul (setelah tag dan nama media dibuang) harus memuat minimal satu kata kunci politik. Daftar kata kunci ada di sel konfigurasi
notebook 01 dan disimpan ke `data/processed/kata_kunci_politik.txt` (lampirkan di laporan).

Pengaturan di notebook: `HOAX_SCOPE = "kata_kunci"` (utama). Pembanding: `"politik"` (penanda bawaan dataset, hanya ada untuk hoaks dan kasar) dan `"semua"`.

Keterbatasan yang wajib ditulis:
- Daftar kata kunci dibuat kelompok, jadi berita politik yang tidak memuat kata di daftar ikut terbuang (di kedua kelas).
- Kata politik yang lolos berbeda antar kelas: fakta cenderung memuat `politik, pemilu, dpr, parpol, capres`, hoaks cenderung `presiden, jokowi, pemerintah, bupati`. Masih ada perbedaan subtopik di dalam politik.
- Hoaks politik tidak mencakup hoaks kesehatan, bencana, dan topik lain, sehingga hasil tidak berlaku untuk semua jenis hoaks.

---

## 3. Keputusan Desain: Teks Apa yang Dipakai Model?

Karena `FullText` hoaks bocor dan `NARASI` tidak lengkap, ada dua skenario. **Disarankan menjalankan keduanya** dan membandingkannya, karena itu justru menjadi bahan analisis leakage yang kuat.

| Skenario | Input model | Catatan |
|---|---|---|
| **A (utama)** | `Title` yang sudah dibersihkan (tag dibuang) | Bocoran minim, teks pendek |
| **B (pembanding)** | `Title` + `FullText` setelah boilerplate dibuang | Kemungkinan skor tinggi, **curigai**, bahas sebagai bukti leakage |

Catatan: konfirmasikan skenario utama ke dosen sebelum training. Jika hasil B jauh lebih tinggi dari A, itu tanda model memakai bocoran, bukan memahami hoaks. Laporkan apa adanya.

---

## 4. Langkah Pengolahan Data

Semua langkah di bawah sudah diimplementasikan di notebook `01_data_pipeline_hoaks.ipynb` (dijalankan dari atas ke bawah). Daftar ini dipakai sebagai penjelasan dan checklist untuk laporan.

### Tahap 1. Data Understanding
- [ ] Muat 4 file RAW, tambah kolom `source` dan `label` (TurnBackHoax = 1, lainnya = 0).
- [ ] Cek: jumlah baris, nilai kosong, duplikat, distribusi kelas, panjang teks (jumlah kata).
- [ ] Buat grafik: distribusi kelas, histogram panjang teks per kelas, jumlah per sumber.
- [ ] Tampilkan 3-5 contoh teks per kelas (untuk lampiran "sebelum preprocessing").

### Tahap 2. Data Cleaning
- [ ] Buang baris dengan `Title` atau `FullText` kosong.
- [ ] Buang baris TurnBackHoax yang bukan hoaks (lihat 2.1). Contoh pola:
  ```python
  hoax_tags = r"^\[(SALAH|HOAX|HOAKS|DISINFORMASI|MISINFORMASI|FALSE|FITNAH|HASUT|SCAM)\]"
  tbh = tbh[tbh["Title"].str.contains(hoax_tags, case=False, regex=True)]
  ```
- [ ] Hapus tag di awal judul: `re.sub(r"^\[[^\]]+\]\s*", "", title)`.
- [ ] Hapus ciri sumber (nama media, pembuka berita, lihat 2.3).
- [ ] Skenario B: hapus boilerplate bantahan (`Hasil Periksa Fakta ...`, `KATEGORI`, `SUMBER`, `PENJELASAN`, `REFERENSI`, `=====`).
- [ ] Buang duplikat (berdasarkan teks dan `Url`), **sebelum** split.
- [ ] Buang teks terlalu pendek (misal kurang dari 3 kata, tentukan ambang dari data).
- [ ] Buang kolom `Tags`, `Author`, `Url`, `Timestamp` dari input model.
- [ ] Simpan hasil ke `data/processed/clean.csv` dan catat jumlah baris sebelum/sesudah tiap langkah (tabel untuk laporan).

### Tahap 3. Data Splitting (SEBELUM fit tokenizer/TF-IDF)
- [ ] Bagi **70% train / 15% validation / 15% test**, `stratify=label`, `random_state=42`.
- [ ] Simpan sebagai file terpisah: `train.csv`, `val.csv`, `test.csv`.
- [ ] Verifikasi: tidak ada teks yang sama di dua split, proporsi kelas mirip di ketiganya.
- [ ] **Kunci data test.** Jangan dipakai untuk memilih hyperparameter atau mengulang training.
- [ ] Tulis alasan rasio di laporan (data cukup besar, validation untuk early stopping, test untuk evaluasi akhir).

### Tahap 4. Preprocessing Teks (aturan dibuat dari train, diterapkan ke ketiganya)
- [ ] Case folding (huruf kecil).
- [ ] Hapus URL, mention, angka, tanda baca, emoji.
- [ ] Normalisasi spasi.
- [ ] (Opsional, bandingkan) stopword removal dan stemming Sastrawi.
- [ ] Simpan fungsi `preprocess(teks)` di satu file `.py`. Fungsi yang **sama** dipakai saat training dan saat demo.

### Tahap 5. Representasi Teks (fit HANYA di train)
- [ ] GRU: `Tokenizer(num_words=..., oov_token="<OOV>")`, `texts_to_sequences`, `pad_sequences`. Tentukan `maxlen` dari persentil 95 panjang teks train.
- [ ] Baseline: `TfidfVectorizer` (fit di train) untuk Logistic Regression.
- [ ] Simpan tokenizer dan vectorizer (`pickle`) untuk dipakai saat demo.

### Tahap 6. Ketidakseimbangan Kelas
- [ ] Hitung `class_weight` dari data train dan pakai saat training.
- [ ] Laporkan metrik per kelas (precision, recall, F1), bukan hanya accuracy.

---

## 5. Checklist Anti-Leakage

- [ ] Split dilakukan setelah penghapusan duplikat dan sebelum fit tokenizer/TF-IDF.
- [ ] Tokenizer, vocabulary, TF-IDF, dan `maxlen` hanya dihitung dari train.
- [ ] Tidak ada tag/label (`[SALAH]`, "Hoax") di teks input.
- [ ] Tidak ada ciri sumber (nama media, pembuka berita) di teks input.
- [ ] Data test tidak dipakai untuk tuning.
- [ ] Hasil skenario A dan B dilaporkan jujur.

---

## 6. Struktur Folder

```
proyek-hoaks/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/            (TIDAK di-push; isi link sumber di README)
│   └── processed/      (TIDAK di-push jika besar)
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_cleaning_splitting.ipynb
│   ├── 03_preprocessing.ipynb
│   └── 04_model_training.ipynb     (tahap berikutnya)
├── src/
│   └── preprocess.py   (fungsi preprocessing bersama)
└── models/             (model + tokenizer, jika ukuran kecil)
```

---

## 7. Pembagian Kerja (isi nama dan NIM)

| Anggota | Peran | Bagian |
|---|---|---|
| TODO | Koordinator | Pendahuluan, studi literatur |
| TODO | Data | Tahap 1-6 di atas, lisensi dan kualitas data |
| TODO | Model | Arsitektur, training, tuning |
| TODO | Evaluasi | Pengujian, metrik, analisis kesalahan, demo |

---

## 8. Cara Menjalankan (isi setelah notebook jadi)

1. TODO: cara mengunduh dataset
2. TODO: `pip install -r requirements.txt`
3. TODO: urutan notebook
4. TODO: cara inferensi/demo

## 9. Penggunaan AI dan Referensi

TODO: cantumkan penggunaan AI generatif sebagai alat bantu (diverifikasi oleh kelompok), sumber dataset, dan seluruh referensi.
