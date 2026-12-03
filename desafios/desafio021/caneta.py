from rich import print

class Caneta:
    def __init__(self, cor="azul"):
        escolha = ""
        match cor.lower().strip():
            case "azul":
                escolha = "[blue]"
            case "vermelho":
                escolha = "[red]"
            case "verde":
                escolha = "[green]"
            case _:
                escolha = "[write]"
        self.cor = escolha
        self.tampada = True


    def escrever(self, msg):
        if self.tampada:
            print(f":prohibited: A {self.cor} caneta[/] está tampada!")
        else:
            print(f"{self.cor}{msg} [/]", end='')

    def quebrar_linha(self, qtd=1):
        print(f"\n" * qtd, end='')
    
    def tampar(self):
        self.tampada = True

    def destampar(self):
        self.tampada = False


c1 = Caneta("azul")
c2 = Caneta("vermelho")
c3 = Caneta("verde")


c1.destampar()
c2.destampar()
c3.destampar()

c1.quebrar_linha()
c1.escrever("Helo word!")
c1.quebrar_linha(2)
c2.escrever("Testando...")
c2.quebrar_linha(2)
c3.escrever("Deu certo!")
c3.quebrar_linha(2)
c2.escrever("Programa aprovado!")
c2.quebrar_linha(2)
