import pydoc
def quadrado(n):
    """retornar o quadrado de um numero"""
    return n ** 2

def somar (a, b=0):
    """ 
    soma dois números e retorna o resultado
    argumentos:
    a: (numero): primeiro número  
    b: (numero opcional) segundo número. Padrão é 0
    
    retorno
    numerico: resultado da soma.

    exemplo:
    >>> somar(5,3)
    8
    >>> somar(10)
    10
   
    """
    return a + b
