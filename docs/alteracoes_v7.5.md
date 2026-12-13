# Alterações da v7.5 (face à v7.4)

**Motivo.** Países com poucos dados pareciam melhores do que são. Andorra estava em 5.º lugar com classe Forte,
com dados para só 56% do que o método avalia (a Dinamarca tem 79%). A nota usa apenas os indicadores que existem:
se faltam justamente os que poderiam correr mal (bancos, dívida externa, desemprego), a falta não pesa. Em Andorra
a área «Preços, moeda e bancos» tinha 100 só com a inflação. O mesmo acontecia com Liechtenstein (41% dos dados,
Forte), Aruba (50%, Forte) e Antígua e Barbuda (60%, Forte). A configuração está em `config/v7.5.yaml`.

## 1. Áreas com poucos dados

Uma área com cobertura abaixo de 0,5 é puxada para 50 em proporção ao que falta:
nota = 50 + (nota − 50) × cobertura ÷ 0,5. **Só para baixo:** uma área má com poucos dados não sobe. Numa
primeira versão, simétrica, o Iémen subia de Crítico para Frágil, o que contraria a regra do método de que a falta
de dados nunca dá vantagem.

## 2. Teto por falta de dados

Sem dados para pelo menos 65% do que o método avalia, a classe não passa de Moderado. O valor de 65% é o limiar a
partir do qual o site já dizia «dados disponíveis: boa».

## Efeito em 2025

| País | Dados | Antes | Depois |
|---|---|---|---|
| Andorra | 56% | 85,5 Forte (5.º) | 83,6 Moderado (8.º) |
| Liechtenstein | 41% | 79,9 Forte (16.º) | 76,2 Moderado (31.º) |
| Aruba | 50% | 79,5 Forte (18.º) | 78,1 Moderado (22.º) |
| Antígua e Barbuda | 60% | 75,2 Forte (36.º) | 75,1 Moderado (36.º) |
| Tuvalu | 50% | 69,1 (62.º) | 66,2 (71.º) |
| Ilhas Marshall | 56% | 66,6 (69.º) | 65,2 (79.º) |

Os países com dados completos não mudam. Backtest: AUC 0,75 (default) e 0,72 (default ou cambial), como na v7.4.

## Site

- Os países com menos de 65% dos dados têm a etiqueta «dados limitados» no Explorar e não entram nos destaques
  («Notas mais altas / mais baixas») da página inicial.
- O resumo da ficha explica o teto: «só há dados para 56% do que o método avalia…».

## O que fica por resolver

A nota de Andorra continua alta (83,6) porque o que se mede é de facto bom: rendimento alto, dívida pública de
30% do PIB, excedente orçamental e inflação de 2,4%. Para a avaliar por completo faltam dados que as fontes
internacionais não publicam para microestados: setor bancário (crédito, malparado, capital), dívida externa,
reservas e desemprego.
