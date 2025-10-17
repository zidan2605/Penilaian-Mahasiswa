def input_nilai(prompt):
    """Meminta input nilai dari pengguna dengan validasi."""
    while True:
        s = input(prompt + " 📝 ")
        try:
            x = float(s)
        except ValueError:
            print("⚠️ Input nilai harus berupa angka. Silakan coba lagi.")
            continue
        if x < 0 or x > 100:
            print("⚠️ Nilai harus antara 0 sampai 100. Silakan coba lagi.")
            continue
        return x

def hitung_grade(akhir):
    """Menentukan grade berdasarkan nilai akhir."""
    if akhir >= 85:
        return 'A'
    elif akhir >= 70:
        return 'B'
    elif akhir >= 55:
        return 'C'
    elif akhir >= 40:
        return 'D'
    else:
        return 'E'

def main():
    print("=== 🎓 Program Hitung Nilai & Grade ===")

    nama = input("Masukkan nama 🙋: ").strip()
    if not nama:
        print("⚠️ Nama tidak boleh kosong.")
        return

    tugas = input_nilai("Masukkan nilai Tugas (0–80)")
    uts = input_nilai("Masukkan nilai UTS (0–90)")
    uas = input_nilai("Masukkan nilai UAS (0–100)")

    # Hitung nilai akhir
    akhir = 0.3 * tugas + 0.3 * uts + 0.4 * uas

    # Tentukan grade
    grade = hitung_grade(akhir)

    # Cetak hasil dengan emotikon
    print("\n✅ Hasil Perhitungan")
    print(f"Nama: {nama}")
    print(f"Nilai Akhir: {akhir:.2f}")
    print(f"Grade: {grade} {'🎉' if grade == 'A' else ''}")
    print("=============")

if __name__ == "__main__":
    main()