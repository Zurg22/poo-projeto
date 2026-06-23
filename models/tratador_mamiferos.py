from models.tratador import Tratador
from models.mamifero import Mamifero
from exceptions.exceptions import TratadorException

class TratadorMamiferos(Tratador):
    def executar_proxima(self):
        if self.fila_tarefas:
            tarefa = self.fila_tarefas[0]

            if not isinstance(tarefa.animal, Mamifero):
                raise TratadorException("Este tratador cuida apenas de mamíferos")

        return super().executar_proxima()