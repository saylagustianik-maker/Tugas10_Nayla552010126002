# main.py

# Mengambil fungsi dari modul utils
from utils import (
    tambah_mahasiswa,
    tampilkan_data,
    cari_tertinggi_terendah
)

# Menyimpan seluruh data mahasiswa
data_mahasiswa = []

print("=== PROGRAM SISTEM NILAI MAHASISWA ===")

# Input data mahasiswa
while True:
    nama = input("\nMasukkan nama mahasiswa: ")

    nilai1 = float(input("Masukkan nilai 1: "))
    nilai2 = float(input("Masukkan nilai 2: "))
    nilai3 = float(input("Masukkan nilai 3: "))

    # Memanggil fungsi untuk menyimpan data
    tambah_mahasiswa(
        data_mahasiswa, nama, nilai1, nilai2, nilai3
    )

    pilihan = input("Tambah mahasiswa lagi? (y/n): ")

    if pilihan.lower() != "y":
        break

# Menampilkan seluruh data
tampilkan_data(data_mahasiswa)

# Menampilkan nilai tertinggi dan terendah
cari_tertinggi_terendah(data_mahasiswa)