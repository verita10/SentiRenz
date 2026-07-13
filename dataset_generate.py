import pandas as pd
import random
import os

OUTPUT_DIR = r"C:\Users\ACER\Documents\Project\SentiRenz"
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "dataset_sentirenz_10000.csv"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ==================================================
# SERVICES
# ==================================================

layanan = [
    "facial", "facial whitening", "facial acne", "facial treatment",
    "creambath", "creambath herbal", "creambath premium",
    "nail art", "nail art design", "nail polish",
    "foot spa", "foot care", "foot massage",
    "body scrub", "body treatment", "body massage",
    "peeling", "chemical peeling",
    "mikrodermabrasi", "dermabrasion",
    "threading", "waxing", "hair removal",
    "eyelash extension", "lash treatment",
    "hair spa", "hair treatment",
    "manicure", "pedicure", "gel nails"
]

# ==================================================
# POSITIVE SENTIMENTS
# ==================================================

positif_awal = [
    "sangat puas", "puas sekali", "super puas", "amat puas",
    "senang banget", "sangat senang", "extremely happy",
    "recommended", "very recommended", "must try",
    "mantap", "mantap jiwa", "keren", "bagus sekali",
    "bagus banget", "luar biasa", "istimewa",
    "pelayanannya memuaskan", "pelayanan terbaik", "layanan prima",
    "staff ramah", "staff profesional", "staff sabar", "staff helpful",
    "hasilnya bagus", "hasilnya sempurna", "hasil maksimal",
    "worth it", "value for money", "tidak sesal",
    "top banget", "nomor satu", "terbaik",
    "salon favorit saya", "favorit saya", "pilihan terbaik",
    "memuaskan sekali", "kepuasan maksimal",
    "akan datang lagi", "akan balik lagi", "akan rekomendasi ke teman",
    "terjangkau", "harga pas", "sesuai harga",
    "cepat selesai", "proses cepat", "efisien",
    "aman", "higienis", "bersih", "rapi",
    "profesional", "berpengalaman", "ahli",
    "nyaman", "santai", "relaksasi", "menenangkan"
]

positif_lanjut_satu = [
    "untuk facial hasil kulit jadi cerah",
    "untuk nail art design-nya unik dan rapi",
    "untuk creambath aromanya enak dan relaxing",
    "untuk waxing tidak sakit dan hasil bersih",
    "untuk eyelash extension terlihat natural",
    "untuk peeling kulit terasa smooth",
    "untuk foot spa kaki jadi ringan",
    "untuk body massage badan jadi segar",
    "untuk hair treatment rambut lebih sehat",
    "untuk pedicure desain cantik dan awet",
    "untuk manicure hasil rapi dan bertahan lama",
    "untuk threading hasil tegas dan rapi",
    "dengan hasil yang memuaskan dan tahan lama",
    "dengan kualitas yang prima dan profesional",
    "dengan harga yang sangat terjangkau",
    "dengan fasilitas yang lengkap dan modern",
    "dengan terapis yang berpengalaman dan sabar"
]

positif_emosi = [
    "😊", "😍", "🥰", "😄", "👍", "❤️", "✨", "🌟", "💯"
]

# ==================================================
# NEGATIVE SENTIMENTS
# ==================================================

negatif_awal = [
    "kecewa sekali", "sangat kecewa", "extremely disappointed",
    "kurang puas", "tidak puas", "sangat tidak puas",
    "tidak sesuai harapan", "mengecewakan", "buruk",
    "pelayanannya lambat", "pelayanan buruk", "layanan jelek",
    "staff kurang ramah", "staff tidak profesional", "staff tidak helpful",
    "mahal", "terlalu mahal", "harga tidak sesuai",
    "nunggu lama", "waktu tunggu lama", "antri terlalu lama",
    "hasilnya kurang bagus", "hasil jelek", "hasil tidak sempurna",
    "tidak rekomendasi", "jangan datang", "waste of money",
    "pengalaman buruk", "kecil hati", "tidak puas hati",
    "kurang memuaskan", "sangat mengecewakan",
    "tidak akan balik", "tidak akan datang lagi", "tidak akan recommend",
    "tidak higienis", "tempat kurang bersih", "alat tidak steril",
    "tidak aman", "berbahaya", "sembarangan",
    "tidak nyaman", "lama", "melelahkan",
    "hasil tidak tahan lama", "result tidak bertahan", "cepat fade",
    "tidak sesuai", "beda dengan iklan", "misleading"
]

