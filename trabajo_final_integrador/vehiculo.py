import abc

class Vehiculo(abc.ABC):

    ESTADO_DISPONIBLE_ID = 1
    ESTADO_VENDIDO_ID = 2
    ESTADO_BAJA_ID = 3

    def __init__(self, numeroId, marca, modelo, anio, sucursalId, estadoId):
        self.__numeroId = numeroId
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__sucursalId = sucursalId
        self.__estadoId = estadoId

    def establecerNumeroId(self, numeroId):
        self.__numeroId = numeroId

    def establecerMarca(self, marca):
        self.__marca = marca

    def establecerModelo(self, modelo):
        self.__modelo = modelo

    def establecerAnio(self, anio):
        self.__anio = anio

    def establecerSucursalId(self, sucursalId):
        self.__sucursalId = sucursalId

    def establecerEstadoId(self, estadoId):
        self.__estadoId = estadoId

    def obtenerNumeroId(self):
        return self.__numeroId

    def obtenerMarca(self):
        return self.__marca

    def obtenerModelo(self):
        return self.__modelo

    def obtenerAnio(self):
        return self.__anio

    def obtenerSucursalId(self):
        return self.__sucursalId

    def obtenerEstadoId(self):
        return self.__estadoId

    @abc.abstractmethod
    def __str__(self):
        pass

    # Consigna 5:
    def __eq__(self, other):
        if isinstance(other, Vehiculo):
            return self.__numeroId == other.__numeroId
        return False 