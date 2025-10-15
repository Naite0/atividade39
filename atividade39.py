# Sistema de Pedidos Online
# Peça o valor total do pedido e o método de entrega: "retirada" ou "entrega".

# Se for entrega e o valor for menor que R$ 50, cobre taxa de R$ 10.

# Caso contrário, o frete é grátis.
# Mostre o valor final a pagar.

valortotal = int(input("Digite o valor da entrega: "))
entrega = input("Digite o método de entrega(Retirada ou Entrega): ")
valoradicional = (valortotal + 10)

if entrega == "Entrega" and valortotal < 50:
    print("Frete de 10 reais adicional.")
    print("Valor final:", valoradicional)
else:
    print("Sem frete adicional.")
    print("Valor final:", valortotal)
