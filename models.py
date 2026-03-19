## 1. Sistema de Reservas para un Cine

## Clases


## 1. Módulo de Personas
class Persona():
    def __init__(self, nombre, email, telefono):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono

    def login(self):
        print(f"{self.nombre} ha iniciado sesión.")

    def logout(self):
        print(f"{self.nombre} ha cerrado sesión.")

    def actualizarDatos(self, nuevoNombre, nuevoEmail, nuevoTelefono):
        self.nombre = nuevoNombre
        self.email = nuevoEmail
        self.telefono = nuevoTelefono
        print("Se han actualizado los datos.")

class Usuario(Persona):
    def __init__(self, nombre, email, telefono, puntosFidelidad=0):
        super().__init__(nombre, email, telefono)

        self.puntosFidelidad = puntosFidelidad
        self.historialReservas = []

    def crearReserva(self):
        print(f"{self.nombre} está haciendo la reserva.")
    
    def consultarPromociones(self):
        print(f"{self.nombre} está consultando las promociones.")

    def cancelarReserva(self):
        print(f"{self.nombre} canceló una reserva.")

class Empleado(Persona):
    def __init__(self, nombre, email, telefono, rol):
        super().__init__(nombre, email, telefono)

        self.rol = rol

    def marcarEntrada(self):
        print(f"{self.nombre} ha marcado entrada como {self.rol}")


## 2. Módulo de Infraestructura
class Espacio():
    def __init__(self, nombreS, ubicacion, disponible=True):
        self.nombreS = nombreS
        self.ubicacion = ubicacion
        self.disponible = disponible

    def verificarDisponibilidad(self):
        if self.disponible:
            print(f"La sala {self.nombreS} en {self.ubicacion} está disponible.")
        else:
            print(f"La sala {self.nombreS} en {self.ubicacion} no está disponible.")

    def limpiarEspacio(self):
        print(f"La sala {self.nombreS} ha sido limpiada.")

class Sala(Espacio):
    def __init__(self, nombreS, ubicacion, tipo,capacidad):
        super().__init__(nombreS, ubicacion)

        self.tipo = tipo
        self.capacidad = capacidad


    def obtenerTipoSala(self):
        print(f"La sala {self.nombreS} es tipo {self.tipo} con capacidad {self.capacidad}")

    def ajustarAforo(self, ajusteAforo):
        self.capacidad = ajusteAforo
        print(f"El aforo de la sala {self.nombreS} se ajustó a {self.capacidad} lugares.")


## 3. Lógica de Funciones y Películas
class Pelicula:
    def __init__(self, titulo, duracion):
        self.titulo = titulo
        self.duracion = duracion

    def obtenerSinopsis(self):
        print(f"Sinopsis de la película {self.titulo}")


class Funcion:
    def __init__(self, pelicula, sala, horario):
        self.pelicula = pelicula
        self.sala = sala
        self.horario = horario

    def obtenerDetallesFuncion(self):
        print(f"Función de {self.pelicula.titulo} en sala {self.sala.nombreS} a las {self.horario}")


## 4. Gestión Comercial
class Reserva:
    def __init__(self, usuario, funcion, asientos):
        self.usuario = usuario
        self.funcion = funcion
        self.asientos = asientos

    def generarTicket(self):
        print(f"Ticket generado para {self.usuario.nombre}, película {self.funcion.pelicula.titulo}, asientos {self.asientos}")

class Promocion:
    def __init__(self, codigo, descuento):
        self.codigo = codigo
        self.descuento = descuento

    def aplicarDescuento(self, monto):
        print(f"Descuento aplicado: {self.descuento}% sobre ${monto}")
