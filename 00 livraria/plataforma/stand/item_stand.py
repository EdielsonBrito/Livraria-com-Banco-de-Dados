
# ARQUIVO: plataforma/stand/item_stand.py


from abc import ABC, abstractmethod

class ItemStand(ABC):
    """
    Classe abstrata base para todos os itens de um stand.
    Define a estrutura que classes filhas (Romance, Terror) devem seguir.
    """

    def __init__(self, nome, preco):
        self._nome = nome
        self._preco = preco

    # Método abstrato: as subclasses precisam implementá-lo
    @abstractmethod
    def aplicar_desconto(self):
        pass
    