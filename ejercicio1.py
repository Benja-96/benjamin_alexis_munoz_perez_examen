def leerOpcion():
    opcionValida = False
    opcion = 0
    while not opcionValida:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                opcionValida = True
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcion

def buscarCodigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False

def validarCodigo(codigo):
    return len(codigo.strip()) > 0

def validarNombre(nombre):
    return len(nombre.strip()) > 0

def validarCategoria(categoria):
    return len(categoria.strip()) > 0

def validarSubcategoria(subcategoria):
    return len(subcategoria.strip()) > 0

def validarMarca(marca):
    return len(marca.strip()) > 0

def validarPaisOrigen(paisOrigen):
    return len(paisOrigen.strip()) > 0

def validarEsElectrica(esElectrica):
    valor = esElectrica.strip().lower()
    return valor == "s" or valor == "n"

def validarPrecio(precio):
    return precio > 0

def validarUnidades(unidades):
    return unidades >= 0

def unidadesCategoria(herramientas, bodega, categoria):
    totalUnidades = 0
    categoriaBuscada = categoria.strip().lower()
    for codigo, datos in herramientas.items():
        if datos[1].lower() == categoriaBuscada:
            totalUnidades += bodega[codigo][1]
    print(f"El total de unidades disponibles es: {totalUnidades}")

def busquedaPrecio(herramientas, bodega, pMin, pMax):
    resultados = []
    for codigo, datosBodega in bodega.items():
        precio = datosBodega[0]
        unidades = datosBodega[1]
        if pMin <= precio <= pMax and unidades != 0:
            nombre = herramientas[codigo][0]
            resultados.append(f"{nombre}--{codigo}")

    if len(resultados) > 0:
        resultados.sort()
        print(f"Las herramientas encontradas son: {resultados}")
    else:
        print("No hay herramientas en ese rango de precios.")

def actualizarPrecio(bodega, codigo, nuevoPrecio):
    if buscarCodigo(bodega, codigo):
        bodega[codigo][0] = nuevoPrecio
        return True
    return False

def agregarHerramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, paisOrigen, esElectrica, precio, unidades):
    if buscarCodigo(herramientas, codigo):
        return False

    herramientas[codigo] = [nombre, categoria, subcategoria, marca, paisOrigen, esElectrica]
    bodega[codigo] = [precio, unidades]
    return True

def eliminarHerramienta(herramientas, bodega, codigo):
    if buscarCodigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    return False

def main():
    herramientas = {
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
    }

    bodega = {
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4]
    }

    opcion = 0

    while opcion != 6:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de herramientas por rango de precio")
        print("3. Actualizar precio de herramienta")
        print("4. Agregar herramienta")
        print("5. Eliminar herramienta")
        print("6. Salir")
        print("=====================================")

        opcion = leerOpcion()

        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidadesCategoria(herramientas, bodega, categoria)

        elif opcion == 2:
            rangoValido = False
            pMin = 0
            pMax = 0
            while not rangoValido:
                try:
                    pMin = int(input("Ingrese precio mínimo: "))
                    pMax = int(input("Ingrese precio máximo: "))
                    if pMin < 0 or pMax < 0 or pMin > pMax:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    else:
                        rangoValido = True
                except ValueError:
                    print("Debe ingresar valores enteros")

            busquedaPrecio(herramientas, bodega, pMin, pMax)

        elif opcion == 3:
            continuar = "s"
            while continuar == "s":
                codigo = input("Ingrese código de la herramienta: ").strip().upper()

                precioValido = False
                nuevoPrecio = 0
                while not precioValido:
                    try:
                        nuevoPrecio = int(input("Ingrese nuevo precio: "))
                        if nuevoPrecio > 0:
                            precioValido = True
                        else:
                            print("El precio debe ser un número entero mayor que cero")
                    except ValueError:
                        print("Debe ingresar valores enteros")

                if actualizarPrecio(bodega, codigo, nuevoPrecio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                respuestaValida = False
                while not respuestaValida:
                    continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if continuar == "s" or continuar == "n":
                        respuestaValida = True
                    else:
                        print("Debe ingresar 's' o 'n'")

        elif opcion == 4:
            codigo = input("Ingrese código de la herramienta: ").strip().upper()
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoría: ")
            subcategoria = input("Ingrese subcategoría: ")
            marca = input("Ingrese marca: ")
            paisOrigen = input("Ingrese país de origen: ")
            esElectricaStr = input("¿Es eléctrica? (s/n): ")
            precioStr = input("Ingrese precio: ")
            unidadesStr = input("Ingrese unidades: ")

            datosValidos = True

            if not validarCodigo(codigo):
                print("Error: El código no puede estar vacío.")
                datosValidos = False

            if not validarNombre(nombre):
                print("Error: El nombre no puede estar vacío.")
                datosValidos = False

            if not validarCategoria(categoria):
                print("Error: La categoría no puede estar vacía.")
                datosValidos = False

            if not validarSubcategoria(subcategoria):
                print("Error: La subcategoría no puede estar vacía.")
                datosValidos = False

            if not validarMarca(marca):
                print("Error: La marca no puede estar vacía.")
                datosValidos = False

            if not validarPaisOrigen(paisOrigen):
                print("Error: El país de origen no puede estar vacío.")
                datosValidos = False

            if not validarEsElectrica(esElectricaStr):
                print("Error: Debe ingresar 's' o 'n' para indicar si es eléctrica.")
                datosValidos = False

            precio = 0
            try:
                precio = int(precioStr)
                if not validarPrecio(precio):
                    print("Error: El precio debe ser un número entero mayor que cero.")
                    datosValidos = False
            except ValueError:
                print("Error: El precio debe ser un número entero.")
                datosValidos = False

            unidades = 0
            try:
                unidades = int(unidadesStr)
                if not validarUnidades(unidades):
                    print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
                    datosValidos = False
            except ValueError:
                print("Error: Las unidades deben ser un número entero.")
                datosValidos = False

            if datosValidos:
                esElectricaBool = (esElectricaStr.strip().lower() == "s")
                agregada = agregarHerramienta(
                    herramientas,
                    bodega,
                    codigo,
                    nombre.strip(),
                    categoria.strip().lower(),
                    subcategoria.strip().lower(),
                    marca.strip(),
                    paisOrigen.strip(),
                    esElectricaBool,
                    precio,
                    unidades
                )
                if agregada:
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código de la herramienta: ").strip().upper()
            if eliminarHerramienta(herramientas, bodega, codigo):
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")

if __name__ == "__main__":
    main()