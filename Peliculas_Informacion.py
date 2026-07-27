consulta = input("Ingrese nombre de artista, pelicula o serie: ").lower()
match consulta:
    case "inception":
        info = "Pelicula de ciencia ficcion dirigida por chritopher Nolan."
    case "beatles":
        info = "Banda britanica de rock formada en 1960."
    case "Rick and Morty":
        info = "Serie animada de comida y cinecia ficcion."
    case "stranger things":
        info = "Serie de terror y ciencia ficcion en Netflix."
    case "avengers":
        info = "Pelicula de superheroes de MCU."
    case _:
        info = "No se encontro informacion."
print("informacion.", info)