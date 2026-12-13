# Alterações da v7.6 (face à v7.5)

**Motivo.** Testei os dados que existem nas fontes abertas e ainda não estavam no método. Para entrar na nota, um
dado tinha de medir o que diz medir, cobrir muitos países e não repetir outro indicador. O teste empírico foi a
crise nos 3 anos seguintes, 1995–2021. Configuração: `config/v7.6.yaml`.

## Entram na nota

| Dado | Fonte | Onde entra | Porquê |
|---|---|---|---|
| Qualidade das estatísticas (SPI, 0–100) | Banco Mundial `IQ.SPI.OVRL`, 188 países | F1, no lugar do PEFA (que não tinha fonte aberta), como substituição; verde 80, vermelho 50 | Mede a capacidade do Estado de medir o que faz e diz quanto se pode confiar nos outros números. Andorra tem 45, a Dinamarca 95. |
| Juros da dívida em % da receita, governo central | Banco Mundial `GC.XPN.INTP.RV.ZS` | C, como recurso quando o FMI não tem o dado ou o seu último dado tem 2+ anos a menos | Correlação de 0,93 com o dado do FMI onde há os dois; AUC de 0,70 para defaults. Ganham o dado Nauru, Samoa, Singapura e Somália. |

O mecanismo é geral: `alternativa` em `pipeline/fontes.yaml` e `usar_alternativas` na configuração.

## Testados e deixados de fora da nota

- **Reservas líquidas dos bancos (% dos ativos).** Baixas antes de crises bancárias (mediana de 9% contra 17%), mas
  por uma razão errada: os bancos dos países ricos financiam-se nos mercados e têm pouca liquidez parada (Dinamarca
  4%, Nigéria 55%). Na nota, premiariam os sistemas bancários pouco desenvolvidos.
- **Dívida privada total (FMI).** Repete o crédito privado: AUC de 0,77 para crises bancárias nos dois casos.
- **Diferença entre juros de empréstimos e de depósitos.** Sinal fraco (AUC de 0,58–0,63).

Ficam como **contexto** nas fichas e nas descargas, sem entrar na nota, com mais 13 séries: massa monetária,
poupança, rendas de recursos naturais, ajuda externa, exportações de alta tecnologia, bolsa, adultos com conta
bancária, crianças que não sabem ler aos 10 anos, desnutrição crónica, rendimento dos 10% mais ricos, poluição do
ar, stress hídrico e energia renovável.

## Efeito em 2025

- As notas mudam entre −1,3 e +1,9 pontos (média +0,3). O fit share médio passa de 69,0% para 69,8%.
- Andorra desce de 83,6 para 82,3: as suas estatísticas são fracas (SPI 45).
- Mudam de classe:
  - Kiribati: Moderado → Intermédio;
  - El Salvador: Frágil → Intermédio;
  - Nauru: passa a ter classe (Moderado, com «dados limitados»), porque ganha um dado fiscal.
- **Backtest:** AUC de 0,75 para default (igual), 0,72 para crise cambial (0,71) e 0,72 para default ou cambial
  (igual). O SPI só existe desde 2016, por isso pesa pouco no backtest.

## Reprodutibilidade

Todas as versões anteriores têm `pefa` em `ignorar_dados` e não usam a alternativa dos juros. O backtest da v7.5
dá um resultado idêntico ao de antes.

## Adenda: risco de crise bancária e significado das classes (não muda a nota)

**Problema.** No backtest, a nota não antecipa as crises bancárias. Entre os países-ano em Forte, 15,9% tiveram uma
crise bancária nos 3 anos seguintes; entre os Críticos, 0%. Estas crises (sobretudo as de 2007–2009) aconteceram em
países ricos com crédito a crescer depressa.

**Risco de crise bancária** (`pipeline/risco_bancario.py`). É um indicador à parte, mostrado nas fichas e nos CSV,
que não entra na nota. É a média de cinco sinais, cada um de 0 a 100, com pelo menos 2 sinais com dados dos últimos
3 anos.

| Sinal | 0 (seguro) → 100 (risco) | AUC sozinho |
|---|---|---|
| Crédito acima da tendência | 0 → 10 p.p. do PIB | 0,77 |
| Subida do crédito em 5 anos | 5 → 20 p.p. do PIB | 0,78 |
| Crédito privado | 60 → 120% do PIB | 0,79 |
| Dívida das famílias | 40 → 80% do PIB | 0,73 |
| Capital dos bancos | 12 → 6% dos ativos | 0,68 |

Testados e postos de parte: crédito malparado (0,51), conta corrente (0,48), desvio do câmbio real (0,52) e juros
reais (0,58).

**Resultados do teste:**
- AUC do índice, 1998–2014: 0,79.
- Só países de rendimento alto: 0,75, quando o PIB per capita sozinho dá 0,55. O índice não mede só a riqueza.
- No backtest 2005–2014, crise bancária nos 3 anos seguintes:

| Risco | Limiar | Com crise |
|---|---|---|
| Baixo | < 25 | 1,8% |
| Médio | 25–50 | 5,7% |
| Alto | ≥ 50 | 15,7% |

- **Limites:**
  - quase todas as crises são de 2007–2009;
  - os limites dos sinais são números redondos fixados antes do teste.

Em 2025 há 14 países em risco alto: Canadá, China, Coreia, Vietname, Timor-Leste, Japão, Dinamarca, Suécia, Austrália,
Reino Unido, Suíça, Noruega, Hong Kong e Nova Zelândia.

**Significado da classe.** Cada ficha diz quantos países dessa classe tiveram um default ou uma crise cambial nos 3
anos seguintes, entre 2005 e 2021. Por exemplo, Moderado: 5 em cada 100; Forte: 1; Crítico: 35. Os números vêm do
painel do backtest da versão oficial.
