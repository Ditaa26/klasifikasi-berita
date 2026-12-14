"""Demo klasifikasi judul berita politik: Hoaks vs Fakta.

Model utama : Embedding -> GRU -> Dense (Keras)
Pembanding  : TF-IDF + Logistic Regression (scikit-learn)

Jalankan dari folder proyek:  streamlit run app/app.py
"""
import json
import os
import pickle
import re
import sys
import warnings
from pathlib import Path

import numpy as np
import streamlit as st
import streamlit.components.v1 as components

warnings.filterwarnings("ignore", message=".*passed an input with a mask.*")  # tidak berbahaya

# ----------------------------------------------------------------- konfigurasi
BASE = Path(os.environ.get("PROJECT_BASE", Path(__file__).resolve().parent.parent))
MODEL_DIR = BASE / "models"
SRC_DIR = BASE / "src"
SKENARIO = "A"          # model dilatih pada judul berita (skenario A)
THRESHOLD = 0.5         # harus sama dengan saat evaluasi

sys.path.insert(0, str(SRC_DIR))
import preprocess as pp  # noqa: E402  (fungsi yang SAMA dengan saat training)
import maskot  # noqa: E402  (karakter animasi)

st.set_page_config(page_title="Deteksi Hoaks Judul Berita Politik", page_icon="📰", layout="centered")

CONTOH = {
    "(pilih contoh)": "",
    "Judul bergaya hoaks": "Video viral anggota DPR bagi-bagi uang tunai di Facebook",
    "Judul berita biasa": "DPR gelar rapat paripurna bahas revisi undang-undang pemilu",
    "Kesalahan model: fakta dikira hoaks": "Jokowi Umumkan Kebijakan Mudik 2022 dengan Syarat Sudah Vaksin Booster",
    "Kesalahan model: hoaks dikira fakta": "DPW Partai NasDem DIY Buat Baliho Dukung Anies Baswedan untuk Pemilu Presiden 2024",
}


# ----------------------------------------------------------------- memuat model
@st.cache_resource(show_spinner="Memuat model...")
def muat_artefak():
    from tensorflow import keras

    model = keras.models.load_model(MODEL_DIR / f"gru_{SKENARIO}.keras")
    with open(MODEL_DIR / f"vocab_{SKENARIO}.json", encoding="utf-8") as f:
        cfg = json.load(f)

    ringkas = None
    p = MODEL_DIR / f"config_eksperimen_{SKENARIO}.json"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            ringkas = json.load(f)

    baseline = None
    p_lr, p_tfidf = MODEL_DIR / f"lr_{SKENARIO}.pkl", MODEL_DIR / "tfidf.pkl"
    if p_lr.exists() and p_tfidf.exists():
        with open(p_lr, "rb") as f:
            lr = pickle.load(f)
        with open(p_tfidf, "rb") as f:
            vec = pickle.load(f)[SKENARIO]
        baseline = (lr, vec)
    return model, cfg, ringkas, baseline


try:
    model, cfg, ringkas, baseline = muat_artefak()
except Exception as e:  # file belum lengkap / versi library tidak cocok
    st.error("Model belum bisa dimuat.")
    st.code(f"{type(e).__name__}: {e}")
    st.info(
        "Periksa: (1) folder `models/` berisi gru_A.keras, vocab_A.json, tfidf.pkl; "
        "(2) folder `src/` berisi preprocess.py; (3) versi TensorFlow/scikit-learn "
        "mirip dengan Colab. Lihat README_Demo.md."
    )
    st.stop()

WORD2ID, MAXLEN = cfg["word2id"], cfg["maxlen"]


# ----------------------------------------------------------------- fungsi bantu
def bersihkan_judul(t: str) -> str:
    """Sama dengan pembersihan judul saat training: buang tag [SALAH] dsb dan nama media."""
    t = re.sub(r"^\s*\[[^\]]+\]\s*", "", str(t))
    t = re.sub(r"(?i)\b(cnn indonesia|kompas\.com|tempo\.co|turnbackhoax(\.id)?)\b", " ", t)
    return re.sub(r"\s+", " ", t).strip(" -|:")


def prediksi(judul: str) -> dict:
    bersih = bersihkan_judul(judul)
    proses = pp.preprocess(bersih)
    kata = proses.split()[:MAXLEN]
    ids = [WORD2ID.get(w, 1) for w in kata]          # 1 = kata tidak dikenal (OOV)
    n_oov = sum(1 for i in ids if i == 1)
    ids_pad = ids + [0] * (MAXLEN - len(ids))        # 0 = padding

    p_gru = float(model.predict(np.array([ids_pad], dtype=np.int32), verbose=0)[0][0])
    p_lr = None
    if baseline is not None:
        lr, vec = baseline
        p_lr = float(lr.predict_proba(vec.transform([proses]))[0, 1])
    return {"bersih": bersih, "proses": proses, "ids": ids, "n_kata": len(kata),
            "n_oov": n_oov, "p_gru": p_gru, "p_lr": p_lr}


