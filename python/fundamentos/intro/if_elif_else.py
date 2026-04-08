edad = 17
acompañado = True



if edad >= 60:
    print("acceso permitido con descuento")

elif edad >= 18 :
    print("acceso permitido")

elif acompañado and edad >=16:

    print("acceso permitido con adulto")
elif edad < 16:

    print("acceso denegado")

else: 
    print("acceso denegado")

