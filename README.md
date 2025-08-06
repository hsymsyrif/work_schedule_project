# 📅 Penjadwalan Kerja Pegawai – Perbandingan Merge Sort dan Dynamic Programming

Proyek ini merupakan simulasi dan analisis algoritma **Merge Sort** dan **Dynamic Programming** untuk menyelesaikan permasalahan **penjadwalan kerja pegawai berbasis profit**.

## 📖 Deskripsi Proyek

Proyek ini membandingkan dua pendekatan algoritma untuk menyelesaikan masalah penjadwalan kerja pegawai, yaitu:

1. **Merge Sort** – digunakan untuk mengurutkan data pekerjaan berdasarkan waktu selesai (end time).
2. **Dynamic Programming (DP)** – digunakan untuk menentukan kombinasi penjadwalan optimal yang memberikan **total profit maksimum** tanpa ada konflik waktu antar pekerjaan.

---

## 🧠 Studi Kasus

Setiap pekerjaan memiliki:

- Nama pekerjaan
- Waktu mulai (`start`)
- Waktu selesai (`end`)
- Profit yang diperoleh jika pekerjaan diambil

**Tujuan**: Menjadwalkan pekerjaan dengan **total profit tertinggi**, tanpa adanya pekerjaan yang saling tumpang tindih.

---

## 🧱 Struktur Folder

job_scheduling/
├── main.py
├── data/
│ └── jobs_data.py
├── models/
│ └── job.py # Class Job
├── algorithms/
│ ├── merge_sort.py # Merge Sort by end time
│ └── dynamic_programming.py # Weighted Job Scheduling with DP
└── utils/
└── printer.py

---

## 🧮 Algoritma yang Digunakan

### 🔹 Merge Sort

Digunakan untuk mengurutkan pekerjaan berdasarkan `end time` secara efisien dengan kompleksitas waktu **O(n log n)**. Hasil urutan digunakan sebagai dasar pemrosesan dalam DP.

### 🔹 Dynamic Programming (Weighted Job Scheduling)

Menentukan **kombinasi optimal** pekerjaan (tidak overlap) dengan total profit **maksimal**. Untuk setiap pekerjaan, solusi mencakup:

- Profit dari pekerjaan saat ini + profit dari pekerjaan sebelumnya yang tidak bentrok
- Atau, profit dari solusi sebelumnya tanpa pekerjaan ini

---

---

## 🧠 Penjelasan Algoritma

### 🔹 1. Merge Sort

**Tujuan**: Mengurutkan pekerjaan berdasarkan waktu selesai (`end_time`) untuk memudahkan proses pemilihan kombinasi kerja optimal.

#### Cara Kerja:

- Divide → membagi daftar menjadi dua bagian.
- Conquer → mengurutkan masing-masing bagian.
- Combine → menggabungkan dua bagian terurut.

---

### 🔹 2. Weighted Job Scheduling (Dynamic Programming)

**Tujuan**: Menentukan kombinasi pekerjaan dengan **total profit maksimum** tanpa tumpang tindih waktu.

#### Langkah-Langkah:

1. **Cari pekerjaan yang tidak bentrok** dengan pekerjaan saat ini (menggunakan binary search).
2. **Gunakan DP** untuk menyimpan solusi optimal dari pekerjaan sebelumnya.
3. Setiap pekerjaan memiliki dua opsi:
   - Diambil: tambahkan profit + hasil optimal dari pekerjaan sebelumnya yang tidak konflik.
   - Tidak diambil: lanjutkan hasil optimal sebelumnya.

---

## 📊 Contoh Output Program

```bash
==============================
 Jadwal Kerja Pegawai Optimal
==============================
1. Nama   : Diana
   Mulai  : 1
   Selesai: 4
   Profit : 50
------------------------------
2. Nama   : Charlie
   Mulai  : 5
   Selesai: 7
   Profit : 70
------------------------------
3. Nama   : Edward
   Mulai  : 8
   Selesai: 11
   Profit : 60
------------------------------
💰 Total Profit Maksimum: 180
```
