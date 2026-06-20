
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
        print("codigo prestamo")
        print("titulo libro")
        print("categoria")
        print("dias prestamo")
        print("multa pendiente")