def label(p: float) -> str:
    return "HOAKS" if p >= THRESHOLD else "FAKTA"


def kartu(nama: str, p: float):
    teks = f"**{nama}**: {label(p)}  \nSkor hoaks: **{p:.3f}**"
    (st.error if p >= THRESHOLD else st.success)(teks)
    st.progress(min(max(p, 0.0), 1.0))


# ----------------------------------------------------------------- tampilan
CSS = """
<style>
.stApp{background:linear-gradient(180deg,#fff6f0 0%,#f4f6ff 100%)}
.block-container{max-width:880px;padding-top:1.2rem;padding-bottom:3rem}
header[data-testid="stHeader"]{background:transparent}
.hero{background:linear-gradient(120deg,#8e0e1a 0%,#c62828 48%,#283593 100%);color:#fff;border-radius:22px;
  padding:22px 26px;margin-bottom:14px;box-shadow:0 8px 22px rgba(142,14,26,.25);position:relative;overflow:hidden}
.hero::after{content:"";position:absolute;right:-40px;top:-40px;width:180px;height:180px;border-radius:50%;background:rgba(255,255,255,.08)}
.hero-t{font-size:1.65rem;font-weight:800;line-height:1.2}
.hero-s{opacity:.92;margin-top:6px;font-size:.95rem}
.chips{margin-top:12px;display:flex;flex-wrap:wrap;gap:8px}
.chip{background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.35);padding:3px 11px;border-radius:999px;font-size:.78rem}
.catatan{background:#fff8e1;border-left:6px solid #f9a825;border-radius:12px;padding:11px 15px;font-size:.9rem;color:#4e3b00;margin:12px 0 6px}
.stButton>button[kind="primary"]{background:linear-gradient(90deg,#c62828,#ad1457);border:0;border-radius:12px;
  font-weight:700;padding:.55rem 1.8rem;box-shadow:0 4px 12px rgba(198,40,40,.3)}
.stButton>button[kind="primary"]:hover{filter:brightness(1.08)}
[data-testid="stTextArea"] textarea{border-radius:14px;border:2px solid #e0c9c4;background:#fff}
[data-testid="stTextArea"] textarea:focus{border-color:#c62828}
.hasil{border-radius:18px;padding:16px 18px;color:#fff;box-shadow:0 6px 16px rgba(0,0,0,.12);margin:6px 0 16px}
.hasil.hoaks{background:linear-gradient(135deg,#c62828,#e53935)}
.hasil.fakta{background:linear-gradient(135deg,#1b7f3b,#2e9e55)}
.hasil .nama{font-size:.82rem;opacity:.92;font-weight:600;letter-spacing:.3px}
.hasil .lab{font-size:1.9rem;font-weight:900;line-height:1.15;margin:2px 0}
.hasil .sk{font-size:.9rem;opacity:.95}
.meter{height:10px;border-radius:99px;background:rgba(255,255,255,.3);margin-top:10px;overflow:hidden}
.meter span{display:block;height:100%;background:#fff;border-radius:99px}
.sepakat{border-radius:12px;padding:9px 14px;margin-top:12px;font-size:.9rem;background:#fff3e0;color:#7a4300;border:1px solid #ffcc80}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

st.markdown(
    """
<div class="hero">
  <div class="hero-t">📰 Deteksi Hoaks pada Judul Berita Politik</div>
  <div class="hero-s">Demo project Kecerdasan Buatan (TIF701), Topik 6: klasifikasi berita hoaks dan fakta dengan neural network.</div>
  <div class="chips"><span class="chip">Model utama: Embedding → GRU → Dense</span>
  <span class="chip">Baseline: TF-IDF + Logistic Regression</span><span class="chip">Data: judul berita politik Indonesia</span></div>
</div>
<div class="catatan"><b>Ini demo akademik.</b> Model hanya dilatih pada <b>judul berita politik berbahasa Indonesia</b>
(CNN Indonesia, Kompas, Tempo untuk fakta; TurnBackHoax untuk hoaks). Model mengenali <b>pola kata dan gaya judul</b>,
bukan memeriksa kebenaran klaim. Skor tinggi bukan bukti sebuah berita salah, dan skor rendah bukan bukti berita benar.</div>
""",
    unsafe_allow_html=True,
)


# ---- alur: tombol memakai callback agar karakter di atas ikut berubah pada render yang sama
def reset_hasil():
    st.session_state["hasil"] = None
    st.session_state["pesan"] = None


def pakai_contoh():
    st.session_state["judul"] = CONTOH[st.session_state["pilih_contoh"]]
    reset_hasil()


def jalankan():
    judul = st.session_state.get("judul", "").strip()
    if not judul:
        st.session_state["hasil"] = None
        st.session_state["pesan"] = "kosong"
    else:
        st.session_state["hasil"] = prediksi(judul)
        st.session_state["pesan"] = None


def keadaan(h) -> str:
    """Keadaan karakter: idle / hoaks / fakta / ragu (model tidak sepakat atau skor dekat batas)."""
    if h is None:
        return "idle"
    p = h["p_gru"]
    if h["p_lr"] is not None and label(h["p_lr"]) != label(p):
        return "ragu"
    if 0.4 <= p <= 0.6:
        return "ragu"
    return "hoaks" if p >= THRESHOLD else "fakta"


def kartu(nama: str, p: float):
    kelas = "hoaks" if p >= THRESHOLD else "fakta"
    st.markdown(
        f"""<div class="hasil {kelas}"><div class="nama">{nama}</div><div class="lab">{label(p)}</div>
