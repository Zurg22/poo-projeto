from models.animal import Animal

class Reptil(Animal):
    def __init__(self, nome):
        super().__init__(nome, "Réptil")

    def alimentar(self):
        return f"{self._nome} está comendo insetos"

    def tratar(self):
        return f"{self._nome} está recebendo aquecimento"