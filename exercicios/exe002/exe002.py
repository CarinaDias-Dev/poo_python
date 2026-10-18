# Declaração de classe
class Gafanhoto:
    """
    Essa classe cria Gafanhoto, que é uma pessoa que tem nome e idade.

    Para criar uma nova pessoa use
    variavel = Gafanhoto(nome, idade)
    """
    def __init__(self, nome = '', idade= 0):
        #Atributos de Instância
        self.nome = nome
        self.idade = idade


    def aniversário(self):
        self.idade += 1


    def __str__(self) -> str:
        return f'{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade.'


# Declaração de Objetos
g1 = Gafanhoto('Maria', 17)
g1.aniversário()
print(g1)

g2 = Gafanhoto('Mauro', 53)
print(g2)

g3 = Gafanhoto()
print(g3)

#print(g1.__doc__) #Dunder Attribute
