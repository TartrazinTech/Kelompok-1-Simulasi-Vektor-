import math

import plotly.graph_objects as go
import streamlit as st

BIRU, ORANYE, HIJAU, ABU = "#0284c7", "#ea580c", "#16a34a", "#94a3b8"

st.set_page_config(page_title="Simulasi Vektor Gaya", layout="wide")
st.title("Simulasi Vektor Gaya")
st.caption("Penerapan: 2 Pekerja Menarik Kereta Barang")

with st.sidebar:
    st.subheader("Tali 1 - Pekerja 1 (F1)")
    f1 = st.number_input("Gaya F1 (N)", min_value=0.0, value=60.0)
    s1 = st.number_input("Sudut Tali 1 (°)", value=25.0)
    st.subheader("Tali 2 - Pekerja 2 (F2)")
    f2 = st.number_input("Gaya F2 (N)", min_value=0.0, value=50.0)
    s2 = st.number_input("Sudut Tali 2 (°)", value=-35.0)
    st.subheader("Kereta & Waktu")
    massa = st.number_input("Massa Kereta (kg)", min_value=0.1, value=20.0)
    durasi = st.number_input("Durasi (detik)", min_value=0.1, value=5.0)
    st.subheader("Tampilkan")
    jajar = st.checkbox("Jajar genjang", True)
    komponen = st.checkbox("Komponen Fx, Fy", False)
    sudut = st.checkbox("Sudut Resultan", True)

# Perhitungan vektor
a1, a2 = math.radians(s1), math.radians(s2)
f1x, f1y = f1 * math.cos(a1), f1 * math.sin(a1)
f2x, f2y = f2 * math.cos(a2), f2 * math.sin(a2)
rx, ry = f1x + f2x, f1y + f2y
R = math.hypot(rx, ry)
if R < 1e-9:
    rx = ry = R = 0.0
arah = math.atan2(ry, rx)
percepatan = R / massa
jarak = 0.5 * percepatan * durasi**2
skala = 150.0 / max(f1, f2, R, 10.0)


def garis(titik, warna, lebar=2, dash=None, panah=False, isi=None, teks=""):
    x, y = [p[0] for p in titik], [p[1] for p in titik]
    t = go.Scatter(
        x=x, y=y, mode="lines", hoverinfo="skip", showlegend=False,
        line=dict(color=warna, width=lebar, dash=dash),
        fill="toself" if isi else "none", fillcolor=isi,
    )
    if panah:
        t.update(mode="lines+markers+text",
                 marker=dict(symbol="arrow", angleref="previous", color=warna,
                             size=[0] * (len(x) - 1) + [16]),
                 text=[""] * (len(x) - 1) + [teks],
                 textposition="top center", textfont=dict(color=warna))
    return t


def gambar(rasio):
    """Semua objek pada satu saat (rasio = waktu / durasi)."""
    geser = 260.0 * rasio**2 if R > 0 else 0.0
    gx, gy = geser * math.cos(arah), geser * math.sin(arah)

    def putar(dx, dy):
        return (gx + dx * math.cos(arah) - dy * math.sin(arah),
                gy + dx * math.sin(arah) + dy * math.cos(arah))

    def kotak(cx, cy, p, l, warna):
        sudut_kotak = [(-p, -l), (p, -l), (p, l), (-p, l), (-p, -l)]
        return garis([putar(cx + i / 2, cy + j / 2) for i, j in sudut_kotak],
                     "#0f172a", 1, isi=warna)

    o = putar(34, 0)  # kait kereta
    p1 = (o[0] + f1x * skala, o[1] + f1y * skala)
    p2 = (o[0] + f2x * skala, o[1] + f2y * skala)
    pr = (o[0] + rx * skala, o[1] + ry * skala)
    kosong = [(None, None)]

    objek = [
        garis([o, p1, pr, p2, o] if jajar else kosong, ABU, 1.5, "dash", isi="rgba(148,163,184,0.12)"),
        garis([(0, 0), (gx, gy)], HIJAU, 2, "dot"),
    ]
    objek += [kotak(x, y, 16, 6, "#1e293b") for x in (-20, 20) for y in (-24, 24)]
    objek += [
        kotak(0, 0, 68, 42, "#475569"),
        kotak(-3, 0, 38, 28, "#d97706"),
        garis([(pr[0], o[1]), pr, (o[0], pr[1])] if komponen else kosong, HIJAU, 1.2, "dot"),
    ]
    busur = [(o[0] + 38 * math.cos(arah * i / 20), o[1] + 38 * math.sin(arah * i / 20))
             for i in range(21)]
    objek.append(garis(busur if sudut and R > 0 else kosong, "#7e22ce"))
    objek += [
        garis([o, p1], BIRU, 3, panah=True),
        garis([o, p2], ORANYE, 3, panah=True),
        garis([o, pr] if R > 0 else kosong, HIJAU, 4, panah=R > 0, teks=f"R = {R:.1f} N"),
    ]
    for p, a, warna, nama in ((p1, a1, BIRU, f"Pekerja 1 ({f1:.0f} N)"),
                              (p2, a2, ORANYE, f"Pekerja 2 ({f2:.0f} N)")):
        objek.append(go.Scatter(
            x=[p[0] + 14 * math.cos(a)], y=[p[1] + 14 * math.sin(a)],
            mode="markers+text", text=[nama], textposition="bottom center",
            textfont=dict(color=warna), hoverinfo="skip", showlegend=False,
            marker=dict(size=20, color=warna, line=dict(width=5, color="#facc15")),
        ))
    return objek


