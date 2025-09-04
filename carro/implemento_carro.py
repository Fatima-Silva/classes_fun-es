from carro import Carro



carro1 = Carro("Toyota", "Corolla", 2020)
carro2 = Carro("Honda", "Civic", 2019)
carro3 = Carro("Volkswagen", "Golf", 2021)


print(f"Carro 1: {carro1.marca} {carro1.modelo}")
print(f"Carro 2: {carro2.marca} {carro2.modelo}")


carro1.acelerar(30)
carro2.acelerar(20)
print(f"Velocidade do carro 1: {carro1.velocidade} km/h")
print(f"Velocidade do carro 2: {carro2.velocidade} km/h")






