# SC v2 [2026-06-25]
## App
SentiRenz|Python Tkinter desktop->.exe(PyInstaller)|offline only
Stack:Pandas,NLTK,Sastrawi,Scikit-learn,Matplotlib,WordCloud
Algo:TF-IDF+MultinomialNB only|Labels:positif/negatif/netral
Arch:ui/pages/|preprocessing/|ml/|utils/|core/state_manager.py|data/
Preprocess:casefold->clean->tokenize->stopword(NLTK)->stem(Sastrawi)
No:web/API/DB/login/deeplearning/other-models

## Rules
1bug/respons->STOP|No rename/refactor beyond scope|No new libs without ask
Semua respons Bahasa Indonesia
Dataset/preprocess/model/prediksi lintas halaman wajib lewat StateManager
Jangan ubah algo utama: tetap TF-IDF + Multinomial Naive Bayes
Setelah source berubah minimal jalankan py_compile file terkait

## Session Summary [2026-06-25]
Batch selesai sesi ini:
B1a:[BUG-028] tokenizer tidak auto-download punkt saat import
B1b:[BUG-029] stopword_handler tidak auto-download stopwords saat import
B1c:[BUG-005A] NLTK stopwords dibundel dan diverifikasi untuk .exe
B2:[BUG-011,BUG-012,BUG-013,BUG-014,BUG-012A] evaluation_page metrics/report/thread/debug fixed
B3:[BUG-015,BUG-011A,BUG-013A] classification probabilities/service/error display fixed
B4:[BUG-017] LabelEncoder tidak refit diam-diam
B5a:[BUG-018] TableWidget column_widths dipakai untuk lebar kolom
B5b:[BUG-019] TableWidget cell tidak lagi truncate hardcode dan formatter aman
B6:[BUG-024] Submit upload disabled saat validation exception
B7:[BUG-026] CSV loader deteksi XLSX/ZIP berkedok CSV
B8:[BUG-030] stopword handler melaporkan error NLTK stopwords dengan jelas
ACTIVE BATCH berikutnya:B9:[BUG-033]|[preprocessing/preprocessing_pipeline.py]

## Packaging State
SentiRenz.spec tersedia dan menyertakan datas=[('nltk_data','nltk_data')]
nltk_data/corpora/stopwords tersedia untuk runtime offline
dist/SentiRenz.exe berhasil dibuat dan smoke test startup: RUNNING_OK lalu STOPPED
Catatan release: build/, dist/, __pycache__, .pyc, dan cache tetap artefak generated; jangan commit kecuali memang diminta sebagai deliverable build

## Done (30)
BUG-001,002:TF-IDF data leakage fixed ✓ (classification_page.py)
BUG-003:Re-upload/load demo reset dependent model/predict/metrics state ✓ (upload_page.py)
BUG-004:reset_preprocessing() cascade ke model/predict/metrics reset ✓ (state_manager.py)
BUG-005:Preprocess baru invalidate model/predict/metrics lama ✓ (preprocessing_page.py)
BUG-006:Clear upload reset dataset dan dependent state ✓ (upload_page.py)
BUG-007:Stratified split guard untuk CSV kecil ✓ (trainer.py, classification_page.py)
BUG-008:Label validation strip whitespace sebelum cek label resmi ✓ (validation.py)
BUG-009:Dataset training wajib memiliki positif/negatif/netral ✓ (validation.py)
BUG-010:Validasi minimum sample per kelas sebelum training ✓ [2026-06-25] (validation.py)
BUG-034:Guard empty preprocessed_text sebelum TF-IDF ✓ [2026-06-25] (classification_page.py)
BUG-003A:Dependency invalidation dataset/preprocess terpusat di StateManager ✓ [2026-06-25] (state_manager.py)
BUG-004A:Label dataset dinormalisasi sebelum disimpan ke state ✓ [2026-06-25] (validation.py, upload_page.py)
BUG-028:NLTK punkt auto-download saat import tokenizer dihapus ✓ [2026-06-25] (tokenizer.py)
BUG-029:NLTK stopwords auto-download saat import stopword handler dihapus ✓ [2026-06-25] (stopword_handler.py)
BUG-005A:NLTK data untuk .exe diverifikasi dan dibundel via SentiRenz.spec ✓ [2026-06-25] (nltk_data, SentiRenz.spec, nltk_resources.py)
BUG-011:Evaluation page memakai metrics lengkap dengan classification_report ✓ [2026-06-25] (evaluation_page.py)
BUG-012:Tab report membaca classification_report dari metrics lengkap ✓ [2026-06-25] (evaluation_page.py)
BUG-013:Evaluation page memakai stored metrics sebagai source of truth sebelum fallback recompute ✓ [2026-06-25] (evaluation_page.py)
BUG-014:Guard thread evaluasi ditambahkan agar navigasi ulang tidak overlap ✓ [2026-06-25] (evaluation_page.py)
BUG-012A:Debug print/traceback release di evaluation_page dihapus ✓ [2026-06-25] (evaluation_page.py)
BUG-015:predictions_df menyimpan probabilitas per kelas prob_negatif/prob_netral/prob_positif ✓ [2026-06-25] (classification_service.py, classification_page.py)
BUG-011A:Orkestrasi ML klasifikasi dipindah dari UI page ke service ML terarah ✓ [2026-06-25] (classification_service.py, classification_page.py)
BUG-013A:Traceback/debug print release pada error update prediksi klasifikasi dihapus ✓ [2026-06-25] (classification_page.py)
BUG-017:encode_labels tidak refit LabelEncoder jika mapping sudah ada ✓ [2026-06-25] (trainer.py)
BUG-018:TableWidget memakai column_widths untuk lebar kolom ✓ [2026-06-25] (table_widget.py)
BUG-019:TableWidget menampilkan isi cell penuh tanpa truncate hardcode dan aman untuk null/list ✓ [2026-06-25] (table_widget.py)
BUG-024:Submit upload disabled saat validation exception dan state tidak siap ✓ [2026-06-25] (upload_page.py)
BUG-026:CSV loader menolak file XLSX/ZIP berkedok .csv dengan pesan jelas ✓ [2026-07-02] (csv_handler.py)
BUG-030:Stopword handler tidak lagi menelan error NLTK stopwords diam-diam ✓ [2026-07-02] (stopword_handler.py)

