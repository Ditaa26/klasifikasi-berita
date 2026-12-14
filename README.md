# Klasifikasi Judul Berita Politik: Hoaks atau Fakta (GRU)

Project kelompok mata kuliah Kecerdasan Buatan (TIF701), Semester Gasal 2026-2027.
Dosen pengampu: Donny Maulana, S.Kom., M.M.S.I.
Kelompok: 6 | Anggota: Dita Tiara Putri, Ifa Nurul Fauziah, Nur Laila, Suci Maolia

Project ini membangun model neural network (Embedding, GRU, Dense) yang mengklasifikasikan
**judul berita politik berbahasa Indonesia** menjadi hoaks atau fakta, lalu membandingkannya
dengan baseline TF-IDF + Logistic Regression. Model mengenali pola kata dan gaya judul,
**bukan memeriksa kebenaran klaim**, sehingga hasilnya hanya indikator awal.

## Dataset

- *Indonesian Fact and Hoax Political News* (linkgish), Kaggle, lisensi MIT:
  https://www.kaggle.com/datasets/linkgish/indonesian-fact-and-hoax-political-news
- Fakta: CNN Indonesia, Kompas, Tempo. Hoaks: TurnBackHoax.
- Data mentah dan data olahan **tidak disertakan** di repositori ini (hak cipta isi berita
  milik media). Unduh dari Kaggle, lalu buat ulang lewat notebook 01.
- Data akhir: 7.068 judul (1.767 hoaks, 5.301 fakta), dibagi 70/15/15 stratified (seed 42):
  train 4.947, validation 1.060, test 1.061.

## Hasil di data test (n = 1.061)

| Model | Accuracy | F1 hoaks |
| --- | --- | --- |
| TF-IDF + Logistic Regression | 0,9227 | 0,8504 |
| GRU + Embedding | 0,9378 | 0,8759 |

Skenario B (judul + isi berita) hanya dipakai sebagai **audit kebocoran data**. Skornya
mendekati sempurna (Logistic Regression 0,9934) karena model mengenali gaya artikel
bantahan, bukan hoaksnya, sehingga skenario utama memakai judul saja.
Rincian lengkap ada di laporan.

## Struktur folder

```
app/            aplikasi demo Streamlit
data/processed/ ringkasan hasil (log pembersihan, split, tuning, hasil test)
figures/        kurva training dan confusion matrix
models/         model GRU, baseline, kosakata, konfigurasi eksperimen
notebooks/      notebook 01 (data), 02 (model), 03 (baseline untuk demo)
src/            fungsi pra-pemrosesan teks (preprocess.py)
```

## Cara menjalankan

Notebook dijalankan di Google Colab dengan Google Drive. Folder kerja di Drive:
`MyDrive/proyek-hoaks/`.

1. Unduh dataset dari Kaggle, simpan arsipnya di `proyek-hoaks/data/raw/archive.zip`
   (ubah `ZIP_NAME` di sel konfigurasi jika namanya berbeda). Salin juga folder `src/`.
2. Jalankan `notebooks/01_data_pipeline_hoaks.ipynb` sampai selesai
   (membuat data olahan, kosakata, dan audit kebocoran).
3. Jalankan `notebooks/02_model_gru_hoaks.ipynb` dengan `SKENARIO = "A"`
   (tuning, evaluasi, dan analisis kesalahan). Isi `SKENARIO = "B"` hanya untuk
   pembanding kebocoran.
4. Jalankan `notebooks/03_simpan_baseline_demo.ipynb` (menyimpan `models/lr_A.pkl`).
5. Demo lokal:
   ```
   pip install -r requirements.txt
   streamlit run app/app.py
   ```
   Versi pustaka yang dipakai di Colab: Python 3.13, TensorFlow 2.21.0, Keras 3.15.1,
   scikit-learn 1.6.1, NumPy 2.4.6. Samakan versi scikit-learn agar `.pkl` bisa dibuka.

Panduan lebih rinci: [README_Demo.md](README_Demo.md) dan
[README_Panduan_Data.md](README_Panduan_Data.md).

## Keterbatasan

- Hanya judul berita politik berbahasa Indonesia; data hingga sekitar 2023.
- Label fakta berdasarkan sumber media, bukan pemeriksaan satu per satu.
- Satu seed dan satu pembagian data; selisih GRU dan baseline tipis.
- Model dapat salah pada berita sah yang memuat nama tokoh tertentu, dan pada hoaks yang
  memakai kosakata khas berita. Jangan memakai skor model sebagai putusan benar atau salah.

