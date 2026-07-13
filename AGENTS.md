# AGENTS.md

## Project Identity

SentiRenz adalah aplikasi desktop Windows berbasis Python/Tkinter untuk analisis sentimen ulasan pelanggan Renz BeautyCare.

Aplikasi mengklasifikasikan ulasan pelanggan ke tiga label resmi:

- `positif`
- `negatif`
- `netral`

Runtime utama:

```bash
python main.py
```

Target distribusi akhir:

```text
SentiRenz.exe
```

SentiRenz adalah aplikasi desktop offline. Project ini bukan web app, bukan API service, bukan aplikasi mobile, tidak memakai database, login system, cloud service, scraping, atau deep learning.

---

## Current Architecture

Struktur source aktual:

```text
main.py                  Entry point aplikasi
config/                  Konstanta, settings, session, dan string UI
core/                    StateManager dan placeholder controller/navigation
data/                    Demo dataset bawaan
ml/                      TF-IDF, trainer, evaluator, predictor
preprocessing/           Cleaning, tokenization, stopword, stemming, pipeline
ui/                      Main window, pages, components, styles
utils/                   CSV loader, validation, helper, search text helper
visualization/           Chart evaluasi, preprocessing chart, confusion matrix, wordcloud
assets/                  Theme/aset placeholder
```

Layer aktual:

```text
UI Layer
- ui/main_window.py
- ui/pages/*
- ui/components/*
- ui/styles/*

State Layer
- core/state_manager.py

Business Logic Layer
- preprocessing/*
- ml/*
- visualization/*

Data/Utility Layer
- data/*
- utils/*
- config/*
```

Catatan arsitektur aktual:

1. `main.py` hanya menjalankan `MainWindow`.
2. Navigasi halaman dilakukan di `ui/main_window.py` dan `ui/components/sidebar.py`.
3. Shared state lintas halaman memakai singleton `core/state_manager.py`.
4. Preprocessing utama berada di `preprocessing/preprocessing_pipeline.py`.
5. TF-IDF berada di `ml/tfidf_engine.py`.
6. Training dan evaluasi inti berada di `ml/trainer.py` dan `ml/evaluator.py`.
7. Orchestration classification masih berada di `ui/pages/classification_page.py`.
8. Beberapa modul masih placeholder kosong: `core/app_controller.py`, `core/navigation_manager.py`, `ml/naive_bayes_model.py`, `utils/export_handler.py`, `visualization/sentiment_chart.py`, dan beberapa komponen UI.

---

## Current Application Pages

Halaman yang terdaftar di `ui/main_window.py`:

- Dashboard
- Upload Dataset
- Preprocessing
- Klasifikasi Sentimen
- Evaluasi Model
- Search / Cari & Filter
- Wordcloud

Halaman membaca readiness dari `StateManager` saat navigasi melalui `update_page()` atau `refresh()` jika method tersedia.

---

## Current Workflow

Workflow aplikasi saat ini:

```text
Upload CSV / Load Demo Dataset
-> Validate Dataset
-> Store raw_dataset + dataset_info in StateManager
-> Preprocess Text
-> Store processed_dataset + preprocessing_stats in StateManager
-> Split preprocessed text + labels into train/test
-> Fit TF-IDF on train texts only
-> Transform test texts
-> Train Multinomial Naive Bayes on train vectors
-> Evaluate on test vectors
-> Transform full dataset using fitted TF-IDF
-> Predict full dataset for UI display
-> Store trainer, vectorizer, metrics, predictions, probabilities, predictions_df in StateManager
-> Dashboard/Search/Wordcloud consume predictions_df and metrics
```

Important current facts:

- Data leakage TF-IDF pada active UI classification flow sudah diperbaiki di `ui/pages/classification_page.py`.
- `python -m py_compile ui\pages\classification_page.py` sudah lolos setelah perbaikan.
- Beberapa audit/test script root-level masih memakai pola lama dan belum menjadi sumber kebenaran workflow aktif.

---

## Machine Learning Rules

Algoritma utama project tetap:

```text
TF-IDF + Multinomial Naive Bayes
```

Aturan ML:

1. Jangan mengganti Multinomial Naive Bayes tanpa persetujuan eksplisit.
2. Jangan menambahkan SVM, Random Forest, KNN, deep learning, API model, atau cloud inference tanpa persetujuan.
3. TF-IDF harus fit pada data training saja.
4. Test set hanya boleh di-transform menggunakan vectorizer yang sudah fit dari train set.
5. Metrics evaluasi harus berasal dari test set.
6. Prediksi seluruh dataset boleh dibuat untuk kebutuhan UI, Search, Dashboard, Wordcloud, dan export, tetapi bukan pengganti metrik evaluasi generalisasi.
7. Label harus diperlakukan sebagai data string terkontrol: `positif`, `negatif`, `netral`.
8. Probability columns harus mengikuti urutan label encoder/model yang valid.
9. Jika persistence model ditambahkan nanti, model, vectorizer, dan label encoder harus disimpan bersama.

---

## Dataset Rules

Dataset utama user adalah CSV.

Kolom minimal:

```text
kolom teks ulasan
kolom label sentimen
```

Nama kolom yang disarankan:

```text
teks_ulasan
label
```

Label valid:

```text
positif
negatif
netral
```

Aturan dataset:

1. Kolom teks dan label harus ada.
2. Kolom teks tidak boleh kosong seluruhnya.
3. Kolom label tidak boleh kosong seluruhnya.
4. Label selain `positif`, `negatif`, dan `netral` harus ditolak atau dinormalisasi eksplisit.
5. Dataset ideal untuk training memiliki ketiga kelas.
6. Dataset ideal memiliki jumlah data cukup per kelas untuk stratified train/test split.
7. Dataset demo hanya untuk testing workflow, bukan bukti performa produksi.

