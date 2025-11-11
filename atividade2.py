class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def exibir_info(self):
        return fMarca: {self.marca}, Modelo: {self.modelo}


class Carro(Veiculo):
    def __init__(self, marca, modelo, numero_portas):
        super().__init__(marca, modelo)
        self.numero_portas = numero_portas

    def exibir_info(self):
        return fMarca: {self.marca}, Modelo: {self.modelo}, Portas: {self.numero_portas}


# Exemplo de uso
if __name__ == "__main__":
    carro1 = Carro("Toyota", "Corolla", 4)
    print(carro1.exibir_info())