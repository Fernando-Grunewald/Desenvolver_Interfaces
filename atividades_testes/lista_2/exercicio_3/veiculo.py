class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def ligar(self, veiculo): # obs self
        if veiculo == "ligado":
            return True
        elif veiculo == "desligado":
            return False
        
    
class Carro(Veiculo):
    def __init__(self, marca, modelo, portas):
        super().__init__(marca, modelo)
        self.portas = portas


    
        