Known current limitations:

- Validasi label belum sepenuhnya men-strip whitespace sebelum pengecekan.
- Validasi belum memastikan semua kelas tersedia dan belum guard minimum sample per kelas.
- File `dataset_ulasan_renz_beautycare.csv` di root berisi format XLSX/ZIP walaupun ekstensi `.csv`.

---

## Preprocessing Rules

Pipeline preprocessing resmi:

```text
Case Folding
-> Cleaning Text
-> Tokenization
-> Stopword Removal
-> Sastrawi Stemming
```

Implementasi aktual:

- Case folding dan cleaning: `preprocessing/cleaner.py`
- Tokenization: `preprocessing/tokenizer.py`
- Stopword removal: `preprocessing/stopword_handler.py`
- Stemming: `preprocessing/stemmer.py`
- Orchestration: `preprocessing/preprocessing_pipeline.py`

Output preprocessing minimal yang dipakai workflow:

```text
preprocessed_text
tokens
```

Known current limitations:

- NLTK `punkt` dan `stopwords` dapat di-download saat import bila resource belum tersedia.
- Per-row preprocessing exception saat ini dapat menghasilkan text/tokens kosong dan hanya mencetak error ke console.

---

## StateManager Rules

State utama berada di `core/state_manager.py`.

State keys aktual:

- `raw_dataset`
- `processed_dataset`
- `preprocessing_stats`
- `model`
- `trainer`
- `tfidf_vectorizer`
- `predictions`
- `probabilities`
- `predictions_df`
- `metrics`
- `confusion_matrix`
- `current_page`
- `dataset_info`

Aturan pengembangan:

1. Data lintas halaman harus melalui `StateManager`.
2. Jangan menyimpan object widget Tkinter di `StateManager`.
3. Dataset baru harus meng-invalidasi preprocessing/model/prediksi lama.
4. Preprocessing baru harus meng-invalidasi model/prediksi lama.
5. Model reset harus membersihkan trainer, vectorizer, predictions, probabilities, predictions dataframe, metrics, dan confusion matrix.

Known current limitations:

- Reset cascade saat dataset/preprocessing berubah belum lengkap.
- State mutation belum thread-locked meskipun background thread dipakai pada preprocessing/classification/evaluation/wordcloud.

---

## GUI Rules

Aplikasi memakai Tkinter dan ttk.

Aturan GUI:

1. Update widget Tkinter harus dilakukan di main thread.
2. Background thread boleh dipakai untuk proses berat.
3. Background thread harus kembali ke main thread memakai `after(...)` untuk update UI.
4. Tombol proses harus disabled saat proses berjalan.
5. Halaman harus menampilkan status no data, ready, processing, success, atau error.
6. Text user-facing sebaiknya memakai `config/strings_id.py`.
7. Warna sebaiknya memakai `ui/styles/colors.py`.
8. Font sebaiknya memakai `ui/styles/fonts.py`.
9. Komponen reusable ditempatkan di `ui/components/`.

Known current limitations:

- Beberapa debug `print()` masih ada di page UI.
- `TableWidget` masih mengabaikan `column_widths` dan memotong text cell ke 50 karakter.
- Search keyword highlighting dibuat lalu marker-nya dihapus sebelum tampil.

---

## Testing and Verification

Validasi minimum setelah perubahan source:

```bash
python -m py_compile <changed_source_file.py>
```

Jika perubahan menyentuh workflow utama, jalankan script relevan yang tersedia, misalnya:

```bash
python test_complete_workflow.py
python test_final_comprehensive.py
python test_wordcloud_integration.py
```

Catatan aktual:

- Tidak ada repository Git di folder kerja saat audit dokumentasi ini dilakukan.
- Setelah fix data leakage di `classification_page.py`, validasi yang sudah dilakukan adalah `python -m py_compile ui\pages\classification_page.py` dan hasilnya lolos.

---

## Development Rules

1. Baca kode sekitar sebelum mengubah file.
2. Buat perubahan kecil dan terarah.
3. Jangan refactor besar tanpa kebutuhan langsung.
4. Jangan mengubah algoritma utama tanpa persetujuan.
5. Jangan menambah dependency tanpa alasan teknis dan update dokumentasi.
6. Jangan hardcode absolute path pada source aplikasi.
7. Gunakan `pathlib.Path` untuk path handling baru.
8. Jangan melakukan network download saat import pada kode release.
9. Jangan memakai bare `except:` kecuali ada alasan jelas.
10. Jangan commit atau memasukkan `.venv*`, `__pycache__`, `.pyc`, build output, cache, atau file temporary ke source release.
11. Jangan menghapus dataset, laporan, atau file user tanpa instruksi eksplisit.
12. Jika diminta analisis saja, jangan mengubah kode.
13. Setelah perubahan, laporkan file yang berubah dan validasi yang dijalankan.

---

## Prohibited Without Explicit Approval

1. Mengganti Multinomial Naive Bayes.
2. Menghapus label `positif`, `negatif`, atau `netral`.
3. Mengubah aplikasi desktop menjadi web/API/mobile.
4. Menambahkan database, login, cloud service, scraping, atau backend server.
5. Menghapus halaman utama aplikasi.
6. Menghapus `StateManager` tanpa desain pengganti.
7. Menghapus preprocessing Bahasa Indonesia.
8. Mengganti Sastrawi dengan stemmer lain.
9. Mengubah evaluasi agar tidak memakai test set.
10. Menambah dependency besar tanpa persetujuan.
11. Menghapus test/laporan penting tanpa backup atau persetujuan.
12. Mengubah target release dari desktop Windows `.exe` tanpa persetujuan.
