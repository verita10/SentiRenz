"""
Lokalisasi Bahasa Indonesia untuk SentiRenz
Indonesian localization strings for SentiRenz
"""

# ============================================================================
# DASHBOARD PAGE
# ============================================================================
DASHBOARD_TITLE = "Dashboard"
DASHBOARD_SUBTITLE = "Ringkasan Analisis Sentimen"
DASHBOARD_WELCOME = "Selamat datang di SentiRenz"
DASHBOARD_WELCOME_LONG = "Selamat datang di SentiRenz"
DASHBOARD_DESC = "Platform analisis sentimen otomatis menggunakan Machine Learning"
DASHBOARD_ANALYZE_DESC = "Analisis sentimen ulasan pelanggan menggunakan klasifikasi berbasis AI"
DASHBOARD_NO_DATA = "Tidak ada data - Mulai dengan menggunggah dataset"
DASHBOARD_STATS = "Statistik Dataset & Model"
DASHBOARD_STATISTICS_LABEL = "Statistik"
DASHBOARD_NO_DATA_MSG = "Tidak ada data yang tersedia. Unggah dataset untuk melihat statistik."

# ============================================================================
# UPLOAD PAGE  
# ============================================================================
UPLOAD_TITLE = "Unggah Dataset"
UPLOAD_DESC = "Unggah file CSV atau Excel dengan data ulasan"
UPLOAD_DEMO = "Gunakan Data Demo"
UPLOAD_CUSTOM = "Unggah File"
UPLOAD_CONTINUE = "Lanjutkan dengan Dataset Ini"
UPLOAD_SUCCESS = "File berhasil diunggah"
UPLOAD_ERROR = "Gagal mengunggah file"
UPLOAD_BUTTON_FILE = "📁 Unggah File CSV"
UPLOAD_BUTTON_DEMO = "⭐ Gunakan Dataset Demo"
UPLOAD_NO_FILE = "Belum ada file yang dipilih"
UPLOAD_SELECT_COLUMNS = "Pilih Kolom"
UPLOAD_TEXT_COLUMN = "Kolom Teks Ulasan:"
UPLOAD_LABEL_COLUMN = "Kolom Label Sentimen:"
UPLOAD_SUBMIT = "Kirim Dataset"
UPLOAD_DEMO_LOADED = "Dataset demo dimuat ({rows} baris)"
UPLOAD_FILE_LOADED = "File dimuat ({rows} baris)"
UPLOAD_VALIDATION_PASSED = "✓ Dataset valid dan siap diproses"
UPLOAD_VALIDATION_FAILED = "❌ Dataset tidak valid"
UPLOAD_VALIDATION_RESULTS = "Hasil Validasi"
UPLOAD_DATASET_PREVIEW = "Preview Dataset (5 Baris Pertama)"
UPLOAD_CONTINUE_BUTTON = "✓ Lanjutkan dengan Dataset Ini"
UPLOAD_CLEAR_BUTTON = "🗑️ Hapus"

# ============================================================================
# PREPROCESSING PAGE
# ============================================================================
PREPROCESSING_TITLE = "Preprocessing"
PREPROCESSING_DESC = "Bersihkan dan siapkan data untuk analisis"
PREPROCESSING_DESC_FULL = "Preproses dataset Anda dengan teknik NLP: case folding, pembersihan, tokenisasi, penghapusan stopword, dan stemming"
PREPROCESSING_START = "▶ Mulai Preprocessing"
PREPROCESSING_RUNNING = "⏳ Sedang memproses..."
PREPROCESSING_COMPLETE = "✓ Preprocessing selesai"
PREPROCESSING_PREVIEW = "Preview Data"
PREPROCESSING_STEP_CASE = "Case Folding - Konversi ke huruf kecil"
PREPROCESSING_STEP_CLEAN = "Pembersihan - Hapus karakter khusus"
PREPROCESSING_STEP_TOKENIZE = "Tokenisasi - Pisahkan menjadi kata"
PREPROCESSING_STEP_STOPWORD = "Hapus Stopword - Hilangkan kata umum"
PREPROCESSING_STEP_STEM = "Stemming - Ubah ke bentuk dasar"
PREPROCESSING_PIPELINE_TITLE = "Tahapan Pipeline Preprocessing"
PREPROCESSING_STATISTICS_TITLE = "Statistik Preprocessing"
PREPROCESSING_TOP_TOKENS = "20 Kata Paling Sering Muncul"
PREPROCESSING_PREVIEW_TITLE = "Preview Data yang Diproses"
PREPROCESSING_DATA_PREVIEW = "Preview Data yang Dipreproses"
PREPROCESSING_BUTTON_START = "▶ Mulai Preprocessing"
PREPROCESSING_BUTTON_CLEAR = "🗑️ Hapus Hasil"
PREPROCESSING_CLEAR_RESULTS = "🗑️ Hapus Hasil"
PREPROCESSING_STEP_LABEL = "Langkah {step}: {name}"
PREPROCESSING_READY = "Siap melakukan preprocessing pada dataset"
PREPROCESSING_READY = "Siap melakukan preprocessing pada dataset"
PREPROCESSING_NO_TOKENS = "Tidak ada token yang tersedia"
PREPROCESSING_TAB_PIPELINE = "Pipeline"
PREPROCESSING_TAB_STATISTICS = "Statistik"
PREPROCESSING_TAB_TOP_WORDS = "Kata Populer"
PREPROCESSING_TAB_PREVIEW = "Preview"
PREPROCESSING_NO_DATA = "Tidak ada data. Jalankan preprocessing terlebih dahulu."
PREPROCESSING_RESULTS_CLEARED = "Hasil telah dihapus. Jalankan preprocessing untuk menghasilkan hasil baru."

