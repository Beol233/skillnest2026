# miyagi.hacer_compra(150)
# miyagi.hacer_compra(300)
# daniel.hacer_compra(45)
# miyagi.pagar_tarjeta(50)
# miyagi.mostrar_saldo_usuario() 

miyagi.hacer_compra(150).hacer_compra(300).pagar_tarjeta(50).mostrar_saldo_usuario()

def hacer_compra(self, monto):  #recibe como argumento el monto de la compra
self.saldo_pagar += monto   #el saldo a pagar del usuario aumenta en la cantidad del valor recibido
    return self