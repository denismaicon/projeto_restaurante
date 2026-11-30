
# Cardápio com pratos e preços
cardapio = {
    "filé com fritas": 30.00,
    "lasanha": 25.00,
    "strogonoff": 28.00,
    "feijoada": 34.99,
    "arroz carreteiro": 39.99,
    "hambúrger": 15.00,
    "parmegiana": 26.99
}

gerentes = ["Paulo", "Denis", "Renato"]

# Variáveis para armazenar o pedido atual
prato_pedido = None
quantidade_pedida = 0


def cadastrar_prato():
    nome = input("Qual o nome do prato? ").strip().lower()
    try:#(Tentar):Você coloca dentro dele o bloco de código que pode gerar um erro
        preco = float(input("O preço? R$ "))
        cardapio[nome] = preco
        print(f"Prato '{nome.capitalize()}' cadastrado com sucesso!")
    except ValueError:# (Lidar com o erro): Se algo der errado no try, o Python interrompe aquele bloco e executa o código do except, evitando que o programa feche ou "quebre" de uma vez.
        print("Preço inválido! Digite apenas números.")


def ver_cardapio():
    print("\n--- Cardápio do Restaurante Sabor Bom ---")
    # Usa enumerate para gerar a numeração automática (1, 2, 3...)
    for i, (prato, preco) in enumerate(cardapio.items(), start=1):
        print(f"{i} - {prato.capitalize()} - R${preco:.2f}")


# Loop principal do menu
while True:
    print("\n" + "=" * 30)
    print("Bem-vindo ao Restaurante Sabor Bom!")
    print("1 - Ver cardápio")
    print("2 - Fazer pedido")
    print("3 - Calcular o pedido e Pagar")
    print("4 - Cadastrar um prato (Pessoal autorizado)")
    print("5 - Sair")

    try:
        escolha = int(input("Qual opção você deseja? "))
    except ValueError:
        print("Opção inválida! Digite um número de 1 a 5.")
        continue

    print("=" * 30)

    # Opção 1: Exibir cardápio
    if escolha == 1:
        ver_cardapio()

    # Opção 2: Fazer pedido escolhendo pelo número do prato
    elif escolha == 2:
        ver_cardapio()
        try:
            num_prato = int(input("\nDigite o número do prato desejado: "))
            lista_pratos = list(cardapio.keys())

            # Verifica se o número digitado está dentro da faixa do cardápio
            if 1 <= num_prato <= len(lista_pratos):
                prato_input = lista_pratos[num_prato - 1]
                quantidade_pedida = int(input(f"Qual a quantidade de '{prato_input.capitalize()}'? "))
                prato_pedido = prato_input
                print("\nSeu pedido está sendo preparado!")
                print("Para selecionar a forma de pagamento e ver o valor total, escolha a opção 3.")
            else:
                print("Número do prato inválido! Escolha um número do cardápio.")
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.")

    # Opção 3: Calcular e selecionar forma de pagamento
    elif escolha == 3:
        if prato_pedido is None:
            print("Você ainda não fez nenhum pedido! Selecione a opção 2 primeiro.")
        else:
            preco = cardapio[prato_pedido]
            subtotal = preco * quantidade_pedida

            print(f"Resumo do Pedido: {quantidade_pedida}x {prato_pedido.capitalize()}")
            print(f"Subtotal: R${subtotal:.2f}")
            print("\n--- Formas de Pagamento ---")
            print("1 - Pix (5% de desconto)")
            print("2 - Cartão de Crédito")
            print("3 - Cartão de Débito")
            print("4 - Dinheiro (5% de desconto)")

            try:
                pagamento = int(input("Escolha a forma de pagamento: "))

                print("-" * 30)
                if pagamento == 1:
                    desconto = subtotal * 0.05
                    total_final = subtotal - desconto
                    print("Forma escolhida: PIX (5% de desconto aplicado)")
                    print(f"Desconto: R${desconto:.2f}")
                    print(f"Total a pagar: R${total_final:.2f}")

                elif pagamento == 2:
                    print("Forma escolhida: Cartão de Crédito")
                    print(f"Total a pagar: R${subtotal:.2f}")

                elif pagamento == 3:
                    print("Forma escolhida: Cartão de Débito")
                    print(f"Total a pagar: R${subtotal:.2f}")
                elif pagamento == 4:
                    desconto = subtotal * 0.05
                    total_final = subtotal - desconto
                    print("Forma Escolhida: Dinheiro (5% de desconto aplicado)")
                    print(f"Desconto: R${desconto:.2f}")
                    print(f"Total a pagr: R${total_final:.2f}")

                else:
                    print("Opção de pagamento inválida. Mantendo o valor original.")
                    print(f"Total a pagar: R${subtotal:.2f}")

                # Limpa o pedido após finalizar o pagamento
                prato_pedido = None
                quantidade_pedida = 0
                print("\nPagamento confirmado! Obrigado e bom apetite!")
                print("=" * 30)
                print("=" * 30)
                input("Aperte ENTER para voltar ao menu!")

            except ValueError:
                print("Entrada inválida! Digite apenas o número da opção de pagamento.")

    # Opção 4: Cadastrar novo prato
    elif escolha == 4:
        nome = input("Nome do gerente: ").strip().title()

        if nome in gerentes:
            cadastrar_prato()
        else:
            print("Funcionário não autorizado ou não encontrado.")

    # Opção 5: Encerrar o programa
    elif escolha == 5:
        print("Obrigado pela preferência, volte em breve!")
        break

    else:
        print("Opção inexistente. Escolha um número de 1 a 5.")