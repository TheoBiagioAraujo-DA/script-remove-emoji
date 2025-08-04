import pandas as pd
import emoji

def remove_emojis(texto):
    return emoji.replace_emoji(texto, replace='')


# Lê arquivo .xlsx
df = pd.read_excel('/home/theo-de-biagio/Downloads/contatos_loungeeventos.xlsx')

# Pega a coluna como uma lista
lista_nomes = df['Nome'].tolist()

# Nova lista sem emojis
nomes_sem_emojis = []

for nome in lista_nomes:
    nome_limpo = remove_emojis(str(nome))
    nomes_sem_emojis.append(nome_limpo)

# Coloca de volta no DataFrame
df['Nome'] = nomes_sem_emojis


# Salva o resultado em um novo arquivo
df.to_excel('contatos_lougeeventos_remasterizado.xlsx', index=False)

print("Processo finalizado com sucesso!")
