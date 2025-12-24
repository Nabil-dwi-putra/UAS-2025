def hitung_gaji(jenis, hari_masuk, hari_tidak_masuk):
    if jenis == "harian":
        return hari_masuk * 60000

    elif jenis == "kontrak":
        total = hari_masuk * 70000 + 300000

    elif jenis == "tetap":
        total = hari_masuk * 80000 + 500000

    else:
        return None

    if hari_tidak_masuk == 1:
        total *= 0.75
    elif hari_tidak_masuk == 2:
        total *= 0.50
    elif hari_tidak_masuk == 3:
        total *= 0.25

    return total