negatif_lanjut = [
    "saat facial kulitnya jadi iritasi",
    "saat nail art warnanya cepat mengelupas",
    "saat creambath rambutnya jadi kering",
    "saat waxing hasilnya tidak bersih",
    "saat eyelash extension terasa tidak natural",
    "saat peeling kulit jadi sensitif",
    "saat foot spa kaki masih pegal",
    "saat body massage malah jadi sakit",
    "saat hair treatment rambut jadi kusam",
    "saat pedicure design cepat luntur",
    "karena alat tidak steril dan tidak higienis",
    "karena terapis kurang berpengalaman",
    "karena fasilitas yang sangat minimal",
    "karena harga tidak sesuai dengan kualitas",
    "karena hasil tidak bertahan lama",
    "karena tidak sesuai dengan request saya",
    "karena layanan sangat mengecewakan",
    "karena tempat kurang terawat dan kotor",
    "karena terapis tidak sabar dan galak",
    "dengan hasil yang sangat mengecewakan"
]

negatif_emosi = [
    "😔", "😞", "😒", "😤", "👎", "💔", "😠", "😡", "😤"
]

# ==================================================
# NEUTRAL SENTIMENTS
# ==================================================

netral_awal = [
    "biasa saja", "cukup baik", "lumayan", "standar",
    "tidak ada yang spesial", "oke", "so so",
    "cukup memuaskan", "normal seperti salon lain",
    "acceptable", "tidak buruk tidak bagus",
    "average", "bisa diterima", "lumayan lah",
    "masa iya segitu aja", "cukup dengan harga segini",
    "seperti biasa", "standar salon"
]

netral_lanjut = [
    "untuk facial result biasa aja seperti salon lain",
    "untuk nail art desain simple tidak terlalu menarik",
    "untuk creambath aroma dan hasil standar",
    "untuk waxing bersih tapi sakit",
    "untuk eyelash extension natural tapi tipis",
    "untuk peeling efektif tapi terasa mengganggu",
    "untuk foot spa cukup menyenangkan",
    "untuk body massage lumayan menenangkan",
    "untuk hair treatment cukup membantu",
    "untuk pedicure tidak ada yang istimewa",
    "untuk manicure hasil biasa saja",
    "dengan harga yang cukup terjangkau",
    "dengan fasilitas yang standar",
    "dengan terapis yang cukup baik",
    "dengan waktu tunggu tidak terlalu lama",
    "cukup dengan apa yang didapatkan",
    "tidak terlalu memuaskan tapi tidak mengecewakan"
]

# ==================================================
# TRANSITIONS
# ==================================================

transisi_positif = [
    "dan juga", "selain itu", "plus", "lagi pula",
    "pun", "lebih-lebih lagi", "tambahan", "yang terbaik"
]

transisi_negatif = [
    "ditambah lagi", "lagi pula", "plus", "semakin parah",
    "bahkan", "yang lebih parah", "juga", "tidak hanya itu"
]

# ==================================================
# ADDITIONAL POSITIVE ELEMENTS
# ==================================================

kelebihan_positif = [
    "tempat bersih dan terawat", "tempat nyaman dan homey",
    "ruangan wangi dan fresh", "alat lengkap dan modern",
    "staff profesional dan berpengalaman", "pelayanan cepat dan tanggap",
    "harga terjangkau dan kompetitif", "hasil tahan lama dan awet",
    "hasil rapi dan detail", "suasana nyaman dan santai",
    "proses higienis", "terapis berpengalaman", "lokasi strategis",
    "parkir luas", "fasilitas modern", "AC dingin", "musik enak"
]

# ==================================================
# ADDITIONAL NEGATIVE ELEMENTS
# ==================================================

kekurangan_negatif = [
    "tempat kurang bersih", "antri lama", "harga terlalu mahal",
    "pelayanan lambat", "hasil kurang rapi", "staff kurang profesional",
    "alat kurang lengkap", "ruangan sempit", "kurang nyaman",
    "tidak higienis", "hasil tidak tahan", "tidak sesuai request",
    "terapis tidak sabar", "fasilitas minimal", "lokasi susah dijangkau",
    "parkir terbatas", "AC tidak dingin", "alat tidak steril", "sulit booking"
]

