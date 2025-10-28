from banco import Banco
import random
Banco.owner = input("Ingrese el nombre del propietario de la cuenta: ")
Banco.account_number = random.randint(10000000, 99999999)
Banco.balance = 0
print(f"Hola {Banco.owner} tu número de cuenta es: {Banco.account_number} y tu saldo inicial es: {Banco.balance}")
while True:
    accion = input("Ingrese la acción a realizar (depositar/retirar/revisar/salir): ").lower()
    if accion == "depositar":
        cantidad = float(input("Ingrese la cantidad a depositar: "))
        Banco.deposit(Banco, cantidad)
    elif accion == "retirar":
        cantidad = float(input("Ingrese la cantidad a retirar: "))
        Banco.withdraw(Banco, cantidad)
    elif accion == "revisar":
        print(f"Propietario de la cuenta: {Banco.owner}")
        print(f"Número de cuenta: {Banco.account_number}")
        print(f"Saldo actual: {Banco.balance}")
    elif accion == "salir":
        print("Entendido adiós.")
        break
    else:
        print("Acción no reconocida.Intente de nuevo (comando acciones depositar/retirar/revisar/salir).")
        