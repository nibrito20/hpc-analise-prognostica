import numpy as np
import matplotlib.pyplot as plt

anos = np.array([2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023])
consumo_twh = np.array([185, 195, 205, 205, 205, 215, 212, 218, 222, 232, 242, 260, 280, 298, 335, 335])

fator_emissao = 0.40
emissoes_historicas = (consumo_twh * 1e9 * fator_emissao) / 1e3

anos_norm = anos - anos[0]
coeficientes = np.polyfit(anos_norm, emissoes_historicas, 2)
modelo_base = np.poly1d(coeficientes)

anos_projecao = np.arange(2008, 2031)
anos_projecao_norm = anos_projecao - anos[0]

predicao_inercial = modelo_base(anos_projecao_norm)
valor_2030_inercial = predicao_inercial[-1]

predicao_acelerada = np.copy(predicao_inercial)
for i, ano in enumerate(anos_projecao):
    if ano > 2023:
        anos_pos_2023 = ano - 2023
        predicao_acelerada[i] = predicao_inercial[i] * (1.03 ** anos_pos_2023)
valor_2030_acelerada = predicao_acelerada[-1]

plt.figure(figsize=(10, 6.5))

plt.scatter(anos, emissoes_historicas, color='red', s=40, label='Dados Históricos Reais (Costa, 2025)', zorder=5)

plt.plot(anos_projecao, predicao_inercial, '--', color='blue', linewidth=2, label='Prognóstico I: Tendência Inercial Histórica')
plt.plot(anos_projecao[15:], predicao_acelerada[15:], ':', color='purple', linewidth=2.5, label='Prognóstico II: Tendência de Alta Demanda (Aceleração Tecnológica)')

plt.scatter(2030, valor_2030_inercial, color='blue', marker='o', s=80, zorder=6)
plt.text(2030, valor_2030_inercial, f'  {valor_2030_inercial/1e6:.2f}M t', color='blue', va='center', fontweight='bold')

plt.scatter(2030, valor_2030_acelerada, color='purple', marker='^', s=80, zorder=6)
plt.text(2030, valor_2030_acelerada, f'  {valor_2030_acelerada/1e6:.2f}M t', color='purple', va='bottom', fontweight='bold')

plt.title('Análise Prognóstica das Emissões de CO2 em Infraestruturas de HPC (Horizonte 2030)', fontsize=12, fontweight='bold', pad=15)
plt.xlabel('Ano', fontsize=11)
plt.ylabel('Emissões Globais de CO2 (Toneladas)', fontsize=11)
plt.xlim(2007, 2032)
plt.xticks(np.arange(2008, 2031, 2))
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper left', fontsize=10)

print("="*65)
print("     VALORES PROGNÓSTICOS PROJETADOS PARA O ARTIGO (2030)")
print("="*65)
print(f"Prognóstico I (Tendência Inercial):  {valor_2030_inercial:,.2f} toneladas de CO2")
print(f"Prognóstico II (Alta Demanda):       {valor_2030_acelerada:,.2f} toneladas de CO2")
print("="*65)

plt.tight_layout()
plt.show()
