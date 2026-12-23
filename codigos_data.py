#Conjunto de códigos para trabalhar com datas

#data de hoje
from datetime import date
hoje = date.today()
print(hoje)

#data específica: formato (ano, mês, dia), útil para datas fixas.
aniversario = date(2026, 11, 24)
print(aniversario)

#acessando parte das datas
hoje = date.today()
print(f"Ano: {hoje.year}")
print(f"Mês: {hoje.month}")
print(f"Dia: {hoje.day}")

#trabalhando com data e hora: datetime
#obtendo date e hora atuais
from datetime import datetime
agora = datetime.now()
print(agora)
print(agora.year)
print(agora.month)
print(agora.day)
print(agora.hour)
print(agora.minute)
print(agora.second)

#calculando diferença entre as datas
from datetime import date
data_inicial = date(2025, 1, 1)
data_final = date(2025, 12, 31)
diferenca = data_final - data_inicial
print(f"Diferença em dias:{diferenca}")

#Dias até o vencimento
vencimento = date(2026, 12, 25)
hoje = date.today()
diferenca = (vencimento - hoje).days
print(f"Dias até o natal:{diferenca}")

#Dias de atraso
vencimento = date(2026, 11, 15)
hoje = date.today()
if hoje > vencimento:
    atraso = (hoje - vencimento).days
    print(f"Dias de atraso:{atraso}")