## Open (28)
### HIGH (0)

### MEDIUM (9)
033|preprocessing_pipeline.py:106|Exception per-row ditelan diam-diam
035|state_manager.py:85|State mutation tidak terkunci saat worker thread
036|state_manager.py:119|State listener jalan di caller thread->Tk violation
042|check_predictions.py:31|Script pakai text mentah bukan preprocessed_text
043|ROOT_CAUSE_ANALYSIS.py:76|Sama dengan 042
044|ml_pipeline_audit.py:250|Audit fit TF-IDF pada semua baris sebelum split
045|ml_pipeline_audit_v2.py:250|Sama dengan 044
014A|wordcloud_generator.py|Error return None diam-diam
015A|test_final_comprehensive.py|Test masih pakai full-dataset TF-IDF fit

### LOW (19)
016|classification_page.py:293|State key model menyimpan trainer wrapper, bukan raw MultinomialNB
020|table_widget.py:82|Treeview iid memakai DataFrame index langsung sehingga duplicate index bisa collision
021|search_page.py:296|Empty results return sebelum pagination info refresh
022|search_page.py:339|Highlight tags dibuat lalu dihapus sehingga keyword tidak terlihat highlighted
023|search_page.py:330|len(text) dipanggil tanpa cast string sehingga non-string/NaN bisa crash render
025|upload_page.py:334|Demo dataset masuk state sebelum validation selesai
027|csv_handler.py:179|Dataset label distribution disimpan raw dan bisa beda dari label normalisasi
031|cleaner.py:119|Regex cleaning masih menjaga underscore karena \w mencakup _
032|cleaner.py:16|case_folding() belum punya type guard untuk input non-string
037|state_manager.py:131|clear_all() menghapus listeners sehingga halaman existing berhenti menerima update
038|wordcloud_generator.py:85|Sentiment filter pakai .str.lower() tanpa null/string guard
039|wordcloud_page.py:244|Wordcloud memakai raw text, bukan preprocessed_text
040|evaluation_chart.py:49|Metrics chart figure size (8,5) berisiko title/label clipping
041|evaluation_chart.py:68|tight_layout() generik masih fragile di Tk frame
046|dataset_generate.py:5|Hardcoded absolute output directory
047|test_state_flow.py:33|Test set dataset_info={} tapi expect None
048|test_bug_fixes.py:55|Test expect old/different tab string
049|test_table_widget_fix.py:36|Test cek stored widths tapi bukan actual Treeview widths
050|README.txt:1|README kosong; setup/run/build docs belum ada

