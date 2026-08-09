import flask
import servicio_concesionarias
import servicio_clientes
import servicio_vehiculos

app = flask.Flask(__name__)


@app.route("/concesionarias/<concesionariaId>/", methods=["GET"])
def obtenerConcesionaria(concesionariaId):

    servicio = servicio_concesionarias.ServicioConcesionarias()

    concesiariaEncontrada = servicio.obtenerPorId(concesionariaId)

    if concesiariaEncontrada is None:
        flask.abort(404)

    return f"<pre>{str(concesiariaEncontrada)}</pre>", 200


@app.route(
    "/concesionarias/<concesionariaId>/clientes/<idCliente>/total-ventas/",
    methods=["GET"],
)
def obtenerTotalVentasDeCliente(concesionariaId, idCliente):

    servicio = servicio_clientes.ServicioClientes()

    totalVentas = servicio.obtenerTotalVentasPorCliente(
        concesionariaId, idCliente
    )

    return str(totalVentas), 200


@app.route(
    "/concesionarias/<concesionariaId>/sucursales/<sucursalId>/vehiculos/",
    methods=["GET"],
)
def obtenerVehiculos(concesionariaId, sucursalId):

    estadoId = flask.request.args.get("estadoId")

    servicio = servicio_vehiculos.ServicioVehiculos()

    vehiculos = servicio.obtenerVehiculosPorSucursalyEstado(
        concesionariaId, sucursalId, estadoId
    )

    textoRespuesta = "Vehículos:\n  "

    textoRespuesta = textoRespuesta + "\n  ".join(
        str(vehiculo) for vehiculo in vehiculos
    )

    return f"<pre>{textoRespuesta}</pre>", 200
