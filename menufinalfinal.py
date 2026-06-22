
def mostrar_menu():
    print("=== MENÚ PRINCIPAL ===")
    print("1. Registrar préstamo")
    print("2. Buscar préstamo")
    print("3. Eliminar préstamo")
    print("4. Actualizar seguimiento")
    print("5. Mostrar préstamos")
    print("6. Salir")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción:"))
            if 1<=opcion<=6:
                return opcion
            print("Error! debe ingresar un número del 1 al 6")
        except ValueError:
            print("ERROR!! opción incorrecta.") 

def mostrar_prestamos(lista):
    if not lista:
        print("No hay prestamos actuales.")
        return
    
    for prestamo in lista:
        print("Codigo prestamo: ",prestamo[ "codigo_prestamo"])
        print("Titulo libro", prestamo["titulo_libro"])
        print("Categoria", prestamo["categoria"])
        print("Dias prestamo", prestamo["dias_prestamo"])
        print("Multa pendiente", prestamo["multa_pendiente"])
        print("Seguimiento: ", prestamo["seguimiento"])

def registrar_prestamo(lista):
    while True:
        codigo_prestamo = input("Ingrese codigo del prestamo: ")
        if validar_codigo_prestamo(codigo_prestamo,lista):
            break
        print("ERROR!! el codigo ingresado es incorrecto.")
    while True:
        titulo_libro = input("Ingrese el titulo del libro: ")
        if validar_titulo_libro(titulo_libro):
            break
        print("ERROR!! nombre de libro no encontrado.")
    while True:
        categoria_libro = input("Ingrese la categoria del libro (A, L, C): ")
        if validar_categoria(categoria_libro):
            break
        print("ERROR!! la categoria del libro es erronea.")
    while True:
        dias_prestamo = input("Ingrese los dias del prestamo: ")
        if validar_dias_prestamo(dias_prestamo):
            break
        print("ERROR!! los dias son incorrectos.")
    while True:
        multa_pendiente = input("Ingrese la multa pendiente: ")
        if validar_multa_pendiente(multa_pendiente):
            multa_pendiente=int(multa_pendiente)
            break
        print("ERROR!! la multa debe ser un vaor númerico mayot a 0.")

    seguimiento = False            

    prestamo = {
        "codigo_prestamo": codigo_prestamo,
        "titulo_libro": titulo_libro,
        "categoria": categoria_libro,
        "dias_prestamo": dias_prestamo,
        "multa_pendiente": multa_pendiente,
        "seguimiento": seguimiento
    }

    lista.append(prestamo)
    print("Préstamo realizado con éxito!")




def validar_codigo_prestamo (codigo, lista):
    if codigo.upper() [0] != "P":
        return False
    if  len(codigo) !=6 or " " in codigo:
        return False
    for prestamo in lista:
        if prestamo["codigo_prestamo"] == codigo:
            return False
    return True    
                   
def validar_titulo_libro (titulo):
    if len(titulo) <5:
        return False
    for letrita in titulo:
        if letrita.isdigit():
            return False
    return True

def validar_categoria (categoria):
    if categoria.upper() not in ["A", "L", "C"]:
        return False
    return True

def validar_dias_prestamo(dias):
    try:
        dias_prestamo = int(dias)
        if 1<= dias_prestamo <=30:
            return True
        return False
    except ValueError:
        return False
    
def validar_multa_pendiente(multa):
    try:
        multita = int(multa)
        if multita >=0:
            return True
        return False
    except ValueError:
        return False

def buscar_prestamo(lista, prestamo):
    for posicion in range(len(lista)):
        if lista[posicion]["codigo_prestamo"]==prestamo:
            return posicion
    return -1

def eliminar_prestamo(lista,eliminar):
    posicion = buscar_prestamo(lista,eliminar)
    if posicion == -1:
        print("Código inexistente.")
    else:
        lista.pop(posicion)
        print("Se ha eliminado correctamente su préstamo.")

def actualizar_confirmaciones(lista):
    for prestamo in lista:
        if prestamo["multa_pendiente"] >=5000:
            prestamo["seguimiento"] = True
        else:
            prestamo["seguimiento"] = False
    print("Estados de confirmacion actualizados.")

prestamos =[]

while True:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        registrar_prestamo(prestamos)
    if opcion==2:
        codigo_reserva = input("Ingrese código a buscar: ")
        posicion = buscar_prestamo(prestamos, codigo_reserva)
        if posicion ==-1:
            print("ERROR! código de reserva no existe.")
        else:
            print("Reservas:", prestamos[posicion])
    if opcion==3:
        codigo_reserva = input("Ingrese código de reserva a eliminar: ")
        eliminar_prestamo(prestamos,codigo_reserva) 
    if opcion==4:
        actualizar_confirmaciones(prestamos)
    if opcion == 5:
        mostrar_prestamos(prestamos)
    if opcion== 6:
        print("Adios!!")
        break            