# ==================================================
# CASUAL WORDS
# ==================================================

gaul_positif = [
    "bgt", "banget", "nih", "dong", "deh", "sih",
    "udh", "udah", "aja", "lah", "ya", "yah",
    "emang", "tuh", "kok"
]

gaul_negatif = [
    "bgt", "banget", "nih", "dong", "deh", "sih",
    "udh", "udah", "aja", "lah", "ya", "yah", "jangan banget"
]

# ==================================================
# ADDITIONAL CLOSING PHRASES
# ==================================================

penutup_positif = [
    "Sangat merekomendasikan!",
    "Harus coba!",
    "Jangan ragu untuk datang!",
    "Pasti akan balik lagi!",
    "Teman-teman harus tahu!",
    "Layanan terbaik!",
    "5 dari 5 bintang!",
    "Salah satu pilihan terbaik!"
]

penutup_negatif = [
    "Tidak akan pernah balik.",
    "Jangan sampai terjebak!",
    "Lebih baik cari yang lain.",
    "Uang terbuang percuma.",
    "Sangat menyesal datang.",
    "Kecewa berat!",
    "Tidak rekomendasi sama sekali."
]

penutup_netral = [
    "Cukup untuk dicoba.",
    "Tidak ada salahnya mencoba.",
    "Silakan jika ingin mencoba.",
    "Bisa menjadi pilihan alternatif.",
    "Tergantung ekspektasi Anda."
]

# ==================================================
# TYPO GENERATOR
# ==================================================

def typo(word):
    """Add realistic typos to make dataset more realistic"""
    chance = random.random()
    
    if chance < 0.1 and len(word) > 3:
        # Missing character
        idx = random.randint(0, len(word) - 1)
        return word[:idx] + word[idx+1:]
    
    if chance < 0.15 and len(word) > 3:
        # Double character
        idx = random.randint(0, len(word) - 1)
        return word[:idx] + word[idx] + word[idx:]
    
    if chance < 0.20 and len(word) > 3:
        # Swap characters
        idx = random.randint(0, len(word) - 2)
        return word[:idx] + word[idx+1] + word[idx] + word[idx+2:]
    
    return word

# ==================================================
# GENERATOR POSITIF
# ==================================================

def generate_positive():
    """Generate positive review"""
    kalimat = []
    
    # Main positive statement
    kalimat.append(random.choice(positif_awal))
    
    # Service context
    kalimat.append("untuk")
    kalimat.append(random.choice(layanan))
    
    # Positive details
    if random.random() < 0.7:
        kalimat.append(random.choice(positif_lanjut_satu))
    
    # Additional positive element
    if random.random() < 0.6:
        kalimat.append(random.choice(transisi_positif))
        kalimat.append(random.choice(kelebihan_positif))
    
    # Casual word
    if random.random() < 0.5:
        kalimat.append(random.choice(gaul_positif))
    
    # Emoji
    if random.random() < 0.4:
        kalimat.append(random.choice(positif_emosi))
    
    # Closing phrase
    if random.random() < 0.3:
        kalimat.append(random.choice(penutup_positif))
    
    teks = " ".join(kalimat)
    
    # Add typos occasionally
    if random.random() < 0.15:
        words = teks.split()
        if len(words) > 0:
            idx = random.randint(0, len(words) - 1)
            words[idx] = typo(words[idx])
            teks = " ".join(words)
    
    return teks.strip()

# ==================================================
# GENERATOR NEGATIF
# ==================================================

def generate_negative():
    """Generate negative review"""
    kalimat = []
    
    # Main negative statement
    kalimat.append(random.choice(negatif_awal))
    
    # Context
    kalimat.append("saat")
    kalimat.append(random.choice(layanan))
    
    # Negative details
    if random.random() < 0.7:
        kalimat.append(random.choice(negatif_lanjut))
    else:
        kalimat.append(random.choice(kekurangan_negatif))
    
    # Additional negative element
    if random.random() < 0.5:
        kalimat.append(random.choice(transisi_negatif))
        kalimat.append(random.choice(kekurangan_negatif))
    
    # Casual word
    if random.random() < 0.4:
        kalimat.append(random.choice(gaul_negatif))
    
    # Emoji
    if random.random() < 0.3:
        kalimat.append(random.choice(negatif_emosi))
    
    # Closing phrase
    if random.random() < 0.2:
        kalimat.append(random.choice(penutup_negatif))
    
    teks = " ".join(kalimat)
    
    # Add typos occasionally
    if random.random() < 0.15:
        words = teks.split()
        if len(words) > 0:
            idx = random.randint(0, len(words) - 1)
            words[idx] = typo(words[idx])
            teks = " ".join(words)
    
    return teks.strip()