# ============================================================================
# CLASSIFICATION PAGE
# ============================================================================
CLASSIFICATION_TITLE = "Klasifikasi Sentimen"
CLASSIFICATION_DESC = "Latih model dan klasifikasi sentimen menggunakan Multinomial Naive Bayes"
CLASSIFICATION_DESC_FULL = "Latih model dan klasifikasi sentimen menggunakan algoritma Multinomial Naive Bayes"
CLASSIFICATION_WAITING = "Menunggu dataset yang sudah dipreproses..."
CLASSIFICATION_READY = "✓ Dataset terdeteksi - Siap untuk klasifikasi"
CLASSIFICATION_DATASET_READY = "✓ Dataset yang dipreproses terdeteksi - Siap untuk klasifikasi"
CLASSIFICATION_NO_DATASET = "✗ Tidak ada dataset yang dipreproses - Silakan preproses terlebih dahulu"
CLASSIFICATION_TRAIN = "▶ Latih Model & Klasifikasi"
CLASSIFICATION_TRAIN_BUTTON = "▶ Latih Model & Klasifikasi"
CLASSIFICATION_CLEAR = "🗑️ Hapus Hasil"
CLASSIFICATION_RUNNING = "⏳ Sedang melatih model dan mengklasifikasi..."
CLASSIFICATION_TRAINING_STATUS = "Sedang melatih model dan mengklasifikasi... Mohon tunggu"
CLASSIFICATION_COMPLETE = "✓ Klasifikasi selesai"
CLASSIFICATION_ERROR = "Gagal melakukan klasifikasi"
CLASSIFICATION_NO_DATA = "⚠️  Tidak ada dataset. Silakan unggah dan preproses data terlebih dahulu"
CLASSIFICATION_TITLE_RESULTS = "Hasil Klasifikasi"
CLASSIFICATION_IN_PROGRESS = "Sedang berlangsung"
CLASSIFICATION_IN_PROGRESS_MSG = "Klasifikasi sudah sedang berjalan..."
CLASSIFICATION_TRAIN_AND_CLASSIFY = "Melatih model dan mengklasifikasi... Mohon tunggu"
CLASSIFICATION_COMPLETE_STATUS = "✓ Klasifikasi Lengkap - Akurasi: {accuracy}"
CLASSIFICATION_ERROR_MSG = "Kesalahan saat klasifikasi"
CLASSIFICATION_PREPROCESS_FIRST = "Silakan preproses dataset terlebih dahulu sebelum melakukan klasifikasi."
CLASSIFICATION_RESULTS_CLEARED = "Hasil telah dihapus"
CLASSIFICATION_MODEL_METRICS = "Metrik Model"

# Tabs
TAB_PERFORMANCE = "Kinerja"
TAB_PREDICTIONS = "Prediksi"
TAB_ORIGINAL_TEXT = "Teks Asli"
TAB_PREDICTION = "Prediksi"
TAB_CONFIDENCE = "Kepercayaan"
TAB_METRICS = "Metrik Kinerja"
TAB_CONFUSION = "Confusion Matrix"
TAB_DISTRIBUTION = "Distribusi Kelas"
TAB_REPORT = "Laporan Detail"
TAB_PIPELINE = "Pipeline"
TAB_STATISTICS = "Statistik"
TAB_TOP_WORDS = "Kata Populer"
TAB_PREVIEW = "Preview"

