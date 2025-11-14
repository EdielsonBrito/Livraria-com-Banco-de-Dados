
# ARQUIVO: plataforma/stand/romance.py


from plataforma.stand.item_stand import ItemStand

class Romance(ItemStand):
    """
    Representa um livro do gênero Romance.
    Herda atributos e métodos de ItemStand.
    """

    def __init__(self, nome, preco):
        # Chama o construtor da classe mãe (ItemStand)
        super().__init__(nome, preco)

    def aplicar_desconto(self):
        # Aplica 10% de desconto ao preço do livro
        self._preco -= self._preco * 0.10  

    def __str__(self):
        # Retorna uma representação amigável do livro
        return f'{self._nome} - R${self._preco:.2f}'
        