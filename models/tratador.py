from collections import deque

class Tratador:
    def __init__(self, nome):
        self.nome = nome
        self.fila_tarefas = deque()

    def adicionar_tarefa(self, tarefa):
        self.fila_tarefas.append(tarefa)

    def executar_proxima(self):
        if self.fila_tarefas:
            tarefa = self.fila_tarefas.popleft()
            resultado = tarefa.executar()
            return f"{self.nome} realizou: {resultado}"
        else:
            return "Nenhuma tarefa na fila"