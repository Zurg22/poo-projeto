from models.ave import Ave
from models.mamifero import Mamifero
from models.reptil import Reptil
from models.tarefa import Tarefa
from models.tratador_aves import TratadorAves
from models.tratador_mamiferos import TratadorMamiferos
from models.tratador import Tratador
from models.administrador import Administrador
from exceptions.exceptions import ZooException

class Sistema:

    def __init__(self):
        self.tratador_aves = TratadorAves("Leonardo Jardim")
        self.tratador_mamiferos = TratadorMamiferos("Paulo César Carpegiani")
        self.tratador_geral = Tratador("Ana")
        self.admin = Administrador()

    def menu(self):
        print("\n===== ZOOLÓGICO =====")
        print("1 - Alimentar")
        print("2 - Tratar")
        print("3 - Consulta")
        print("4 - Limpar")
        print("5 - Relatório")
        print("6 - Contagem")
        print("7 - Sair")

    def escolher_animal(self):
        print("\n1 - Ave\n2 - Mamífero\n3 - Réptil")
        op = input("Escolha: ")

        if op == "1":
            return Ave("Loro")
        elif op == "2":
            return Mamifero("Leão")
        elif op == "3":
            return Reptil("Cobra")
        return None

    def executar(self):
        while True:
            try:
                self.menu()
                op = input("Opção: ")

                if op in ["1","2","3","4"]:
                    animal = self.escolher_animal()
                    if not animal:
                        continue

                    tipos = {"1":"alimentar","2":"tratar","3":"consultar","4":"limpar"}
                    tarefa = Tarefa(tipos[op], animal)

                    if isinstance(animal, Ave):
                        self.tratador_aves.adicionar_tarefa(tarefa)
                        resultado = self.tratador_aves.executar_proxima()

                    elif isinstance(animal, Mamifero):
                        self.tratador_mamiferos.adicionar_tarefa(tarefa)
                        resultado = self.tratador_mamiferos.executar_proxima()

                    else:
                        self.tratador_geral.adicionar_tarefa(tarefa)
                        resultado = self.tratador_geral.executar_proxima()

                    print(resultado)
                    self.admin.registrar(resultado)

                elif op == "5":
                    self.admin.mostrar_relatorio()

                elif op == "6":
                    self.admin.contar_tarefas()

                elif op == "7":
                    break

            except ZooException as e:
                print("Erro do sistema:", e)

            except Exception as e:
                print("Erro inesperado:", e)