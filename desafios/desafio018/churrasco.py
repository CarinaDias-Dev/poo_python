from rich import print
from rich.panel import Panel

class Churrasco:

    #atributos de classe
    consumo_padrao:float = 0.400  # Cada pessoa come em média 400g de carne
    preco_kg:float = 82.40 # Cada Kg de carne custa

    def __init__(self, titulo,participantes):
        self.titulo = titulo
        self.participantes = participantes

    def __str__(self) -> str:
        return f'Esse é {self.titulo} com {self.participantes} pessoas participando'


    def calcular_qtd_carne(self) -> float:
        return self.participantes * Churrasco.consumo_padrao

    def calcular_custo_total(self) -> float:
        return self.calcular_qtd_carne() * Churrasco.preco_kg

    def calcular_custo_individual(self) -> float:
        return self.calcular_custo_total() / self.participantes


    def analisar(self):
        conteudo = f'Analisando [green]{self.titulo}[/] com [blue]{self.participantes} convidados[/]'
        conteudo += f'\nCada participante comerá {Churrasco.consumo_padrao:.3f}Kg e cada Kg custa {Churrasco.preco_kg}.'
        conteudo += f'\nRecomendo [blue]comprar {self.calcular_qtd_carne():.3f}Kg[/] de carne'
        conteudo += f'\nO custo total será de R${self.calcular_custo_total():.2f}'
        conteudo += f'\nCada pessoa pagará R${self.calcular_custo_individual():.2f}'
        analisar = Panel(conteudo, title=self.titulo, width=60)
        print(analisar)


c1 = Churrasco('Churrasco com os amigos', 15)
c1.analisar()

c2 = Churrasco('Fim de Ano', 30)
c2.analisar()