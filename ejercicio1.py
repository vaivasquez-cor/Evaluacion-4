estudiantes=[]
#validaciones

def validar_nombre(valor):
    if len(valor.strip())==0:
        return False
    else:
        return True
    
#validar_nombre("")

def validar_edad(valor):#int
    if valor > 0:
        return True
    else:
        return False
#validar_edad(0)

def validar_nota(valor):#float
    if valor >= 1.0 and valor <= 7.0:
        return True
    else:
        return False
#validar_nota(7.1)

def agregar_estudiante(lista):
    #nombre
    while True:
        nombre=input("Ingrese nombre del o la estudiante")
        if validar_nombre(nombre):
            print("Nombre registrado")
            break
        else:
            print("Error! Nombre no puede estar vacio o solo contener espacios")

    while True:
        try:
            edad=int(input("Ingrese edad del o la estudiante"))
            if validar_edad(edad):
                print("Edad registrada")
                break
            else:
                print("Error! Edad tiene que ser un número entero mayor que cero")
        except:
            print("Error! ingrese números enteros")
    while True:
        try:
            nota=float(input("Ingrese nota del o la estudiante"))
            if validar_nota(nota):
                print("Nota registrada")
                break
            else:
                print("Error! La nota debe ser un número decimal entre 1.0 y 7.0.")
        except:
            print("Error! Ingrese solo números")
    
    estudiante={
        "nombre":nombre,
        "edad":edad,
        "nota":nota,
        "aprobado":False
    }
    lista.append(estudiante)

#agregar_estudiante(estudiantes)

#Buscar estudiante
def buscar_estudiante(valor,lista):
    for posicion,estudiante in enumerate(lista):
        if estudiante["nombre"]==valor:
            return posicion
    return -1

#menu
def mostrar_menu():
    menu="""
========== MENÚ PRINCIPAL ==========
1. Agregar estudiante
2. Buscar estudiante
3. Eliminar estudiante
4. Actualizar estados
5. Mostrar estudiantes
6. Salir
=====================================
"""
    print(menu)

def opciones_menu():
    try:
        valor=int(input("Ingrese opción(1-6)"))
        if valor<1 or valor > 6:
            return False
        else:
            return valor
    except:
        print("Ingrese numeros")

def menu():
    while True:
        opcion=opciones_menu()    
        if opcion==1:
            agregar_estudiante(estudiantes)
        if opcion==2:
            nombre_estudiante=input("Ingrese nombre de estudiante a buscar")
            posicion=buscar_estudiante(nombre_estudiante,estudiantes)
            if posicion == -1:
                print("Estudiante no encontrado")
            else:
                print(estudiantes[posicion])
menu()