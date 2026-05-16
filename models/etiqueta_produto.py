from rich import print
from rich.panel import Panel


class Produto:
    def __init__(self, produto, preco):
        self.nome_produto = produto
        self.preco = preco

    def __str__(self):
        return self.nome_produto

    def etiqueta(self):
        conteudo = f"{self.nome_produto.center(30, ' ')}"
        conteudo += f"{'-' * 30}"
        precof = f"R${self.preco:,.2f}"
        conteudo += f"{precof.center(30, '.')}"
        etiqueta = Panel(conteudo, title="Produto", width=34)
        print(etiqueta)