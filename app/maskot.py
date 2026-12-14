"""Karakter fiktif beranimasi (SVG + CSS) untuk halaman demo.

Dua petugas ilustrasi (bukan tokoh atau lembaga sungguhan) bereaksi sesuai hasil prediksi:
  idle  : menunggu judul
  hoaks : waspada, lampu sirine merah berkedip
  fakta : senang, jempol, lampu hijau, konfeti
  ragu  : bingung, lampu kuning (model tidak sepakat atau skor mendekati batas)
"""

TEKS_BUBBLE = {
    "idle": "Masukkan judul berita politik, lalu klik <b>Prediksi</b>.",
    "hoaks": "Waspada! Pola judul ini <b>mirip hoaks</b>.",
    "fakta": "Pola judul ini <b>mirip berita biasa</b>.",
    "ragu": "Hmm, hasilnya <b>belum meyakinkan</b>. Jangan dipercaya begitu saja.",
}


def _karakter(jenis: str) -> str:
    """SVG satu karakter. jenis: 'pria' (peci, seragam khaki) atau 'wanita' (hijab, blazer merah marun)."""
    if jenis == "pria":
        kulit, kulit2 = "#E8B98F", "#D9A57A"
        jas, jas2 = "#C9B27C", "#B49B63"
        atas = '''
          <path d="M42 58 Q43 22 80 20 Q117 22 118 58 L118 63 Q80 51 42 63 Z" fill="#1d1d1d"/>
          <path d="M42 58 Q80 47 118 58" stroke="#c9a227" stroke-width="2.2" fill="none"/>
          <circle cx="43" cy="74" r="7" fill="%s"/><circle cx="117" cy="74" r="7" fill="%s"/>''' % (kulit, kulit)
        belakang = ""
        kerah = '<path d="M62 112 L80 142 L66 152 Z" fill="%s"/><path d="M98 112 L80 142 L94 152 Z" fill="%s"/><path d="M68 112 L80 134 L92 112 Z" fill="#f5f5f5"/>' % (jas2, jas2)
        lencana = '<rect x="100" y="154" width="28" height="15" rx="3" fill="#fff"/><rect x="104" y="158" width="14" height="2.5" fill="#999"/><rect x="104" y="163" width="20" height="2.5" fill="#bbb"/>'
        saku = '<path d="M28 168 L52 168 M28 168 L28 190" stroke="%s" stroke-width="2" fill="none"/>' % jas2
    else:
        kulit, kulit2 = "#F0C6A2", "#E0B08A"
        jas, jas2 = "#8E1B2E", "#6F1322"
        atas = '''
          <path d="M38 76 Q38 30 80 30 Q122 30 122 76 Q122 98 108 108 L52 108 Q38 98 38 76 Z" fill="#1F3A6B" opacity="0"/>'''
        belakang = '<path d="M30 80 Q30 18 80 18 Q130 18 130 80 Q130 116 112 128 L48 128 Q30 116 30 80 Z" fill="#1F3A6B"/>'
        kerah = '<path d="M60 124 L80 146 L64 154 Z" fill="%s"/><path d="M100 124 L80 146 L96 154 Z" fill="%s"/><path d="M68 122 L80 140 L92 122 Z" fill="#f5f5f5"/>' % (jas2, jas2)
        lencana = '<rect x="100" y="154" width="28" height="15" rx="3" fill="#fff"/><rect x="104" y="158" width="14" height="2.5" fill="#999"/><rect x="104" y="163" width="20" height="2.5" fill="#bbb"/>'
        saku = '<path d="M30 160 Q40 150 50 160" stroke="#d4a017" stroke-width="2" fill="none"/>'

    wajah_rx, wajah_ry, wajah_cy = (36, 40, 72) if jenis == "pria" else (31, 35, 76)
    return f'''
<svg class="char {jenis}" viewBox="0 0 160 254" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Karakter ilustrasi petugas">
 <g transform="translate(0,46)">
  <g class="tubuh">
   {belakang}
   <path d="M18 210 L18 152 Q18 120 52 114 L108 114 Q142 120 142 152 L142 210 Z" fill="{jas}"/>
   {saku}
   <rect x="70" y="96" width="20" height="26" rx="6" fill="{kulit2}"/>
   {kerah}
   {lencana}
   <g class="lengan-kiri">
     <rect x="6" y="120" width="24" height="70" rx="12" fill="{jas}"/>
     <circle cx="18" cy="192" r="12" fill="{kulit}"/>
   </g>
   <g class="lengan-kanan">
     <rect x="130" y="120" width="24" height="70" rx="12" fill="{jas}"/>
     <circle cx="142" cy="192" r="12" fill="{kulit}"/>
     <rect class="jempol" x="138" y="196" width="9" height="20" rx="4.5" fill="{kulit}"/>
   </g>
   <g class="kepala">
    <ellipse cx="80" cy="{wajah_cy}" rx="{wajah_rx}" ry="{wajah_ry}" fill="{kulit}"/>
    {atas}
    <g class="mata">
      <ellipse cx="66" cy="{wajah_cy}" rx="7" ry="8" fill="#fff"/><circle class="pupil" cx="66" cy="{wajah_cy + 1}" r="3.6" fill="#222"/>
      <ellipse cx="94" cy="{wajah_cy}" rx="7" ry="8" fill="#fff"/><circle class="pupil" cx="94" cy="{wajah_cy + 1}" r="3.6" fill="#222"/>
    </g>
    <line class="alis alis-k" x1="57" y1="{wajah_cy - 15}" x2="75" y2="{wajah_cy - 15}" stroke="#2b2b2b" stroke-width="3" stroke-linecap="round"/>
    <line class="alis alis-r" x1="85" y1="{wajah_cy - 15}" x2="103" y2="{wajah_cy - 15}" stroke="#2b2b2b" stroke-width="3" stroke-linecap="round"/>
    <path d="M80 {wajah_cy + 4} Q77 {wajah_cy + 13} 82 {wajah_cy + 13}" stroke="{kulit2}" stroke-width="2.4" fill="none" stroke-linecap="round"/>
    <circle class="pipi" cx="56" cy="{wajah_cy + 14}" r="6" fill="#ff8a80" opacity=".55"/>
    <circle class="pipi" cx="104" cy="{wajah_cy + 14}" r="6" fill="#ff8a80" opacity=".55"/>
    <path class="m m-idle" d="M70 {wajah_cy + 22} Q80 {wajah_cy + 28} 90 {wajah_cy + 22}" stroke="#5a2a1a" stroke-width="3" fill="none" stroke-linecap="round"/>
    <ellipse class="m m-hoaks" cx="80" cy="{wajah_cy + 24}" rx="8" ry="9" fill="#5a1a14"/>
    <path class="m m-fakta" d="M64 {wajah_cy + 18} Q80 {wajah_cy + 40} 96 {wajah_cy + 18} Z" fill="#7a1f1a"/>
    <path class="m m-ragu" d="M69 {wajah_cy + 24} Q74 {wajah_cy + 19} 80 {wajah_cy + 24} T91 {wajah_cy + 24}" stroke="#5a2a1a" stroke-width="3" fill="none" stroke-linecap="round"/>
    <path class="keringat" d="M121 {wajah_cy - 20} Q127 {wajah_cy - 8} 121 {wajah_cy - 6} Q115 {wajah_cy - 8} 121 {wajah_cy - 20} Z" fill="#6ec1ff"/>
   </g>
   <g class="simbol simbol-hoaks"><circle cx="80" cy="-14" r="15" fill="#e53935"/><rect x="77.5" y="-24" width="5" height="14" rx="2.5" fill="#fff"/><circle cx="80" cy="-4" r="2.8" fill="#fff"/></g>
   <g class="simbol simbol-ragu"><circle cx="80" cy="-14" r="15" fill="#f9a825"/><text x="80" y="-7" text-anchor="middle" font-size="22" font-weight="800" fill="#fff" font-family="Arial,sans-serif">?</text></g>
   <g class="simbol simbol-fakta"><circle cx="80" cy="-14" r="15" fill="#2e7d32"/><path d="M72 -14 L78 -8 L89 -21" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
  </g>
 </g>
</svg>'''


