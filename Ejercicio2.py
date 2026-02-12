transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

balances = {}

for fecha, cliente, tipo, monto, moneda in transacciones:    
    if cliente not in balances:
        balances[cliente] = 0
    
    if tipo == "deposito":
        balances[cliente] += monto
    elif tipo == "retiro":
        balances[cliente] -= monto

print("Balances finales:")
print(balances)

mayor_balance = 0
cliente_mayor = ""

for cliente in balances:
    
    balance_actual = balances[cliente]
    
    if balance_actual > mayor_balance:
        mayor_balance = balance_actual
        cliente_mayor = cliente
print(f"\nCliente con mayor balance: {cliente_mayor} con {mayor_balance}")