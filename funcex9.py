def adcionar(valor):
   def closure(numero):
       return numero + valor
   return closure

adcionar_5 = adcionar(5)
print(adcionar_5(10))  