from models.animal import Animal

class Mamifero(Animal):
    def __init__(self, nome):
        super().__init__(nome, "Mamífero")

    def alimentar(self):
        return f"{self._nome} está comendo ração"

    def tratar(self):
        return f"{self._nome} recebeu cuidados veterinários"