from rich import print
from rich.table import Table

tabela = Table(title='Tabela de Preços')

tabela.add_column('nome', justify='right', style='red')
tabela.add_column('Preço', justify='center', style='blue')

tabela.add_row('Lápis', '1.50')
tabela.add_row('Borracha', 'R$5,00')

print(tabela)
