# Fayl nomi: totti_class.py

class Totti:
    def __init__(self, ism, yosh, rang):
        """To‘tining atributlarini o‘rnatadi."""
        self.ism = ism
        self.yosh = yosh
        self.rang = rang

    def gapir(self):
        """Foydalanuvchidan so‘z olib, uni takrorlaydi."""
        soz = input(f"{self.ism}ga biror so‘z ayting: ")
        print(f"{self.ism} dedi: '{soz}!'" )

    def uch(self):
        """To‘tining uchishini ifodalaydi."""
        print(f"{self.ism} qanot qoqmoqda... 🕊️ ({self.rang} rangli to‘ti uchmoqda!)")


# Sinov uchun obyekt yaratamiz:
if __name__ == "__main__":
    totti1 = Totti("Kesha", 2, "yashil")
    print(f"To‘ti haqida ma’lumot:\nIsm: {totti1.ism}\nYoshi: {totti1.yosh}\nRangi: {totti1.rang}\n")

    totti1.gapir()
    totti1.uch()


# Fayl nomi: mashina_class.py

class Mashina:
    def __init__(self, marka, model, tezlik=0):
        """Mashina atributlarini o‘rnatadi."""
        self.marka = marka
        self.model = model
        self.tezlik = max(0, tezlik)  # manfiy bo‘lmasligi uchun

    def tezlash(self):
        """Tezlikni 10 taga oshiradi."""
        self.tezlik += 10
        print(f"{self.marka} {self.model} tezlashmoqda. Hozirgi tezlik: {self.tezlik} km/soat")

    def __str__(self):
        """Mashina haqida to‘liq ma’lumot."""
        return f"Nomi: {self.marka}, Model: {self.model}, Tezligi: {self.tezlik} km/soat"


# Sinov uchun:
if __name__ == "__main__":
    mashina1 = Mashina("BMW", "M5", 0)
    print(mashina1)

    for _ in range(10):  # 10 marta tezlash (0 dan 100 gacha)
        mashina1.tezlash()

    print(f"Yakuniy tezlik: {mashina1.tezlik} km/soat")
