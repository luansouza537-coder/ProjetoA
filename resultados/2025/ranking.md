# Ranking automático — ano de referência 2025 (método v6.8)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 37 · Moderado 69 · Intermédio 39 · Frágil 17 · Crítico 15 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Oman](paises/OMN.md) | 90,1 | Forte | 60% |  |  |
| 2 | [United Arab Emirates](paises/ARE.md) | 89,4 | Forte | 57% |  |  |
| 3 | [Qatar](paises/QAT.md) | 88,7 | Forte | 58% |  |  |
| 4 | [Saudi Arabia](paises/SAU.md) | 86,7 | Forte | 62% |  |  |
| 5 | [Denmark](paises/DNK.md) | 85,7 | Forte | 66% |  |  |
| 6 | [Ireland](paises/IRL.md) | 84,3 | Forte | 68% |  |  |
| 7 | [Czechia](paises/CZE.md) | 84,1 | Forte | 66% |  |  |
| 8 | [Norway](paises/NOR.md) | 83,1 | Forte | 69% |  |  |
| 9 | [Indonesia](paises/IDN.md) | 82,4 | Forte | 69% |  | Conflito armado ativo |
| 10 | [Israel](paises/ISR.md) | 82,3 | Moderado / Intermédio | 66% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 11 | [Lithuania](paises/LTU.md) | 81,7 | Forte | 69% |  |  |
| 12 | [Switzerland](paises/CHE.md) | 81,2 | Forte | 68% |  |  |
| 13 | [Australia](paises/AUS.md) | 81,0 | Forte | 67% |  |  |
| 14 | [Micronesia, Fed. Sts.](paises/FSM.md) | 81,0 | Forte | 46% |  |  |
| 15 | [Sweden](paises/SWE.md) | 80,8 | Forte | 67% |  |  |
| 16 | [Cyprus](paises/CYP.md) | 80,7 | Forte | 68% |  |  |
| 17 | [Slovenia](paises/SVN.md) | 80,3 | Forte | 68% |  |  |
| 18 | [Paraguay](paises/PRY.md) | 80,2 | Forte | 67% |  |  |
| 19 | [Malta](paises/MLT.md) | 80,1 | Forte | 68% |  |  |
| 20 | [Malaysia](paises/MYS.md) | 80,0 | Forte | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 21 | [Viet Nam](paises/VNM.md) | 80,0 | Forte | 67% |  | Reservas < 2 meses de importações |
| 22 | [Peru](paises/PER.md) | 79,7 | Moderado | 68% |  |  |
| 23 | [Samoa](paises/WSM.md) | 79,5 | Forte | 60% |  |  |
| 24 | [Croatia](paises/HRV.md) | 79,1 | Forte | 67% |  |  |
| 25 | [Netherlands](paises/NLD.md) | 79,0 | Forte | 68% |  |  |
| 26 | [Mongolia](paises/MNG.md) | 78,9 | Forte | 69% |  |  |
| 27 | [Cabo Verde](paises/CPV.md) | 78,8 | Forte | 58% |  | Dívida pública/PIB acima do limiar e crescente |
| 28 | [Kuwait](paises/KWT.md) | 78,6 | Forte | 61% |  |  |
| 29 | [Estonia](paises/EST.md) | 77,9 | Forte | 68% |  |  |
| 30 | [Germany](paises/DEU.md) | 77,3 | Forte | 68% |  |  |
| 31 | [Canada](paises/CAN.md) | 77,0 | Forte | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [Macao SAR, China](paises/MAC.md) | 77,0 | Forte | 52% |  |  |
| 33 | [Spain](paises/ESP.md) | 76,4 | Forte | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 34 | [Portugal](paises/PRT.md) | 76,2 | Forte | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 35 | [Italy](paises/ITA.md) | 76,0 | Forte | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 36 | [Korea, Rep.](paises/KOR.md) | 75,8 | Forte | 66% |  |  |
| 37 | [Brunei Darussalam](paises/BRN.md) | 75,6 | Forte | 60% |  |  |
| 38 | [Panama](paises/PAN.md) | 75,4 | Forte | 66% |  |  |
| 39 | [Ecuador](paises/ECU.md) | 75,3 | Moderado | 70% |  |  |
| 40 | [Tonga](paises/TON.md) | 75,3 | Forte | 66% |  |  |
| 41 | [Bulgaria](paises/BGR.md) | 74,9 | Moderado | 67% |  |  |
| 42 | [Iceland](paises/ISL.md) | 74,8 | Moderado | 62% |  |  |
| 43 | [Nicaragua](paises/NIC.md) | 74,7 | Moderado | 65% |  |  |
| 44 | [Albania](paises/ALB.md) | 74,3 | Moderado | 69% |  |  |
| 45 | [Austria](paises/AUT.md) | 74,2 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 46 | [Poland](paises/POL.md) | 74,2 | Moderado | 65% |  |  |
| 47 | [Philippines](paises/PHL.md) | 74,1 | Moderado | 70% |  | Conflito armado ativo |
| 48 | [Maldives](paises/MDV.md) | 73,9 | Intermédio | 63% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 49 | [Cambodia](paises/KHM.md) | 72,6 | Moderado | 66% |  | Conflito armado ativo |
| 50 | [Chile](paises/CHL.md) | 72,3 | Moderado | 66% |  |  |
| 51 | [Mexico](paises/MEX.md) | 72,2 | Moderado | 71% |  |  |
| 52 | [Botswana](paises/BWA.md) | 72,1 | Moderado | 67% |  |  |
| 53 | [Finland](paises/FIN.md) | 72,1 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 54 | [Kazakhstan](paises/KAZ.md) | 72,1 | Intermédio | 68% | Serviço da dívida/exportações > 40% |  |
| 55 | [Thailand](paises/THA.md) | 72,0 | Moderado | 70% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 56 | [Bahrain](paises/BHR.md) | 71,9 | Crítico | 58% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 57 | [Morocco](paises/MAR.md) | 71,9 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 58 | [Antigua and Barbuda](paises/ATG.md) | 71,8 | Moderado | 52% |  | Dívida pública/PIB acima do limiar e crescente |
| 59 | [Slovak Republic](paises/SVK.md) | 71,8 | Moderado | 68% |  |  |
| 60 | [China](paises/CHN.md) | 71,7 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 61 | [Uruguay](paises/URY.md) | 71,6 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 62 | [France](paises/FRA.md) | 71,4 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 63 | [Belize](paises/BLZ.md) | 71,3 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente |
| 64 | [Singapore](paises/SGP.md) | 71,3 | Intermédio | 54% | Dívida pública/PIB acima do limiar e crescente |  |
| 65 | [Tajikistan](paises/TJK.md) | 71,3 | Moderado | 66% |  |  |
| 66 | [Turkiye](paises/TUR.md) | 71,1 | Intermédio | 68% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 67 | [Barbados](paises/BRB.md) | 71,0 | Moderado | 49% |  | Dívida pública/PIB acima do limiar e crescente |
| 68 | [Japan](paises/JPN.md) | 70,9 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 69 | [India](paises/IND.md) | 70,7 | Moderado | 69% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 70 | [Fiji](paises/FJI.md) | 70,2 | Intermédio | 64% | Dívida pública/PIB acima do limiar e crescente |  |
| 71 | [Russian Federation](paises/RUS.md) | 69,9 | Crítico | 67% | Conflito armado ativo; Default / debt distress |  |
| 72 | [Bosnia and Herzegovina](paises/BIH.md) | 69,5 | Moderado | 68% |  |  |
| 73 | [Latvia](paises/LVA.md) | 69,5 | Moderado | 68% |  |  |
| 74 | [Serbia](paises/SRB.md) | 69,5 | Moderado | 66% |  |  |
| 75 | [Guyana](paises/GUY.md) | 69,3 | Intermédio | 61% | Reservas < 2 meses de importações |  |
| 76 | [United States](paises/USA.md) | 69,1 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 77 | [Azerbaijan](paises/AZE.md) | 68,9 | Moderado | 67% |  |  |
| 78 | [Georgia](paises/GEO.md) | 68,7 | Moderado | 71% |  |  |
| 79 | [Nepal](paises/NPL.md) | 68,6 | Moderado | 67% |  |  |
| 80 | [Luxembourg](paises/LUX.md) | 68,3 | Moderado | 68% |  |  |
| 81 | [Belgium](paises/BEL.md) | 68,1 | Moderado | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 82 | [Trinidad and Tobago](paises/TTO.md) | 68,1 | Moderado | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 83 | [Libya](paises/LBY.md) | 68,0 | Moderado | 56% |  | Dívida pública/PIB acima do limiar e crescente |
| 84 | [New Zealand](paises/NZL.md) | 67,9 | Moderado | 63% |  |  |
| 85 | [Guatemala](paises/GTM.md) | 67,6 | Moderado | 69% |  |  |
| 86 | [Bhutan](paises/BTN.md) | 67,3 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 87 | [Algeria](paises/DZA.md) | 67,3 | Moderado | 67% |  |  |
| 88 | [Vanuatu](paises/VUT.md) | 67,3 | Moderado | 57% |  |  |
| 89 | [Puerto Rico (US)](paises/PRI.md) | 67,2 | Moderado | 46% |  |  |
| 90 | [Uzbekistan](paises/UZB.md) | 67,1 | Moderado | 68% |  |  |
| 91 | [Djibouti](paises/DJI.md) | 67,0 | Intermédio | 61% | Reservas < 2 meses de importações |  |
| 92 | [Dominican Republic](paises/DOM.md) | 67,0 | Moderado | 70% |  |  |
| 93 | [United Kingdom](paises/GBR.md) | 67,0 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 94 | [Costa Rica](paises/CRI.md) | 66,9 | Moderado | 65% |  |  |
| 95 | [Hong Kong SAR, China](paises/HKG.md) | 66,7 | Moderado | 60% |  |  |
| 96 | [Belarus](paises/BLR.md) | 66,5 | Intermédio | 67% | Default / debt distress |  |
| 97 | [Mauritius](paises/MUS.md) | 66,4 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 98 | [Hungary](paises/HUN.md) | 66,0 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente |
| 99 | [Montenegro](paises/MNE.md) | 65,9 | Moderado | 70% |  | Dívida pública/PIB acima do limiar e crescente |
| 100 | [South Africa](paises/ZAF.md) | 65,9 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 101 | [Honduras](paises/HND.md) | 65,6 | Moderado | 68% |  |  |
| 102 | [Brazil](paises/BRA.md) | 65,5 | Moderado | 70% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 103 | [Solomon Islands](paises/SLB.md) | 65,5 | Moderado | 62% |  |  |
| 104 | [North Macedonia](paises/MKD.md) | 65,0 | Moderado | 68% |  |  |
| 105 | [Argentina](paises/ARG.md) | 64,2 | Intermédio | 69% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 106 | [Timor-Leste](paises/TLS.md) | 63,9 | Moderado | 63% |  |  |
| 107 | [Moldova](paises/MDA.md) | 63,8 | Moderado | 70% |  |  |
| 108 | [St. Vincent and the Grenadines](paises/VCT.md) | 63,7 | Intermédio | 60% | Dívida pública/PIB acima do limiar e crescente |  |
| 109 | [Greece](paises/GRC.md) | 63,1 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 110 | [Grenada](paises/GRD.md) | 62,9 | Moderado | 55% |  | Dívida pública/PIB acima do limiar e crescente |
| 111 | [El Salvador](paises/SLV.md) | 62,9 | Intermédio | 71% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 112 | [Jordan](paises/JOR.md) | 62,6 | Intermédio | 64% | Dívida pública/PIB acima do limiar e crescente |  |
| 113 | [Lesotho](paises/LSO.md) | 62,6 | Moderado | 65% |  |  |
| 114 | [Tunisia](paises/TUN.md) | 62,6 | Intermédio | 68% | Dívida pública/PIB acima do limiar e crescente |  |
| 115 | [Romania](paises/ROU.md) | 62,4 | Moderado | 67% |  |  |
| 116 | [Eswatini](paises/SWZ.md) | 62,2 | Intermédio | 65% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 117 | [Kyrgyz Republic](paises/KGZ.md) | 61,9 | Moderado | 69% |  |  |
| 118 | [Armenia](paises/ARM.md) | 61,8 | Moderado | 70% |  |  |
| 119 | [Jamaica](paises/JAM.md) | 61,6 | Intermédio | 64% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 120 | [Colombia](paises/COL.md) | 60,9 | Intermédio | 70% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 121 | [Dominica](paises/DMA.md) | 60,4 | Intermédio | 54% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 122 | [Lao PDR](paises/LAO.md) | 60,1 | Intermédio | 61% | Dívida pública/PIB acima do limiar e crescente |  |
| 123 | [St. Kitts and Nevis](paises/KNA.md) | 59,6 | Moderado | 51% |  |  |
| 124 | [Suriname](paises/SUR.md) | 58,6 | Crítico | 61% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 125 | [Comoros](paises/COM.md) | 58,5 | Moderado | 64% |  |  |
| 126 | [Ghana](paises/GHA.md) | 58,5 | Intermédio | 67% | Default / debt distress |  |
| 127 | [Namibia](paises/NAM.md) | 58,3 | Intermédio | 63% | Dívida pública/PIB acima do limiar e crescente |  |
| 128 | [St. Lucia](paises/LCA.md) | 58,2 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 129 | [Bangladesh](paises/BGD.md) | 57,3 | Moderado | 69% |  |  |
| 130 | [Sri Lanka](paises/LKA.md) | 56,6 | Intermédio | 63% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 131 | [Mauritania](paises/MRT.md) | 56,6 | Moderado | 57% |  |  |
| 132 | [Mali](paises/MLI.md) | 56,2 | Intermédio / Frágil | 61% | Conflito armado ativo |  |
| 133 | [Tanzania](paises/TZA.md) | 56,2 | Moderado | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 134 | [Cote d'Ivoire](paises/CIV.md) | 55,7 | Intermédio | 65% | Dívida pública/PIB acima do limiar e crescente |  |
| 135 | [Iraq](paises/IRQ.md) | 55,1 | Moderado | 67% |  | Conflito armado ativo |
| 136 | [Papua New Guinea](paises/PNG.md) | 54,6 | Intermédio | 61% |  | Dívida pública/PIB acima do limiar e crescente |
| 137 | [Chad](paises/TCD.md) | 54,5 | Intermédio | 59% |  |  |
| 138 | [Iran, Islamic Rep.](paises/IRN.md) | 54,3 | Crítico | 59% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 139 | [Senegal](paises/SEN.md) | 53,0 | Frágil | 64% | Dívida pública/PIB acima do limiar e crescente |  |
| 140 | [Rwanda](paises/RWA.md) | 52,8 | Intermédio | 69% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 141 | [Burkina Faso](paises/BFA.md) | 52,2 | Frágil | 62% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 142 | [Equatorial Guinea](paises/GNQ.md) | 52,2 | Intermédio | 61% |  |  |
| 143 | [Myanmar](paises/MMR.md) | 52,2 | Frágil | 52% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 144 | [Egypt, Arab Rep.](paises/EGY.md) | 52,0 | Intermédio | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 145 | [Ethiopia](paises/ETH.md) | 51,0 | Crítico | 63% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações |  |
| 146 | [Lebanon](paises/LBN.md) | 50,2 | Frágil | 63% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 147 | [Bolivia](paises/BOL.md) | 49,8 | Crítico | 69% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 148 | [Niger](paises/NER.md) | 49,4 | Intermédio | 62% |  | Conflito armado ativo |
| 149 | [Kenya](paises/KEN.md) | 48,3 | Frágil | 69% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 150 | [Cameroon](paises/CMR.md) | 48,2 | Intermédio | 66% |  | Conflito armado ativo |
| 151 | [Sao Tome and Principe](paises/STP.md) | 48,1 | Intermédio | 61% |  | Dívida pública/PIB acima do limiar e crescente |
| 152 | [Gabon](paises/GAB.md) | 48,0 | Intermédio | 57% |  | Dívida pública/PIB acima do limiar e crescente |
| 153 | [Nigeria](paises/NGA.md) | 48,0 | Frágil | 65% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 154 | [Haiti](paises/HTI.md) | 47,7 | Crítico | 61% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 155 | [Gambia, The](paises/GMB.md) | 47,5 | Intermédio | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 156 | [Zambia](paises/ZMB.md) | 47,2 | Frágil | 68% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 157 | [Congo, Rep.](paises/COG.md) | 47,1 | Frágil | 57% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 158 | [Zimbabwe](paises/ZWE.md) | 46,8 | Crítico | 64% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 159 | [Congo, Dem. Rep.](paises/COD.md) | 46,6 | Crítico | 69% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 160 | [Uganda](paises/UGA.md) | 46,5 | Intermédio | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 161 | [Burundi](paises/BDI.md) | 46,0 | Crítico | 64% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 162 | [Pakistan](paises/PAK.md) | 46,0 | Frágil | 68% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Guinea](paises/GIN.md) | 44,0 | Frágil | 60% | Reservas < 2 meses de importações |  |
| 164 | [Ukraine](paises/UKR.md) | 43,7 | Crítico | 65% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 165 | [Somalia, Fed. Rep.](paises/SOM.md) | 42,8 | Frágil | 46% | Conflito armado ativo |  |
| 166 | [Benin](paises/BEN.md) | 42,7 | Frágil | 64% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 167 | [Central African Republic](paises/CAF.md) | 42,2 | Intermédio | 58% |  | Conflito armado ativo |
| 168 | [Madagascar](paises/MDG.md) | 42,2 | Intermédio | 67% |  |  |
| 169 | [Liberia](paises/LBR.md) | 41,8 | Intermédio | 57% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 170 | [Togo](paises/TGO.md) | 41,5 | Frágil | 59% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 171 | [Sierra Leone](paises/SLE.md) | 40,7 | Crítico | 62% | Default / debt distress; Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente |
| 172 | [Afghanistan](paises/AFG.md) | 39,2 | Frágil | 52% |  | Conflito armado ativo |
| 173 | [Guinea-Bissau](paises/GNB.md) | 38,1 | Frágil | 60% |  | Dívida pública/PIB acima do limiar e crescente |
| 174 | [Malawi](paises/MWI.md) | 37,3 | Crítico | 62% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 175 | [Angola](paises/AGO.md) | 36,8 | Frágil | 67% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 176 | [Sudan](paises/SDN.md) | 35,7 | Crítico | 53% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 177 | [Mozambique](paises/MOZ.md) | 31,3 | Crítico | 65% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |

## Sem dados suficientes (40)

American Samoa, Andorra, Aruba, Bahamas, The, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Kiribati, Korea, Dem. People's Rep., Kosovo, Liechtenstein, Marshall Islands, Monaco, Naoero, New Caledonia, Northern Mariana Islands, Palau, San Marino, Seychelles, Sint Maarten (Dutch part), South Sudan, St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Tuvalu, Venezuela, RB, Virgin Islands (U.S.), West Bank and Gaza, Yemen, Rep.