N = 50
semua = [gambar(i / N) for i in range(N + 1)]
judul = [f"Waktu: {durasi * i / N:.2f} s | Perpindahan: {jarak * (i / N) ** 2:.2f} m"
         for i in range(N + 1)]

xs = [v for f in (semua[0], semua[-1]) for t in f for v in t.x if v is not None]
ys = [v for f in (semua[0], semua[-1]) for t in f for v in t.y if v is not None]

opsi = dict(frame=dict(duration=durasi * 1000 / N, redraw=False),
            transition=dict(duration=0), mode="immediate", fromcurrent=False)

fig = go.Figure(
    data=semua[0],
    frames=[go.Frame(data=f, layout=dict(title_text=judul[i]), name=str(i))
            for i, f in enumerate(semua)],
)
fig.update_layout(
    title_text=judul[0], height=620, template="plotly_white", dragmode="pan",
    margin=dict(l=10, r=10, t=50, b=10),
    xaxis=dict(range=[min(xs) - 60, max(xs) + 60], title="+X (Depan)"),
    yaxis=dict(range=[min(ys) - 60, max(ys) + 60], title="+Y (Kiri)",
               scaleanchor="x", scaleratio=1),
    updatemenus=[dict(
        type="buttons", direction="left", x=0, y=1, xanchor="left", yanchor="top",
        buttons=[
            dict(label="▶ Jalankan Gerak", method="animate", args=[None, opsi]),
            dict(label="Reset", method="animate", args=[["0"], opsi]),
        ],
    )],
)

# Sumbu X dan Y melalui titik awal kereta (0, 0)
sumbu = dict(zeroline=False, showline=True, linecolor="#64748b", mirror=True,
             showgrid=True, gridcolor="#e2e8f0", showticklabels=True)
fig.update_xaxes(**sumbu)
fig.update_yaxes(**sumbu)
garis_sumbu = dict(color="#334155", width=2, dash="dash")
fig.add_hline(y=0, line=garis_sumbu, layer="below",
              annotation_text="+X (Depan)", annotation_position="top right")
fig.add_vline(x=0, line=garis_sumbu, layer="below",
              annotation_text="+Y (Kiri)", annotation_position="top right")

kiri, kanan = st.columns([4, 1])
with kiri:
    st.plotly_chart(fig, theme=None, config={"scrollZoom": True})
with kanan:
    st.subheader("Hasil")
    st.write(f"**F1:** ({f1x:.2f}, {f1y:.2f}) N")
    st.write(f"**F2:** ({f2x:.2f}, {f2y:.2f}) N")
    st.write(f"**R:** ({rx:.2f}, {ry:.2f}) N")
    st.metric("Besar |R|", f"{R:.2f} N")
    st.metric("Arah Resultan", f"{math.degrees(arah):.2f}°")
    st.metric("Percepatan", f"{percepatan:.2f} m/s²")
    st.metric(f"Jarak ({durasi:.1f} s)", f"{jarak:.2f} m")
