class Produto:
   
    def __init__(self, nome, preco, estoque=0):
       
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
        self._vendido = False 
        
    def calcular_valor_total(self):
     return self.preco * self.estoque
    
   
    def vender(self, quantidade):
        if quantidade <= self.estoque:
            self.estoque -= quantidade
            return True
        else:
            print("Quantidade insuficiente em estoque.")
            return False

    def __str__(self):
        return f"Produto: {self.nome}, Preço: R${self.preco:.2f}, Estoque: {self.estoque}" # Atributo com convenção de "privado"
    
    def adcionar__produto(self, quantidade):
        self.estoque += quantidade

    def verificar__disponibilidade(self):
        return self.estoque > 0    
        