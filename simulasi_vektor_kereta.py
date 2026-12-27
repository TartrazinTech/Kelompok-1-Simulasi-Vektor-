import math
import tkinter as tk

# --- PENGATURAN WARNA (LATAR PUTIH BERSIH) ---
BG_UTAMA = "#f1f5f9"
BG_PANEL = "#ffffff"
BG_INPUT = "#f8fafc"
BG_KANVAS = "#ffffff"
WARNA_GRID = "#e2e8f0"
WARNA_SUMBU = "#64748b"
WARNA_TEKS = "#0f172a"
WARNA_REDUP = "#475569"

WARNA_F1 = "#0284c7"        # Biru untuk Gaya 1 (Pekerja 1)
WARNA_F2 = "#ea580c"        # Oranye untuk Gaya 2 (Pekerja 2)
WARNA_R = "#16a34a"         # Hijau untuk Resultan R
WARNA_JAJAR = "#94a3b8"     # Abu-abu garis jajar genjang


class SimulasiVektorKeretaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulasi Vektor Gaya - Penarikan Kereta Barang")
        self.root.geometry("1220x700")
        self.root.configure(bg=BG_UTAMA)

        self.sedang_jalan = False
        self.waktu_sekarang = 0.0
        self.animasi_id = None

        # Variabel Zoom & Geser Kamera (Pan)
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last_x = None
        self._drag_last_y = None

        self.buat_tampilan()
        self.ikat_kontrol_kanvas()
        self.hitung_dan_gambar()

    def buat_tampilan(self):
        # Panel Kiri (Input & Hasil)
        panel_kiri = tk.Frame(
            self.root, bg=BG_PANEL, width=355,
            padx=18, pady=15, highlightthickness=1, highlightbackground="#cbd5e1"
        )
        panel_kiri.pack(side="left", fill="y", padx=(12, 6), pady=12)
        panel_kiri.pack_propagate(False)

        tk.Label(
            panel_kiri, text="Simulasi Vektor Gaya", font=("Segoe UI", 15, "bold"),
            bg=BG_PANEL, fg=WARNA_TEKS
        ).pack(anchor="w")
        tk.Label(
            panel_kiri, text="Penerapan: 2 Pekerja Menarik Kereta Barang",
            font=("Segoe UI", 9), bg=BG_PANEL, fg=WARNA_REDUP
        ).pack(anchor="w", pady=(0, 12))

        # --- INPUT PEKERJA 1 / GAYA 1 (F1) ---
        self.buat_label_seksi(panel_kiri, "Tali 1 - Pekerja 1 (F1)", WARNA_F1)
        frame_f1 = tk.Frame(panel_kiri, bg=BG_PANEL)
        frame_f1.pack(fill="x", pady=(2, 8))
        self.entry_f1 = self.buat_kolom_input(frame_f1, "Gaya F1 (N)", "60", 0)
        self.entry_sudut1 = self.buat_kolom_input(frame_f1, "Sudut Tali 1 (°)", "25", 1)

        # --- INPUT PEKERJA 2 / GAYA 2 (F2) ---
        self.buat_label_seksi(panel_kiri, "Tali 2 - Pekerja 2 (F2)", WARNA_F2)
        frame_f2 = tk.Frame(panel_kiri, bg=BG_PANEL)
        frame_f2.pack(fill="x", pady=(2, 8))
        self.entry_f2 = self.buat_kolom_input(frame_f2, "Gaya F2 (N)", "50", 0)
        self.entry_sudut2 = self.buat_kolom_input(frame_f2, "Sudut Tali 2 (°)", "-35", 1)

        # --- INPUT MASSA KERETA & DURASI ---
        self.buat_label_seksi(panel_kiri, "Data Kereta Barang & Waktu", WARNA_R)
        frame_benda = tk.Frame(panel_kiri, bg=BG_PANEL)
        frame_benda.pack(fill="x", pady=(2, 10))
        self.entry_massa = self.buat_kolom_input(frame_benda, "Massa Kereta (kg)", "20", 0)
        self.entry_durasi = self.buat_kolom_input(frame_benda, "Durasi (detik)", "5", 1)

        # --- OPSI TAMPILAN VISUAL ---
        tk.Label(
            panel_kiri, text="Tampilkan di Kanvas", font=("Segoe UI", 10, "bold"),
            bg=BG_PANEL, fg=WARNA_TEKS
        ).pack(anchor="w", pady=(4, 4))

        self.var_jajar = tk.BooleanVar(value=True)
        self.var_komponen = tk.BooleanVar(value=False)
        self.var_sudut = tk.BooleanVar(value=True)

        opsi_frame = tk.Frame(panel_kiri, bg=BG_PANEL)
        opsi_frame.pack(fill="x", pady=(0, 10))

        tk.Checkbutton(
            opsi_frame, text="Jajar genjang", variable=self.var_jajar,
            command=self.hitung_dan_gambar, bg=BG_PANEL, fg=WARNA_TEKS,
            selectcolor=BG_INPUT, activebackground=BG_PANEL, activeforeground=WARNA_TEKS
        ).grid(row=0, column=0, sticky="w")

        tk.Checkbutton(
            opsi_frame, text="Komponen Fx, Fy", variable=self.var_komponen,
            command=self.hitung_dan_gambar, bg=BG_PANEL, fg=WARNA_TEKS,
            selectcolor=BG_INPUT, activebackground=BG_PANEL, activeforeground=WARNA_TEKS
        ).grid(row=0, column=1, sticky="w", padx=(12, 0))

        tk.Checkbutton(
            opsi_frame, text="Sudut Resultan", variable=self.var_sudut,
            command=self.hitung_dan_gambar, bg=BG_PANEL, fg=WARNA_TEKS,
            selectcolor=BG_INPUT, activebackground=BG_PANEL, activeforeground=WARNA_TEKS
        ).grid(row=1, column=0, sticky="w")

        # --- TOMBOL AKSI ---
        tombol_frame = tk.Frame(panel_kiri, bg=BG_PANEL)
        tombol_frame.pack(fill="x", pady=(2, 10))

        tk.Button(
            tombol_frame, text="Hitung Vektor", command=self.hitung_dan_gambar,
            bg="#2563eb", fg="white", font=("Segoe UI", 9, "bold"),
            relief="flat", padx=10, pady=6, cursor="hand2"
        ).pack(side="left", expand=True, fill="x", padx=(0, 4))

        tk.Button(
            tombol_frame, text="Jalankan Gerak", command=self.mulai_simulasi,
            bg="#16a34a", fg="white", font=("Segoe UI", 9, "bold"),
            relief="flat", padx=10, pady=6, cursor="hand2"
        ).pack(side="left", expand=True, fill="x", padx=4)

        tk.Button(
            tombol_frame, text="Reset", command=self.reset_simulasi,
            bg="#64748b", fg="white", font=("Segoe UI", 9),
            relief="flat", padx=10, pady=6, cursor="hand2"
        ).pack(side="left", padx=(4, 0))

        # --- KOTAK HASIL PERHITUNGAN ---
        hasil_box = tk.Frame(
            panel_kiri, bg=BG_INPUT, padx=12, pady=10,
            highlightthickness=1, highlightbackground="#e2e8f0"
        )
        hasil_box.pack(fill="both", expand=True)

        self.label_hasil = tk.Label(
            hasil_box, text="", font=("Consolas", 9), bg=BG_INPUT,
            fg=WARNA_TEKS, justify="left", anchor="nw"
        )
        self.label_hasil.pack(fill="both", expand=True)

        # Panel Kanan (Kanvas Simulasi + Kontrol Zoom & Geser)
        panel_kanan = tk.Frame(
            self.root, bg=BG_PANEL,
            highlightthickness=1, highlightbackground="#cbd5e1"
        )
        panel_kanan.pack(side="right", fill="both", expand=True, padx=(6, 12), pady=12)

        toolbar_kanvas = tk.Frame(panel_kanan, bg="#f8fafc", padx=10, pady=6)
        toolbar_kanvas.pack(fill="x")

        tk.Label(
            toolbar_kanvas,
            text="Tips: Scroll mouse untuk Zoom | Seret mouse untuk Geser tampilan",
            font=("Segoe UI", 8), bg="#f8fafc", fg=WARNA_REDUP
        ).pack(side="left")

        tk.Button(
            toolbar_kanvas, text="Reset View", command=self.reset_kamera,
            bg="#e2e8f0", fg=WARNA_TEKS, font=("Segoe UI", 8, "bold"),
            relief="flat", padx=8, pady=2, cursor="hand2"
        ).pack(side="right", padx=(4, 0))

        self.label_zoom = tk.Label(
            toolbar_kanvas, text="100%", font=("Segoe UI", 8, "bold"),
            bg="#f8fafc", fg=WARNA_TEKS, width=6
        )
        self.label_zoom.pack(side="right")

        tk.Button(
            toolbar_kanvas, text="+", command=lambda: self.ubah_zoom(1.15),
            bg="#e2e8f0", fg=WARNA_TEKS, font=("Segoe UI", 9, "bold"),
            relief="flat", width=3, pady=1, cursor="hand2"
        ).pack(side="right", padx=2)

        tk.Button(
            toolbar_kanvas, text="-", command=lambda: self.ubah_zoom(1 / 1.15),
            bg="#e2e8f0", fg=WARNA_TEKS, font=("Segoe UI", 9, "bold"),
            relief="flat", width=3, pady=1, cursor="hand2"
        ).pack(side="right", padx=2)

        self.kanvas = tk.Canvas(panel_kanan, bg=BG_KANVAS, highlightthickness=0)
        self.kanvas.pack(fill="both", expand=True)
        self.kanvas.bind("<Configure>", lambda event: self.hitung_dan_gambar(self._geser_x_terakhir, self._geser_y_terakhir))

        self._geser_x_terakhir = 0.0
        self._geser_y_terakhir = 0.0

    def ikat_kontrol_kanvas(self):
        # Zoom dengan scroll wheel di Windows / Linux / macOS
        self.kanvas.bind("<MouseWheel>", self._on_mouse_wheel)
        self.kanvas.bind("<Button-4>", lambda e: self.ubah_zoom(1.15))
        self.kanvas.bind("<Button-5>", lambda e: self.ubah_zoom(1 / 1.15))

        # Geser (pan) dengan klik & seret mouse
        self.kanvas.bind("<ButtonPress-1>", self._on_drag_start)
        self.kanvas.bind("<B1-Motion>", self._on_drag_move)
        self.kanvas.bind("<ButtonRelease-1>", self._on_drag_end)

    def _on_mouse_wheel(self, event):
        if event.delta > 0:
            self.ubah_zoom(1.15, event.x, event.y)
        elif event.delta < 0:
            self.ubah_zoom(1 / 1.15, event.x, event.y)

    def ubah_zoom(self, faktor, titik_x=None, titik_y=None):
        zoom_baru = max(0.35, min(3.5, self.zoom * faktor))
        rasio = zoom_baru / self.zoom

        if titik_x is not None and titik_y is not None:
            lebar = max(self.kanvas.winfo_width(), 1)
            tinggi = max(self.kanvas.winfo_height(), 1)
            cx_awal = lebar * 0.28 + self.pan_x
            cy_awal = tinggi * 0.55 + self.pan_y

            self.pan_x = (titik_x - cx_awal) * (1 - rasio) + self.pan_x
            self.pan_y = (titik_y - cy_awal) * (1 - rasio) + self.pan_y
        else:
            self.pan_x *= rasio
            self.pan_y *= rasio

        self.zoom = zoom_baru
        self.label_zoom.config(text=f"{int(round(self.zoom * 100))}%")
        self.hitung_dan_gambar(self._geser_x_terakhir, self._geser_y_terakhir)

    def _on_drag_start(self, event):
        self._drag_last_x = event.x
        self._drag_last_y = event.y
        self.kanvas.config(cursor="fleur")

    def _on_drag_move(self, event):
        if self._drag_last_x is None or self._drag_last_y is None:
            return
        dx = event.x - self._drag_last_x
        dy = event.y - self._drag_last_y
        self.pan_x += dx
        self.pan_y += dy
        self._drag_last_x = event.x
        self._drag_last_y = event.y
        self.hitung_dan_gambar(self._geser_x_terakhir, self._geser_y_terakhir)

    def _on_drag_end(self, event):
        self._drag_last_x = None
        self._drag_last_y = None
        self.kanvas.config(cursor="")

    def reset_kamera(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.label_zoom.config(text="100%")
        self.hitung_dan_gambar(self._geser_x_terakhir, self._geser_y_terakhir)

    def buat_label_seksi(self, parent, teks, warna_garis):
        baris = tk.Frame(parent, bg=BG_PANEL)
        baris.pack(fill="x", pady=(2, 0))
        tk.Frame(baris, bg=warna_garis, width=4, height=16).pack(side="left", padx=(0, 6))
        tk.Label(baris, text=teks, font=("Segoe UI", 10, "bold"), bg=BG_PANEL, fg=WARNA_TEKS).pack(side="left")

    def buat_kolom_input(self, parent, judul, nilai_awal, kolom):
        wadah = tk.Frame(parent, bg=BG_PANEL)
        wadah.grid(row=0, column=kolom, sticky="ew", padx=(0 if kolom == 0 else 6, 0))
        parent.columnconfigure(kolom, weight=1)

        tk.Label(wadah, text=judul, font=("Segoe UI", 8), bg=BG_PANEL, fg=WARNA_REDUP).pack(anchor="w")
        entry = tk.Entry(
            wadah, bg=BG_INPUT, fg=WARNA_TEKS, insertbackground=WARNA_TEKS,
            font=("Segoe UI", 10), relief="solid", bd=1
        )
        entry.insert(0, nilai_awal)
        entry.pack(fill="x", ipady=4, pady=(2, 0))
        return entry

    def ke_layar(self, dx_dunia, dy_dunia):
        """Mengubah offset dunia (satuan piksel dasar, +Y ke atas) ke koordinat kanvas ter-zoom & ter-geser."""
        lebar = max(self.kanvas.winfo_width(), 750)
        tinggi = max(self.kanvas.winfo_height(), 600)
        origin_x = lebar * 0.28 + self.pan_x
        origin_y = tinggi * 0.55 + self.pan_y

        sx = origin_x + dx_dunia * self.zoom
        sy = origin_y - dy_dunia * self.zoom
        return sx, sy

    def ambil_data_input(self):
        try:
            f1 = float(self.entry_f1.get())
            s1 = float(self.entry_sudut1.get())
            f2 = float(self.entry_f2.get())
            s2 = float(self.entry_sudut2.get())
            massa = float(self.entry_massa.get())
            durasi = float(self.entry_durasi.get())
            if massa <= 0 or durasi <= 0:
                raise ValueError
            return f1, s1, f2, s2, massa, durasi
        except ValueError:
            self.label_hasil.config(
                text="Input tidak valid!\nPastikan semua kolom diisi angka\ndan massa/durasi > 0."
            )
            return None

    def gambar_lantai_dan_grid(self):
        self.kanvas.delete("all")
        lebar = max(self.kanvas.winfo_width(), 750)
        tinggi = max(self.kanvas.winfo_height(), 600)

        jarak_grid = max(16.0, 40.0 * self.zoom)
        origin_x = lebar * 0.28 + self.pan_x
        origin_y = tinggi * 0.55 + self.pan_y

        # Garis petak lantai yang ikut ter-zoom dan ter-geser
        start_x = origin_x % jarak_grid
        x = start_x
        while x < lebar:
            self.kanvas.create_line(x, 0, x, tinggi, fill=WARNA_GRID)
            x += jarak_grid

        start_y = origin_y % jarak_grid
        y = start_y
        while y < tinggi:
            self.kanvas.create_line(0, y, lebar, y, fill=WARNA_GRID)
            y += jarak_grid

        # Sumbu koordinat acuan di titik awal kereta
        ax_left_x, ax_left_y = self.ke_layar(-500, 0)
        ax_right_x, ax_right_y = self.ke_layar(1200, 0)
        self.kanvas.create_line(ax_left_x, ax_left_y, ax_right_x, ax_right_y, fill=WARNA_SUMBU, width=1.5, dash=(4, 4))

        ay_bot_x, ay_bot_y = self.ke_layar(0, -600)
        ay_top_x, ay_top_y = self.ke_layar(0, 600)
        self.kanvas.create_line(ay_bot_x, ay_bot_y, ay_top_x, ay_top_y, fill=WARNA_SUMBU, width=1.5, dash=(4, 4))

        lx, ly = self.ke_layar(460, 14)
        self.kanvas.create_text(lx, ly, text="+X (Depan)", fill=WARNA_REDUP, font=("Segoe UI", 8, "bold"))

        ty_x, ty_y = self.ke_layar(28, 260)
        self.kanvas.create_text(ty_x, ty_y, text="+Y (Kiri)", fill=WARNA_REDUP, font=("Segoe UI", 8, "bold"))

    def gambar_kereta_barang(self, wx_pusat, wy_pusat, sudut_gerak_rad):
        """Menggambar wujud kereta barang tampak atas dengan 4 roda dan muatan kotak kayu."""
        panjang = 68.0
        lebar = 42.0
        cos_a = math.cos(sudut_gerak_rad)
        sin_a = math.sin(sudut_gerak_rad)

        def ke_kanvas_dunia(dx, dy):
            wx = wx_pusat + dx * cos_a - dy * sin_a
            wy = wy_pusat + dx * sin_a + dy * cos_a
            return self.ke_layar(wx, wy)

        # 1. Gambar 4 roda kereta
        posisi_roda = [(-20, -24), (20, -24), (-20, 24), (20, 24)]
        for rdx, rdy in posisi_roda:
            sudut_roda = [
                ke_kanvas_dunia(rdx - 8, rdy - 3),
                ke_kanvas_dunia(rdx + 8, rdy - 3),
                ke_kanvas_dunia(rdx + 8, rdy + 3),
                ke_kanvas_dunia(rdx - 8, rdy + 3),
            ]
            self.kanvas.create_polygon(sudut_roda, fill="#1e293b", outline="#0f172a", width=1.2)

        # 2. Badan utama kereta barang
        bodi = [
            ke_kanvas_dunia(-panjang / 2, -lebar / 2),
            ke_kanvas_dunia(panjang / 2, -lebar / 2),
            ke_kanvas_dunia(panjang / 2, lebar / 2),
            ke_kanvas_dunia(-panjang / 2, lebar / 2),
        ]
        self.kanvas.create_polygon(bodi, fill="#475569", outline="#0f172a", width=2)

        # 3. Muatan kotak barang kayu
        muatan = [
            ke_kanvas_dunia(-22, -14),
            ke_kanvas_dunia(16, -14),
            ke_kanvas_dunia(16, 14),
            ke_kanvas_dunia(-22, 14),
        ]
        self.kanvas.create_polygon(muatan, fill="#d97706", outline="#78350f", width=1.5)

        p1, p2, p3, p4 = muatan
        self.kanvas.create_line(p1[0], p1[1], p3[0], p3[1], fill="#78350f", width=1.2)
        self.kanvas.create_line(p2[0], p2[1], p4[0], p4[1], fill="#78350f", width=1.2)

        # 4. Kait besi di bagian depan kereta
        w_kait_x = wx_pusat + (panjang / 2) * cos_a
        w_kait_y = wy_pusat + (panjang / 2) * sin_a
        kx, ky = self.ke_layar(w_kait_x, w_kait_y)
        r_kait = max(2.5, 4.0 * self.zoom)
        self.kanvas.create_oval(kx - r_kait, ky - r_kait, kx + r_kait, ky + r_kait, fill="#ffffff", outline="#0f172a", width=1.5)
        return w_kait_x, w_kait_y

    def gambar_pekerja(self, wx_tangan, wy_tangan, sudut_tali_rad, warna_baju, label_nama, fase_jalan):
        """Menggambar sosok pekerja (tampak atas) yang memegang ujung tali."""
        jarak_badan = 14.0
        wx_badan = wx_tangan + jarak_badan * math.cos(sudut_tali_rad)
        wy_badan = wy_tangan + jarak_badan * math.sin(sudut_tali_rad)

        ayun = math.sin(fase_jalan) * 5.0 if self.sedang_jalan else 0.0
        perp_x = -math.sin(sudut_tali_rad)
        perp_y = math.cos(sudut_tali_rad)

        wk1_x = wx_badan + perp_x * 6.0 + math.cos(sudut_tali_rad) * ayun
        wk1_y = wy_badan + perp_y * 6.0 + math.sin(sudut_tali_rad) * ayun
        wk2_x = wx_badan - perp_x * 6.0 - math.cos(sudut_tali_rad) * ayun
        wk2_y = wy_badan - perp_y * 6.0 - math.sin(sudut_tali_rad) * ayun

        k1x, k1y = self.ke_layar(wk1_x, wk1_y)
        k2x, k2y = self.ke_layar(wk2_x, wk2_y)
        bx, by = self.ke_layar(wx_badan, wy_badan)
        tx, ty = self.ke_layar(wx_tangan, wy_tangan)

        rk = max(2.5, 4.0 * self.zoom)
        rb = max(6.0, 10.0 * self.zoom)
        rh = max(3.0, 5.0 * self.zoom)

        self.kanvas.create_oval(k1x - rk, k1y - rk, k1x + rk, k1y + rk, fill="#334155", outline="")
        self.kanvas.create_oval(k2x - rk, k2y - rk, k2x + rk, k2y + rk, fill="#334155", outline="")
        self.kanvas.create_line(bx, by, tx, ty, fill=warna_baju, width=max(2.0, 4.0 * self.zoom), capstyle=tk.ROUND)
        self.kanvas.create_oval(bx - rb, by - rb, bx + rb, by + rb, fill=warna_baju, outline="#0f172a", width=1.2)
        self.kanvas.create_oval(bx - rh, by - rh, bx + rh, by + rh, fill="#facc15", outline="#713f12")

        self.kanvas.create_text(
            bx + 16 * max(0.7, self.zoom),
            by - 14 * max(0.7, self.zoom),
            text=label_nama,
            fill=warna_baju,
            font=("Segoe UI", 8, "bold")
        )

    def hitung_dan_gambar(self, geser_x=0.0, geser_y=0.0):
        self._geser_x_terakhir = geser_x
        self._geser_y_terakhir = geser_y

        data = self.ambil_data_input()
        if not data:
            return

        f1, s1_deg, f2, s2_deg, massa, durasi = data
        s1 = math.radians(s1_deg)
        s2 = math.radians(s2_deg)

        f1x, f1y = f1 * math.cos(s1), f1 * math.sin(s1)
        f2x, f2y = f2 * math.cos(s2), f2 * math.sin(s2)
        rx, ry = f1x + f2x, f1y + f2y

        besar_r = math.sqrt(rx**2 + ry**2)
        arah_r_rad = math.atan2(ry, rx) if besar_r > 0 else 0.0
        arah_r_deg = math.degrees(arah_r_rad)
        percepatan = besar_r / massa
        jarak_akhir = 0.5 * percepatan * (durasi**2)

        teks_hasil = (
            f"F1 (Pekerja 1): ({f1x:.2f}, {f1y:.2f}) N\n"
            f"F2 (Pekerja 2): ({f2x:.2f}, {f2y:.2f}) N\n"
            f"Resultan R    : ({rx:.2f}, {ry:.2f}) N\n"
            f"Besar |R|     : {besar_r:.2f} N\n"
            f"Arah Resultan : {arah_r_deg:.2f}°\n"
            f"Percepatan a  : {percepatan:.2f} m/s²\n"
            f"Jarak ({durasi:.1f}s)  : {jarak_akhir:.2f} m"
        )
        self.label_hasil.config(text=teks_hasil)

        self.gambar_lantai_dan_grid()

        # Jejak lintasan kereta dari titik awal (0, 0)
        if geser_x != 0.0 or geser_y != 0.0:
            x_awal, y_awal = self.ke_layar(0, 0)
            x_kini, y_kini = self.ke_layar(geser_x, geser_y)
            self.kanvas.create_line(x_awal, y_awal, x_kini, y_kini, fill=WARNA_R, width=2, dash=(6, 4))

        # Gambar kereta barang dan dapatkan koordinat kait di satuan dunia
        fase_langkah = self.waktu_sekarang * 12.0
        wx0, wy0 = self.gambar_kereta_barang(geser_x, geser_y, arah_r_rad)
        x0, y0 = self.ke_layar(wx0, wy0)

        gaya_maks = max(abs(f1), abs(f2), besar_r, 10.0)
        skala = 150.0 / gaya_maks

        wx1, wy1 = wx0 + f1x * skala, wy0 + f1y * skala
        wx2, wy2 = wx0 + f2x * skala, wy0 + f2y * skala
        wxr, wyr = wx0 + rx * skala, wy0 + ry * skala

        x1, y1 = self.ke_layar(wx1, wy1)
        x2, y2 = self.ke_layar(wx2, wy2)
        xr, yr = self.ke_layar(wxr, wyr)

        # 1. Garis bantu Jajar Genjang
        if self.var_jajar.get():
            self.kanvas.create_polygon(x0, y0, x1, y1, xr, yr, x2, y2, fill="#f1f5f9", outline="")
            self.kanvas.create_line(x1, y1, xr, yr, fill=WARNA_JAJAR, dash=(5, 4), width=1.5)
            self.kanvas.create_line(x2, y2, xr, yr, fill=WARNA_JAJAR, dash=(5, 4), width=1.5)

        # 2. Komponen Fx dan Fy dari Resultan
        if self.var_komponen.get():
            self.kanvas.create_line(xr, yr, xr, y0, fill=WARNA_R, dash=(3, 3), width=1.2)
            self.kanvas.create_line(xr, yr, x0, yr, fill=WARNA_R, dash=(3, 3), width=1.2)

        # 3. Busur Sudut Resultan
        if self.var_sudut.get() and besar_r > 0:
            r_busur = max(16.0, 38.0 * self.zoom)
            self.kanvas.create_arc(
                x0 - r_busur, y0 - r_busur, x0 + r_busur, y0 + r_busur,
                start=0, extent=arah_r_deg, style="arc", outline="#7e22ce", width=2
            )
            sudut_tengah = math.radians(arah_r_deg / 2.0)
            tx = x0 + (r_busur + 18.0 * max(0.7, self.zoom)) * math.cos(sudut_tengah)
            ty = y0 - (r_busur + 18.0 * max(0.7, self.zoom)) * math.sin(sudut_tengah)
            self.kanvas.create_text(tx, ty, text=f"{arah_r_deg:.1f}°", fill="#7e22ce", font=("Segoe UI", 8, "bold"))

        # 4. Tali Tambang 1 & 2 + Panah Gaya F1, F2
        lebar_tali = max(2.0, 4.0 * self.zoom)
        self.kanvas.create_line(x0, y0, x1, y1, fill="#ca8a04", width=lebar_tali)
        self.kanvas.create_line(x0, y0, x1, y1, fill=WARNA_F1, width=2, arrow=tk.LAST, arrowshape=(11, 14, 5))

        self.kanvas.create_line(x0, y0, x2, y2, fill="#ca8a04", width=lebar_tali)
        self.kanvas.create_line(x0, y0, x2, y2, fill=WARNA_F2, width=2, arrow=tk.LAST, arrowshape=(11, 14, 5))

        # 5. Dua Sosok Pekerja
        self.gambar_pekerja(wx1, wy1, s1, WARNA_F1, f"Pekerja 1 (F1={f1:.0f}N)", fase_langkah)
        self.gambar_pekerja(wx2, wy2, s2, WARNA_F2, f"Pekerja 2 (F2={f2:.0f}N)", fase_langkah + 1.5)

        # 6. Panah Arah Resultan R
        if besar_r > 0:
            self.kanvas.create_line(
                x0, y0, xr, yr, fill=WARNA_R, width=3,
                arrow=tk.LAST, arrowshape=(14, 17, 6)
            )
            self.kanvas.create_text(
                xr + 14, yr - 10, text=f"Arah Gerak R ({besar_r:.1f} N)",
                fill=WARNA_R, font=("Segoe UI", 9, "bold"), anchor="w"
            )

        # 7. Info waktu & perpindahan di pojok kiri atas kanvas
        lebar = max(self.kanvas.winfo_width(), 750)
        tinggi = max(self.kanvas.winfo_height(), 600)
        jarak_saat_ini = 0.5 * percepatan * (self.waktu_sekarang**2)

        self.kanvas.create_rectangle(8, 8, min(lebar - 8, 560), 36, fill="#ffffff", outline="#e2e8f0")
        self.kanvas.create_text(
            16, 22, anchor="w", fill=WARNA_TEKS, font=("Segoe UI", 9, "bold"),
            text=f"Waktu: {self.waktu_sekarang:.2f} s   |   Perpindahan Kereta: {jarak_saat_ini:.2f} m   |   Percepatan: {percepatan:.2f} m/s²"
        )

        # 8. Keterangan simbol di bagian bawah kanvas
        self.kanvas.create_text(
            lebar // 2, tinggi - 16, fill=WARNA_REDUP, font=("Segoe UI", 8),
            text="Kereta Barang & Muatan     ━━ Tali Tarik (F1 & F2)     ━━ Arah Resultan (R)     ┄┄ Jejak Gerak Kereta"
        )

    def mulai_simulasi(self):
        if self.animasi_id:
            self.root.after_cancel(self.animasi_id)
        self.waktu_sekarang = 0.0
        self.sedang_jalan = True
        self.langkah_animasi()

    def langkah_animasi(self):
        data = self.ambil_data_input()
        if not data or not self.sedang_jalan:
            return

        f1, s1_deg, f2, s2_deg, massa, durasi = data
        s1, s2 = math.radians(s1_deg), math.radians(s2_deg)
        rx = f1 * math.cos(s1) + f2 * math.cos(s2)
        ry = f1 * math.sin(s1) + f2 * math.sin(s2)
        besar_r = math.sqrt(rx**2 + ry**2)

        rasio = min(self.waktu_sekarang / durasi, 1.0)
        faktor_gerak = rasio**2

        if besar_r > 0:
            jarak_dunia_maks = 260.0
            geser_x = (rx / besar_r) * jarak_dunia_maks * faktor_gerak
            geser_y = (ry / besar_r) * jarak_dunia_maks * faktor_gerak
        else:
            geser_x, geser_y = 0.0, 0.0

        self.hitung_dan_gambar(geser_x, geser_y)

        if self.waktu_sekarang < durasi:
            self.waktu_sekarang = min(self.waktu_sekarang + 0.05, durasi)
            self.animasi_id = self.root.after(40, self.langkah_animasi)
        else:
            self.sedang_jalan = False

    def reset_simulasi(self):
        if self.animasi_id:
            self.root.after_cancel(self.animasi_id)
        self.sedang_jalan = False
        self.waktu_sekarang = 0.0
        self.hitung_dan_gambar(0.0, 0.0)


if __name__ == "__main__":
    root = tk.Tk()
    app = SimulasiVektorKeretaApp(root)
    root.mainloop()