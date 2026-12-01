from rich import print
from time import sleep


class Livro:
    def __init__(self, titulo, pag):
        self.titulo = titulo
        self.totpag = pag
        self.pag_atual = 1


        print(f":open_book: [blue]Você acabou de abrir o livro [red]'{self.titulo}' [/]com [green]{self.totpag}[/] páginas no total. Você está na página [yellow]{self.pag_atual}[/].")


    def avancar_pag(self, qtd=1):
        cont = 0
        for pg in range(0, qtd, 1):
            if not self.fim_livro():
                self.pag_atual += 1
                print(f"Pág{self.pag_atual} :arrow_forward: ", end='')
                cont += 1
                
        print(f'\nVocê avançou {cont} páginas.[blue] Agora você está na página [yellow]{self.pag_atual}[/]')
        if self.fim_livro:
            print( f':closed_book: Você chegou ao final do livro {self.titulo}')


    def fim_livro(self):
        return True if self.totpag == self.pag_atual else False



l1 = Livro('Python para Iniciantes', 10)
l1.avancar_pag(10)
