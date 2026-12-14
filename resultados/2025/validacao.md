# Validação dos dados — ano de referência 2025

Gerado por `python -m pipeline validar`. Regras em `pipeline/validacao.yaml`; correções em `dados/correcoes.yaml`; anomalias revisadas em `dados/validacao_revista.yaml`.

**A revisar: 0** · já revisadas: 73 · eventos por confirmar: 4 · fontes desatualizadas: 0

## Anomalias a revisar

Nenhuma.

## Eventos por confirmar

Defaults e conflitos herdados da última edição da fonte. Confirmar e declarar em `dados/eventos.yaml`.

| País | Indicador | Ano | Verificação | Detalhe |
|---|---|---|---|---|
| Congo, Rep. (COG) | default | 2025 | evento | credores privados externos: 1.3% do PIB; estado de 2024 (última edição BoC–BoE) |
| Dominica (DMA) | default | 2025 | evento | credores privados externos: 1.1% do PIB; estado de 2024 (última edição BoC–BoE) |
| Mozambique (MOZ) | default | 2025 | evento | credores privados externos: 1.0% do PIB; estado de 2024 (última edição BoC–BoE) |
| Sierra Leone (SLE) | default | 2025 | evento | credores privados externos: 3.3% do PIB; estado de 2024 (última edição BoC–BoE) |

## Atrasos por decidir

Atrasos a credores oficiais ou em moeda local registrados pelo Bank of Canada / Bank of England. A regra automática não os trata como calote, por isso não há alerta grave. Decidir caso a caso em `dados/eventos.yaml` (`default: atrasados` ou `default: nenhum` com a justificação).

| País | Indicador | Ano | Verificação | Detalhe |
|---|---|---|---|---|
| Afghanistan (AFG) | default | 2025 | por decidir | calote oficial/moeda local de 14.5% do PIB (BoC–BoE) |
| Antigua and Barbuda (ATG) | default | 2025 | por decidir | calote oficial/moeda local de 9.1% do PIB (BoC–BoE) |
| Central African Republic (CAF) | default | 2025 | por decidir | calote oficial/moeda local de 8.6% do PIB (BoC–BoE) |
| Congo, Dem. Rep. (COD) | default | 2025 | por decidir | calote oficial/moeda local de 1.3% do PIB (BoC–BoE) |
| Djibouti (DJI) | default | 2025 | por decidir | calote oficial/moeda local de 19.0% do PIB (BoC–BoE) |
| Gabon (GAB) | default | 2025 | por decidir | calote oficial/moeda local de 1.2% do PIB (BoC–BoE) |
| Gambia, The (GMB) | default | 2025 | por decidir | calote oficial/moeda local de 1.5% do PIB (BoC–BoE) |
| Grenada (GRD) | default | 2025 | por decidir | calote oficial/moeda local de 2.6% do PIB (BoC–BoE) |
| Haiti (HTI) | default | 2025 | por decidir | calote oficial/moeda local de 6.7% do PIB (BoC–BoE) |
| Iraq (IRQ) | default | 2025 | por decidir | calote oficial/moeda local de 15.5% do PIB (BoC–BoE) |
| Cambodia (KHM) | default | 2025 | por decidir | calote oficial/moeda local de 1.4% do PIB (BoC–BoE) |
| Mauritania (MRT) | default | 2025 | por decidir | calote oficial/moeda local de 3.0% do PIB (BoC–BoE) |
| Nicaragua (NIC) | default | 2025 | por decidir | calote oficial/moeda local de 6.2% do PIB (BoC–BoE) |
| Pakistan (PAK) | default | 2025 | por decidir | calote oficial/moeda local de 4.9% do PIB (BoC–BoE) |
| Sao Tome and Principe (STP) | default | 2025 | por decidir | calote oficial/moeda local de 13.5% do PIB (BoC–BoE) |
| Syrian Arab Republic (SYR) | default | 2025 | por decidir | calote oficial/moeda local de 17.7% do PIB (BoC–BoE) |
| Tanzania (TZA) | default | 2025 | por decidir | calote oficial/moeda local de 1.8% do PIB (BoC–BoE) |

## Anomalias já revisadas

