"""
class dator:
    def __init__(self, name, ip_adress, online = False):
        self.name = name
        self.ip_adress = ip_adress
        self.online = online

    def show_info(self):
        status = "Online" if self.online else "Offline"
        print(f"{self.name} ({self.ip_adress}) - {status}")

    def connect(self):
        self.online = True
        print(f"{self.name} Ansluten.")

    def disonnect(self):
        self.online = False
        print(f"{self.name} frånkopplad.")

dator1 = dator("server-1", "192.168.1.10", True)
dator2 = dator("Arbetsstation-2", "192.168.1.20")
dator3 = dator("Laptop", "192.168.1.30", True)

dator1.show_info()
dator2.show_info()
dator3.show_info()


dator2.connect()
dator3.disonnect()
dator1.show_info()
dator1.show_info()
dator2.show_info()
dator3.show_info()
"""

#2
class ljus:
    def __init__(self, name, is_on=False, brightness = 100):
        self.name = name
        self.is_on = is_on
        self.brightness = brightness

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def set_brightness(self, value):
        if 0 <= value <= 100:
            self.brightness = value
        else:
            print("Fel: ljusstyrka måste vara 0-100")

    def show_status(self):
        status = "På" if self.is_on else "Av"
        print (f"{self.name}: {status}, styrka {self.brightness}%")
lampa1 = ljus("Vardagsrum")
lampa2 = ljus("kök")

lampa1.turn_on()
lampa1.set_brightness(70)
lampa2.turn_on()
lampa2.set_brightness(30)

lampa1.show_status()
lampa2.show_status()

lampa1.turn_off()
lampa1.show_status()

lampa2.set_brightness(160)