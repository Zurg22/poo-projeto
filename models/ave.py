from models.animal import Animal

class Ave(Animal):
    def __init__(self, nome):
        super().__init__(nome, "Ave")

    def alimentar(self):
        return f"{self._nome} está comendo sementes"

    def tratar(self):
        return f"{self._nome} teve as asas verificadas"