# ============================================================================
# EVALUATION PAGE
# ============================================================================
EVALUATION_TITLE = "Evaluasi Model"
EVALUATION_DESC = "Lihat metrik kinerja dan analisis detail model"
EVALUATION_NO_MODEL = "⚠️  Tidak ada hasil klasifikasi. Silakan latih model terlebih dahulu."
EVALUATION_COMPLETE = "✓ Evaluasi selesai"
EVALUATION_ERROR = "Gagal melakukan evaluasi"

# Metrics
METRIC_ACCURACY = "Akurasi"
METRIC_PRECISION = "Presisi"
METRIC_RECALL = "Recall"
METRIC_F1 = "F1-Score"

CHART_TITLE_METRICS = "Metrik Kinerja Model"
CHART_TITLE_CONFUSION = "Confusion Matrix"
CHART_TITLE_DISTRIBUTION = "Distribusi Train vs Test"
CHART_TITLE_PREDICTIONS = "Distribusi Prediksi"
CHART_LABEL_TRUE = "Label Sebenarnya"
CHART_LABEL_PREDICTED = "Label Prediksi"
CHART_LABEL_SAMPLES = "Jumlah Sampel"
CHART_LABEL_SENTIMENT = "Kelas Sentimen"

# Classification Report
REPORT_TITLE = "Laporan Klasifikasi"
REPORT_ACCURACY = "Akurasi Keseluruhan"
REPORT_METRICS_MACRO = "Metrik Macro-average"
REPORT_CONFUSION = "Confusion Matrix"

# ============================================================================
# SEARCH PAGE
# ============================================================================
SEARCH_TITLE = "Cari & Filter Ulasan"
SEARCH_DESC = "Cari dan filter ulasan yang telah diklasifikasi"
SEARCH_NO_DATA = "Tidak ada data untuk dicari. Silakan klasifikasi data terlebih dahulu."

# Search controls
SEARCH_KEYWORD = "Kata Kunci:"
SEARCH_SENTIMENT = "Sentimen:"
SEARCH_ALL = "Semua"
SEARCH_POSITIVE = "positif"
SEARCH_NEGATIVE = "negatif"
SEARCH_NEUTRAL = "netral"

SEARCH_BTN = "Cari"
SEARCH_SORT = "Urutkan Berdasarkan Kepercayaan"
SEARCH_EXPORT = "Ekspor Hasil"
SEARCH_RESET = "Atur Ulang"

SEARCH_RESULTS = "Ditemukan {count} hasil"
SEARCH_NO_RESULTS = "Tidak ada hasil. Coba kriteria pencarian yang berbeda."
SEARCH_SORTED = "Diurutkan berdasarkan kepercayaan (tertinggi terlebih dahulu)"
SEARCH_RESET_MSG = "Filter telah diatur ulang"

# Pagination
PAGINATION_PAGE = "Halaman {page} dari {total} ({count} hasil)"
PAGINATION_NO_PAGES = "Tidak ada halaman"
PAGINATION_PREV = "< Sebelumnya"
PAGINATION_NEXT = "Berikutnya >"

# Review display
REVIEW_CONFIDENCE = "Kepercayaan"
REVIEW_LABEL = "Label"

# Export
EXPORT_SUCCESS = "Hasil berhasil diekspor ke:\n{path}"
EXPORT_ERROR = "Gagal mengekspor: {error}"

# ============================================================================
# SIDEBAR & NAVIGATION
# ============================================================================
NAV_DASHBOARD = "Dashboard"
NAV_UPLOAD = "Unggah"
NAV_PREPROCESSING = "Preprocessing"
NAV_CLASSIFICATION = "Klasifikasi"
NAV_EVALUATION = "Evaluasi"
NAV_SEARCH = "Pencarian"
NAV_WORDCLOUD = "Wordcloud"

