class Animal:
    def __init__(self, nome, especie):
        self._nome = nome
        self._especie = especie

    def alimentar(self):
        raise NotImplementedError

    def tratar(self):
        raise NotImplementedError

    def __str__(self):
        return f"{self._nome} ({self._especie})"