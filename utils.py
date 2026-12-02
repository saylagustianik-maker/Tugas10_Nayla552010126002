# utils.py

# Fungsi untuk menyimpan data mahasiswa
def tambah_mahasiswa(data_mahasiswa, nama, nilai1, nilai2, nilai3):
    mahasiswa = {
        "nama": nama,
        "nilai1": nilai1,
        "nilai2": nilai2,
        "nilai3": nilai3
    }

    data_mahasiswa.append(mahasiswa)


# Fungsi untuk menghitung rata-rata nilai
def hitung_rata_rata(mahasiswa):
    total = mahasiswa["nilai1"] + mahasiswa["nilai2"] + mahasiswa["nilai3"]
    return total / 3


# Fungsi untuk menentukan status kelulusan
def tentukan_status(rata_rata):
    if rata_rata >= 60:
        return "LULUS"
    else:
        return "TIDAK LULUS"


# Fungsi untuk menampilkan data mahasiswa
def tampilkan_data(data_mahasiswa):
    print("\n=== DATA NILAI MAHASISWA ===")

    for mahasiswa in data_mahasiswa:
        rata = hitung_rata_rata(mahasiswa)
        status = tentukan_status(rata)

        print("Nama:", mahasiswa["nama"])
        print("Rata-rata:", rata)
        print("Status:", status)
        print("----------------------")


# Fungsi mencari nilai tertinggi dan terendah
def cari_tertinggi_terendah(data_mahasiswa):
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
        return

    tertinggi = max(data_mahasiswa, key=hitung_rata_rata)
    terendah = min(data_mahasiswa, key=hitung_rata_rata)

    print("\n=== HASIL NILAI ===")
    print("Tertinggi:", tertinggi["nama"])
    print("Terendah:", terendah["nama"])