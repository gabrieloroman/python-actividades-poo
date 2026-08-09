import vehiculo

class Moto(vehiculo.Vehiculo):

    def __init__(
        self, numeroId, marca, modelo, anio, sucursalId, estadoId, cilindrada
    ):
        super().__init__(numeroId, marca, modelo, anio, sucursalId, estadoId)
        self.__cilindrada = cilindrada

    def establecerCilindrada(self, cilindrada):
        self.__cilindrada = cilindrada

    def obtenerCilindrada(self):
        return self.__cilindrada

    # Consigna 5:
    def __str__(self):
        return (
            f"\n  Moto (ID: {self.obtenerNumeroId()})\n"
            f"  - Marca: {self.obtenerMarca()}\n"
            f"  - Modelo: {self.obtenerModelo()}\n"
            f"  - Año: {self.obtenerAnio()}\n"
            f"  - Estado: {self.obtenerEstadoId()}\n"
            f"  - Sucursal ID: {self.obtenerSucursalId()}\n"
            f"  - Especificaciones:\n"
            f"    - Cilindrada: {self.obtenerCilindrada()}cc\n"
        ) 
