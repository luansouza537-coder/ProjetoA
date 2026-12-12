# Ranking automático — ano de referência 2025 (método v6.7)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 38 · Moderado 69 · Intermédio 39 · Frágil 15 · Crítico 15 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Oman](paises/OMN.md) | 89,6 | Forte | 59% |  |  |
| 2 | [Qatar](paises/QAT.md) | 89,4 | Forte | 57% |  |  |
| 3 | [United Arab Emirates](paises/ARE.md) | 89,2 | Forte | 56% |  |  |
| 4 | [Denmark](paises/DNK.md) | 86,5 | Forte | 65% |  |  |
| 5 | [Saudi Arabia](paises/SAU.md) | 86,3 | Forte | 61% |  |  |
| 6 | [Ireland](paises/IRL.md) | 83,9 | Forte | 67% |  |  |
| 7 | [Czechia](paises/CZE.md) | 83,7 | Forte | 65% |  |  |
| 8 | [Indonesia](paises/IDN.md) | 83,4 | Forte | 68% |  | Conflito armado ativo |
| 9 | [Norway](paises/NOR.md) | 83,0 | Forte | 68% |  |  |
| 10 | [Switzerland](paises/CHE.md) | 82,6 | Forte | 67% |  |  |
| 11 | [Australia](paises/AUS.md) | 81,8 | Forte | 66% |  |  |
| 12 | [Israel](paises/ISR.md) | 81,8 | Moderado / Intermédio | 65% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 13 | [Viet Nam](paises/VNM.md) | 81,4 | Forte | 66% |  | Reservas < 2 meses de importações |
| 14 | [Lithuania](paises/LTU.md) | 81,1 | Forte | 68% |  |  |
| 15 | [Micronesia, Fed. Sts.](paises/FSM.md) | 81,0 | Forte | 46% |  |  |
| 16 | [Paraguay](paises/PRY.md) | 80,9 | Forte | 66% |  |  |
| 17 | [Malaysia](paises/MYS.md) | 80,5 | Forte | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Peru](paises/PER.md) | 80,5 | Forte | 67% |  |  |
| 19 | [Sweden](paises/SWE.md) | 80,5 | Forte | 66% |  |  |
| 20 | [Cyprus](paises/CYP.md) | 80,3 | Forte | 67% |  |  |
| 21 | [Slovenia](paises/SVN.md) | 79,9 | Forte | 67% |  |  |
| 22 | [Samoa](paises/WSM.md) | 79,9 | Forte | 59% |  |  |
| 23 | [Malta](paises/MLT.md) | 79,7 | Forte | 67% |  |  |
| 24 | [Mongolia](paises/MNG.md) | 79,2 | Forte | 68% |  |  |
| 25 | [Croatia](paises/HRV.md) | 78,7 | Forte | 66% |  |  |
| 26 | [Netherlands](paises/NLD.md) | 78,6 | Forte | 67% |  |  |
| 27 | [Kuwait](paises/KWT.md) | 78,4 | Forte | 60% |  |  |
| 28 | [Korea, Rep.](paises/KOR.md) | 77,5 | Forte | 65% |  |  |
| 29 | [Cabo Verde](paises/CPV.md) | 77,3 | Forte | 57% |  | Dívida pública/PIB acima do limiar e crescente |
| 30 | [Germany](paises/DEU.md) | 76,8 | Forte | 67% |  |  |
| 31 | [Estonia](paises/EST.md) | 76,8 | Forte | 67% |  |  |
| 32 | [Ecuador](paises/ECU.md) | 76,4 | Forte | 69% |  |  |
| 33 | [Macao SAR, China](paises/MAC.md) | 76,4 | Forte | 51% |  |  |
| 34 | [Canada](paises/CAN.md) | 75,9 | Forte | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 35 | [Nicaragua](paises/NIC.md) | 75,6 | Forte | 64% |  |  |
| 36 | [Portugal](paises/PRT.md) | 75,6 | Forte | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 37 | [Panama](paises/PAN.md) | 75,3 | Forte | 65% |  |  |
| 38 | [Italy](paises/ITA.md) | 75,2 | Forte | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 39 | [Cambodia](paises/KHM.md) | 75,1 | Forte | 65% |  | Conflito armado ativo |
| 40 | [Brunei Darussalam](paises/BRN.md) | 74,9 | Moderado | 59% |  |  |
| 41 | [Spain](paises/ESP.md) | 74,9 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 42 | [Tonga](paises/TON.md) | 74,7 | Moderado | 65% |  |  |
| 43 | [Bulgaria](paises/BGR.md) | 74,6 | Moderado | 66% |  |  |
| 44 | [China](paises/CHN.md) | 74,2 | Intermédio | 69% | Dívida pública/PIB acima do limiar e crescente |  |
| 45 | [Iceland](paises/ISL.md) | 74,1 | Moderado | 61% |  |  |
| 46 | [Albania](paises/ALB.md) | 73,9 | Moderado | 68% |  |  |
| 47 | [Thailand](paises/THA.md) | 73,8 | Moderado | 69% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 48 | [Philippines](paises/PHL.md) | 73,6 | Moderado | 69% |  | Conflito armado ativo |
| 49 | [Poland](paises/POL.md) | 73,6 | Moderado | 64% |  |  |
| 50 | [Austria](paises/AUT.md) | 73,4 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 51 | [Maldives](paises/MDV.md) | 73,3 | Intermédio | 61% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 52 | [Japan](paises/JPN.md) | 73,1 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente |
| 53 | [India](paises/IND.md) | 72,3 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 54 | [Mexico](paises/MEX.md) | 71,9 | Moderado | 70% |  |  |
| 55 | [Antigua and Barbuda](paises/ATG.md) | 71,8 | Moderado | 52% |  | Dívida pública/PIB acima do limiar e crescente |
| 56 | [Kazakhstan](paises/KAZ.md) | 71,6 | Intermédio | 67% | Serviço da dívida/exportações > 40% |  |
| 57 | [United States](paises/USA.md) | 71,4 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 58 | [Bahrain](paises/BHR.md) | 71,3 | Crítico | 56% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 59 | [Chile](paises/CHL.md) | 71,3 | Moderado | 65% |  |  |
| 60 | [Slovak Republic](paises/SVK.md) | 71,2 | Moderado | 67% |  |  |
| 61 | [Botswana](paises/BWA.md) | 71,0 | Moderado | 65% |  |  |
| 62 | [Morocco](paises/MAR.md) | 70,9 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 63 | [Azerbaijan](paises/AZE.md) | 70,7 | Moderado | 66% |  |  |
| 64 | [Finland](paises/FIN.md) | 70,6 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 65 | [France](paises/FRA.md) | 70,6 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 66 | [Tajikistan](paises/TJK.md) | 70,6 | Moderado | 64% |  |  |
| 67 | [Uruguay](paises/URY.md) | 70,6 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 68 | [Fiji](paises/FJI.md) | 70,2 | Intermédio | 63% | Dívida pública/PIB acima do limiar e crescente |  |
| 69 | [Belize](paises/BLZ.md) | 70,1 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 70 | [Barbados](paises/BRB.md) | 69,9 | Moderado | 47% |  | Dívida pública/PIB acima do limiar e crescente |
| 71 | [Turkiye](paises/TUR.md) | 69,7 | Intermédio | 67% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 72 | [Nepal](paises/NPL.md) | 69,4 | Moderado | 66% |  |  |
| 73 | [Russian Federation](paises/RUS.md) | 69,3 | Crítico | 66% | Conflito armado ativo; Default / debt distress |  |
| 74 | [Bhutan](paises/BTN.md) | 69,0 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 75 | [Vanuatu](paises/VUT.md) | 68,9 | Moderado | 56% |  |  |
| 76 | [Latvia](paises/LVA.md) | 68,7 | Moderado | 67% |  |  |
| 77 | [New Zealand](paises/NZL.md) | 68,6 | Moderado | 61% |  |  |
| 78 | [Hong Kong SAR, China](paises/HKG.md) | 68,4 | Moderado | 59% |  |  |
| 79 | [Serbia](paises/SRB.md) | 68,4 | Moderado | 65% |  |  |
| 80 | [Georgia](paises/GEO.md) | 68,1 | Moderado | 70% |  |  |
| 81 | [Guatemala](paises/GTM.md) | 68,1 | Moderado | 68% |  |  |
| 82 | [Bosnia and Herzegovina](paises/BIH.md) | 68,0 | Moderado | 67% |  |  |
| 83 | [Guyana](paises/GUY.md) | 68,0 | Intermédio | 60% | Reservas < 2 meses de importações |  |
| 84 | [Trinidad and Tobago](paises/TTO.md) | 67,8 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 85 | [Solomon Islands](paises/SLB.md) | 67,6 | Moderado | 61% |  |  |
| 86 | [Luxembourg](paises/LUX.md) | 67,5 | Moderado | 67% |  |  |
| 87 | [Belgium](paises/BEL.md) | 67,2 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 88 | [Dominican Republic](paises/DOM.md) | 66,9 | Moderado | 69% |  |  |
| 89 | [Uzbekistan](paises/UZB.md) | 66,8 | Moderado | 67% |  |  |
| 90 | [United Kingdom](paises/GBR.md) | 66,6 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 91 | [Costa Rica](paises/CRI.md) | 66,0 | Moderado | 64% |  |  |
| 92 | [Djibouti](paises/DJI.md) | 66,0 | Intermédio | 60% | Reservas < 2 meses de importações |  |
| 93 | [Puerto Rico (US)](paises/PRI.md) | 65,9 | Moderado | 45% |  |  |
| 94 | [Honduras](paises/HND.md) | 65,8 | Moderado | 67% |  |  |
| 95 | [Mauritius](paises/MUS.md) | 65,7 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente |
| 96 | [Timor-Leste](paises/TLS.md) | 65,7 | Moderado | 62% |  |  |
| 97 | [Algeria](paises/DZA.md) | 65,5 | Moderado | 66% |  |  |
| 98 | [Libya](paises/LBY.md) | 65,5 | Moderado | 55% |  | Dívida pública/PIB acima do limiar e crescente |
| 99 | [Belarus](paises/BLR.md) | 65,4 | Intermédio | 66% | Default / debt distress |  |
| 100 | [Hungary](paises/HUN.md) | 65,3 | Moderado | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 101 | [Moldova](paises/MDA.md) | 65,1 | Moderado | 69% |  |  |
| 102 | [South Africa](paises/ZAF.md) | 64,9 | Intermédio | 69% | Dívida pública/PIB acima do limiar e crescente |  |
| 103 | [Brazil](paises/BRA.md) | 64,7 | Moderado | 69% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 104 | [Montenegro](paises/MNE.md) | 64,3 | Moderado | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 105 | [North Macedonia](paises/MKD.md) | 63,5 | Moderado | 66% |  |  |
| 106 | [Argentina](paises/ARG.md) | 63,2 | Intermédio | 68% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 107 | [Grenada](paises/GRD.md) | 62,9 | Moderado | 55% |  | Dívida pública/PIB acima do limiar e crescente |
| 108 | [El Salvador](paises/SLV.md) | 62,5 | Intermédio | 70% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 109 | [Lao PDR](paises/LAO.md) | 62,2 | Intermédio | 60% | Dívida pública/PIB acima do limiar e crescente |  |
| 110 | [Greece](paises/GRC.md) | 61,8 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 111 | [Lesotho](paises/LSO.md) | 61,7 | Moderado | 64% |  |  |
| 112 | [St. Vincent and the Grenadines](paises/VCT.md) | 61,4 | Intermédio | 59% | Dívida pública/PIB acima do limiar e crescente |  |
| 113 | [Romania](paises/ROU.md) | 61,2 | Moderado | 66% |  |  |
| 114 | [Jamaica](paises/JAM.md) | 61,0 | Intermédio | 63% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 115 | [Kyrgyz Republic](paises/KGZ.md) | 61,0 | Moderado | 68% |  |  |
| 116 | [Eswatini](paises/SWZ.md) | 61,0 | Intermédio | 64% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 117 | [Tunisia](paises/TUN.md) | 60,8 | Intermédio | 67% | Dívida pública/PIB acima do limiar e crescente |  |
| 118 | [Jordan](paises/JOR.md) | 60,7 | Intermédio | 63% | Dívida pública/PIB acima do limiar e crescente |  |
| 119 | [Colombia](paises/COL.md) | 60,5 | Intermédio | 69% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 120 | [Dominica](paises/DMA.md) | 60,4 | Intermédio | 54% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 121 | [Ghana](paises/GHA.md) | 60,4 | Intermédio | 66% | Default / debt distress |  |
| 122 | [Armenia](paises/ARM.md) | 60,2 | Moderado | 69% |  |  |
| 123 | [Comoros](paises/COM.md) | 60,0 | Moderado | 63% |  |  |
| 124 | [St. Kitts and Nevis](paises/KNA.md) | 59,6 | Moderado | 51% |  |  |
| 125 | [Bangladesh](paises/BGD.md) | 59,1 | Moderado | 68% |  |  |
| 126 | [Tanzania](paises/TZA.md) | 58,5 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 127 | [Mali](paises/MLI.md) | 58,2 | Intermédio / Frágil | 60% | Conflito armado ativo |  |
| 128 | [Cote d'Ivoire](paises/CIV.md) | 57,9 | Intermédio | 64% | Dívida pública/PIB acima do limiar e crescente |  |
| 129 | [Mauritania](paises/MRT.md) | 57,3 | Moderado | 56% |  |  |
| 130 | [Suriname](paises/SUR.md) | 57,2 | Crítico | 60% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 131 | [Sri Lanka](paises/LKA.md) | 56,8 | Intermédio | 62% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 132 | [Namibia](paises/NAM.md) | 56,8 | Intermédio | 62% | Dívida pública/PIB acima do limiar e crescente |  |
| 133 | [St. Lucia](paises/LCA.md) | 56,6 | Moderado | 61% |  | Dívida pública/PIB acima do limiar e crescente |
| 134 | [Chad](paises/TCD.md) | 56,5 | Moderado | 58% |  |  |
| 135 | [Papua New Guinea](paises/PNG.md) | 56,2 | Moderado | 60% |  | Dívida pública/PIB acima do limiar e crescente |
| 136 | [Senegal](paises/SEN.md) | 54,9 | Frágil | 63% | Dívida pública/PIB acima do limiar e crescente |  |
| 137 | [Myanmar](paises/MMR.md) | 54,6 | Frágil | 50% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 138 | [Burkina Faso](paises/BFA.md) | 54,3 | Frágil | 61% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 139 | [Iraq](paises/IRQ.md) | 53,6 | Intermédio | 66% |  | Conflito armado ativo |
| 140 | [Iran, Islamic Rep.](paises/IRN.md) | 53,1 | Crítico | 58% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 141 | [Ethiopia](paises/ETH.md) | 52,9 | Crítico | 62% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações |  |
| 142 | [Rwanda](paises/RWA.md) | 52,2 | Intermédio | 68% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 143 | [Equatorial Guinea](paises/GNQ.md) | 51,4 | Intermédio | 60% |  |  |
| 144 | [Niger](paises/NER.md) | 51,4 | Intermédio | 61% |  | Conflito armado ativo |
| 145 | [Bolivia](paises/BOL.md) | 51,0 | Crítico | 68% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 146 | [Egypt, Arab Rep.](paises/EGY.md) | 50,7 | Intermédio | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 147 | [Cameroon](paises/CMR.md) | 50,2 | Intermédio | 65% |  | Conflito armado ativo |
| 148 | [Nigeria](paises/NGA.md) | 50,1 | Frágil | 64% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 149 | [Kenya](paises/KEN.md) | 49,8 | Frágil | 68% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 150 | [Gambia, The](paises/GMB.md) | 48,9 | Intermédio | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 151 | [Haiti](paises/HTI.md) | 48,8 | Crítico | 60% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 152 | [Zambia](paises/ZMB.md) | 48,7 | Frágil | 67% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 153 | [Congo, Dem. Rep.](paises/COD.md) | 48,4 | Crítico | 67% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 154 | [Uganda](paises/UGA.md) | 48,3 | Intermédio | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 155 | [Burundi](paises/BDI.md) | 48,0 | Crítico | 63% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 156 | [Congo, Rep.](paises/COG.md) | 47,9 | Frágil | 56% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 157 | [Zimbabwe](paises/ZWE.md) | 47,7 | Crítico | 63% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 158 | [Lebanon](paises/LBN.md) | 47,6 | Frágil | 62% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 159 | [Pakistan](paises/PAK.md) | 47,2 | Frágil | 67% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 160 | [Guinea](paises/GIN.md) | 46,4 | Frágil | 59% | Reservas < 2 meses de importações |  |
| 161 | [Gabon](paises/GAB.md) | 46,3 | Intermédio | 56% |  | Dívida pública/PIB acima do limiar e crescente |
| 162 | [Sao Tome and Principe](paises/STP.md) | 46,2 | Intermédio | 60% |  | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Benin](paises/BEN.md) | 44,8 | Frágil | 63% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 164 | [Central African Republic](paises/CAF.md) | 44,6 | Intermédio | 57% |  | Conflito armado ativo |
| 165 | [Liberia](paises/LBR.md) | 44,5 | Intermédio | 56% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 166 | [Madagascar](paises/MDG.md) | 43,8 | Intermédio | 66% |  |  |
| 167 | [Togo](paises/TGO.md) | 43,6 | Frágil | 57% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 168 | [Sierra Leone](paises/SLE.md) | 43,0 | Crítico | 61% | Default / debt distress; Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente |
| 169 | [Somalia, Fed. Rep.](paises/SOM.md) | 42,4 | Frágil | 45% | Conflito armado ativo |  |
| 170 | [Ukraine](paises/UKR.md) | 42,1 | Crítico | 64% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 171 | [Afghanistan](paises/AFG.md) | 40,4 | Intermédio | 51% |  | Conflito armado ativo |
| 172 | [Guinea-Bissau](paises/GNB.md) | 40,0 | Intermédio | 59% |  | Dívida pública/PIB acima do limiar e crescente |
| 173 | [Malawi](paises/MWI.md) | 38,8 | Crítico | 60% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 174 | [Angola](paises/AGO.md) | 37,3 | Frágil | 66% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 175 | [Sudan](paises/SDN.md) | 34,5 | Crítico | 52% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 176 | [Mozambique](paises/MOZ.md) | 32,6 | Crítico | 64% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |

## Sem dados suficientes (41)

American Samoa, Andorra, Aruba, Bahamas, The, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Kiribati, Korea, Dem. People's Rep., Kosovo, Liechtenstein, Marshall Islands, Monaco, Naoero, New Caledonia, Northern Mariana Islands, Palau, San Marino, Seychelles, Singapore, Sint Maarten (Dutch part), South Sudan, St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Tuvalu, Venezuela, RB, Virgin Islands (U.S.), West Bank and Gaza, Yemen, Rep.
