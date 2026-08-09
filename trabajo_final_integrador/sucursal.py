class Sucursal:

    # Consigna 1:
    def __init__(self, numeroId, direccion):
        self.__numeroId = numeroId
        self.__direccion = direccion
        self.__ventas = []

    def establecerNumeroId(self, numeroId):
        self.__numeroId = numeroId

    def establecerDireccion(self, direccion):
        self.__direccion = direccion

    def agregarVenta(self, venta):
        self.__ventas.append(venta)

    def removerVenta(self, venta):
        self.__ventas.remove(venta)

    def obtenerNumeroId(self):
        return self.__numeroId

    def obtenerDireccion(self):
        return self.__direccion

    def obtenerVentas(self):
        return self.__ventas

    # Consigna 5:
    def __eq__(self, otraSucursal):
        if not isinstance(otraSucursal, Sucursal):
            return False
        return self.__numeroId == otraSucursal.obtenerNumeroId()

    def __str__(self):
        ventasStr = "\n      ".join(str(v) for v in self.__ventas)
        return (
            f"\n  Sucursal N°: {self.__numeroId}, Dirección: {self.__direccion}\n"
            f"    Ventas:\n      {ventasStr}"
        )