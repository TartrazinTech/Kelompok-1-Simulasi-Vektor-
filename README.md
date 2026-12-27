# Simulasi Vektor Gaya – Penarikan Kereta Barang

## 1. Deskripsi Project

Project ini merupakan aplikasi simulasi interaktif berbasis Python yang menerapkan konsep vektor gaya dalam kehidupan sehari-hari, yaitu dua pekerja yang menarik sebuah kereta barang menggunakan dua tali dengan arah dan besar gaya yang berbeda.

Aplikasi ini dibuat untuk memvisualisasikan konsep penjumlahan vektor, komponen gaya, resultan gaya, dan penerapan Hukum II Newton melalui simulasi gerak kereta barang secara interaktif.

## 2. Anggota Kelompok

Project ini dikerjakan secara berkelompok dengan anggota sebagai berikut:

| No. | Nama Anggota | NIM |
|---|---|---|
| 1 | Puti Nurul Atillah | 2610931014 |
| 2 | Brylian Adhila Manelsa | 2610932025 |
| 3 | Muhammad Akhtar Abdillah | 2610932033 |
| 4 | Aira Arifatunnisa | 2610933039 |
| 5 | Fitri Aulia Ramadhani | 2610937005 |

## 3. Tujuan Project

- Memahami konsep dasar vektor dan penjumlahan gaya.
- Menghitung komponen gaya pada sumbu X dan Y.
- Menentukan besar dan arah resultan dua gaya.
- Memahami hubungan antara resultan gaya, massa, dan percepatan.
- Memvisualisasikan pengaruh gaya terhadap perpindahan benda.

## 4. Teknologi yang Digunakan

- **Python** – Bahasa pemrograman utama.
- **Tkinter** – Framework untuk membangun antarmuka grafis (GUI).
- **Math** – Modul matematika untuk perhitungan trigonometri dan vektor.

## 5. Fitur Aplikasi

### A. Input Parameter Simulasi

Pengguna dapat mengatur beberapa parameter, yaitu:
- Besar gaya pekerja 1 (F1).
- Sudut tali pekerja 1.
- Besar gaya pekerja 2 (F2).
- Sudut tali pekerja 2.
- Massa kereta barang.
- Durasi simulasi.

### B. Perhitungan Vektor

Aplikasi melakukan perhitungan secara otomatis meliputi:
- Komponen gaya F1 pada sumbu X dan Y.
- Komponen gaya F2 pada sumbu X dan Y.
- Komponen resultan gaya (Rx dan Ry).
- Besar resultan gaya (R).
- Arah resultan gaya.
- Percepatan kereta.
- Jarak perpindahan berdasarkan durasi simulasi.

### C. Visualisasi Interaktif

Aplikasi menyediakan visualisasi yang mencakup:
- Dua pekerja yang menarik kereta barang.
- Representasi arah gaya F1 dan F2.
- Panah resultan gaya.
- Diagram jajar genjang.
- Komponen gaya Fx dan Fy.
- Sudut arah resultan.
- Grid dan sumbu koordinat.
- Jejak perpindahan kereta selama simulasi.

### D. Kontrol Simulasi

- **Hitung Vektor** – Menghitung dan memperbarui hasil berdasarkan input.
- **Jalankan Gerak** – Menjalankan animasi pergerakan kereta.
- **Reset** – Mengembalikan simulasi ke kondisi awal.
- **Zoom In/Out** – Memperbesar atau memperkecil tampilan.
- **Pan** – Menggeser area visualisasi menggunakan mouse.
- **Reset View** – Mengembalikan tampilan kanvas ke posisi awal.

### E. Validasi Input

Aplikasi memeriksa input agar sesuai dengan ketentuan perhitungan. Massa kereta dan durasi simulasi harus bernilai lebih dari nol, sedangkan seluruh kolom input harus berisi angka.

## 6. Konsep dan Rumus yang Digunakan

### A. Komponen Vektor

Komponen gaya pada sumbu X:

Fx = F × cos(θ)

Komponen gaya pada sumbu Y:

Fy = F × sin(θ)

### B. Resultan Gaya

Komponen resultan:

Rx = F1x + F2x

Ry = F1y + F2y

Besar resultan:

R = √(Rx² + Ry²)

Arah resultan:

θ = atan2(Ry, Rx)

### C. Hukum II Newton

Percepatan kereta dihitung menggunakan:

a = R / m

### D. Perpindahan Kereta

Perpindahan dihitung menggunakan persamaan:

s = ½ × a × t²

**Keterangan:**
- F = Besar gaya (N)
- θ = Sudut gaya (derajat)
- R = Resultan gaya (N)
- m = Massa kereta (kg)
- a = Percepatan (m/s²)
- s = Perpindahan (m)
- t = Waktu (sekon)

## 7. Struktur Project

```text
Simulasi-Vektor-Kereta/
│
├── simulasi_vektor_kereta.py
└── README.md
```

## 8. Cara Menjalankan Aplikasi

1. Pastikan Python sudah terinstal pada komputer.
2. Clone repository GitHub:

```text
git clone [URL-REPOSITORY]
```

3. Masuk ke folder project.
4. Jalankan program melalui terminal:

```text
python simulasi_vektor_kereta.py
```

5. Jendela aplikasi akan terbuka dan siap digunakan.

**Catatan:** Aplikasi menggunakan Tkinter yang umumnya sudah tersedia dalam instalasi Python standar. Pastikan dukungan Tkinter tersedia pada sistem yang digunakan.

## 9. Contoh Parameter Awal

Aplikasi menyediakan nilai awal sebagai berikut:

| Parameter | Nilai |
|---|---:|
| Gaya F1 | 60 N |
| Sudut F1 | 25° |
| Gaya F2 | 50 N |
| Sudut F2 | -35° |
| Massa Kereta | 20 kg |
| Durasi | 5 detik |

Nilai tersebut dapat diubah sesuai kebutuhan simulasi.

## 10. Penggunaan Project

Project ini ditujukan sebagai media pembelajaran dan visualisasi penerapan konsep vektor dalam bidang fisika dan Teknik Industri, khususnya untuk memahami pengaruh dua gaya yang bekerja pada suatu benda terhadap arah gerak, percepatan, dan perpindahannya.

---

**Project:** Simulasi Vektor Gaya – Penarikan Kereta Barang  
**Language:** Python  
**Interface:** Tkinter GUI
