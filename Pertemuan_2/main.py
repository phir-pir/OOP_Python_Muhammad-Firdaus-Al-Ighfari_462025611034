class Hewan:
    def __init__(self, nama, jenis, umur):
        self.nama = nama
        self.jenis = jenis
        self.umur = umur


hewan1 = Hewan("Tom", "Kucing", 2)
hewan2 = Hewan("Doge", "Anjing", 4)

print("Hewan 1")
print("Nama  :", hewan1.nama)
print("Jenis :", hewan1.jenis)
print("Umur  :", hewan1.umur)

print("\nHewan 2")
print("Nama  :", hewan2.nama)
print("Jenis :", hewan2.jenis)
print("Umur  :", hewan2.umur)