from produto import Produto

Produto1 = Produto("Caneta", 1.50, 50)
print(Produto1)
Produto1.vender(10)
print(f"Estoque após venda: {Produto1.estoque}")
print(f"{Produto1} \n")

Produto1.adcionar__produto(10)
print(f"{Produto1} \n")

print(Produto1.verificar__disponibilidade())