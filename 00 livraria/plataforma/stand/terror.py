
# ARQUIVO: plataforma/stand/terror.py


from plataforma.stand.item_stand import ItemStand

class Terror(ItemStand):
    """
    Representa um livro do gênero Terror.
    Herda atributos e métodos da classe ItemStand.
    """

    def __init__(self, nome, preco):
        super().__init__(nome, preco)

    def aplicar_desconto(self):
        # Aplica 10% de desconto ao preço
        self._preco -= self._preco * 0.10  

    def __str__(self):
        return f'{self._nome} - R${self._preco:.2f}'



