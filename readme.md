# Análise Prognóstica do Consumo de Energia e Impacto Ambiental em Computação de Alto Desempenho (HPC)

Este repositório contém o modelo preditivo e os scripts de simulação quantitativa desenvolvidos para o artigo científico intitulado **"Impacto Ambiental em Computação de Alto Desempenho: Uma Análise Prognóstica das Emissões de Carbono Associadas ao Consumo de Energia"**.

O objetivo deste modelo é **preventivo e preditivo**, buscando mensurar os potenciais cenários de emissões de dióxido de carbono ($CO_2$) até o horizonte de **2030**, baseando-se na evolução histórica do consumo energético global de infraestruturas de processamento e Data Centers.

---

## 📊 Estrutura dos Modelos Prognósticos

O script realiza o ajuste de uma curva polinomial de 2º grau (Regressão Quadrática) sobre a série histórica de consumo energético (2008–2023). Os dados reais de consumo e os parâmetros de intensidade de carbono utilizados para calibrar o modelo foram extraídos e adaptados da pesquisa de **Costa (2025)**.

A partir do encerramento dos dados históricos em 2023, o modelo projeta dois caminhos de impacto ambiental:

1. **Prognóstico I (Tendência Inercial Histórica):** Projeta o volume de emissões caso o crescimento da infraestrutura global de HPC mantenha rigorosamente a mesma taxa de aceleração média registrada nos últimos 15 anos.
2. **Prognóstico II (Tendência de Alta Demanda / Aceleração Tecnológica):** Modela o impacto preventivo caso o avanço de tecnologias emergentes e o processamento de modelos de Inteligência Artificial de grande escala gerem um desvio incremental de 3% ao ano sobre o consumo a partir de 2024.

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

O modelo foi desenvolvido em **Python 3** utilizando as seguintes bibliotecas científicas:
* [NumPy](https://numpy.org/) - Para manipulação de vetores e ajuste polinomial (`polyfit`).
* [Matplotlib](https://matplotlib.org/) - Para a geração de gráficos com padrão de publicação acadêmica.

---

## 🚀 Como Executar o Script

### 1. Pré-requisitos
Certifique-se de ter o Python e o gerenciador de pacotes `pip` instalados. Instale as dependências necessárias executando:

```bash
pip install numpy matplotlib
```

### 1. Pré-requisitos
Certifique-se de ter o Python e o gerenciador de pacotes `pip` instalados. Instale as dependências necessárias executando:

```bash
pip install numpy matplotlib
```

### 2. Execução

Clone o repositório e execute o script principal para gerar os outputs textuais (no terminal) e a plotagem gráfica:

```bash
python simulacao_prognostica.py
```

## 🔬 Metodologia de Cálculo

As emissões de carbono foram quantificadas convertendo a energia total consumida em Terawatts-hora ($TWh$) para Quilowatts-hora ($kWh$) e aplicando um fator de emissão fixo para matrizes baseadas em combustíveis fósseis:

$$\text{Emissões (tCO}_2) = \frac{\text{Consumo (TWh)} \times 10^9 \times \text{Fator de Emissão}}{10^3}$$

- Fator de emissão adotado: $0,40 \text{ kg CO}_2/\text{kWh}$ (Conforme referenciado em Costa, 2025).
- Fator de conversão de escala: Divisão por $10^3$ para expressar o resultado final em toneladas métricas.

## 📌 Citação e Referências

Para citar este repositório / modelo preditivo:

MEDEIROS, A. M.; SIQUEIRA, L. M. S.; BARRETO, N. M. B. S. Impacto Ambiental em Computação de Alto Desempenho: Uma Análise Prognóstica das Emissões de Carbono Associadas ao Consumo de Energia. Recife: CESAR School, 2026.

### Fonte dos Dados Primários Utilizados:

O modelo matemático e a curva de calibração foram construídos a partir dos dados históricos extraídos de:

- COSTA, L. S. Inteligência artificial e sustentabilidade energética: impacto ambiental do consumo e compensação com energia solar. 2025. 39 f. Trabalho de Conclusão de Curso (Graduação em Engenharia de Energias Renováveis) – Centro de Tecnologia, Universidade Federal do Ceará, Fortaleza, 2025.

## 📈 Gráfico de Projeção Gerado

![Análise Prognóstica](./grafico_prognostico.png)