<div class="sk">Skor hoaks: <b>{p:.3f}</b> (batas {THRESHOLD})</div>
<div class="meter"><span style="width:{min(max(p, 0), 1) * 100:.1f}%"></span></div></div>""",
        unsafe_allow_html=True,
    )


hasil = st.session_state.get("hasil")
components.html(maskot.html_maskot(keadaan(hasil)), height=300)

st.selectbox("Contoh judul (opsional)", list(CONTOH.keys()), key="pilih_contoh", on_change=pakai_contoh)
st.text_area("Tempel atau ketik judul berita di sini", key="judul", height=90, on_change=reset_hasil,
             placeholder="Contoh: DPR gelar rapat paripurna bahas revisi undang-undang pemilu")
st.button("🔍 Prediksi", type="primary", on_click=jalankan)

if st.session_state.get("pesan") == "kosong":
    st.info("Isi judul berita dulu.")

if hasil is not None:
    if hasil["n_kata"] < 3:
        st.warning("Judul terlalu pendek (kurang dari 3 kata). Hasil tidak dapat diandalkan.")
    elif hasil["n_oov"] / hasil["n_kata"] > 0.5:
        st.warning(
            f"{hasil['n_oov']} dari {hasil['n_kata']} kata tidak dikenal model. "
            "Judul mungkin di luar topik atau gaya data latih, jadi hasilnya kurang bisa dipercaya."
        )

    if hasil["p_lr"] is not None:
        k1, k2 = st.columns(2)
        with k1:
            kartu("GRU (model utama)", hasil["p_gru"])
        with k2:
            kartu("Logistic Regression (baseline)", hasil["p_lr"])
        if label(hasil["p_gru"]) != label(hasil["p_lr"]):
            st.markdown('<div class="sepakat">Kedua model <b>tidak sepakat</b> untuk judul ini.</div>', unsafe_allow_html=True)
    else:
        kartu("GRU (model utama)", hasil["p_gru"])
        st.caption("Baseline belum tersedia (file `lr_A.pkl` tidak ditemukan).")

    with st.expander("Lihat tahap preprocessing"):
        st.write("**Setelah tag dan nama media dibuang:**", hasil["bersih"])
        st.write("**Setelah preprocessing (huruf kecil, tanda baca dibuang):**", hasil["proses"])
        st.write(f"**ID kata** (0 = padding, 1 = tidak dikenal; {hasil['n_oov']} dari {hasil['n_kata']} kata tidak dikenal):")
        st.code(str(hasil["ids"]))

with st.expander("Tentang model dan keterbatasannya"):
    st.markdown(
        f"""
**Arsitektur:** input urutan ID kata (panjang {MAXLEN}) → Embedding (`mask_zero=True`) → GRU → Dropout → Dense 32 (ReLU)
→ Dropout → Dense 1 (sigmoid). Loss: binary cross-entropy, optimizer: Adam. Batas keputusan: skor ≥ {THRESHOLD} berarti hoaks.
"""
    )
    if ringkas:
        st.markdown("**Konfigurasi dan hasil pada data test (dari eksperimen):**")
        st.json({k: ringkas[k] for k in ("konfigurasi_terpilih", "metrik_test_gru") if k in ringkas})
    st.markdown(
        """
**Keterbatasan:**
- Hanya judul berita politik berbahasa Indonesia; topik lain (kesehatan, bencana, dll) tidak dicakup.
- Model cenderung menganggap judul berisi kata seperti *video*, *foto*, *akun*, atau nama tokoh sebagai hoaks, dan judul bernuansa
  pemilu/partai sebagai fakta. Ini pola dari data latih, bukan penilaian kebenaran.
- Data latih berasal dari satu periode (sebelum 2023); isu terbaru bisa tidak dikenali.
- Label fakta ditentukan dari sumber media, bukan pemeriksaan satu per satu.
- Dua karakter di atas adalah ilustrasi fiktif. Mereka bukan pejabat, instansi, atau lembaga pemeriksa fakta sungguhan.
"""
    )