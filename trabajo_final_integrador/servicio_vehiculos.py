import servicio_concesionarias

class ServicioVehiculos:

    def obtenerVehiculosPorSucursalyEstado(self, concesionariaId, sucursalId, estadoId):
        servicioConc = servicio_concesionarias.ServicioConcesionarias()
        concesionaria = servicioConc.obtenerPorId(concesionariaId)

        if concesionaria is None:
            return []

        sucursalId = int(sucursalId)

        sucursalEncontrada = False
        for sucursal in concesionaria.obtenerSucursales():
            if sucursal.obtenerNumeroId() == sucursalId:
                sucursalEncontrada = True
        
        if not sucursalEncontrada:
            return []

        estadoId = int(estadoId)

        vehiculosFiltrados = []

        for vehiculo in concesionaria.obtenerVehiculos():
            condicionSucursal = vehiculo.obtenerSucursalId() == sucursalId
            condicionEstado = vehiculo.obtenerEstadoId() == estadoId
            if condicionSucursal and condicionEstado:
                vehiculosFiltrados.append(vehiculo)
        return vehiculosFiltrados 