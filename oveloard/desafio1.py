#programa que receba valores inteiros ou não e some esses valores, com o uso dos args
#minha solução

'''def soma (*args):
    total = 0
    for num in args:
        total += num
    return total

print (soma(1, 2, 3, 4, 5)) 
print (soma(10.10, 20, 30))'''


class somaValores:
    def soma_valor (*args):
        soma = 0.0
        for valor in args:
            if isinstance(valor, (int, float)):
                soma += valor
            else:
                raise TypeError(f"Valor inválido: {valor}. Não é um numero inteiro ou ponto flutuante.")
            
            return soma
        
    print ("Funções chamadas:")
    s= ()
    print (f" a soma dos valores 1, 2, 3, 4 e 5 é: {s.soma_valor(1, 2, 3, 4, 5)}")