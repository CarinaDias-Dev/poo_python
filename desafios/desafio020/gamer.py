from rich import print
from rich.panel import Panel

class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = list()


    def add_favoritos(self, game):
        self.favoritos.append(game)



    def ficha(self):
        conteudo = f'[black on white]Nome verdadeiro: {self.nome}[/]'
        for num, game in enumerate(self.favoritos):
            conteudo += f'\n:video_game: [blue]{game}[/]'
        painel = Panel(conteudo, title=f'jogador <{self.nick}>', width=40)
        print(painel)


j1 = Gamer('João', 'Detoneitor2026')
j1.add_favoritos('Fortnite')
j1.add_favoritos('Super Mario Bros')
j1.add_favoritos('Sonic')
j1.ficha()
