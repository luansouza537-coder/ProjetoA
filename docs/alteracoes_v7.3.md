# Alterações da v7.3 (face à v7.2)

**Motivo.** Dar dados a indicadores do método que nenhum país tinha, usando fontes abertas que já são
descarregadas automaticamente e atualizadas todos os anos. A configuração está em `config/v7.3.yaml` (herda a v7.2).
Pesos, escalas e regras não mudam.

## 1. Taxa de suicídio

- **Fonte:** OMS via Banco Mundial (`SH.STA.SUIC.P5`), já descarregada desde a v6.7.
- **Problema:** a OMS publica estimativas a cada 3–4 anos (a última cobre 2021). Com a janela dos índices anuais
  (3 anos), o dado era descartado em todos os países.
- **Mudança:** passa à janela das avaliações periódicas (6 anos; aviso «Antigo» depois de 3).

## 2. Pobreza multidimensional

- **Fonte:** Índice de Pobreza Multidimensional global do PNUD e da OPHI, via Our World in Data
  (`share-multi-poverty`, % da população). É o indicador que o método pede, sem substituição.
- **Cobertura:** só países em desenvolvimento, com inquérito nos últimos 5 anos. Nos restantes continua em falta,
  como antes (não há imputação).
- As versões anteriores ignoram este dado (`ignorar_dados`), para os seus resultados continuarem iguais.

## 3. Outros dados (não entram na nota)

Secção nova `outros` em `pipeline/fontes.yaml`, mostrada na ficha de cada país (com a mediana da região) e nas
descargas em CSV: população, tamanho da economia, impostos, despesa em saúde, em educação e militar, investigação e
desenvolvimento, desemprego jovem, banda larga, mulheres no parlamento e emissões de CO₂ por pessoa (todos do Banco
Mundial). Para acrescentar outro basta uma linha nesse ficheiro.

## Efeito em 2025

- Notas: variação entre −0,8 e +1,2 pontos (média +0,2); dados disponíveis de 68,2% para 69,0% em média.
- Mudam de classe 4 países que estavam a menos de meio ponto do limite: Japão e Antígua e Barbuda (Moderado →
  Forte), Argélia (Intermédio → Moderado) e Togo (Frágil → Intermédio).
- Backtest igual ao da v7.2 (AUC 0,75 para default, 0,72 para default ou crise cambial).

## O que continua sem dados

Salário médio e mínimo (OIT/ILOSTAT, exige liberar o acesso a `ilostat.ilo.org`), inflação subjacente, expectativas
de inflação, vendas a retalho, regras fiscais, PEFA, execução do investimento, EGDI, SIGI, restrições religiosas
(Pew) e emigração de qualificados: sem fonte aberta nos sites a que o pipeline tem acesso.
