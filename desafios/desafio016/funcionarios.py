from rich import print
from rich import inspect


class Funcionario:
    # Atibutos de classe
    empresa = "Curso em Vídeo"

    def __init__(self, nome, setor, cargo):
        # Atributos de uma instância
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self) -> str:
        return f":handshake: Olá, sou {self.nome} e sou [green]{self.cargo}[/green] do setor de {self.setor} da empresa {Funcionario.empresa} "


c1 = Funcionario("Maria", "Administração", "Diretora")
c2 = Funcionario("Pedro", "TI", "Programador")

print(c1.apresentacao())
print(c2.apresentacao())


#inspect(c1, methods=True)
#inspect(Funcionario)
