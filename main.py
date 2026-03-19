from models import Persona, Usuario, Empleado, Espacio, Sala, Pelicula, Funcion, Reserva, Promocion

print(" --- REGISTRO DE USUARIOS --- ")
usuarios = [
    Usuario("Juan Pérez", "juan@mail.com", "555-1111", 120),
    Usuario("María López", "maria@mail.com", "555-2222", 80),
    Usuario("Carlos Ramírez", "carlos@mail.com", "555-3333", 150),
    Usuario("Ana Torres", "ana@mail.com", "555-4444", 95),
    Usuario("Luis Hernández", "luis@mail.com", "555-5555", 200),
    Usuario("Sofía García", "sofia@mail.com", "555-6666", 60),
    Usuario("Pedro Sánchez", "pedro@mail.com", "555-7777", 110),
    Usuario("Laura Díaz", "laura@mail.com", "555-8888", 130),
    Usuario("Miguel Castillo", "miguel@mail.com", "555-9999", 75),
    Usuario("Paola Fernández", "paola@mail.com", "555-0000", 90),
]
for u in usuarios:
    print(f"{u.nombre} creado con {u.puntosFidelidad} puntos")

print("\n --- REGISTRO DE EMPLEADOS --- ")
empleados = [
    Empleado("Roberto Gómez", "roberto@mail.com", "555-1010", "TAQUILLERO"),
    Empleado("Elena Cruz", "elena@mail.com", "555-2020", "ADMIN"),
    Empleado("Jorge Martínez", "jorge@mail.com", "555-3030", "LIMPIEZA"),
    Empleado("Patricia Morales", "patricia@mail.com", "555-4040", "TAQUILLERO"),
    Empleado("Andrés Silva", "andres@mail.com", "555-5050", "ADMIN"),
    Empleado("Gabriela Ortega", "gabriela@mail.com", "555-6060", "LIMPIEZA"),
    Empleado("Héctor Vargas", "hector@mail.com", "555-7070", "TAQUILLERO"),
    Empleado("Claudia Reyes", "claudia@mail.com", "555-8080", "ADMIN"),
    Empleado("Fernando Ríos", "fernando@mail.com", "555-9090", "LIMPIEZA"),
    Empleado("Isabel Navarro", "isabel@mail.com", "555-0001", "TAQUILLERO"),
]
for e in empleados:
    print(f"{e.nombre} creado con rol {e.rol}")

print("\n --- REGISTRO DE PELÍCULAS --- ")
peliculas = [
    Pelicula("Matrix", 120),
    Pelicula("Titanic", 195),
    Pelicula("Avatar", 160),
    Pelicula("Inception", 140),
    Pelicula("Gladiator", 155),
    Pelicula("Toy Story", 90),
    Pelicula("Shrek", 95),
    Pelicula("Coco", 105),
    Pelicula("Frozen", 100),
    Pelicula("Up", 96),
]
for p in peliculas:
    print(f"'{p.titulo}' creada con duración {p.duracion} min")

print("\n --- PRUEBAS DE MÉTODOS --- ")
usuarios[0].crearReserva()
usuarios[1].consultarPromociones()
usuarios[2].cancelarReserva()
empleados[0].marcarEntrada()

espacio1 = Sala("Sala 1", "Planta Baja", "2D", 100)
espacio2 = Sala("Sala 2", "Planta Alta", "3D", 120)
espacio1.verificarDisponibilidad()
espacio2.verificarDisponibilidad()
espacio1.limpiarEspacio()
espacio1.obtenerTipoSala()
espacio1.ajustarAforo(80)

peliculas[0].obtenerSinopsis()

funcion1 = Funcion(peliculas[0], espacio1, "18:00")
funcion1.obtenerDetallesFuncion()

reserva1 = Reserva(usuarios[0], funcion1, ["A1", "A2"])
reserva1.generarTicket()

promo1 = Promocion("PROMO20", 20)
promo1.aplicarDescuento(200)

print("\n --- FLUJO COMPLETO --- ")
usuarios[0].login()
usuarios[0].crearReserva()
funcion1.obtenerDetallesFuncion()
reserva1.generarTicket()
promo1.aplicarDescuento(200)
usuarios[0].logout()