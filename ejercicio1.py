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

agregar_estudiante(estudiantes)


