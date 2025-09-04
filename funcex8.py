def combinar_funcoes(f1, f2):
    def combinada(x):
        return f1(f2(x))
    return combinada

dobrar = lambda x: x * 2
adcionar_um = lambda x: x + 1
combinada = combinar_funcoes(dobrar, adcionar_um)

print(combinada(3))  