# ============================================================================
# WORDCLOUD PAGE
# ============================================================================
WORDCLOUD_TITLE = "Wordcloud"
WORDCLOUD_DESC = "Visualisasi kata yang paling sering muncul pada hasil klasifikasi"
WORDCLOUD_SENTIMENT_FILTER = "Filter Sentimen"
WORDCLOUD_ALL_SENTIMENTS = "Semua Sentimen"
WORDCLOUD_POSITIVE = "Positif"
WORDCLOUD_NEGATIVE = "Negatif"
WORDCLOUD_NEUTRAL = "Netral"
WORDCLOUD_COLORMAP = "Skema Warna"
WORDCLOUD_GENERATE_BUTTON = "Buat Wordcloud"
WORDCLOUD_EXPORT_BUTTON = "Ekspor Gambar"
WORDCLOUD_READY = "Siap membuat wordcloud dari hasil klasifikasi"
WORDCLOUD_NO_DATA = "Tidak ada data wordcloud. Jalankan klasifikasi terlebih dahulu."
WORDCLOUD_NO_CLASSIFICATION = "Tidak ada hasil klasifikasi. Jalankan klasifikasi terlebih dahulu."
WORDCLOUD_GENERATING = "Sedang membuat wordcloud..."
WORDCLOUD_NO_DATA_ERROR = "Data klasifikasi tidak tersedia untuk wordcloud."
WORDCLOUD_NO_TEXT_COLUMN = "Kolom teks tidak ditemukan pada hasil klasifikasi."
WORDCLOUD_GENERATION_FAILED = "Wordcloud gagal dibuat. Pastikan data teks tersedia."
WORDCLOUD_EXPORT_EMPTY = "Belum ada wordcloud untuk diekspor."
WORDCLOUD_EXPORTED = "Wordcloud berhasil diekspor ke:"
WORDCLOUD_EXPORT_FAILED = "Gagal mengekspor wordcloud."
WORDCLOUD_GENERATED_SUCCESS = "Wordcloud berhasil dibuat."

# ============================================================================
# COMMON/GENERAL
# ============================================================================
SUCCESS = "Sukses"
ERROR = "Gagal"
WARNING = "Peringatan"
INFO = "Informasi"

LOADING = "Memuat..."
PROCESSING = "Memproses..."
COMPLETE = "Selesai"
CANCEL = "Batal"
OK = "OK"
YES = "Ya"
NO = "Tidak"
SUBMIT = "Kirim"
CLEAR = "Hapus"
BACK = "Kembali"

# Button labels
BUTTON_UPLOAD = "Unggah"
BUTTON_DOWNLOAD = "Unduh"
BUTTON_EXPORT = "Ekspor"
BUTTON_SEARCH = "Cari"
BUTTON_RESET = "Atur Ulang"
BUTTON_NEXT = "Berikutnya"
BUTTON_PREVIOUS = "Sebelumnya"
BUTTON_START = "Mulai"
BUTTON_STOP = "Berhenti"
BUTTON_DELETE = "Hapus"
BUTTON_CONFIRM = "Konfirmasi"

# Status messages
STATUS_LOADING = "⏳ Memuat..."
STATUS_SUCCESS = "✓ {message}"
STATUS_ERROR = "❌ {message}"
STATUS_WARNING = "⚠️  {message}"
STATUS_IN_PROGRESS = "⏳ Sedang berlangsung..."

# ============================================================================
# SENTIMENT LABELS
# ============================================================================
SENTIMENT_POSITIVE = "Positif"
SENTIMENT_NEGATIVE = "Negatif"
SENTIMENT_NEUTRAL = "Netral"

# ============================================================================
# DIALOGS
# ============================================================================
CONFIRM_CLEAR = "Apakah Anda yakin ingin menghapus hasil?"
CONFIRM_RESET = "Apakah Anda yakin ingin mengatur ulang semua filter?"

# ============================================================================
# DATA STATISTICS
# ============================================================================
STATS_TOTAL_REVIEWS = "Total Ulasan"
STATS_POSITIVE = "Positif"
STATS_NEGATIVE = "Negatif"
STATS_NEUTRAL = "Netral"
STATS_ACCURACY = "Akurasi"
STATS_PROCESSED = "Diproses"
STATS_CONFIDENCE = "Kepercayaan Rata-rata"

# ============================================================================
# MODEL INFO
# ============================================================================
MODEL_NAME = "Multinomial Naive Bayes"
MODEL_ALGORITHM = "Algoritma"
MODEL_TRAINING_SAMPLES = "Sampel Pelatihan"
MODEL_TEST_SAMPLES = "Sampel Pengujian"
MODEL_FEATURES = "Fitur (Vocabulary)"
MODEL_LANGUAGE = "Bahasa"
MODEL_LANGUAGE_ID = "Indonesia"
