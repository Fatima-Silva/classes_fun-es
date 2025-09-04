class Animal:
 def falar(self):
    pass
 
class Cachorro(Animal):
    def falar(self):
        return "Au Au"
class Gato(Animal):
    def falar(self):
        return "Miau Miau"
class Vaca(Animal):
    def falar(self):
        return "Muu Muu"
def emitir_som(animal: Animal):
    print(animal.falar()) 
    cachorro = Cachorro()
    gato = Gato()
    vaca = Vaca()
emitir_som(Cachorro)
emitir_som(Gato)
emitir_som(Vaca)

    
print("\n----------------------\n")
