
import pandas as pd
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

data_ini = datetime.today()
data_fim = data_ini + timedelta(days=7)

data_ini = data_ini.strftime("%Y-%m-%d")
data_fim = data_fim.strftime('%Y-%m-%d')


class Meteorologico:
    def __init__(self, key, city, data_ini, data_fim):
        self.key = key
        self.city = city
        self.data_ini = data_ini
        self.data_fim = data_fim

    def informacao(self):
        url = f'https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{self.city}/{self.data_ini}/{self.data_fim}?unitGroup=metric&include=days&key={self.key}&contentType=csv'
        dados = pd.read_csv(url)
        return dados


def filtra_dados(df):
    df = df[['name','datetime','tempmin','tempmax','temp','humidity']]
    df = df.rename(columns={
    'name':'CIDADE',
    'datetime':'DATA',
    'tempmin':'TEMPERATURA_MINIMA',
    'tempmax':'TEMPERATURA_MAXIMA',
    'temp':'TEMPERATURA',
    'humidity':'HUMIDADE'})
    return df


def grafico_temper():
    DadosTempo['DATA'] = pd.to_datetime(DadosTempo['DATA'])
    plt.figure(figsize=(10,5))
    plt.plot(DadosTempo['DATA'], DadosTempo['TEMPERATURA_MINIMA'], marker='o', label='Mínima')
    plt.plot(DadosTempo['DATA'], DadosTempo['TEMPERATURA_MAXIMA'], marker='o', label='Máxima')
    plt.title(f'Temperaturas em {cidade} nos Próximos 7 Dias')
    plt.xlabel('Data')
    plt.ylabel('Temperatura °C')
    plt.legend()
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()
    return plt.show()


def grafico_humidade():
    plt.figure(figsize=(10,5))
    plt.bar(DadosTempo['DATA'], DadosTempo['HUMIDADE'])
    plt.title(f'Umidade em {cidade} nos Próximos 7 Dias')
    plt.xlabel('Data')
    plt.ylabel('Umidade (%)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    return plt.show()
    

cidade = 'Boston'
boston = Meteorologico(f'8YSH2ETN63LNQV6SL9RBLCS8R', cidade, data_ini, data_fim)
DadosTempo = boston.informacao()
#colunas = DadosTempo.columns
DadosTempo = filtra_dados(DadosTempo)

grafico_temper()
grafico_humidade()
###############################################################################

print('-------------------------------------------------------')
print(f"-------- Previsão do dia {cidade} --------")
print("Temperatura {}°C".format(DadosTempo['TEMPERATURA'][0]))
print("Temperatura máxima {}°C".format(DadosTempo['TEMPERATURA_MAXIMA'][0]))
print("Temperatura minima {}°C".format(DadosTempo['TEMPERATURA_MINIMA'][0]))
print("Humidade do ar {}%".format(DadosTempo['HUMIDADE'][0]))
print('-------------------------------------------------------')

