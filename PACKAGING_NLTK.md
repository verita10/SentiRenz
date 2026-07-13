# Packaging NLTK untuk SentiRenz

SentiRenz adalah aplikasi desktop offline. Resource NLTK yang dipakai runtime harus tersedia sebelum build `.exe`.

## Resource yang Dibundel

- `stopwords`: dipakai oleh stopword removal Bahasa Indonesia di `preprocessing/stopword_handler.py`.
- `punkt`: tidak wajib untuk aplikasi karena tokenizer aktif memakai `TreebankWordTokenizer` dan tidak membutuhkan corpus `punkt`.

Folder resource lokal project:

```text
nltk_data/
  corpora/stopwords/
```

## Persiapan Resource

Jalankan di environment build, bukan saat aplikasi user berjalan:

```bash
python -m nltk.downloader -d nltk_data stopwords
```

## Verifikasi Resource Lokal

```bash
python -c "import nltk; nltk.data.path.insert(0, 'nltk_data'); nltk.data.find('corpora/stopwords'); print('NLTK stopwords OK')"
```

## Build PyInstaller

Gunakan spec yang sudah menyertakan folder `nltk_data`:

```bash
pyinstaller --noconfirm SentiRenz.spec
```

Atau command langsung:

```bash
pyinstaller --onefile --windowed --name SentiRenz --add-data "nltk_data;nltk_data" main.py
```

Catatan Windows: pemisah source/destination untuk `--add-data` adalah titik koma (`;`).

## Verifikasi Build

Build dinyatakan siap diuji offline jika:

- `nltk_data/corpora/stopwords` tersedia di project.
- PyInstaller berhasil membuat `dist/SentiRenz.exe`.
- Archive `.exe` berisi `nltk_data\corpora\stopwords\indonesian`.
- Modul runtime memanggil `configure_nltk_data_path()` sebelum membaca stopwords, sehingga data yang dibundel di folder ekstraksi PyInstaller ikut terbaca.

Catatan: hook bawaan PyInstaller untuk NLTK dapat ikut menyertakan resource NLTK lain yang tersedia di environment build. Resource wajib untuk workflow aktif SentiRenz tetap `stopwords`.
