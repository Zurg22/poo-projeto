from models.tratador import Tratador
from models.ave import Ave
from exceptions.exceptions import TratadorException

class TratadorAves(Tratador):
    def executar_proxima(self):
        if self.fila_tarefas:
            tarefa = self.fila_tarefas[0]

            if not isinstance(tarefa.animal, Ave):
                raise TratadorException("Este tratador cuida apenas de aves")

        return super().executar_proxima()