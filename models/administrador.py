from exceptions.exceptions import ArquivoException

class Administrador:
    def __init__(self):
        self.registros = []

    def registrar(self, info):
        self.registros.append(info)

        try:
            with open("data/registros.txt", "a", encoding="utf-8") as f:
                f.write(info + "\n")
        except:
            raise ArquivoException("Erro ao salvar arquivo")

    def mostrar_relatorio(self):
        print("\n--- RELATÓRIO (MEMÓRIA) ---")
        for r in self.registros:
            print(r)

        print("\n--- RELATÓRIO (ARQUIVO) ---")
        try:
            with open("data/registros.txt", "r", encoding="utf-8") as f:
                print(f.read())
        except:
            raise ArquivoException("Erro ao ler arquivo")

    def contar_tarefas(self):
        contagem = {}

        for r in self.registros:
            contagem[r] = contagem.get(r, 0) + 1

        print("\n--- CONTAGEM DE TAREFAS ---")
        for k, v in contagem.items():
            print(f"{k}: {v}x")