import vehiculo

class Auto(vehiculo.Vehiculo):

    # Consigna 3:
    def __init__(
        self, numeroId, marca, modelo, anio, sucursalId, estadoId, 
        airbags, frenosAbs, caballosFuerza
    ):
        super().__init__(numeroId, marca, modelo, anio, sucursalId, estadoId)
        self.__airbags = airbags
        self.__frenosAbs = frenosAbs
        self.__caballosFuerza = caballosFuerza

    def establecerAirbags(self, airbags):
        self.__airbags = airbags

    def establecerFrenosAbs(self, frenosAbs):
        self.__frenosAbs = frenosAbs

    def establecerCaballosFuerza(self, caballosFuerza):
        self.__caballosFuerza = caballosFuerza

    def obtenerAirbags(self):
        return self.__airbags

    def obtenerFrenosAbs(self):
        return self.__frenosAbs

    def obtenerCaballosFuerza(self):
        return self.__caballosFuerza
    
    # Consigna 5:
    def __str__(self):
        absStr = "Sí" if self.__frenosAbs else "No"
        estado = self.obtenerEstadoId()
        return (
            f"\n  Auto (ID: {self.obtenerNumeroId()})\n"
            f"  - Marca: {self.obtenerMarca()}\n"
            f"  - Modelo: {self.obtenerModelo()}\n"
            f"  - Año: {self.obtenerAnio()}\n"
            f"  - Estado: {estado}\n"
            f"  - Sucursal ID: {self.obtenerSucursalId()}\n"
            f"  - Especificaciones:\n"
            f"    - Caballos de fuerza: {self.__caballosFuerza}HP,\n"
            f"    - Cantidad de airbags: {self.__airbags},\n"
            f"    - Tiene frenos ABS: {absStr}"
        ) 
