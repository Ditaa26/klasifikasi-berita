# Demo Streamlit: Deteksi Hoaks pada Judul Berita Politik

Halaman web lokal untuk mencoba model (GRU + baseline Logistic Regression) pada judul berita baru.
Dijalankan di laptop (VS Code), bukan di Colab.

## 1. Struktur folder yang dibutuhkan

```
proyek-hoaks/
├── .streamlit/
│   └── config.toml                   (tema warna; unduh sebagai config.toml lalu taruh di folder .streamlit)
├── app/
│   ├── app.py
│   └── maskot.py                     (karakter animasi, harus satu folder dengan app.py)
├── models/
│   ├── gru_A.keras
│   ├── vocab_A.json
│   ├── tfidf.pkl
│   ├── lr_A.pkl                      (dibuat oleh 03_simpan_baseline_demo.ipynb)
│   └── config_eksperimen_A.json
├── src/
│   └── preprocess.py
└── requirements.txt
```

## 2. Siapkan file (sekali saja)

1. Di Colab, jalankan **`03_simpan_baseline_demo.ipynb`** (menghasilkan `models/lr_A.pkl`).
   Notebook ini tidak melatih ulang GRU dan tidak memakai data test.
2. Di Google Drive, unduh folder `proyek-hoaks/models` dan `proyek-hoaks/src` (klik kanan, Download).
3. Di laptop, buat folder `proyek-hoaks`, lalu susun seperti struktur di atas
   (taruh `app.py` di dalam folder `app`, dan `requirements.txt` di folder utama).
   Folder `data/` **tidak** diperlukan untuk demo.

## 3. Versi library (sudah disamakan dengan Colab)

`requirements.txt` sudah memakai versi dari Colab-mu: **TensorFlow 2.21.0, Keras 3.15.1, scikit-learn 1.6.1**
(NumPy 2.4.6; Streamlit dibiarkan otomatis menyesuaikan). Versi ini penting karena model `.keras` dan file `.pkl`
dibuat dengan versi tersebut.

Versi **Python tidak harus sama** dengan Colab. Yang harus sama hanya versi library di atas. Python 3.11, 3.12, atau 3.13
semuanya bisa dipakai (sudah dicek paket Windows 64-bit tersedia untuk 3.12 dan 3.13). Pakai Python yang sudah terpasang di laptop
supaya tidak perlu memasang yang baru. Kalau Colab nanti memakai versi library yang berbeda, ulangi
`!pip list | grep -i -E "tensorflow|keras|scikit-learn"` dan sesuaikan angka di `requirements.txt`.

## 4. Instalasi (Windows, PowerShell di VS Code)

```powershell
cd proyek-hoaks
py --version                      # 3.11 / 3.12 / 3.13 semuanya bisa
py -0                             # daftar versi Python yang terpasang
py -3.12 -m venv .venv            # ganti 3.12 dengan versi yang terpasang di laptopmu
.venv\Scripts\activate
pip install -r requirements.txt
```

Kalau `activate` ditolak karena kebijakan eksekusi, jalankan dulu:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, lalu ulangi `activate`.

## 5. Menjalankan

```powershell
streamlit run app/app.py
```

Browser terbuka otomatis di `http://localhost:8501`. Pemuatan pertama agak lama (memuat TensorFlow), berikutnya cepat.
Hentikan dengan `Ctrl + C` di terminal.

## 6. Cara memakai

1. Pilih contoh, atau ketik/tempel judul berita politik berbahasa Indonesia.
2. Klik **Prediksi**.
3. Lihat hasil GRU dan baseline berdampingan, beserta skor hoaks (0 sampai 1, batas 0,5).
4. Buka *Lihat tahap preprocessing* untuk menunjukkan apa yang sebenarnya dimasukkan ke model.

Dua contoh di daftar sengaja berupa **kesalahan model** dari data uji. Gunakan saat presentasi untuk menjelaskan keterbatasan.

## 7. Masalah umum

| Gejala | Penyebab dan solusi |
|---|---|
| "Model belum bisa dimuat" | Ada file yang belum ada di `models/` atau `src/`, atau versi TensorFlow berbeda dari Colab |
| `ModuleNotFoundError: preprocess` | Folder `src/` belum diletakkan sejajar dengan `app/` |
| Peringatan versi scikit-learn saat membuka `.pkl` | Samakan versi scikit-learn dengan Colab (langkah 3) |
| Baseline tidak muncul | `lr_A.pkl` belum dibuat atau tidak ada di `models/` |
| Port 8501 terpakai | `streamlit run app/app.py --server.port 8502` |

## 8. Tampilan dan karakter

- Dua karakter di bagian atas adalah **ilustrasi fiktif** (bukan pejabat, instansi, atau lembaga sungguhan) yang bereaksi pada hasil:
  netral saat menunggu, waspada dengan lampu merah untuk **hoaks**, senang dengan konfeti untuk **fakta**, dan bingung dengan lampu kuning
  kalau GRU dan baseline **tidak sepakat** atau skor mendekati batas (0,4 sampai 0,6).
- Reaksi karakter hanya menggambarkan **pola judul mirip hoaks atau mirip berita biasa**, bukan putusan benar atau salah.
- Animasi otomatis berhenti kalau sistem mengaktifkan pengaturan *reduce motion*.
- Warna dasar diatur di `.streamlit/config.toml` dan CSS di `app.py`. Folder `.streamlit` harus di folder utama proyek,
  tempat kamu menjalankan `streamlit run`.

## 9. Tips presentasi

- Jalankan sekali **sebelum** presentasi agar model sudah termuat.
- Siapkan cadangan: sel Tahap 13 di notebook 02 (fungsi `prediksi`) kalau laptop bermasalah.
- Jelaskan bahwa skor tinggi berarti "judulnya mirip pola hoaks di data latih", bukan "terbukti hoaks".