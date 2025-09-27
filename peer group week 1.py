arr = ['a', 'b', 'c', 'd']
i = 0
jumlah_SKS = input('jumlah : ')
while i < len(arr) and jumlah_SKS:
    jumlah = 'mata kuliah' + str(i) + input('= ')
    print("Mata kuliah" + str(i) + " = " + jumlah)
    i+=1