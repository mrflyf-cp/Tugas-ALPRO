# ========================================
# SISTEM PENILAIAN MAHASISWA
# Dibuat untuk Tugas Pengganti Kuis
# Mata Kuliah: Algoritma Pemrograman
# Dosen: Mohamad Hilmy Zhafrani, S.Kom., M.T.I.
# ========================================

def main():
    """
    Program untuk menghitung rata-rata nilai mahasiswa
    dari 5 mata kuliah dan menentukan grade akhir
    """
    
    # Header program
    print("=" * 50)
    print("          SISTEM PENILAIAN MAHASISWA")
    print("=" * 50)
    print()
    
    # INPUT - Data mahasiswa
    print("--- Input Data Mahasiswa ---")
    nim = input("Masukkan NIM        : ")
    nama = input("Masukkan Nama       : ")
    print()
    
    # Inisialisasi variabel
    nilai = []  # Array untuk menyimpan nilai
    total = 0   # Total nilai untuk menghitung rata-rata
    
    # LOOP - Perulangan input nilai untuk 5 mata kuliah
    print("--- Input Nilai Mata Kuliah ---")
    for i in range(1, 6):
        while True:
            try:
                # Input nilai dengan validasi
                n = float(input(f"Masukkan nilai mata kuliah ke-{i} (0-100): "))
                
                # IF - Percabangan untuk validasi input
                if 0 <= n <= 100:
                    nilai.append(n)
                    total += n
                    break
                else:
                    print("⚠️  Nilai harus antara 0-100! Silakan input ulang.")
            except ValueError:
                print("⚠️  Input tidak valid! Harap masukkan angka.")
    
    print()
    
    # PROSES - Hitung rata-rata
    rata_rata = total / 5
    
    # IF - Percabangan untuk menentukan grade berdasarkan rata-rata
    if rata_rata >= 85:
        grade = 'A'
        keterangan = "Sangat Baik"
    elif rata_rata >= 70:
        grade = 'B'
        keterangan = "Baik"
    elif rata_rata >= 60:
        grade = 'C'
        keterangan = "Cukup"
    else:
        grade = 'D'
        keterangan = "Kurang"
    
    # IF - Percabangan untuk menentukan status kelulusan
    if grade == 'D':
        status = "❌ TIDAK LULUS"
    else:
        status = "✅ LULUS"
    
    # OUTPUT - Tampilkan hasil penilaian
    print("=" * 50)
    print("              HASIL PENILAIAN")
    print("=" * 50)
    print(f"NIM             : {nim}")
    print(f"Nama            : {nama}")
    print("-" * 50)
    print("Detail Nilai:")
    for i, n in enumerate(nilai, 1):
        print(f"  Mata Kuliah {i} : {n:.2f}")
    print("-" * 50)
    print(f"Rata-rata       : {rata_rata:.2f}")
    print(f"Grade           : {grade}")
    print(f"Keterangan      : {keterangan}")
    print(f"Status          : {status}")
    print("=" * 50)
    print()
    
    # Pesan tambahan
    if status == "✅ LULUS":
        print("🎉 Selamat! Anda dinyatakan LULUS.")
    else:
        print("📚 Tingkatkan belajar Anda untuk semester berikutnya.")
    print()

# Fungsi untuk menjalankan program berulang
def run_program():
    """
    Fungsi untuk menjalankan program dengan opsi mengulang
    """
    while True:
        main()
        
        # Tanya apakah ingin input data lagi
        ulang = input("Apakah ingin menginput data mahasiswa lain? (y/n): ")
        if ulang.lower() != 'y':
            print("\n✨ Terima kasih telah menggunakan Sistem Penilaian Mahasiswa!")
            print("Program selesai.\n")
            break
        print("\n")

# Main program execution
if __name__ == "__main__":
    run_program()