## BATCH PLAN
B1a:[BUG-028]|[preprocessing/tokenizer.py]|[Batch kecil untuk menghapus auto-download NLTK punkt saat import tokenizer]
B1b:[BUG-029]|[preprocessing/stopword_handler.py]|[Batch kecil untuk menghapus auto-download NLTK stopwords saat import stopword handler]
B1c:[BUG-005A]|[packaging,nltk_data,SentiRenz.spec]|[Batch kecil untuk verifikasi bundling NLTK data ke .exe setelah runtime download dihapus]
B2:[BUG-011,BUG-012,BUG-013,BUG-014,BUG-012A]|[ui/pages/evaluation_page.py]|[Semua berada di halaman evaluasi dan terkait sumber metrik, report, thread evaluasi, serta noise debug]
B3:[BUG-015,BUG-011A,BUG-013A]|[ui/pages/classification_page.py]|[Semua menyentuh halaman klasifikasi: output probabilitas, hutang orchestration ML di UI, dan UX error]
B4:[BUG-017]|[ml/trainer.py]|[Perbaikan LabelEncoder berdiri sendiri di trainer]
B5a:[BUG-018]|[ui/components/table_widget.py]|[Memakai column_widths untuk lebar kolom TableWidget tanpa mengubah format isi cell]
B5b:[BUG-019]|[ui/components/table_widget.py]|[Menghapus truncate hardcode isi cell TableWidget dengan formatter aman]
B6:[BUG-024]|[ui/pages/upload_page.py]|[Perbaikan state tombol submit pada validation exception berdiri sendiri]
B7:[BUG-026]|[utils/csv_handler.py]|[Deteksi file XLSX/ZIP berkedok CSV berdiri sendiri di CSV loader]
B8:[BUG-030]|[preprocessing/stopword_handler.py]|[Penanganan error stopword berdiri sendiri setelah isu import-time NLTK]
B9:[BUG-033]|[preprocessing/preprocessing_pipeline.py]|[Pelaporan exception per-row preprocessing berdiri sendiri]
B10:[BUG-035,BUG-036]|[core/state_manager.py]|[Keduanya terkait thread safety state dan listener yang berdampak pada update Tkinter]
B11:[BUG-042,BUG-043]|[check_predictions.py,ROOT_CAUSE_ANALYSIS.py]|[Keduanya script analisis lama yang memakai text mentah alih-alih preprocessed_text]
B12:[BUG-044,BUG-045]|[ml_pipeline_audit.py,ml_pipeline_audit_v2.py]|[Keduanya audit script yang masih memakai pola TF-IDF leaky sebelum split]
B13:[BUG-014A]|[visualization/wordcloud_generator.py]|[Propagasi error wordcloud berdiri sendiri]
B14:[BUG-015A]|[test_final_comprehensive.py]|[Update test workflow TF-IDF berdiri sendiri]
B15:[BUG-016]|[ui/pages/classification_page.py]|[Klarifikasi state key model berdiri sendiri dan prioritas rendah]
B16:[BUG-020]|[ui/components/table_widget.py]|[Perbaikan iid Treeview berdiri sendiri setelah batch tampilan TableWidget]
B17:[BUG-021,BUG-022,BUG-023]|[ui/pages/search_page.py]|[Ketiganya berada di render/search result page dan terkait tampilan hasil pencarian]
B18:[BUG-025]|[ui/pages/upload_page.py]|[Urutan validasi demo dataset sebelum simpan state berdiri sendiri]
B19:[BUG-027]|[utils/csv_handler.py]|[Normalisasi distribusi label dataset info berdiri sendiri]
B20:[BUG-031,BUG-032]|[preprocessing/cleaner.py]|[Keduanya memperkuat cleaning text dan guard input cleaner]
B21:[BUG-037]|[core/state_manager.py]|[Perilaku clear_all terhadap listener berdiri sendiri]
B22:[BUG-038]|[visualization/wordcloud_generator.py]|[Guard null/string untuk filter sentiment wordcloud berdiri sendiri]
B23:[BUG-039]|[ui/pages/wordcloud_page.py]|[Pemilihan sumber text wordcloud berdiri sendiri di halaman wordcloud]
B24:[BUG-040,BUG-041]|[visualization/evaluation_chart.py]|[Keduanya menyentuh ukuran dan layout chart evaluasi]
B25:[BUG-046]|[dataset_generate.py]|[Hardcoded output path script dataset berdiri sendiri]
B26:[BUG-047]|[test_state_flow.py]|[Perbaikan ekspektasi test state flow berdiri sendiri]
B27:[BUG-048]|[test_bug_fixes.py]|[Update string tab test stale berdiri sendiri]
B28:[BUG-049]|[test_table_widget_fix.py]|[Penguatan assertion width TableWidget berdiri sendiri]
B29:[BUG-050]|[README.txt]|[Dokumentasi README kosong berdiri sendiri]

## ACTIVE BATCH
B9:[BUG-033]|[preprocessing/preprocessing_pipeline.py]|[Pelaporan exception per-row preprocessing berdiri sendiri]
