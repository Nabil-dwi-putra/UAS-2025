from inputdata import input_data
from prosesdata import hitung_gaji
from cetakdata import cetak

nama, jenis, hari_masuk, hari_tidak_masuk = input_data()
gaji = hitung_gaji(jenis, hari_masuk, hari_tidak_masuk)

if gaji is None:
    print("Jenis karyawan tidak diketahui")
else:
    cetak(nama, gaji)
