class Motor:
    def __init__(self, tipo:str, potencia:int):
        self.__tipo = tipo
        self.__potencia = potencia
        self.__encender_motor= True
        self.__detener_motor= False

    @property
    def tipo(self):
        return self.__tipo
    @tipo.setter
    def tipo(self, nuevo_tipo):
        self.__tipo= nuevo_tipo

    @property
    def potencia(self):
        return self.__potencia
    @potencia.setter
    def potencia(self, nueva_potencia):
        self.__potencia = nueva_potencia

    def encender_motor(self):
        self.__encender = True
    print(f"se ha encendido el motor")

    def detener_motor(self):
        self.__detener = False
    print(f"se ha apagado el motor")

    def __str__(self):
        return f"Motor: {self.__dict__.__str__()}"


motor = Motor("Gasolina", 120)

print(motor)
motor.encender_motor()
motor.detener_motor()






