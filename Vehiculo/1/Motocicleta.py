

from Vehiculo import Vehiculo
'''
Clase Hija 2: Motocicleta
'''

class Motocicleta(Vehiculo):
    def __init__(self, marca:str, modelo:str, anio:int, cilindraje:int):
        super().__init__(marca=marca, modelo=modelo, anio=anio)
        self.__cilindraje = cilindraje
        self.__hacer_caballito= False
        self.__patada_arranque= False


    @property
    def cilindraje(self):
        return self.__cilindraje

    @cilindraje.setter
    def cilindraje(self, nuevo_cilindraje):
        self.__cilindraje = nuevo_cilindraje

    def hacer_caballito(self):
        self.__maletero= True
    print(f" se ha hecho caballido")

    def patada_arranque(self):
        self.__arranque= True
    print(f" se ha usado el arraque")

    def __str__(self):
        return f"motocicleta: {self.__dict__.__str__()}"

moto1= Motocicleta("Yamaha", "R3", 2019, 300)

print(moto1)
moto1.hacer_caballito()
moto1.patada_arranque()






