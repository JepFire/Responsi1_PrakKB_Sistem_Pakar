# Sistem Pakar Rekomendasi Strategi Ekonomi CS2

Sistem Pakar berbasis aturan (**Rule-Based Expert System**) untuk membantu pemain pemula Counter-Strike 2 mengambil keputusan belanja senjata secara optimal (Buy Management) layaknya pemain profesional.

## Deskripsi Masalah
Manajemen ekonomi adalah kunci kemenangan di CS2. Pemain pemula seringkali mengalami kekalahan beruntun karena selalu menghabiskan uang di setiap ronde (*force buy* yang tidak perlu). Sistem Pakar ini menggunakan metode perhitungan poin (weight-based) untuk menentukan strategi belanja terbaik.

## Basis Pengetahuan (Poin & Bobot)

### 1. Kondisi Keuangan & Ronde
- **Rata-rata Uang Tim >= $3.500**: +50 poin
- **Rata-rata Uang Tim < $2.000**: -40 poin
- **Hasil Ronde Sebelumnya Menang**: +20 poin
- **Hasil Ronde Sebelumnya Kalah**: -10 poin
- **Status Pertandingan (Ronde Terakhir)**: +100 poin
- **Kekalahan Beruntun >= 3 Ronde**: +30 poin

## Keputusan & Rekomendasi Strategi
Berdasarkan total poin yang terkumpul, sistem memberikan rekomendasi sebagai berikut:

### 🟢 Full Buy (Poin >= 60)
- **Keputusan**: Belanja Penuh.
- **Rekomendasi**: AK-47/M4, Kevlar + Helmet, Defuse Kit, & Full Granat.

### 🟡 Force Buy (Poin 10 s/d 59)
- **Keputusan**: Paksa Belanja.
- **Rekomendasi**: SMG (MP9/MAC-10) atau Galil/FAMAS + Kevlar.

### 🔴 Full Eco (Poin < 10)
- **Keputusan**: Simpan Uang.
- **Rekomendasi**: Jangan belanja. Gunakan pistol gratis (Glock/USP).



