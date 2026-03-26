# 🍕 Food Ordering Behavior: Contextual Intelligence Analysis

> **A Vibecoding Project** exploring 50,000 food orders in the India Market.

## 🚀 Overview

Proyek ini bukan sekadar analisis data transaksi biasa. Di sini, kita membedah perilaku 50.000 pesanan menggunakan pendekatan **Context-Driven Strategy**. Kita membuktikan bahwa **Konteks** (Mood, Rasa Lapar, dan Cuaca) jauh lebih berpengaruh terhadap nilai belanja daripada sekadar faktor demografi.

## 📊 Data Source

Dataset yang digunakan dalam analisis ini berasal dari Kaggle:
- **Dataset:** [Food Ordering Behavior (India, 50K Orders)](https://www.kaggle.com/datasets/rhythmghai/food-ordering-behavior-india-50k-orders) oleh Rhythm Ghai.
- **Context:** Dataset ini mensimulasikan perilaku pemesanan makanan dunia nyata yang terinspirasi oleh platform seperti Zomato dan Swiggy di pasar India.

## 🧠 The 3-Pillar Framework

Analisis ini dipandu oleh tiga pilar utama untuk memastikan setiap temuan memiliki nilai bisnis:

- **💰 Revenue Contextualization:** Mencari kondisi yang menghasilkan transaksi bernilai tinggi (*High-Spend Quartile*).
- **⚡ Operational Resilience:** Mengukur bagaimana faktor lingkungan (cuaca) dan kondisi fisik (lapar) memengaruhi efisiensi biaya.
- **⭐ Behavioral Segmentation:** Membangun profil pelanggan berdasarkan perilaku nyata (Mood & Hunger) untuk personalisasi layanan.

## 📈 Key "Aha!" Moments (Findings)

Selama proses *vibecoding*, ditemukan beberapa paradoks menarik:

- **The Hunger Paradox:** User yang sangat lapar (`High Hunger`) secara paradoks butuh waktu **lebih lama** (~7.5 menit) untuk memilih makanan. *Decision Paralysis* itu nyata!
- **The Subsidy Trap:** Segmen budget rendah (Segment 4) ternyata memiliki rasio biaya kirim menembus **18.5%**. Secara bisnis, platform "nombok" di segmen ini, yang disubsidi silang oleh segmen Premium (Segment 1).
- **Weather Resilience:** Menu utama (Biryani & Chinese) sangat tahan banting terhadap cuaca. Namun, kategori **Desserts** anjlok saat hujan—buktinya orang lebih nyari *warm comfort food* pas lagi mendung.

## 🛠️ Tech Stack

- **Language:** Python 3.10
- **Libraries:** Pandas, Seaborn, Matplotlib
- **Environment:** VS Code + Jupyter Notebook

## 💡 Strategic Recommendations

- **Dynamic Pricing:** Terapkan *Rainy Surcharge* karena data membuktikan loyalitas menu tetap tinggi saat hujan.
- **Minimum Order Value:** Set batas order minimal di angka **$350** untuk menyehatkan margin pada segmen yang selama ini disubsidi.
- **Contextual Recommendation:** Gunakan sinyal Mood & Weather untuk personalisasi menu di halaman utama aplikasi.

---

*Created with ☕ and high-vibe coding sessions.*
