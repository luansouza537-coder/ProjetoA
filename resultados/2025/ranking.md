# Ranking automático — ano de referência 2025 (método v8.1)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 34 · Moderado 79 · Intermediário 40 · Frágil 20 · Crítico 16 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar são mostradas as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revisados.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,7 | Forte | 81% |  |  |
| 2 | [Ireland](paises/IRL.md) | 86,3 | Forte | 82% |  |  |
| 3 | [Czechia](paises/CZE.md) | 86,0 | Forte | 82% |  |  |
| 4 | [Lithuania](paises/LTU.md) | 85,0 | Forte | 82% |  |  |
| 5 | [Sweden](paises/SWE.md) | 83,8 | Forte | 81% |  |  |
| 6 | [Seychelles](paises/SYC.md) | 83,7 | Forte | 71% |  |  |
| 7 | [Australia](paises/AUS.md) | 83,2 | Forte | 80% |  |  |
| 8 | [Andorra](paises/AND.md) | 83,0 | Moderado | 58% |  |  |
| 9 | [Switzerland](paises/CHE.md) | 82,8 | Forte | 81% |  |  |
| 10 | [Canada](paises/CAN.md) | 82,0 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 11 | [Norway](paises/NOR.md) | 81,8 | Forte | 83% |  |  |
| 12 | [Estonia](paises/EST.md) | 81,4 | Forte | 82% |  |  |
| 13 | [Germany](paises/DEU.md) | 80,5 | Forte | 81% |  |  |
| 14 | [Iceland](paises/ISL.md) | 79,9 | Forte | 78% |  |  |
| 15 | [Israel](paises/ISR.md) | 79,9 | Moderado | 79% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 16 | [Netherlands](paises/NLD.md) | 79,5 | Forte | 81% |  |  |
| 17 | [Portugal](paises/PRT.md) | 79,2 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Poland](paises/POL.md) | 78,9 | Forte | 80% |  |  |
| 19 | [Aruba](paises/ABW.md) | 78,5 | Moderado | 51% |  | Dívida pública/PIB acima do limiar e crescente |
| 20 | [Croatia](paises/HRV.md) | 78,5 | Forte | 81% |  |  |
| 21 | [Spain](paises/ESP.md) | 77,8 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 22 | [Finland](paises/FIN.md) | 77,8 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 23 | [Malta](paises/MLT.md) | 77,6 | Forte | 80% |  |  |
| 24 | [Slovenia](paises/SVN.md) | 77,3 | Forte | 82% |  |  |
| 25 | [France](paises/FRA.md) | 77,2 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 26 | [Latvia](paises/LVA.md) | 77,2 | Forte | 82% |  |  |
| 27 | [Chile](paises/CHL.md) | 76,8 | Forte | 81% |  |  |
| 28 | [Korea, Rep.](paises/KOR.md) | 76,5 | Forte | 80% |  |  |
| 29 | [Cyprus](paises/CYP.md) | 76,3 | Forte | 82% |  |  |
| 30 | [Cabo Verde](paises/CPV.md) | 76,1 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 31 | [Uruguay](paises/URY.md) | 76,0 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [Liechtenstein](paises/LIE.md) | 75,7 | Moderado | 42% |  |  |
| 33 | [Austria](paises/AUT.md) | 75,5 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 34 | [Antigua and Barbuda](paises/ATG.md) | 75,3 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 35 | [Italy](paises/ITA.md) | 75,3 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 36 | [New Zealand](paises/NZL.md) | 75,2 | Forte | 77% |  |  |
| 37 | [Indonesia](paises/IDN.md) | 75,1 | Forte | 83% |  | Conflito armado ativo |
| 38 | [Japan](paises/JPN.md) | 75,1 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 39 | [Bulgaria](paises/BGR.md) | 75,0 | Forte | 83% |  |  |
| 40 | [Samoa](paises/WSM.md) | 74,3 | Moderado | 73% |  |  |
| 41 | [Peru](paises/PER.md) | 73,8 | Moderado | 84% |  |  |
| 42 | [United States](paises/USA.md) | 72,7 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 43 | [Barbados](paises/BRB.md) | 72,2 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente |
| 44 | [Luxembourg](paises/LUX.md) | 72,1 | Moderado | 80% |  |  |
| 45 | [San Marino](paises/SMR.md) | 72,1 | Moderado | 60% |  |  |
| 46 | [Slovak Republic](paises/SVK.md) | 72,0 | Moderado | 81% |  |  |
| 47 | [Belgium](paises/BEL.md) | 71,9 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 48 | [Paraguay](paises/PRY.md) | 71,8 | Moderado | 83% |  |  |
| 49 | [Albania](paises/ALB.md) | 71,5 | Moderado | 83% |  |  |
| 50 | [United Kingdom](paises/GBR.md) | 71,3 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 51 | [Singapore](paises/SGP.md) | 71,3 | Intermediário | 71% | Dívida pública/PIB acima do limiar e crescente |  |
| 52 | [Panama](paises/PAN.md) | 70,9 | Moderado | 79% |  |  |
| 53 | [Tonga](paises/TON.md) | 70,9 | Moderado | 75% |  |  |
| 54 | [Qatar](paises/QAT.md) | 70,8 | Moderado | 72% |  |  |
| 55 | [Saudi Arabia](paises/SAU.md) | 70,8 | Moderado | 76% |  |  |
| 56 | [Malaysia](paises/MYS.md) | 70,4 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 57 | [Mauritius](paises/MUS.md) | 70,3 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 58 | [Costa Rica](paises/CRI.md) | 70,1 | Moderado | 80% |  |  |
| 59 | [Macao SAR, China](paises/MAC.md) | 70,1 | Moderado | 59% |  |  |
| 60 | [United Arab Emirates](paises/ARE.md) | 69,9 | Moderado | 72% |  |  |
| 61 | [Brazil](paises/BRA.md) | 69,7 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 62 | [Tuvalu](paises/TUV.md) | 69,7 | Moderado | 53% |  |  |
| 63 | [Mongolia](paises/MNG.md) | 69,3 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 64 | [Oman](paises/OMN.md) | 69,1 | Moderado | 73% |  |  |
| 65 | [Viet Nam](paises/VNM.md) | 68,2 | Moderado | 82% |  | Reservas < 2 meses de importações |
| 66 | [Marshall Islands](paises/MHL.md) | 67,7 | Moderado | 58% |  |  |
| 67 | [Trinidad and Tobago](paises/TTO.md) | 67,7 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 68 | [Brunei Darussalam](paises/BRN.md) | 67,6 | Moderado | 68% |  |  |
| 69 | [Ecuador](paises/ECU.md) | 67,5 | Moderado | 83% |  |  |
| 70 | [Nepal](paises/NPL.md) | 67,3 | Moderado | 82% |  |  |
| 71 | [Philippines](paises/PHL.md) | 67,3 | Moderado | 85% |  | Conflito armado ativo |
| 72 | [Puerto Rico (US)](paises/PRI.md) | 67,2 | Moderado | 55% |  |  |
| 73 | [Belize](paises/BLZ.md) | 66,7 | Moderado | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 74 | [Montenegro](paises/MNE.md) | 66,4 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente |
| 75 | [Botswana](paises/BWA.md) | 66,3 | Moderado | 83% |  |  |
| 76 | [Dominican Republic](paises/DOM.md) | 66,2 | Moderado | 85% |  |  |
| 77 | [Bhutan](paises/BTN.md) | 66,1 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 78 | [Micronesia, Fed. Sts.](paises/FSM.md) | 66,1 | Moderado | 55% |  |  |
| 79 | [Fiji](paises/FJI.md) | 65,6 | Intermediário | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 80 | [Greece](paises/GRC.md) | 65,5 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 81 | [India](paises/IND.md) | 65,5 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 82 | [Bosnia and Herzegovina](paises/BIH.md) | 65,3 | Moderado | 83% |  |  |
| 83 | [Naoero](paises/NRU.md) | 65,0 | Moderado | 51% |  |  |
| 84 | [South Africa](paises/ZAF.md) | 65,0 | Intermediário | 86% | Dívida pública/PIB acima do limiar e crescente |  |
| 85 | [Mexico](paises/MEX.md) | 64,9 | Moderado | 87% |  |  |
| 86 | [Kuwait](paises/KWT.md) | 64,8 | Moderado | 76% |  |  |
| 87 | [Vanuatu](paises/VUT.md) | 64,6 | Moderado | 73% |  |  |
| 88 | [Bahamas, The](paises/BHS.md) | 64,3 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 89 | [Hong Kong SAR, China](paises/HKG.md) | 64,3 | Moderado | 72% |  |  |
| 90 | [China](paises/CHN.md) | 64,0 | Intermediário | 83% | Dívida pública/PIB acima do limiar e crescente | Crédito subindo rápido: > 20 p.p. do PIB em 5 anos |
| 91 | [St. Kitts and Nevis](paises/KNA.md) | 64,0 | Moderado | 57% |  |  |
| 92 | [Romania](paises/ROU.md) | 64,0 | Moderado | 82% |  |  |
| 93 | [Guyana](paises/GUY.md) | 63,9 | Intermediário | 77% | Reservas < 2 meses de importações |  |
| 94 | [Kazakhstan](paises/KAZ.md) | 63,8 | Intermediário | 84% | Serviço da dívida/exportações > 40% |  |
| 95 | [Morocco](paises/MAR.md) | 63,8 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 96 | [Georgia](paises/GEO.md) | 63,1 | Moderado | 85% |  |  |
| 97 | [Hungary](paises/HUN.md) | 63,1 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 98 | [Argentina](paises/ARG.md) | 62,9 | Intermediário | 84% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 99 | [Maldives](paises/MDV.md) | 62,9 | Intermediário | 78% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 100 | [Suriname](paises/SUR.md) | 62,8 | Intermediário | 77% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 101 | [Thailand](paises/THA.md) | 62,7 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 102 | [Tajikistan](paises/TJK.md) | 62,7 | Moderado | 81% |  |  |
| 103 | [Guatemala](paises/GTM.md) | 62,5 | Moderado | 84% |  |  |
| 104 | [Moldova](paises/MDA.md) | 62,4 | Moderado | 85% |  |  |
| 105 | [North Macedonia](paises/MKD.md) | 62,0 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente |
| 106 | [Serbia](paises/SRB.md) | 61,6 | Moderado | 80% |  |  |
| 107 | [Timor-Leste](paises/TLS.md) | 61,6 | Moderado | 78% |  | Risco bancário: crédito > 10 p.p. do PIB acima da tendência; Crédito subindo rápido: > 20 p.p. do PIB em 5 anos |
| 108 | [Ghana](paises/GHA.md) | 61,3 | Moderado | 83% |  |  |
| 109 | [St. Vincent and the Grenadines](paises/VCT.md) | 61,3 | Intermediário | 71% | Dívida pública/PIB acima do limiar e crescente |  |
| 110 | [Grenada](paises/GRD.md) | 61,1 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 111 | [Cambodia](paises/KHM.md) | 61,1 | Moderado | 81% |  | Conflito armado ativo |
| 112 | [Bahrain](paises/BHR.md) | 61,0 | Crítico | 69% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 113 | [Jamaica](paises/JAM.md) | 61,0 | Intermediário | 80% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 114 | [Solomon Islands](paises/SLB.md) | 60,9 | Moderado | 77% |  |  |
| 115 | [Honduras](paises/HND.md) | 60,8 | Moderado | 83% |  |  |
| 116 | [Colombia](paises/COL.md) | 60,4 | Intermediário | 86% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 117 | [Azerbaijan](paises/AZE.md) | 60,1 | Moderado | 83% |  |  |
| 118 | [Nicaragua](paises/NIC.md) | 60,0 | Moderado | 81% |  |  |
| 119 | [Uzbekistan](paises/UZB.md) | 60,0 | Moderado | 83% |  |  |
| 120 | [Lesotho](paises/LSO.md) | 59,6 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 121 | [Armenia](paises/ARM.md) | 59,4 | Moderado | 84% |  |  |
| 122 | [Turkiye](paises/TUR.md) | 59,3 | Intermediário | 84% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 123 | [Sri Lanka](paises/LKA.md) | 59,0 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 124 | [St. Lucia](paises/LCA.md) | 58,7 | Moderado | 70% |  | Dívida pública/PIB acima do limiar e crescente |
| 125 | [Namibia](paises/NAM.md) | 58,6 | Intermediário | 78% | Dívida pública/PIB acima do limiar e crescente |  |
| 126 | [Tunisia](paises/TUN.md) | 58,4 | Intermediário | 82% | Dívida pública/PIB acima do limiar e crescente |  |
| 127 | [Kyrgyz Republic](paises/KGZ.md) | 58,3 | Moderado | 84% |  |  |
| 128 | [Algeria](paises/DZA.md) | 58,0 | Moderado | 82% |  |  |
| 129 | [Russian Federation](paises/RUS.md) | 56,8 | Crítico | 82% | Conflito armado ativo; Default / debt distress |  |
| 130 | [Kiribati](paises/KIR.md) | 55,7 | Moderado | 60% |  |  |
| 131 | [Belarus](paises/BLR.md) | 54,6 | Frágil | 80% | Default / debt distress |  |
| 132 | [El Salvador](paises/SLV.md) | 54,5 | Frágil | 85% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 133 | [Jordan](paises/JOR.md) | 54,0 | Frágil | 82% | Dívida pública/PIB acima do limiar e crescente |  |
| 134 | [Cote d'Ivoire](paises/CIV.md) | 53,8 | Intermediário | 80% |  |  |
| 135 | [Dominica](paises/DMA.md) | 53,8 | Intermediário | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 136 | [Libya](paises/LBY.md) | 53,3 | Intermediário | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 137 | [Lao PDR](paises/LAO.md) | 52,7 | Frágil | 75% | Dívida pública/PIB acima do limiar e crescente |  |
| 138 | [Senegal](paises/SEN.md) | 52,6 | Frágil | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 139 | [Papua New Guinea](paises/PNG.md) | 52,1 | Intermediário | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 140 | [Gambia, The](paises/GMB.md) | 51,9 | Intermediário | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 141 | [Bangladesh](paises/BGD.md) | 51,8 | Intermediário | 81% |  |  |
| 142 | [Sao Tome and Principe](paises/STP.md) | 51,6 | Intermediário | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 143 | [Bolivia](paises/BOL.md) | 51,1 | Crítico | 84% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 144 | [Burkina Faso](paises/BFA.md) | 50,4 | Frágil | 78% | Conflito armado ativo |  |
| 145 | [Eswatini](paises/SWZ.md) | 50,2 | Frágil | 82% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 146 | [Comoros](paises/COM.md) | 50,1 | Intermediário | 79% |  |  |
| 147 | [Tanzania](paises/TZA.md) | 50,0 | Intermediário | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 148 | [Djibouti](paises/DJI.md) | 49,9 | Frágil | 75% | Reservas < 2 meses de importações |  |
| 149 | [Kenya](paises/KEN.md) | 49,6 | Frágil | 82% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 150 | [Mali](paises/MLI.md) | 49,2 | Frágil | 79% | Conflito armado ativo |  |
| 151 | [Zambia](paises/ZMB.md) | 49,1 | Intermediário | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 152 | [Niger](paises/NER.md) | 47,2 | Intermediário | 78% |  | Conflito armado ativo |
| 153 | [Iran, Islamic Rep.](paises/IRN.md) | 46,8 | Crítico | 72% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 154 | [Rwanda](paises/RWA.md) | 46,8 | Intermediário | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 155 | [Iraq](paises/IRQ.md) | 46,6 | Intermediário | 81% |  | Conflito armado ativo |
| 156 | [Chad](paises/TCD.md) | 46,4 | Intermediário | 77% |  |  |
| 157 | [Mauritania](paises/MRT.md) | 46,0 | Intermediário | 72% |  |  |
| 158 | [Liberia](paises/LBR.md) | 45,8 | Intermediário | 74% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 159 | [Venezuela, RB](paises/VEN.md) | 45,7 | Crítico | 60% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 160 | [Egypt, Arab Rep.](paises/EGY.md) | 45,6 | Intermediário | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 161 | [Nigeria](paises/NGA.md) | 45,5 | Frágil | 82% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 162 | [Benin](paises/BEN.md) | 45,4 | Intermediário | 79% |  | Conflito armado ativo |
| 163 | [Uganda](paises/UGA.md) | 45,1 | Intermediário | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 164 | [Gabon](paises/GAB.md) | 43,6 | Intermediário | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 165 | [Pakistan](paises/PAK.md) | 43,4 | Frágil | 84% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 166 | [Myanmar](paises/MMR.md) | 43,1 | Frágil | 67% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 167 | [Congo, Dem. Rep.](paises/COD.md) | 42,9 | Crítico | 83% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 168 | [Lebanon](paises/LBN.md) | 42,5 | Frágil | 79% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 169 | [Ukraine](paises/UKR.md) | 42,5 | Crítico | 81% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 170 | [Haiti](paises/HTI.md) | 42,1 | Crítico | 76% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 171 | [Cameroon](paises/CMR.md) | 42,0 | Intermediário | 82% |  | Conflito armado ativo |
| 172 | [Sierra Leone](paises/SLE.md) | 41,8 | Crítico | 77% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 173 | [Togo](paises/TGO.md) | 41,7 | Intermediário | 75% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 174 | [Madagascar](paises/MDG.md) | 41,6 | Intermediário | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 175 | [Ethiopia](paises/ETH.md) | 41,4 | Crítico | 78% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 176 | [Equatorial Guinea](paises/GNQ.md) | 41,4 | Intermediário | 73% |  |  |
| 177 | [Central African Republic](paises/CAF.md) | 40,5 | Intermediário | 74% |  | Conflito armado ativo |
| 178 | [Guinea](paises/GIN.md) | 39,5 | Frágil | 73% | Reservas < 2 meses de importações |  |
| 179 | [Burundi](paises/BDI.md) | 38,8 | Crítico | 79% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp | Crédito subindo rápido: > 20 p.p. do PIB em 5 anos |
| 180 | [Malawi](paises/MWI.md) | 38,7 | Crítico | 75% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 181 | [Zimbabwe](paises/ZWE.md) | 37,1 | Crítico | 77% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 182 | [Angola](paises/AGO.md) | 35,0 | Frágil | 83% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 183 | [Congo, Rep.](paises/COG.md) | 34,0 | Frágil | 76% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 184 | [Guinea-Bissau](paises/GNB.md) | 31,9 | Frágil | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 185 | [Mozambique](paises/MOZ.md) | 31,0 | Frágil | 80% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 186 | [Afghanistan](paises/AFG.md) | 30,4 | Frágil | 66% |  | Conflito armado ativo |
| 187 | [South Sudan](paises/SSD.md) | 30,0 | Crítico | 63% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 188 | [Yemen, Rep.](paises/YEM.md) | 24,2 | Crítico | 60% |  | Conflito armado ativo |
| 189 | [Sudan](paises/SDN.md) | 22,8 | Crítico | 64% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |

## Sem dados suficientes (28)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Monaco, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
