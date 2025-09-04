class CalculadoraSimples:
    #None representa a ausência de um valor ou valor nulo
    # objeto de um tipo especifico 'Nonetype'
    def somar (self,  a, b, c =None):
        if c is not None:
            return a + b + c
        else:
            return a + b
        
print("-------exemplo 1: parametros opcionais-------")
calc= CalculadoraSimples()
print (f" a soma de 5 e 3 é: {calc.somar(5, 3)}")
print (f" a soma de 5, 3 e 2 é: {calc.somar(5, 3, 2)}")

print("----------------------------------------------\n")

""" Polimorfismo SOBRECARGA . VERIFICAÇAO DE TIPO E LOGICA CONDICIONAL """

class Exibidor:
     def  exibir(self, dado):
        if isinstance (self, int):
            print(f"numero inteiro: {dado}")
        elif isinstance (self, str):
            print(f"texto: {dado}")
        elif isinstance (self, list):
            print(f"lista de itens : {','.join(map(str, dado))}")
        else:
            print(f"Tipo de dado não suportado: {type(dado)}")

print("---------exemplo 2: VERIFICAÇÃO DE TIPO E LOGICA CONDICIONAL---------")

exibidor = Exibidor()
exibidor.exibir(10)
exibidor.exibir("Olá, mundo!")
exibidor.exibir([1, 2, 3, 4, 5]) 
exibidor.exibir(True)

print("---------------------------------------------------\n")
""" Polimorfismo SOBRECARGA - Argumentos variaveis (*args, ** kwargs) """
class ProcessadorDeDados:
    def processar(self, *args, **kwargs):
        if args and not kwargs:
            if all( isinstance(arg , (int, float)) for arg in args):
                print (f" somando todos os numeros: {sum(args)}")
            else:
                print(f"processando lista de itens : {list(args)}")
        elif kwargs and not args:
            print(f"processando informações nomeados: ")
            for key, value in kwargs.items():
                print(f"{key}: {value}")
        else:
            print("Nenhum dado para processar ou dados não suportados.")

            print("---------exemplo 3: *args e **kwargs---------")
proc = ProcessadorDeDados()
proc.processar(1, 2, 33, 45, 60)
proc.processar("apple", "banana", "cherry")
proc.processar(nome="João", idade=30, cidade="São Paulo")

""" Polimorfismo SOBRECARGA - ultilizando functools.singledispatch
esse é mais avançado, faremos em outro momento """