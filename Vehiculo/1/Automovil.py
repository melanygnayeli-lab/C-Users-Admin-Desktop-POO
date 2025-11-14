'''
Clase Hija 1: Automovil
'''


from Vehiculo import Vehiculo


class Automovil(Vehiculo):
    def __init__(self, marca:str, modelo: str, anio= int, num_puertas=int):
        super().__init__(marca=marca, modelo=modelo, anio=anio)

        self._num_puertas = num_puertas
        self.__abrir_maletero= True
        self.__tocar_claxon= True


    @property
    def num_puertas(self):
        return self._num_puertas

    @num_puertas.setter
    def num_puertas(self, nuevas_puertas):
        self._num_puertas = nuevas_puertas

    '''
    Comportamiento
    '''

    def abrir_maletero(self):
        self.__maletero= True
        print(f"El maletero se abrio")

    def tocar_claxon(self):
        self.__claxon= True
        print(f"Tocarón el claxon")

    def __str__(self):
        return f"Automovil: {self.__dict__.__str__()}"

auto1 = Automovil("Toyota", "Corolla", 2020)


print(auto1)
auto1.abrir_maletero()
auto1.tocar_claxon()





