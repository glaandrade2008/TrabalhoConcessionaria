print("=== CADASTRO ===\n")

cliente = {
    "nome": input("Informe seu nome: "),
    "numero_telefone": input("Coloque seu número de telefone: "),
    "saldo_bancario": float(input("Deposite o saldo que quer ter: R$ "))
}

tabela_precos = {
    "Revuelto": 500000.00,
    "Urus": 700000.00,
    "Huracán": 380000.00,
    "Taycan": 250000.00,
    "Panamera": 590000.00,
    "911": 300000.00,
    "X5": 220000.00,
    "M3": 850000.00,
    "M5": 4000000.00
}

carros_venda = [
    {"marca": "Lamborghini", "modelo": "Urus"},
    {"marca": "Lamborghini", "modelo": "Huracán"},
    {"marca": "Porsche", "modelo": "911"},
    {"marca": "BMW", "modelo": "X5"},
    {"marca": "BMW", "modelo": "M3"}
]

carros_alugado = [
    {"modelo": "Revuelto", "marca": "Lamborghini"},
    {"modelo": "Taycan", "marca": "Porsche"}
]

def menu():
    print("\n==== CONCESSIONÁRIA DDS 27 ====")
    print("1 - Para alugar um carro")
    print("2 - Para vender um carro")
    print("3 - Para comprar um carro")
    print("4 - Ver saldo")
    print("0 - Para sair")

def vender_carro():
    print("\n--- VENDA DE CARRO ---")
    modelo_carro = input("Informe o modelo do carro: ").strip()
    marca_carro = input("Informe a marca do carro: ").strip()

    if modelo_carro not in tabela_precos:
        print("Este carro não está disponível. Venda não realizada.")
        return

    valor_referencia = tabela_precos[modelo_carro]
    proposta = valor_referencia * 0.88

    print(f"\nValor de referência: R${valor_referencia:,.2f}")
    print(f"Proposta da concessionária: R${proposta:,.2f}")

    confirmacao = input("Deseja vender o carro (SIM/NÃO)? ").strip().lower()
    if confirmacao == "sim":
        cliente["saldo_bancario"] += proposta
        carros_venda.append({"marca": marca_carro, "modelo": modelo_carro})
        print("Carro vendido! Saldo atualizado.")
    else:
        print("Venda cancelada!")

def alugar_carro():
    print("\n==== ALUGAR CARRO ====")
    if not carros_alugado:
        print("Não há carros disponíveis.")
        return

    print("\nCarros disponíveis:")
    for i, carro in enumerate(carros_alugado):
        print(f"{i+1} - {carro['marca']} {carro['modelo']}")

    try:
        escolha = int(input("Escolha o número do carro: ")) - 1
    except ValueError:
        print("Entrada inválida.")
        return

    if escolha < 0 or escolha >= len(carros_alugado):
        print("Opção inválida.")
        return

    try:
        dias = int(input("Por quantos dias deseja alugar o carro? "))
        if dias <= 0:
            print("Dias inválidos.")
            return
    except ValueError:
        print("Entrada inválida.")
        return

    preco_diario = 77
    valor_aluguel_total = dias * preco_diario

    print(f"\nO valor total do aluguel: R${valor_aluguel_total:,.2f}")

    if cliente["saldo_bancario"] < valor_aluguel_total:
        print("Saldo insuficiente!")
        return

    confirmacao = input("Confirmar o aluguel (Sim/Não)? ").strip().lower()
    if confirmacao == "sim":
        cliente["saldo_bancario"] -= valor_aluguel_total
        alugado = carros_alugado.pop(escolha)
        print(f"Você alugou o carro: {alugado['marca']} {alugado['modelo']}")
    else:
        print("Aluguel cancelado!")

def comprar_carro():
    print("\n==== COMPRA DE CARRO ====")
    if not carros_venda:
        print("Não há carros à venda.")
        return

    print("\nCarros disponíveis:")
    for i, carro in enumerate(carros_venda):
        print(f"{i+1} - {carro['marca']} ({carro['modelo']})")

    try:
        escolha = int(input("Escolha o número do carro: ")) - 1
    except ValueError:
        print("Entrada inválida.")
        return

    if escolha < 0 or escolha >= len(carros_venda):
        print("Opção inválida.")
        return

    selecionado = carros_venda[escolha]
    modelo = selecionado["modelo"]

    if modelo not in tabela_precos:
        print("Sem preço de referência. Compra não realizada.")
        return

    valor_base = tabela_precos[modelo]
    valor_final = valor_base * 1.25

    print(f"\nValor final do carro: R${valor_final:,.2f}")

    if cliente["saldo_bancario"] < valor_final:
        print("Saldo insuficiente!")
        return

    confirmacao = input("Confirmar compra (Sim/Não)? ").strip().lower()
    if confirmacao == "sim":
        cliente["saldo_bancario"] -= valor_final
        comprado = carros_venda.pop(escolha)
        print(f"Você comprou o carro: {comprado['marca']} {comprado['modelo']}")
    else:
        print("Compra cancelada.")

while True:
    menu()
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        alugar_carro()
    elif opcao == "2":
        vender_carro()
    elif opcao == "3":
        comprar_carro()
    elif opcao == "4":
        print(f"\nSaldo atual: R${cliente['saldo_bancario']:,.2f}")
    elif opcao == "0":
        print("Loja fechando. Até mais!")
        break
    else:
        print("Opção inválida!")
