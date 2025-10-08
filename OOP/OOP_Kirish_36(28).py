class Talaba:
    def __init__(self,ism,familiya,yili):
        self.ism=ism
        self.familiya=familiya
        self.yili=yili
    def get_name(self):
        return self.ism
    def get_age(self,yil):
        return yil- self.yili
    def tanishtir(self):
        return f"Ismim {self.ism}"
talaba1 = Talaba("Anvar","Mamatov",1993)



#print(talaba1.get_age(2025))