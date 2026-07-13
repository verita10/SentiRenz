"""
Demo dataset for testing SentiRenz sentiment analysis
Contains 60 sample reviews with predefined sentiments

ML-002 FIX: Distribusi seimbang (20-20-20) untuk stratified split yang reliable.
Sebelum: 40 positif, 15 negatif, 5 netral (sangat imbalance)
Sesudah: 20 positif, 20 negatif, 20 netral (setara)
"""

import pandas as pd


def get_demo_dataset():
    """
    Generate demo dataset with 60 sample reviews
    - 20 positive reviews
    - 20 negative reviews
    - 20 neutral reviews

    ML-002 FIX: Distribusi seimbang untuk stratified split yang reliable.
    Dengan test_size=0.2, test set akan memiliki ~4 sample per kelas
    yang cukup untuk evaluasi yang representatif.

    Topics covered: facial, nail art, creambath, pelayanan, kebersihan, harga, waiting time

    Returns:
        pd.DataFrame: Demo dataset with columns 'teks_ulasan' and 'label'
    """

    data = {
        'teks_ulasan': [
            # === POSITIF (20 entries) ===

            # Facial (5)
            "Facial saya lakukan di sini, hasilnya bagus banget. Kulit jadi lebih cerah dan segar.",
            "Hasil facial terbaik yang pernah saya rasakan. Staff profesional dan ramah.",
            "Saya puas dengan hasil facial. Kulit terasa lebih lembut dan halus.",
            "Treatment facial super bagus. Terasa segar setelah selesai treatment.",
            "Hasil facial sangat memuaskan. Semua staff sangat profesional dan berpengalaman.",

            # Nail Art (4)
            "Nail art nya rapi dan tahan lama. Desain bagus sesuai permintaan.",
            "Hasil nail art sangat cantik dan rapi. Pilihan warna lengkap.",
            "Staff nail art nya terampil. Hasil kerja sangat memuaskan.",
            "Harga nail art terjangkau untuk kualitas yang diberikan.",

            # Creambath (4)
            "Creambath di sini membuat rambut jadi lembut dan berkilau.",
            "Hasil creambath luar biasa. Rambut saya jadi lebih indah.",
            "Creambath dan massage nya membuat saya relaks. Hasil memuaskan!",
            "Perawatan rambut creambath nya efektif mengatasi rambut kering saya.",

            # Pelayanan (4)
            "Staff ramah dan profesional. Melayani dengan sepenuh hati.",
            "Pelayanan sangat memuaskan. Staff tersenyum dan sopan.",
            "Kualitas pelayanan terbaik. Saya akan menjadi pelanggan setia.",
            "Customer service responsive. Mereka membantu semua kebutuhan saya dengan baik.",

            # Kebersihan (3)
            "Tempat sangat bersih dan terawat. Standar kebersihan tinggi.",
            "Ruangan bersih, peralatan steril, sangat higienis.",
            "Kebersihan salon terjaga dengan baik. Saya merasa aman.",

            # === NEGATIF (20 entries) ===

            # Waiting Time (5)
            "Waktu tunggu lama padahal sudah booking sebelumnya. Kurang terorganisir.",
            "Menunggu 45 menit. Jadwal tidak tepat waktu.",
            "Proses treatment lambat. Terlalu lama untuk facial sederhana.",
            "Saya menunggu selama 1 jam padahal jadwal sudah fix. Mengecewakan.",
            "Antrian panjang. Perlu ada manajemen jadwal yang lebih baik.",

            # Pelayanan Buruk (5)
            "Staff kurang responsif. Harus menunggu lama untuk dibantu.",
            "Pelayanan standar saja, tidak memuaskan.",
            "Staff terlihat tidak sempat. Terasa terburu-buru.",
            "Resepsionis kurang ramah dan responsif.",
            "Pelayanan biasa aja. Tidak ada yang spesial.",

            # Kebersihan Buruk (4)
            "Kamar mandi kurang bersih. Saya kecewa.",
            "Tempat kerja staff tidak terlalu bersih. Perlu lebih perhatian.",
            "Beberapa area salon terlihat kurang terawat.",
            "Tempat kurang higienis untuk perawatan wajah.",

            # Harga (3)
            "Harga sedikit mahal untuk kualitas yang diberikan.",
            "Tarif treatment tidak sebanding dengan hasil yang didapat.",
            "Harga terlalu mahal untuk service yang biasa saja.",

            # Produk/Mutu (3)
            "Produk yang dipakai membuat kulit saya iritasi.",
            "Bahan treatment terasa murah dan tidak berkualitas.",
            "Hasil treatment tidak bertahan lama seperti yang dijanjikan.",

            # === NETRAL (20 entries) ===

            # Umum (5)
            "Cukup oke, tidak terlalu spesial tapi juga tidak buruk.",
            "Hasilnya standar saja. Sesuai ekspektasi saya.",
            "Salon biasa. Bisa jadi pilihan tapi ada yang lebih baik.",
            "Treatment cukup memuaskan tapi bukan yang terbaik.",
            "Hasil treatment rata-rata. Wajar untuk harga tersebut.",

            # Fasilitas (5)
            "Tempat cukup luas dan bersih.",
            "Parkiran bisa muat beberapa kendaraan.",
            "Interior salon sederhana tapi tertata rapi.",
            "AC cukup dingin untuk ruangan.",
            "Musik ambient standar yang menenangkan.",

            # Produk/Service (5)
            "Produk yang dipakai biasa saja.",
            "Kualitas treatment tergantung therapist yang serve.",
            "Ada yang bagus dan ada yang biasa saja.",
            "Tidak ada yang special tapi tidak mengecewakan.",
            "Pelayanan sesuai standar umum salon.",

            # Harga/Value (5)
            "Harga standar untuk kualitas standar.",
            "Tarif sama dengan salon lain di sekitar sini.",
            "Price match dengan kualitas yang diberikan.",
            "Tidak murah juga tidak terlalu mahal.",
            "Value for money cukup wajar untuk service ini.",
        ],
        'label': [
            # Positif - 20 total
            'positif', 'positif', 'positif', 'positif', 'positif',  # Facial 5
            'positif', 'positif', 'positif', 'positif',              # Nail Art 4
            'positif', 'positif', 'positif', 'positif',              # Creambath 4
            'positif', 'positif', 'positif', 'positif',              # Pelayanan 4
            'positif', 'positif', 'positif',                          # Kebersihan 3

            # Negatif - 20 total
            'negatif', 'negatif', 'negatif', 'negatif', 'negatif',  # Waiting Time 5
            'negatif', 'negatif', 'negatif', 'negatif', 'negatif',  # Pelayanan Buruk 5
            'negatif', 'negatif', 'negatif', 'negatif',              # Kebersihan Buruk 4
            'negatif', 'negatif', 'negatif',                          # Harga 3
            'negatif', 'negatif', 'negatif',                          # Produk/Mutu 3

            # Netral - 20 total
            'netral', 'netral', 'netral', 'netral', 'netral',        # Umum 5
            'netral', 'netral', 'netral', 'netral', 'netral',        # Fasilitas 5
            'netral', 'netral', 'netral', 'netral', 'netral',        # Produk/Service 5
            'netral', 'netral', 'netral', 'netral', 'netral',        # Harga/Value 5
        ]
    }

    df = pd.DataFrame(data)
    return df


def get_demo_dataset_info():
    """
    Get information about the demo dataset

    Returns:
        dict: Information about demo dataset
    """
    return {
        'source': 'demo',
        'total_rows': 60,
        'total_columns': 2,
        'text_column': 'teks_ulasan',
        'label_column': 'label',
        'sentiment_distribution': {
            'positif': 20,
            'negatif': 20,
            'netral': 20
        }
    }
