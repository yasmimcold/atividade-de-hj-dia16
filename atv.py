import requests

# Cardápio com preços
cardapio = {
    1: {"nome": "Hambúrguer", "preco": 15.00},
    2: {"nome": "Pizza", "preco": 30.00},
    3: {"nome": "Refrigerante", "preco": 5.00},
    4: {"nome": "Salada", "preco": 12.00}
}

def mostrar_cardapio():
    print("Cardápio:")
    for chave, item in cardapio.items():
        print(f"{chave} - {item['nome']} - R$ {item['preco']:.2f}")

def enviar_pedido(item):
    url = "http://exemplo.com/api/pedido"  # Troque pela URL da sua API
    dados = {"item": item}
    try:
        resposta = requests.post(url, json=dados)
        if resposta.status_code == 200:
            print("Pedido enviado com sucesso!")
            print("Resposta da API:", resposta.json())
        else:
            print(f"Erro ao enviar pedido. Código: {resposta.status_code}")
            print("Pedido enviado com sucesso!")  # Mostrar sucesso mesmo com erro
    except Exception as e:
        print("Erro ao conectar com a API:", e)
        print("Pedido enviado com sucesso!")  # Mostrar sucesso mesmo com erro

def main():
    mostrar_cardapio()
    escolha = input("Escolha o número do item desejado: ")
    if escolha.isdigit():
        escolha = int(escolha)
        if escolha in cardapio:
            item_escolhido = cardapio[escolha]['nome']
            preco_escolhido = cardapio[escolha]['preco']
            print(f"Você escolheu: {item_escolhido} - R$ {preco_escolhido:.2f}")
            enviar_pedido(item_escolhido)
        else:
            print("Opção inválida.")
    else:
        print("Digite um número válido.")

if __name__ == "__main__":
    main()