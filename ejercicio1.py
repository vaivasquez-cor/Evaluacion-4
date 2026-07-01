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

#eliminar estudiante
def eliminar_estudiante(valor,lista):
    buscar_estudiante(valor,lista)
    if buscar_estudiante==-1:
        return False
    else:
        lista.pop(buscar_estudiante(valor,lista))

def actualizar_datos(lista):
    if not lista:
        return False
    for estudiante in lista:
        if estudiante["nota"]>=4.0:
            estudiante["aprobado"]=True
        else:
            estudiante["aprobado"]=False


def mostrar_estudiantes(lista):
    for posicion in lista:
        print("Nombre:",posicion["nombre"])
        print("Edad:",posicion["edad"])
        print("Nota:",posicion["nota"])
        if posicion["aprobado"]:
            print("Estado: APROBADO")
        else:
            print("Estado: DESAPROBADO")
        print("********************************************")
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
                print("El estudiante",nombre_estudiante," no se encuentra registrado")
            else:
                print(estudiantes[posicion])#arreglar
                #for posiciones in estudiantes:
                    #if posiciones==posicion:
                        #print("Nombre:",posiciones["nombre"])
                        #print("Edad:",posiciones["edad"])
                        #print("Nota:",posiciones["nota"])
        if opcion==3:
            nombre_estudiante=input("Ingrese nombre de estudiante a eliminar")
            posicion=eliminar_estudiante(nombre_estudiante,estudiantes)
            if posicion == -1:
                print("Estudiante no encontrado")
            else:
                print("Estudiante eliminado")
        if opcion==4:
            actualizar_datos(estudiantes)
            print("datos actualizados")
        if opcion==5:
            actualizar_datos(estudiantes)
            mostrar_estudiantes(estudiantes)
        if opcion==6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            exit()
            
menu()