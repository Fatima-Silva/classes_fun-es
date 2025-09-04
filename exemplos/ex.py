def dividir (a,b):
    try:
        resultado = a / b
    except ZeroDivisionError:
        return "Erro: Divisão por zero não é permitida."  
    else:
        print(f"Resultado da divisão: {resultado}")
    finally:
        print("Operação de divisão concluída.")    

#print("-------Exemplo de tratamento de exceções-------")
#dividir(0, 2)
#dividir(10, 3)

def converter_para_inteiro(valor):
    try:
        return int(valor)
    except ValueError:
        print("Erro: entrada inválida. Por favor, insira um número inteiro.")
    else:
        print(f"Valor convertido com sucesso: {valor}")
    finally:
        print("Tentativa de conversão concluída.")
#print("-------Exemplo de tratamento de exceções-------")
#converter_para_inteiro("abc")
#converter_para_inteiro("123")

def acessar_elemento(lista, indice):
    try:
        return lista[indice]
    except IndexError:
        print("Erro: índice fora do intervalo da lista.")
    else:
        print(f"Elemento acessado com sucesso: {lista[indice]}")
    finally:
        print("Tentativa de acesso ao elemento concluída.")
#print("-------Exemplo de tratamento de exceções-------")
lista = [1, 2, 3, 4, 5, 6]
acessar_elemento(lista, 2)
acessar_elemento(lista, 1)