# ==================================================
# GENERATOR NETRAL
# ==================================================

def generate_neutral():
    """Generate neutral review"""
    kalimat = []
    
    # Main neutral statement
    kalimat.append(random.choice(netral_awal))
    
    # Context
    if random.random() < 0.7:
        kalimat.append(random.choice(netral_lanjut))
    else:
        kalimat.append(f"untuk {random.choice(layanan)}")
    
    # Additional comment
    if random.random() < 0.4:
        if random.random() < 0.5:
            kalimat.append(random.choice(kelebihan_positif))
        else:
            kalimat.append(random.choice(kekurangan_negatif))
    
    # Casual word
    if random.random() < 0.3:
        kalimat.append(random.choice(gaul_positif))
    
    # Closing phrase
    if random.random() < 0.2:
        kalimat.append(random.choice(penutup_netral))
    
    teks = " ".join(kalimat)
    
    # Add typos occasionally
    if random.random() < 0.1:
        words = teks.split()
        if len(words) > 0:
            idx = random.randint(0, len(words) - 1)
            words[idx] = typo(words[idx])
            teks = " ".join(words)
    
    return teks.strip()

# ==================================================
# MEMBUAT DATASET
# ==================================================

print("Generating 10,000 high-quality reviews...")
print()

data = []

# Generate positive reviews (6000 = 60%)
print("Generating positive reviews...", end=" ", flush=True)
for _ in range(6000):
    data.append({
        "teks_ulasan": generate_positive(),
        "label": "positif"
    })
print("✓")

# Generate negative reviews (2500 = 25%)
print("Generating negative reviews...", end=" ", flush=True)
for _ in range(2500):
    data.append({
        "teks_ulasan": generate_negative(),
        "label": "negatif"
    })
print("✓")

# Generate neutral reviews (1500 = 15%)
print("Generating neutral reviews...", end=" ", flush=True)
for _ in range(1500):
    data.append({
        "teks_ulasan": generate_neutral(),
        "label": "netral"
    })
print("✓")

# Shuffle data
print("Shuffling data...", end=" ", flush=True)
random.shuffle(data)
print("✓")

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
print("Saving to CSV...", end=" ", flush=True)
df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)
print("✓")

print()
print("=" * 70)
print("DATASET SENTIRENZ 10,000 REVIEWS - GENERATED SUCCESSFULLY")
print("=" * 70)
print()
print("📍 Output Location:")
print(f"   {OUTPUT_FILE}")
print()
print("📊 Dataset Distribution:")
print(f"   Positif : {(df['label'] == 'positif').sum():6d} ({(df['label'] == 'positif').sum()/len(df)*100:5.1f}%)")
print(f"   Negatif : {(df['label'] == 'negatif').sum():6d} ({(df['label'] == 'negatif').sum()/len(df)*100:5.1f}%)")
print(f"   Netral  : {(df['label'] == 'netral').sum():6d} ({(df['label'] == 'netral').sum()/len(df)*100:5.1f}%)")
print()
print(f"📈 Total Reviews: {len(df):d}")
print(f"📝 Sample Reviews:")
for i in range(3):
    print(f"   [{i+1}] {df.iloc[i]['label'].upper():7s} - {df.iloc[i]['teks_ulasan'][:60]}...")
print()
print("=" * 70)
print("✓ Ready for training and classification!")
print("=" * 70)

random.shuffle(data)

df = pd.DataFrame(data)

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("=" * 60)
print("DATASET SENTIRENZ BERHASIL DIBUAT")
print("=" * 60)
print("Lokasi:")
print(OUTPUT_FILE)
print()
print("Distribusi Label:")
print(df["label"].value_counts())
print()
print("Total Data:")
print(len(df))
print("=" * 60)