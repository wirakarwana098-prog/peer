def konversi_huruf(huruf):
    if huruf in ['A', 'a']:
        return 4.0
    elif huruf in ['B+', 'b+']:
        return 3.5
    elif huruf in ['B', 'b']:
        return 3.0
    elif huruf in ['C+', 'c+']:
        return 2.5
    elif huruf in ['C', 'c']:
        return 2.0
    elif huruf in ['D', 'd']:
        return 1.0
    elif huruf in ['E', 'e']:
        return 0.0
    else:
        print(0.0)
def hitung_ipk(jumlah_mk):
    tbobot = 0
    tsks = 0
    for i in range(jumlah_mk):
        print(f"\nMata Kuliah {i+1}")
        sks = int(input("Jumlah SKS: "))
        huruf = input("Huruf mutu (A, B+, B, C+, C, D, E): ")
        bobot = konversi_huruf(huruf)
        tbobot += bobot * sks
        tsks += sks
    ipk = tbobot / tsks
    return ipk
print("===== Hitungan IPK =====")
jumlah_mk = int(input("Jumlah mata kuliah: "))
ipk = hitung_ipk(jumlah_mk)
print(f"\nIPK Anda: {ipk}")