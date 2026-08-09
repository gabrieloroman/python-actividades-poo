import servicio_concesionarias

class ServicioClientes():

    def obtenerTotalVentasPorCliente(self, concesionariaId, clienteId):
        servicioConc = servicio_concesionarias.ServicioConcesionarias()
        concesionaria = servicioConc.obtenerPorId(concesionariaId)

        if concesionaria is None:
            return 0 

        clienteId = int(clienteId)

        clienteEncontrado = False
        for cliente in concesionaria.obtenerClientes():
            if cliente.obtenerNumeroId() == clienteId:
                clienteEncontrado = True
        
        if not clienteEncontrado:
            return 0 

        totalVentas = 0
        
        for sucursal in concesionaria.obtenerSucursales():
            for venta in sucursal.obtenerVentas():
                if venta.obtenerClienteId() == clienteId:
                    totalVentas += venta.obtenerMonto()
        return totalVentas 