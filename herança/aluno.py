from pessoa import Pessoa
class  Aluno (Pessoa):   
    def __init__(self, nome, idade, matricula):
        super().__init__(nome, idade)  # Chama o construtor da classe pai (Pessoa)
        self.matricula = matricula

    def apresentar(self):
        super().apresentar()  # Chama o método apresentar da classe pai (Pessoa)
        print(f"Minha matrícula é {self.matricula}.")  # Adiciona informação específica do Aluno 
# Criando instâncias da classe Aluno
'''Aluno1 = Aluno("Fátima", 17, "2023001")   
Aluno1.apresentar()'''



