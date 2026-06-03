import pandas as pd
import numpy as np


# obtendo os dados 
try:
    print("Obtendo os dados...")
    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    #iso-8859-1 | utf-8 | latini1 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    #delimitando as variáveis
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]
    #agrupando a quantificaçao de variaveis quantitativa
    df_roubo_veiculo = df_roubo_veiculo.groupby('munic', as_index=False)['roubo_veiculo'].sum()
    
    #ordenancdo em decrescente:
    df_roubo_veiculo = df_roubo_veiculo.sort_values(by='roubo_veiculo', ascending=False)
    #print(df_roubo_veiculo)
except Exception as e:
    print(f'Erro ao obter dados: {e}')
    exit()


#obtendo informções 
try:
    print('Obtendo as informações a cerca dos roubos de carro')
    array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo'])

    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    mediana_roubo_veiculo = np.median (array_roubo_veiculo)
    distancia = abs((media_roubo_veiculo - mediana_roubo_veiculo) / mediana_roubo_veiculo)

    print('\nMedidas de tendencia central')
    print(40*'-')
    print(f'Média: {media_roubo_veiculo}')
    print(f'Médiana: {mediana_roubo_veiculo}')
    print(f'Distancia entre Média e Médiana: {distancia}')

    #Obtendo os quartis
    q1 = np.quantile(array_roubo_veiculo, 0.25)
    q2 = np.quantile(array_roubo_veiculo, 0.50)
    q3 = np.quantile(array_roubo_veiculo, 0.75)
    
    print('\nMedidas de posiçao')
    print(40*'-')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')

except Exception as e:
    print(f'erro ao calcular  as informações')