def _lampu() -> str:
    return '''
<svg class="lampu" viewBox="0 0 120 140" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Lampu indikator hasil">
  <defs><filter id="blur"><feGaussianBlur stdDeviation="7"/></filter></defs>
  <circle class="cahaya" cx="60" cy="52" r="34" filter="url(#blur)"/>
  <path class="kubah" d="M30 80 Q30 22 60 22 Q90 22 90 80 Z"/>
  <path d="M42 70 Q42 40 56 34" stroke="#ffffff" stroke-opacity=".55" stroke-width="5" fill="none" stroke-linecap="round"/>
  <rect x="24" y="80" width="72" height="12" rx="4" fill="#37474f"/>
  <rect x="38" y="92" width="44" height="34" rx="4" fill="#546e7a"/>
  <rect x="30" y="126" width="60" height="8" rx="4" fill="#37474f"/>
</svg>'''


def html_maskot(state: str = "idle") -> str:
    if state not in TEKS_BUBBLE:
        state = "idle"
    konfeti = "".join(
        f'<i style="left:{x}%;animation-delay:{d}s;background:{c}"></i>'
        for x, d, c in [(6, 0, "#e53935"), (14, .6, "#fbc02d"), (22, .2, "#1e88e5"), (31, .9, "#43a047"),
                        (40, .4, "#e53935"), (49, 1.1, "#8e24aa"), (58, .1, "#fbc02d"), (66, .7, "#1e88e5"),
                        (74, .3, "#43a047"), (82, 1.0, "#e53935"), (90, .5, "#fbc02d"), (96, .8, "#1e88e5")]
    )
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}
html,body{{margin:0;background:transparent;font-family:"Segoe UI",system-ui,-apple-system,Arial,sans-serif;overflow:hidden}}
body{{--lamp:#9e9e9e;--glow:.0;--tone:#78909c}}
body.hoaks{{--lamp:#ff1744;--tone:#d32f2f}} body.fakta{{--lamp:#00c853;--tone:#2e7d32}}
body.ragu{{--lamp:#ffab00;--tone:#ef6c00}}
.stage{{position:relative;display:flex;align-items:flex-end;justify-content:center;gap:2%;
  max-width:760px;height:282px;margin:0 auto;padding:6px 26px 0;border-radius:22px;
  background:linear-gradient(180deg,#ffffff 0%,#fff3f0 100%);border:2px solid color-mix(in srgb,var(--tone) 35%,#fff);
  box-shadow:0 6px 18px rgba(0,0,0,.08);overflow:hidden}}
.stage::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 70%,var(--lamp),transparent 60%);opacity:0;pointer-events:none}}
body.hoaks .stage::before{{animation:alarm .9s infinite}} body.fakta .stage::before{{opacity:.12}} body.ragu .stage::before{{opacity:.1}}
.lantai{{position:absolute;left:0;right:0;bottom:0;height:22px;background:linear-gradient(180deg,#d7ccc8,#bcaaa4)}}
.char{{height:246px;width:auto;flex:0 1 190px;position:relative;z-index:1;margin-bottom:8px;overflow:visible}}
.tengah{{flex:1 1 280px;max-width:300px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;position:relative;z-index:1;margin-bottom:18px}}
.bubble{{position:relative;background:#fff;border:2.5px solid var(--tone);color:#263238;border-radius:16px;padding:10px 14px;
  font-size:15px;line-height:1.35;text-align:center;box-shadow:0 3px 10px rgba(0,0,0,.08);margin-bottom:14px;min-height:62px;display:flex;align-items:center}}
.bubble::after{{content:"";position:absolute;bottom:-12px;left:50%;margin-left:-10px;border:10px solid transparent;border-top-color:var(--tone);border-bottom:0}}
.lampu{{width:104px;height:122px}}
.kubah{{fill:var(--lamp)}} .cahaya{{fill:var(--lamp);opacity:0}}
body.hoaks .cahaya{{opacity:.9;animation:kedip .7s infinite}} body.hoaks .kubah{{animation:kedip .7s infinite}}
body.fakta .cahaya{{opacity:.7;animation:denyut 2s ease-in-out infinite}}
body.ragu .cahaya{{opacity:.8;animation:kedip 1.6s infinite}} body.ragu .kubah{{animation:kedip 1.6s infinite}}
/* karakter */
.tubuh{{animation:napas 3.2s ease-in-out infinite}} .char.wanita .tubuh{{animation-delay:-1.4s}}
.mata{{transform-box:fill-box;transform-origin:center;animation:kedipmata 4.5s infinite}}
.m,.keringat,.simbol,.pipi{{display:none}} .jempol{{opacity:0}}
.lengan-kanan,.lengan-kiri{{transform-box:fill-box;transform-origin:50% 8%;transition:transform .5s}}
.alis{{transform-box:fill-box;transform-origin:center;transition:transform .4s}}
body.idle .m-idle{{display:inline}}
body.hoaks .m-hoaks,body.hoaks .keringat,body.hoaks .simbol-hoaks{{display:inline}}
body.fakta .m-fakta,body.fakta .pipi,body.fakta .simbol-fakta{{display:inline}}
body.ragu .m-ragu,body.ragu .simbol-ragu{{display:inline}}
body.hoaks .alis-k{{transform:translateY(-4px) rotate(14deg)}} body.hoaks .alis-r{{transform:translateY(-4px) rotate(-14deg)}}
body.ragu .alis-k{{transform:translateY(-3px) rotate(-10deg)}} body.ragu .alis-r{{transform:translateY(1px) rotate(8deg)}}
body.hoaks .char .kepala{{animation:geleng .55s ease-in-out infinite}}
body.hoaks .simbol-hoaks,body.fakta .simbol-fakta,body.ragu .simbol-ragu{{animation:loncat .9s ease-in-out infinite}}
body.hoaks .lengan-kanan{{transform:rotate(-18deg)}} body.hoaks .lengan-kiri{{transform:rotate(18deg)}}
body.fakta .lengan-kanan{{transform:rotate(-155deg)}} body.fakta .jempol{{opacity:1}}
body.fakta .char .kepala{{animation:angguk 1.1s ease-in-out infinite}}
body.ragu .lengan-kanan{{transform:rotate(-165deg);animation:garuk .8s ease-in-out infinite}}
body.ragu .char .kepala{{animation:miring 2s ease-in-out infinite}}
.konfeti{{position:absolute;inset:0;pointer-events:none;display:none;z-index:0}}
body.fakta .konfeti{{display:block}}
.konfeti i{{position:absolute;top:-14px;width:8px;height:14px;border-radius:2px;animation:jatuh 2.6s linear infinite}}
.kaki{{position:absolute;bottom:2px;right:10px;font-size:10.5px;color:#78909c;z-index:3}}
@keyframes napas{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-3px)}}}}
@keyframes kedipmata{{0%,92%,100%{{transform:scaleY(1)}}95%{{transform:scaleY(.08)}}}}
@keyframes kedip{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
@keyframes denyut{{0%,100%{{opacity:.35}}50%{{opacity:.85}}}}
@keyframes alarm{{0%,100%{{opacity:0}}50%{{opacity:.22}}}}
@keyframes geleng{{0%,100%{{transform:rotate(0)}}25%{{transform:rotate(-4deg)}}75%{{transform:rotate(4deg)}}}}
@keyframes angguk{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(3px)}}}}
@keyframes miring{{0%,100%{{transform:rotate(-3deg)}}50%{{transform:rotate(3deg)}}}}
@keyframes garuk{{0%,100%{{transform:rotate(-165deg)}}50%{{transform:rotate(-155deg)}}}}
@keyframes loncat{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
@keyframes jatuh{{to{{transform:translateY(300px) rotate(300deg)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}}}
@media (max-width:560px){{.stage{{padding:6px 12px 0}}.char{{flex-basis:120px;height:196px}}.lampu{{width:80px}}.bubble{{font-size:13px;padding:8px 10px}}}}
</style></head><body class="{state}">
<div class="stage">
  <div class="lantai"></div>
  <div class="konfeti">{konfeti}</div>
  {_karakter("pria")}
  <div class="tengah"><div class="bubble"><span>{TEKS_BUBBLE[state]}</span></div>{_lampu()}</div>
  {_karakter("wanita")}
  <div class="kaki">Karakter fiktif untuk ilustrasi, bukan pejabat atau lembaga sungguhan.</div>
</div></body></html>"""
