#1-misol
# 1. Kitob
class Kitob:
    def __init__(self, nomi, muallif, sahifa):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa = sahifa

    def info(self):
        print(self.nomi, self.muallif, self.sahifa)

Kitob("O‘tkan kunlar", "Abdulla Qodiriy", 300).info()
Kitob("Alkimyogar", "Paulo Coelho", 200).info()


# 2. Talaba
class Talaba:
    def __init__(self, ism, yosh, kurs):
        self.ism = ism
        self.yosh = yosh
        self.kurs = kurs

    def info(self):
        print(self.ism, self.yosh, self.kurs)

Talaba("Ali", 20, 2).info()
Talaba("Vali", 22, 3).info()


# 3.-misol
class Telefon:
    def __init__(self, model, rang, narx):
        self.model = model
        self.rang = rang
        self.narx = narx

    def info(self):
        print(self.model, self.rang, self.narx)

Telefon("iPhone 13", "qora", 1200).info()
Telefon("Samsung S21", "oq", 900).info()


# 4-misol
class Mashina:
    def __init__(self, marka, rang, yil):
        self.marka = marka
        self.rang = rang
        self.yil = yil

    def info(self):
        print(self.marka, self.rang, self.yil)

Mashina("Cobalt", "oq", 2022).info()
Mashina("Malibu", "qora", 2023).info()


# 5-misol
class Xodim:
    def __init__(self, ism, lavozim, maosh):
        self.ism = ism
        self.lavozim = lavozim
        self.maosh = maosh

    def info(self):
        print(self.ism, self.lavozim, self.maosh)

Xodim("Ali", "Dasturchi", 1000).info()
Xodim("Vali", "Manager", 1500).info()
