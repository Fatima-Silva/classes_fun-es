class Carro:
     def mover(self):
        return "O carro está se movendo"
     def ligar_motor(self):
        return "O motor do carro está ligado"   
class Bicicleta:
        def mover(self):
            return "A bicicleta está se movendo"
        def tocar_campainha(self):
            return "A campainha da bicicleta está tocando"
        
        def Simular_movimento(veiculo):
           print(veiculo.mover())

Carro = Carro()
Bicicleta = Bicicleta()


    