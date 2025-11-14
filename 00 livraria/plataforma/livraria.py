
# ARQUIVO: plataforma/livraria.py


from banco_sqlite import conectar
from plataforma.avaliacao import Avaliacao
from plataforma.stand.item_stand import ItemStand

class Livraria:
    # Lista que guarda todas as livrarias criadas
    livrarias = []

    def __init__(self, nome, categoria):
        # Atributos privados da classe (usam "_")
        self._nome = nome
        self._categoria = categoria
        self._ativo = True                  # Define se a livraria está ativa
        self._avaliacao = []                # Guarda avaliações feitas
        self._stand = [] 
        
        # salva no DB e obtém id
        con = conectar()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO livrarias (nome, categoria, ativo) VALUES (?, ?, ?)",
            (self._nome, self._categoria, 1)
        )
        self.id = cur.lastrowid
        con.commit()
        con.close()
                           # Guarda os livros da livraria
        Livraria.livrarias.append(self)     # Adiciona esta instância à lista geral

    def __str__(self):
        # Retorna uma descrição simples da livraria
        return f'{self._nome} | {self._categoria} | {"Ativo" if self._ativo else "Inativo"}'

    @classmethod
    def listar_livrarias(cls):
        con = conectar()
        cur = con.cursor()
        cur.execute("SELECT id, nome, categoria, ativo FROM livrarias")

        # Exibe todas as livrarias criadas até agora
        print(f'{"ID":<4} {"Nome da Livraria":<20} | {"Categoria":<15} | {"Ativo"}')
        print('-' * 60)
        for livraria in cls.livrarias:
            print(f'{"ID":<4} {livraria._nome:<20} | {livraria._categoria:<15} | {livraria.ativo}')
        con.close()

    @property
    def ativo(self):
        # Propriedade que retorna o status ativo/inativo de forma legível
        return 'Verdadeiro' if self._ativo else 'Falso'

    def receber_avaliacao(self, leitor, nota):
        # Cria uma nova avaliação, se a nota for válida (entre 1 e 10)
        if 0 < nota <= 10:
            # salva no DB
            con = conectar()
            cur = con.cursor()
            cur.execute(
                "INSERT INTO avaliacoes (leitor, nota, livraria_id) VALUES (?, ?, ?)",
                (leitor, nota, self.id)
            )
            con.commit()
            con.close()

            avaliacao = Avaliacao(leitor, nota)
            self._avaliacao.append(avaliacao)

    def media_avaliacoes(self):
        # Calcula a média das notas recebidas
        #if not self._avaliacao:
            #return '_'
        #soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
        #quantidade = len(self._avaliacao)
        #return round(soma_das_notas / quantidade, 1)

        con = conectar()
        cur = con.cursor()
        cur.execute("SELECT AVG(nota) FROM avaliacoes WHERE livraria_id = ?", (self.id,))
        row = cur.fetchone()
        con.close()
        if not row or row[0] is None:
            return '_'
        return round(row[0], 1)

    def adicionar_no_stand(self, item):
        # Adiciona um item (livro) ao stand se for do tipo correto
         if isinstance(item, ItemStand):
            # salva no DB
            con = conectar()
            cur = con.cursor()
            cur.execute(
                "INSERT INTO livros (nome, preco, categoria, livraria_id) VALUES (?, ?, ?, ?)",
                (item._nome, item._preco, self._categoria, self.id)
            )
            con.commit()
            con.close()
            self._stand.append(item)

    def exibir_stand(self):
        # Mostra todos os livros disponíveis no stand
        print(f'Stand da Livraria {self._nome}\n')
         # buscar do DB (mais fiel ao estado real)
        con = conectar()
        cur = con.cursor()
        cur.execute("SELECT nome, preco FROM livros WHERE livraria_id = ?", (self.id,))
        rows = cur.fetchall()
        if not rows:
            print("Nenhum item no stand.")
        else:
            for i, (nome, preco) in enumerate(rows, start=1):
                 print(f'{i}. {nome} - R${preco:.2f}')
            #for i, item in enumerate(self._stand, start=1):
            #print(f'{i}. {item._nome} - R${item._preco:.2f}')
        con.close()