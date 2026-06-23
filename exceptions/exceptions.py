class ZooException(Exception):
    """Classe base para todas as exceções do sistema"""
    pass


class AnimalException(ZooException):
    """Erro relacionado a animais"""
    pass


class TratadorException(ZooException):
    """Erro relacionado a tratadores"""
    pass


class TarefaException(ZooException):
    """Erro relacionado a tarefas"""
    pass


class ArquivoException(ZooException):
    """Erro relacionado a arquivos"""
    pass