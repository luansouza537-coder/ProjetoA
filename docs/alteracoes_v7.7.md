# Alterações da v7.7 (face à v7.6)

**Critério.** Só entram dados com valores de 2022 ou mais recentes, que cubram pelo menos 180 países e que se
atualizem sozinhos numa fonte acessível ao pipeline. Ficam de fora os dados parados há anos (por exemplo, a emigração
de qualificados, cuja última base é de 2016) e as fontes a que o pipeline não chega. Configuração: `config/v7.7.yaml`.

## Entram na nota

Só mudam os pesos dentro das linhas: as áreas e as linhas mantêm o seu peso.

| Dado | Fonte | Países (último ano) | Onde | Escala |
|---|---|---|---|---|
| Vacinação contra o sarampo | OMS/UNICEF via BM `SH.IMM.MEAS` | 237 (2024) | Social › saúde, 10% | verde 95% (meta da OMS), vermelho 80% |
| Médicos por 1.000 habitantes | OMS via BM `SH.MED.PHYS.ZS` | 197 (2023) | Social › saúde, 10% | verde 2,5, vermelho 1 (falta crítica, OMS) |
| Conclusão do ensino primário | UNESCO via BM `SE.PRM.CMPT.ZS` | 184 (2025) | Social › educação, 20% | verde 95%, vermelho 70% |
| Cozinhar com gás ou eletricidade | OMS via BM `EG.CFT.ACCS.ZS` | 236 (2024) | Capacidade do Estado › infraestruturas, 25% | verde 95%, vermelho 50% |

Novos pesos dentro das linhas:
- **Saúde:** mortalidade infantil 25, gastos de saúde pagos pelas famílias 15, esperança de vida 25, subnutrição 15,
  vacinação 10, médicos 10.
- **Educação:** matrícula no superior 30, anos de escolaridade ajustados à aprendizagem 20, anos de escolaridade
  esperados 30, conclusão do primário 20.
- **Infraestruturas:** água, saneamento, eletricidade e cozinha limpa, 25 cada.

## Contexto (fichas e CSV, sem entrar na nota)

Exportações em % do PIB, investimento estrangeiro que entra, população urbana e participação no mercado de trabalho.

## Testados e postos de parte

Repetiam dados que já usamos:
- **Mortalidade até aos 5 anos:** repete a mortalidade infantil.
- **Trabalhadores assalariados:** repete o emprego vulnerável.
- **Inflação do Banco Mundial:** repete a do FMI.
- **Natalidade:** repete a fecundidade.

## Efeito em 2025

- As notas mudam entre −1,2 e +1,1 pontos (média −0,1).
- Exemplo: o Reino Unido desce 0,9 pontos, porque só 89% das crianças estão vacinadas contra o sarampo.
- Mudam de classe:
  - Bielorrússia: Frágil → Intermédio;
  - El Salvador: Intermédio → Frágil.

  Os dois estavam perto do limite entre classes.
- **Backtest:** AUC de 0,75 para default (igual) e 0,71 para crise cambial (0,72 na v7.6). Estes dados medem bem-estar
  e capacidade, não risco de crise, por isso era de esperar que mudassem pouco.

## Reprodutibilidade

Os quatro indicadores não existem nas configurações anteriores. O backtest da v7.6 dá um resultado idêntico ao de
antes.
