class A:
    def __init__(self):
        print("Constructor A")

    def info(self):
        print("Metode dari kelas A")


class B(A):
    def __init__(self):
        super().__init__()
        print("Constructor B")

    def info(self):
        super().info()
        print("Metode dari kelas B")


class C(A):
    def __init__(self):
        super().__init__()
        print("Constructor C")

    def info(self):
        super().info()
        print("Metode dari kelas C")


class D(B, C):
    def __init__(self):
        super().__init__()
        print("Constructor D")

    def info(self):
        super().info()
        print("Metode dari kelas D")


obj = D()

print("\n=== Output Method ===")
obj.info()

print("\n=== MRO (Method Resolution Order) ===")
print(D.__mro__)