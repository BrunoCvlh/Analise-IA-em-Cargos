import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


caminho_arquivo = r"C:\Users\bruno\PyCharmMiscProject\Global_Climate_Change_Data_2020_2025.csv"
df = pd.read_csv(caminho_arquivo)
df_brasil = df[df['Country'] == 'Brazil']

df_agregado = df_brasil.groupby('Year')[['Avg_Temperature(°C)', 'CO2_Emissions(Mt)']].mean().reset_index()
anos = df_agregado['Year'].unique()

sns.set_theme(style='darkgrid')
fig, ax1 = plt.subplots(figsize=(12, 6))

# eixo y temperatura
cor_temp = 'tab:red'
ax1.set_xlabel('Ano')
ax1.set_ylabel('Temperatura Média (°C)', color="red")
sns.lineplot(data=df_agregado, x='Year', y='Avg_Temperature(°C)', ax=ax1, color=cor_temp, marker='o', label='Temperatura Média')
ax1.tick_params(axis='y', labelcolor=cor_temp)
ax1.grid(False)

# eixo y emissões
ax2 = ax1.twinx()
cor_co2 = 'tab:blue'
ax2.set_ylabel('Emissões de CO2 (Mt)', color=cor_co2)
sns.lineplot(data=df_agregado, x='Year', y='CO2_Emissions(Mt)', ax=ax2, color=cor_co2, marker='s', label='Emissões de CO2')
ax2.tick_params(axis='y', labelcolor=cor_co2)

# 4. Finalização
plt.title('Tendência Anual: Temperatura Média vs. Emissões de CO2 no BRASIL')

lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax2.legend(lines + lines2, labels + labels2, loc='upper left')

ax1.set_xticks(anos)
plt.show()