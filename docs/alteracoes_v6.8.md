# Alterações da v6.8 (face à v6.7)

Motivo: na revisão de casos, o Camboja, a Nicarágua, o Equador e o Peru saíam “Forte” com instituições muito
fracas (bloco F2 entre 7 e 22), desemprego oficial quase nulo por causa do trabalho informal e crédito elevado
contado como virtude. A configuração está em `config/v6.8.yaml` (herda a v6.7).

1. **Teto institucional.** Se o bloco F2 (qualidade institucional) tiver score abaixo de 25, com cobertura
   suficiente, a classe não passa de Moderado (`teto_instituicoes`).
2. **Crédito ao setor privado em forma de U.** Nota máxima entre 40% e 100% do PIB; desce até 0 em 20% e em 180%
   (“too much finance”, Arcand, Berkes e Panizza, 2015).
3. **Informalidade automatizada** com o emprego vulnerável da OIT (Banco Mundial SL.EMP.VULN.ZS), como
   substituição (penalização de 0,25 no fit share). É o indicador que contrabalança o desemprego oficial baixo
   nas economias informais.

Efeito no ranking de 2025: 13 países mudam de classe. Saem de Forte: Peru, Equador, Nicarágua, Camboja. Entram em
Forte: Espanha, Brunei, Tonga (crédito moderado, pouca informalidade). Cingapura passa a ter dados suficientes
(Intermediário, por causa do veto de dívida pública).

Backtest 2005–2021: AUC igual (default 0,74; cambial 0,69); a classe Forte fica mais confiável — default ou crise
cambial em 3 anos de 1,2% dos país-anos Fortes, contra 2,5% na v6.7.

No site: aviso “no limite entre duas classes” quando a nota está a menos de 2,5 pontos de um corte (e a classe
pode de fato mudar), explicação quando um teto ou um veto baixa a classe, e lista dos dados importantes faltando.
