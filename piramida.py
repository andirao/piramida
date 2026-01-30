class Piramida:

    def __init__(self, tinggiPiramida):
        self.tinggi = tinggiPiramida
    
    def piramidaAtas(self):
        for x in range(self.tinggi):
            spasi = " " * x
            bintang = "*" * (2 * (self.tinggi - x) - 1)
            print(spasi + bintang)
    
    def piramidaBawah(self):
        for x in range(self.tinggi+1):
            spasi = " " * (self.tinggi-x)
            bintang = "*" * (2 * (x) - 1)
            print(spasi + bintang)

    
    def piramidaKiriAtas(self):
        for x in range (self.tinggi+1):
            y = (self.tinggi-x) * "*"
            print(f"{y}")
    
    def piramidaKananAtas(self):
        for x in range (self.tinggi+1):
            y = (self.tinggi-x) * "*"
            print(f"{y:>{self.tinggi}}")
    
    def piramidaKiriBawah(self):
        for x in range (self.tinggi+1):
            y = x * "*"
            print(f"{y}")

    def piramidaKananBawah(self):
        for x in range (self.tinggi+1):
            y = (x) * "*"
            print(f"{y:>{self.tinggi}}")
    
    
        
print("1. Piramida Atas\n2. Piramida Bawah\n3. Piramida Kiri Atas\n4. Piramida Kanan Atas\n5. Piramida Kiri Bawah\n6. Piramida Kanan Bawah")
opsi = int(input("Masukkan opsi: "))
tinggiPiramida = int(input("Masukkan tinggi piramida: "))

if opsi == 1:  
    Piramida(tinggiPiramida).piramidaAtas()
elif opsi == 2:
    Piramida(tinggiPiramida).piramidaBawah()
elif opsi == 3:
    Piramida(tinggiPiramida).piramidaKiriAtas()
elif opsi == 4:
    Piramida(tinggiPiramida).piramidaKananAtas()
elif opsi == 5:
    Piramida(tinggiPiramida).piramidaKiriBawah()
elif opsi == 6:
    Piramida(tinggiPiramida).piramidaKananBawah()
else:
    print("Masukkkan opsi yang valid.")