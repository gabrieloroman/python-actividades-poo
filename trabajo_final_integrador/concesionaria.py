class Concesionaria:

    def __init__(self, numeroId, nombre):
        self.__numeroId = numeroId
        self.__nombre = nombre
        self.__clientes = []
        self.__sucursales = []
        self.__vehiculos = []

    def establecerNumeroId(self, numeroId):
        self.__numeroId = numeroId

    def establecerNombre(self, nombre):
        self.__nombre = nombre

    def agregarCliente(self, cliente):
        self.__clientes.append(cliente)

    def removerCliente(self, cliente):
        self.__clientes.remove(cliente)

    def agregarSucursal(self, sucursal):
        self.__sucursales.append(sucursal)

    def removerSucursal(self, sucursal):
        self.__sucursales.remove(sucursal)

    def agregarVehiculo(self, vehiculo):
        self.__vehiculos.append(vehiculo)

    def removerVehiculo(self, vehiculo):
        self.__vehiculos.remove(vehiculo)

    def obtenerNumeroId(self):
        return self.__numeroId

    def obtenerNombre(self):
        return self.__nombre

    def obtenerClientes(self):
        return self.__clientes

    def obtenerSucursales(self):
        return self.__sucursales

    def obtenerVehiculos(self):
        return self.__vehiculos

    # Consigna 5:
    def __str__(self):
            clientesStr = "\n    ".join(str(cliente) for cliente in self.__clientes)
            sucursalesStr = "\n    ".join(str(sucursal) for sucursal in self.__sucursales)
            vehiculosStr = "\n    ".join(str(vehiculo) for vehiculo in self.__vehiculos)
            
            return (
                f"\n  Consecionaria: (ID: {self.__numeroId})\n"
                f"  - Nombre:  {self.__nombre}\n"
                f"\n  - Clientes ({len(self.__clientes)}): {clientesStr}\n"
                f"\n  - Sucursales ({len(self.__sucursales)}): {sucursalesStr}\n"
                f"\n  - Vehículos ({len(self.__vehiculos)}): {vehiculosStr}"
            ) 

    def __eq__(self, otro):
        if isinstance(otro, Concesionaria):
            return self.__numeroId == otro.__numeroId
        return False
