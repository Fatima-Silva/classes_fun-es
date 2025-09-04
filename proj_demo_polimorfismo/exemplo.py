class Animal:
    def __init__(self, nome):
        self.nome = nome

class cachorro(Animal):
    def falar(self):
        return "Au Au"
class gato(Animal):
    def falar(self):
        return "Miau Miau"
class vaca(Animal):
    def falar(self):
        return "Muu Muu"
class pato(Animal):
    def falar(self):
        return "Quack Quack"
    
def falar_animal(animal):
    if isinstance(animal, Animal):
        return animal.falar()
    else:
        raise TypeError("O objeto não é um Animal")
    
    print(falar_animal(cachorro("Rex")))
    print(falar_animal(gato("Mia")))
    print(falar_animal(vaca("Mimosa")))
    print(falar_animal(pato("Donald")))


    
    


    




   
    





    
    

    

 

 
    
