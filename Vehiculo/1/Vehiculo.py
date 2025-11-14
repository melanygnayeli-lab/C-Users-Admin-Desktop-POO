


class Vehiculo:
    '''
    clase que permite crear objeto vehiculo
    '''
    def __init__(self, marca:str, modelo:str, anio:int):
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__encender= True
        self.__apagado= False


    '''
     Encapsulamiento con property y setter
    '''
    @property
    def marca(self):
        return self.__marca

    @marca.setter
    def marca(self, nueva_marca):
        self.__marca = nueva_marca

    @property
    def modelo(self):
        return self.__modelo

    @modelo.setter
    def modelo(self, nuevo_modelo):
        self.__modelo = nuevo_modelo

    @property
    def anio(self):
        return self.__anio

    @anio.setter
    def anio(self, nuevo_anio):
        self.__anio = nuevo_anio
    '''
    Comportamiento
    '''

    def encender(self):
        self.__encender = True
    print(f"El vehiculo esta encendido")

    def apagado(self):
        self.__apagado =False
    print (f"El vehiculo esta apagado")

    def __str__(self):
        return f"vehiculo: {self.__dict__.__str__()}"


Vehiculo1= Vehiculo( "Yamaha", "R3",  2019)

print(Vehiculo1)
Vehiculo1.encender()
Vehiculo1.apagado()