| País | Indicador | Ano | Verificação | Detalhe | Revisão |
|---|---|---|---|---|---|
| Equatorial Guinea (GNQ) | capital_bancario | 2023 | limite | -6.403 fora de [0, 40] | aviso em correcoes.yaml |
| Chad (TCD) | capital_bancario | 2023 | limite | -1.044 fora de [0, 40] | aviso em correcoes.yaml |
| Naoero (NRU) | receita | 2025 | limite | 132.2 fora de [3, 120] | real: receitas do centro de processamento de requerentes de asilo pago pela Austrália |
| Naoero (NRU) | neet | 2024 | limite | 50.41 fora de [0, 50] | plausível: microestado com pouco emprego jovem |
| Somalia, Fed. Rep. (SOM) | neet | 2022 | limite | 50.95 fora de [0, 50] | plausível: conflito e pouca escolarização |
| Greece (GRC) | matricula_superior | 2023 | limite | 165.1 fora de [0, 150] | real: taxa bruta (inclui inscritos fora da idade e inativos) |
| Hong Kong SAR, China (HKG) | movel | 2024 | limite | 364.8 fora de [0, 250] | real: muitos cartões por pessoa e visitantes |
| Burundi (BDI) | participacao_feminina | 2025 | limite | 103.3 fora de [0, 100] | real: rácio mulheres/homens, pode passar de 100 |
| Moldova (MDA) | participacao_feminina | 2025 | limite | 100.1 fora de [0, 100] | real: rácio mulheres/homens, pode passar de 100 |
| Macao SAR, China (MAC) | tfr | 2024 | limite | 0.582 fora de [0.6, 8] | real: das fecundidades mais baixas do mundo |
| Haiti (HTI) | credito_privado | 2025 | quebra | mediana dos anos anteriores 8.342 → 3.208 | aviso em correcoes.yaml |
| Sao Tome and Principe (STP) | credito_privado | 2023 | quebra | mediana dos anos anteriores 21.19 → 7.816 | plausível: revisão em alta do PIB |
| Timor-Leste (TLS) | credito_privado | 2025 | quebra | mediana dos anos anteriores 13.2 → 39.15 | plausível: crédito cresce a partir de base baixa |
| Hong Kong SAR, China (HKG) | divida_publica | 2025 | quebra | mediana dos anos anteriores 3.1 → 12.1 | real: emissão de obrigações desde 2023 |
| Kuwait (KWT) | divida_publica | 2025 | quebra | mediana dos anos anteriores 5.15 → 14.6 | real: nova lei da dívida de 2025 |
| Turkmenistan (TKM) | divida_publica | 2025 | quebra | mediana dos anos anteriores 9.7 → 3.1 | plausível: revisão do FMI; dados opacos |
| Tuvalu (TUV) | divida_publica | 2025 | quebra | mediana dos anos anteriores 8.4 → 2.8 | plausível: amortizações e PIB maior |
| Bolivia (BOL) | reservas_meses | 2025 | quebra | mediana dos anos anteriores 4.035 → 0.5137 | real: crise cambial da Bolívia |
| Croatia (HRV) | reservas_meses | 2025 | quebra | mediana dos anos anteriores 7.026 → 0.7876 | real: adesão ao euro em 2023 (reservas passam para o BCE; perfil P2) |
| Haiti (HTI) | divida_externa | 2025 | quebra | mediana dos anos anteriores 15.44 → 2.579 | aviso em correcoes.yaml |
| Nigeria (NGA) | divida_externa | 2025 | quebra | mediana dos anos anteriores 19.97 → 51.48 | plausível: desvalorização do naira reduziu o RNB em dólares |
| Somalia, Fed. Rep. (SOM) | divida_externa | 2025 | quebra | mediana dos anos anteriores 42.08 → 13.81 | real: perdão da dívida (HIPC) em dez. 2023 |
| Turkmenistan (TKM) | divida_externa | 2025 | quebra | mediana dos anos anteriores 16 → 5.665 | plausível: amortizações |
| Lebanon (LBN) | va_manufatura | 2021 | quebra | mediana dos anos anteriores 7.747 → 1.427 | real: crise libanesa |
| Lebanon (LBN) | fbkf | 2024 | quebra | mediana dos anos anteriores 6.729 → 1.445 | real: colapso do investimento |
| Ethiopia (ETH) | remessas | 2024 | quebra | mediana dos anos anteriores 0.4124 → 4.767 | real: flutuação do birr em 2024 reduziu o PIB em dólares |
| West Bank and Gaza (PSE) | remessas | 2025 | quebra | mediana dos anos anteriores 17.91 → 4.038 | real: guerra e fim do trabalho em Israel |
| Bhutan (BTN) | npl | 2024 | quebra | mediana dos anos anteriores 6.885 → 2.222 | real: limpeza ou deterioração do crédito malparado |
| Cyprus (CYP) | npl | 2025 | quebra | mediana dos anos anteriores 8.328 → 2.135 | real: limpeza ou deterioração do crédito malparado |
| Djibouti (DJI) | npl | 2024 | quebra | mediana dos anos anteriores 11.41 → 3.069 | real: limpeza ou deterioração do crédito malparado |
| Fiji (FJI) | npl | 2021 | quebra | mediana dos anos anteriores 2.757 → 8.484 | real: limpeza ou deterioração do crédito malparado |
| Greece (GRC) | npl | 2025 | quebra | mediana dos anos anteriores 10.03 → 2.951 | real: limpeza ou deterioração do crédito malparado |
| India (IND) | npl | 2025 | quebra | mediana dos anos anteriores 5.677 → 2.063 | real: limpeza ou deterioração do crédito malparado |
| Cambodia (KHM) | npl | 2024 | quebra | mediana dos anos anteriores 1.904 → 6.563 | real: limpeza ou deterioração do crédito malparado |
| Macao SAR, China (MAC) | npl | 2025 | quebra | mediana dos anos anteriores 1.078 → 4.434 | real: limpeza ou deterioração do crédito malparado |
| Nepal (NPL) | npl | 2025 | quebra | mediana dos anos anteriores 2.061 → 5.154 | real: limpeza ou deterioração do crédito malparado |
| San Marino (SMR) | npl | 2025 | quebra | mediana dos anos anteriores 56.03 → 14.8 | real: limpeza ou deterioração do crédito malparado |
| Tanzania (TZA) | npl | 2025 | quebra | mediana dos anos anteriores 6.485 → 2.475 | real: limpeza ou deterioração do crédito malparado |
| Ukraine (UKR) | npl | 2025 | quebra | mediana dos anos anteriores 37.74 → 13.92 | real: limpeza ou deterioração do crédito malparado |
| Andorra (AND) | matricula_superior | 2024 | quebra | mediana dos anos anteriores 15.57 → 67.68 | aviso em correcoes.yaml |
| Eritrea (ERI) | internet | 2020 | quebra | mediana dos anos anteriores 1.837 → 14.35 | plausível: estimativa da UIT a partir de base muito baixa |
| Pakistan (PAK) | internet | 2024 | quebra | mediana dos anos anteriores 17.07 → 57.25 | plausível: nova série baseada em inquérito |
| Ecuador (ECU) | homicidios | 2023 | quebra | mediana dos anos anteriores 7.332 → 45.72 | real: onda de violência de 2023 |
| Haiti (HTI) | homicidios | 2023 | quebra | mediana dos anos anteriores 12.79 → 41.15 | real: violência dos gangues |
| El Salvador (SLV) | homicidios | 2022 | quebra | mediana dos anos anteriores 46.17 → 7.898 | real: queda após o regime de exceção |
| Venezuela, RB (VEN) | homicidios | 2022 | quebra | mediana dos anos anteriores 41.03 → 12.65 | aviso em correcoes.yaml |
| Venezuela, RB (VEN) | subnutricao | 2024 | quebra | mediana dos anos anteriores 15.55 → 5.3 | aviso em correcoes.yaml |
| Guyana (GUY) | pib_pc_ppp | 2025 | quebra | mediana dos anos anteriores 3.129e+04 → 9.79e+04 | real: produção de petróleo desde 2020 |
| Ethiopia (ETH) | servico_divida | 2025 | quebra | mediana dos anos anteriores 19.76 → 7.257 | aviso em correcoes.yaml |
| Fiji (FJI) | servico_divida | 2025 | quebra | mediana dos anos anteriores 7.843 → 21.25 | plausível: amortizações concentradas |
| Ghana (GHA) | servico_divida | 2025 | quebra | mediana dos anos anteriores 13.35 → 4.776 | aviso em correcoes.yaml |
| Lebanon (LBN) | servico_divida | 2025 | quebra | mediana dos anos anteriores 48.51 → 13.78 | aviso em correcoes.yaml |
| Thailand (THA) | servico_divida | 2025 | quebra | mediana dos anos anteriores 8.142 → 2.658 | plausível: exportações maiores e reembolsos antecipados |
| Vanuatu (VUT) | servico_divida | 2025 | quebra | mediana dos anos anteriores 6.281 → 16.38 | plausível: amortizações concentradas |
| Ghana (GHA) | combustiveis_exportacoes | 2025 | quebra | mediana dos anos anteriores 26.16 → 8.797 | real: exportações de ouro dispararam em 2025 |
| Israel (ISR) | combustiveis_exportacoes | 2022 | quebra | mediana dos anos anteriores 1.746 → 5.32 | real: exportação de gás desde 2020 |
| Kiribati (KIR) | combustiveis_exportacoes | 2021 | quebra | mediana dos anos anteriores 8.282 → 0.01664 | plausível: reexportações de combustível pontuais num país sem petróleo |
| Lebanon (LBN) | combustiveis_exportacoes | 2024 | quebra | mediana dos anos anteriores 0.5685 → 7.709 | plausível: reexportação de combustíveis |
| Niger (NER) | combustiveis_exportacoes | 2024 | quebra | mediana dos anos anteriores 27.5 → 87.99 | aviso em correcoes.yaml |
| Turkmenistan (TKM) | dep_cereais | 2024 | quebra | mediana dos anos anteriores 19.9 → 6.73 | plausível: boa colheita |
| Zambia (ZMB) | dep_cereais | 2024 | quebra | mediana dos anos anteriores 4.064 → 21 | real: seca de 2024 (El Niño) |
| Burkina Faso (BFA) | democracia | 2025 | quebra | mediana dos anos anteriores 34 → 10.3 | real: junta militar dissolveu partidos |
| Guinea-Bissau (GNB) | democracia | 2025 | quebra | mediana dos anos anteriores 27.6 → 9.5 | real: adiamento das eleições e repressão |
| Sudan (SDN) | direitos_fh | 2025 | quebra | mediana dos anos anteriores 10 → 1 | real: guerra civil |
| Syrian Arab Republic (SYR) | direitos_fh | 2025 | quebra | mediana dos anos anteriores 1 → 10 | real: queda do regime de Assad em dez. 2024 |
| Afghanistan (AFG) | expressao | 2025 | quebra | mediana dos anos anteriores 11.05 → 2.2 | real: regime talibã |
| Burkina Faso (BFA) | expressao | 2025 | quebra | mediana dos anos anteriores 78.15 → 26.1 | real: junta militar |
| Nicaragua (NIC) | expressao | 2025 | quebra | mediana dos anos anteriores 11 → 1.8 | real: repressão |
| Russian Federation (RUS) | expressao | 2025 | quebra | mediana dos anos anteriores 21.35 → 8 | real: repressão em tempo de guerra |
| Syrian Arab Republic (SYR) | expressao | 2025 | quebra | mediana dos anos anteriores 3.95 → 35.8 | real: queda do regime de Assad |
| Nicaragua (NIC) | imprensa | 2025 | quebra | mediana dos anos anteriores 21.61 → 8.43 | real (V-Dem): repressão aos meios de comunicação independentes pelo governo Ortega |
| Syrian Arab Republic (SYR) | imprensa | 2025 | quebra | mediana dos anos anteriores 15.08 → 46.38 | real (V-Dem): melhoria depois da queda do regime de Assad (dezembro de 2024) |
| Slovenia (SVN) | imprensa~direitos_fh | 2025 | cruzamento | Imprensa (V-Dem) vs Freedom House: percentil 39 vs 94 | real (V-Dem): os especialistas pioraram a avaliação do assédio a jornalistas e da autocensura em 2024–2025 |
