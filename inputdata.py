def input_data():
    nama = input("Nama Karyawan: ")
    jenis = input("Jenis Karyawan (harian/kontrak/tetap): ").lower()
    hari_masuk = int(input("Hari Masuk: "))
    hari_tidak_masuk = int(input("Hari Tidak Masuk: "))
    return nama, jenis, hari_masuk, hari_tidak_masuk
