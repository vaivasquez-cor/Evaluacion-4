lista=[]
#validaciones

def validar_nombre(valor):
    if not valor or len(valor.strip())==0:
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

