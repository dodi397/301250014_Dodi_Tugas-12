# Sistem Manajemen Nilai Mahasiswa
# Program ini menggunakan bahasa Python murni untuk mengelola data mahasiswa.
# Data disimpan dalam list of dictionaries, dan dapat disimpan/baca dari file CSV.

import csv  # Library untuk menangani file CSV
import os   # Library untuk operasi file sistem (opsional, digunakan untuk cek keberadaan file)

# Nama file CSV untuk menyimpan data
FILE_CSV = "data_mahasiswa.csv"

# List untuk menyimpan data mahasiswa
data_mahasiswa = []

# Fungsi untuk membaca data dari file CSV saat program dimulai
def baca_data_dari_csv():
    global data_mahasiswa
    if os.path.exists(FILE_CSV):  # Cek apakah file CSV ada
        with open(FILE_CSV, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            data_mahasiswa = list(reader)  # Baca semua baris ke list of dict
            # Konversi nilai string ke float untuk perhitungan
            for mahasiswa in data_mahasiswa:
                mahasiswa['tugas'] = float(mahasiswa['tugas'])
                mahasiswa['uts'] = float(mahasiswa['uts'])
                mahasiswa['uas'] = float(mahasiswa['uas'])
                mahasiswa['rata_rata'] = float(mahasiswa['rata_rata'])
        print("Data berhasil dimuat dari file CSV.")
    else:
        print("File CSV tidak ditemukan. Memulai dengan data kosong.")

# Fungsi untuk menyimpan data ke file CSV
def simpan_ke_csv():
    with open(FILE_CSV, mode='w', newline='') as file:
        fieldnames = ['nama', 'tugas', 'uts', 'uas', 'rata_rata']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()  # Tulis header
        writer.writerows(data_mahasiswa)  # Tulis semua data
    print("Data berhasil disimpan ke file CSV.")

# Fungsi untuk menambah data mahasiswa
def tambah_data():
    print("\n--- Tambah Data Mahasiswa ---")
    nama = input("Masukkan nama mahasiswa: ").strip()
    if not nama:  # Validasi nama tidak kosong
        print("Nama tidak boleh kosong!")
        return
    
    try:
        tugas = float(input("Masukkan nilai tugas (0-100): "))
        uts = float(input("Masukkan nilai UTS (0-100): "))
        uas = float(input("Masukkan nilai UAS (0-100): "))
        # Validasi nilai dalam rentang 0-100
        if not (0 <= tugas <= 100 and 0 <= uts <= 100 and 0 <= uas <= 100):
            print("Nilai harus antara 0 dan 100!")
            return
    except ValueError:
        print("Nilai harus berupa angka!")
        return
    
    # Hitung rata-rata otomatis
    rata_rata = (tugas + uts + uas) / 3
    # Tambahkan ke list
    data_mahasiswa.append({
        'nama': nama,
        'tugas': tugas,
        'uts': uts,
        'uas': uas,
        'rata_rata': round(rata_rata, 2)  # Bulatkan ke 2 desimal
    })
    print(f"Data mahasiswa '{nama}' berhasil ditambahkan.")

# Fungsi untuk menampilkan semua data dalam bentuk tabel
def tampilkan_data():
    print("\n--- Data Mahasiswa ---")
    if not data_mahasiswa:
        print("Tidak ada data mahasiswa.")
        return
    
    # Header tabel
    print(f"{'Nama':<20} {'Tugas':<10} {'UTS':<10} {'UAS':<10} {'Rata-rata':<10}")
    print("-" * 60)
    # Isi tabel
    for mahasiswa in data_mahasiswa:
        print(f"{mahasiswa['nama']:<20} {mahasiswa['tugas']:<10.2f} {mahasiswa['uts']:<10.2f} {mahasiswa['uas']:<10.2f} {mahasiswa['rata_rata']:<10.2f}")

# Fungsi untuk mencari data berdasarkan nama
def cari_data():
    print("\n--- Cari Data Mahasiswa ---")
    nama_cari = input("Masukkan nama yang dicari: ").strip().lower()
    if not nama_cari:
        print("Nama tidak boleh kosong!")
        return
    
    hasil = [m for m in data_mahasiswa if nama_cari in m['nama'].lower()]
    if hasil:
        print(f"{'Nama':<20} {'Tugas':<10} {'UTS':<10} {'UAS':<10} {'Rata-rata':<10}")
        print("-" * 60)
        for mahasiswa in hasil:
            print(f"{mahasiswa['nama']:<20} {mahasiswa['tugas']:<10.2f} {mahasiswa['uts']:<10.2f} {mahasiswa['uas']:<10.2f} {mahasiswa['rata_rata']:<10.2f}")
    else:
        print("Data mahasiswa tidak ditemukan.")

# Fungsi utama untuk menjalankan menu
def main():
    baca_data_dari_csv()  # Baca data saat program dimulai
    while True:
        print("\n=== Sistem Manajemen Nilai Mahasiswa ===")
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Cari Data")
        print("4. Simpan ke CSV")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ").strip()
        
        if pilihan == '1':
            tambah_data()
        elif pilihan == '2':
            tampilkan_data()
        elif pilihan == '3':
            cari_data()
        elif pilihan == '4':
            simpan_ke_csv()
        elif pilihan == '5':
            print("Terima kasih telah menggunakan program ini.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih 1-5.")

# Jalankan program
if __name__ == "__main__":
    main()
    