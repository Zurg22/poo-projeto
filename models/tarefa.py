from models.alimentacao import Alimentacao
from models.consulta_veterinaria import ConsultaVeterinaria
from exceptions.exceptions import TarefaException

class Tarefa:
    def __init__(self, tipo, animal):
        self.tipo = tipo
        self.animal = animal

    def executar(self):
        if self.tipo == "alimentar":
            return Alimentacao().alimentar(self.animal)

        elif self.tipo == "tratar":
            return self.animal.tratar()

        elif self.tipo == "consultar":
            return ConsultaVeterinaria().consultar(self.animal)

        elif self.tipo == "limpar":
            return f"Habitat de {self.animal} foi limpo"

        else:
            raise TarefaException("Tipo de tarefa inválido")