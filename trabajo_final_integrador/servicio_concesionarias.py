import json
import concesionaria
import moto
import auto
import cliente
import sucursal
import venta


class ServicioConcesionarias:

    def obtenerPorId(self, concesionariaId):

        with open("datos.json", "r", encoding="utf-8") as f:
            datos = json.load(f)

        concesionarias = []

        for objeto in datos:
            concesionarias.append(self.__extraerConcesionaria(objeto))

        for conc in concesionarias:
            if conc.obtenerNumeroId() == int(concesionariaId):
                return conc

        return None

    def __extraerConcesionaria(self, objeto):
        conc = concesionaria.Concesionaria(
            objeto.get("numeroId"), objeto.get("nombre")
        )

        clientes = objeto.get("clientes")
        for cli in clientes:
            clienteRegistro = cliente.Cliente(
                cli.get("numeroId"),
                cli.get("nombres"),
                cli.get("apellidos"),
                cli.get("email"),
            )
            conc.agregarCliente(clienteRegistro)

        vehiculos = objeto.get("vehiculos")

        for veh in vehiculos:
            match veh.get("tipo"):
                case "auto":
                    vehiculoRegistro = auto.Auto(
                        veh.get("numeroId"),
                        veh.get("marca"),
                        veh.get("modelo"),
                        veh.get("anio"),
                        veh.get("sucursalId"),
                        veh.get("estadoId"),
                        veh.get("airbags"),
                        veh.get("frenosAbs"),
                        veh.get("caballosFuerza"),
                    )
                    conc.agregarVehiculo(vehiculoRegistro)
                case "moto":
                    vehiculoRegistro = moto.Moto(
                        veh.get("numeroId"),
                        veh.get("marca"),
                        veh.get("modelo"),
                        veh.get("anio"),
                        veh.get("sucursalId"),
                        veh.get("estadoId"),
                        veh.get("cilindrada"),
                    )
                    conc.agregarVehiculo(vehiculoRegistro)

        sucursales = objeto.get("sucursales")

        for suc in sucursales:
            sucursalRegistro = sucursal.Sucursal(
                suc.get("numeroId"), suc.get("direccion")
            )

            ventas = suc.get("ventas")

            for ven in ventas:
                ventaRegistro = venta.Venta(
                    ven.get("numeroId"),
                    ven.get("fecha"),
                    ven.get("clienteId"),
                    ven.get("vehiculoId"),
                    ven.get("monto"),
                )
                sucursalRegistro.agregarVenta(ventaRegistro)

            conc.agregarSucursal(sucursalRegistro)

        return conc
