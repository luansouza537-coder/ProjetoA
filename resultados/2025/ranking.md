# Ranking automático — ano de referência 2025 (método v8.0)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 32 · Moderado 80 · Intermédio 41 · Frágil 19 · Crítico 17 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,7 | Forte | 81% |  |  |
| 2 | [Ireland](paises/IRL.md) | 86,3 | Forte | 82% |  |  |
| 3 | [Czechia](paises/CZE.md) | 85,9 | Forte | 82% |  |  |
| 4 | [Lithuania](paises/LTU.md) | 84,9 | Forte | 82% |  |  |
| 5 | [Seychelles](paises/SYC.md) | 83,9 | Forte | 71% |  |  |
| 6 | [Sweden](paises/SWE.md) | 83,8 | Forte | 81% |  |  |
| 7 | [Australia](paises/AUS.md) | 83,4 | Forte | 80% |  |  |
| 8 | [Andorra](paises/AND.md) | 83,2 | Moderado | 58% |  |  |
| 9 | [Switzerland](paises/CHE.md) | 82,8 | Forte | 81% |  |  |
| 10 | [Canada](paises/CAN.md) | 82,0 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 11 | [Norway](paises/NOR.md) | 81,8 | Forte | 83% |  |  |
| 12 | [Estonia](paises/EST.md) | 81,4 | Forte | 82% |  |  |
| 13 | [Germany](paises/DEU.md) | 80,5 | Forte | 81% |  |  |
| 14 | [Iceland](paises/ISL.md) | 80,2 | Forte | 78% |  |  |
| 15 | [Israel](paises/ISR.md) | 80,0 | Moderado / Intermédio | 79% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 16 | [Netherlands](paises/NLD.md) | 79,8 | Forte | 81% |  |  |
| 17 | [Portugal](paises/PRT.md) | 79,2 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Spain](paises/ESP.md) | 78,8 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 19 | [Croatia](paises/HRV.md) | 78,7 | Forte | 81% |  |  |
| 20 | [Aruba](paises/ABW.md) | 78,5 | Moderado | 51% |  | Dívida pública/PIB acima do limiar e crescente |
| 21 | [Poland](paises/POL.md) | 78,3 | Forte | 80% |  |  |
| 22 | [Slovenia](paises/SVN.md) | 78,1 | Forte | 82% |  |  |
| 23 | [Finland](paises/FIN.md) | 77,8 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 24 | [Latvia](paises/LVA.md) | 77,3 | Forte | 82% |  |  |
| 25 | [Cyprus](paises/CYP.md) | 77,1 | Forte | 82% |  |  |
| 26 | [France](paises/FRA.md) | 77,1 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 27 | [Malta](paises/MLT.md) | 77,1 | Forte | 80% |  |  |
| 28 | [Cabo Verde](paises/CPV.md) | 76,5 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 29 | [Korea, Rep.](paises/KOR.md) | 76,5 | Forte | 80% |  |  |
| 30 | [Chile](paises/CHL.md) | 76,4 | Forte | 81% |  |  |
| 31 | [Italy](paises/ITA.md) | 76,3 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [Liechtenstein](paises/LIE.md) | 76,0 | Moderado | 42% |  |  |
| 33 | [Uruguay](paises/URY.md) | 76,0 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 34 | [Austria](paises/AUT.md) | 75,7 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 35 | [Antigua and Barbuda](paises/ATG.md) | 75,3 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 36 | [New Zealand](paises/NZL.md) | 75,2 | Forte | 77% |  |  |
| 37 | [Japan](paises/JPN.md) | 75,1 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 38 | [Bulgaria](paises/BGR.md) | 75,0 | Moderado | 83% |  |  |
| 39 | [Indonesia](paises/IDN.md) | 74,9 | Moderado | 83% |  | Conflito armado ativo |
| 40 | [Samoa](paises/WSM.md) | 74,5 | Moderado | 73% |  |  |
| 41 | [Peru](paises/PER.md) | 73,7 | Moderado | 84% |  |  |
| 42 | [United States](paises/USA.md) | 73,0 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 43 | [San Marino](paises/SMR.md) | 72,6 | Moderado | 60% |  |  |
| 44 | [Slovak Republic](paises/SVK.md) | 72,3 | Moderado | 81% |  |  |
| 45 | [United Kingdom](paises/GBR.md) | 72,1 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 46 | [Luxembourg](paises/LUX.md) | 72,1 | Moderado | 80% |  |  |
| 47 | [Albania](paises/ALB.md) | 71,9 | Moderado | 83% |  |  |
| 48 | [Belgium](paises/BEL.md) | 71,9 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 49 | [Barbados](paises/BRB.md) | 71,8 | Moderado | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 50 | [Paraguay](paises/PRY.md) | 71,7 | Moderado | 83% |  |  |
| 51 | [Singapore](paises/SGP.md) | 71,3 | Intermédio | 71% | Dívida pública/PIB acima do limiar e crescente |  |
| 52 | [Macao SAR, China](paises/MAC.md) | 71,1 | Moderado | 59% |  |  |
| 53 | [Tonga](paises/TON.md) | 71,1 | Moderado | 75% |  |  |
| 54 | [Panama](paises/PAN.md) | 71,0 | Moderado | 79% |  |  |
| 55 | [Qatar](paises/QAT.md) | 70,9 | Moderado | 72% |  |  |
| 56 | [Saudi Arabia](paises/SAU.md) | 70,8 | Moderado | 76% |  |  |
| 57 | [Costa Rica](paises/CRI.md) | 70,6 | Moderado | 80% |  |  |
| 58 | [Malaysia](paises/MYS.md) | 70,4 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 59 | [United Arab Emirates](paises/ARE.md) | 70,0 | Moderado | 72% |  |  |
| 60 | [Mauritius](paises/MUS.md) | 69,9 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 61 | [Mongolia](paises/MNG.md) | 69,4 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 62 | [Tuvalu](paises/TUV.md) | 69,3 | Moderado | 53% |  |  |
| 63 | [Oman](paises/OMN.md) | 69,2 | Moderado | 73% |  |  |
| 64 | [Brazil](paises/BRA.md) | 68,8 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 65 | [Viet Nam](paises/VNM.md) | 68,2 | Moderado | 82% |  | Reservas < 2 meses de importações |
| 66 | [Trinidad and Tobago](paises/TTO.md) | 67,8 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 67 | [Brunei Darussalam](paises/BRN.md) | 67,6 | Moderado | 68% |  |  |
| 68 | [Ecuador](paises/ECU.md) | 67,5 | Moderado | 83% |  |  |
| 69 | [Marshall Islands](paises/MHL.md) | 67,3 | Moderado | 58% |  |  |
| 70 | [Puerto Rico (US)](paises/PRI.md) | 67,2 | Moderado | 55% |  |  |
| 71 | [Nepal](paises/NPL.md) | 66,9 | Moderado | 82% |  |  |
| 72 | [Philippines](paises/PHL.md) | 66,9 | Moderado | 85% |  | Conflito armado ativo |
| 73 | [Belize](paises/BLZ.md) | 66,8 | Moderado | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 74 | [Botswana](paises/BWA.md) | 66,7 | Moderado | 83% |  |  |
| 75 | [Bhutan](paises/BTN.md) | 66,5 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 76 | [Naoero](paises/NRU.md) | 66,2 | Moderado | 51% |  |  |
| 77 | [Dominican Republic](paises/DOM.md) | 66,1 | Moderado | 85% |  |  |
| 78 | [Fiji](paises/FJI.md) | 66,1 | Intermédio | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 79 | [Montenegro](paises/MNE.md) | 66,0 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente |
| 80 | [Greece](paises/GRC.md) | 65,9 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 81 | [Bosnia and Herzegovina](paises/BIH.md) | 65,8 | Moderado | 83% |  |  |
| 82 | [Micronesia, Fed. Sts.](paises/FSM.md) | 65,8 | Moderado | 55% |  |  |
| 83 | [South Africa](paises/ZAF.md) | 65,4 | Intermédio | 86% | Dívida pública/PIB acima do limiar e crescente |  |
| 84 | [India](paises/IND.md) | 65,3 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 85 | [Hong Kong SAR, China](paises/HKG.md) | 65,1 | Moderado | 72% |  |  |
| 86 | [Kuwait](paises/KWT.md) | 65,0 | Moderado | 76% |  |  |
| 87 | [Mexico](paises/MEX.md) | 64,8 | Moderado | 87% |  |  |
| 88 | [Bahamas, The](paises/BHS.md) | 64,3 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 89 | [Romania](paises/ROU.md) | 64,3 | Moderado | 82% |  |  |
| 90 | [Guyana](paises/GUY.md) | 64,2 | Intermédio | 77% | Reservas < 2 meses de importações |  |
| 91 | [China](paises/CHN.md) | 64,0 | Intermédio | 83% | Dívida pública/PIB acima do limiar e crescente | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 92 | [St. Kitts and Nevis](paises/KNA.md) | 64,0 | Moderado | 57% |  |  |
| 93 | [Kazakhstan](paises/KAZ.md) | 63,8 | Intermédio | 84% | Serviço da dívida/exportações > 40% |  |
| 94 | [Morocco](paises/MAR.md) | 63,6 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 95 | [Vanuatu](paises/VUT.md) | 63,6 | Moderado | 73% |  |  |
| 96 | [Hungary](paises/HUN.md) | 63,5 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 97 | [Maldives](paises/MDV.md) | 63,4 | Intermédio | 78% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 98 | [Georgia](paises/GEO.md) | 63,3 | Moderado | 85% |  |  |
| 99 | [Argentina](paises/ARG.md) | 63,1 | Intermédio | 84% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 100 | [Suriname](paises/SUR.md) | 63,1 | Intermédio | 77% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 101 | [Tajikistan](paises/TJK.md) | 62,7 | Moderado | 81% |  |  |
| 102 | [Moldova](paises/MDA.md) | 62,6 | Moderado | 85% |  |  |
| 103 | [Thailand](paises/THA.md) | 62,4 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 104 | [Serbia](paises/SRB.md) | 62,3 | Moderado | 80% |  |  |
| 105 | [North Macedonia](paises/MKD.md) | 62,2 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente |
| 106 | [Guatemala](paises/GTM.md) | 61,9 | Moderado | 84% |  |  |
| 107 | [Jamaica](paises/JAM.md) | 61,7 | Intermédio | 80% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 108 | [Timor-Leste](paises/TLS.md) | 61,7 | Moderado | 78% |  | Risco bancário: crédito > 10 p.p. do PIB acima da tendência; Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 109 | [Ghana](paises/GHA.md) | 61,2 | Moderado | 83% |  |  |
| 110 | [Cambodia](paises/KHM.md) | 61,1 | Moderado | 81% |  | Conflito armado ativo |
| 111 | [St. Vincent and the Grenadines](paises/VCT.md) | 61,1 | Intermédio | 71% | Dívida pública/PIB acima do limiar e crescente |  |
| 112 | [Bahrain](paises/BHR.md) | 61,0 | Crítico | 69% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 113 | [Grenada](paises/GRD.md) | 60,9 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 114 | [Nicaragua](paises/NIC.md) | 60,3 | Moderado | 81% |  |  |
| 115 | [Azerbaijan](paises/AZE.md) | 60,1 | Moderado | 83% |  |  |
| 116 | [Uzbekistan](paises/UZB.md) | 60,0 | Moderado | 83% |  |  |
| 117 | [Lesotho](paises/LSO.md) | 59,9 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 118 | [Solomon Islands](paises/SLB.md) | 59,8 | Moderado | 77% |  |  |
| 119 | [Armenia](paises/ARM.md) | 59,7 | Moderado | 84% |  |  |
| 120 | [Colombia](paises/COL.md) | 59,7 | Intermédio | 86% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 121 | [Honduras](paises/HND.md) | 59,7 | Moderado | 83% |  |  |
| 122 | [Turkiye](paises/TUR.md) | 59,3 | Intermédio | 84% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 123 | [Namibia](paises/NAM.md) | 59,1 | Intermédio | 78% | Dívida pública/PIB acima do limiar e crescente |  |
| 124 | [Kyrgyz Republic](paises/KGZ.md) | 58,9 | Moderado | 84% |  |  |
| 125 | [Tunisia](paises/TUN.md) | 58,6 | Intermédio | 82% | Dívida pública/PIB acima do limiar e crescente |  |
| 126 | [St. Lucia](paises/LCA.md) | 58,4 | Moderado | 70% |  | Dívida pública/PIB acima do limiar e crescente |
| 127 | [Algeria](paises/DZA.md) | 58,0 | Moderado | 82% |  |  |
| 128 | [Sri Lanka](paises/LKA.md) | 57,7 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 129 | [Russian Federation](paises/RUS.md) | 56,8 | Crítico | 82% | Conflito armado ativo; Default / debt distress |  |
| 130 | [Kiribati](paises/KIR.md) | 55,7 | Moderado | 60% |  |  |
| 131 | [El Salvador](paises/SLV.md) | 55,2 | Intermédio | 85% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 132 | [Belarus](paises/BLR.md) | 54,6 | Frágil | 80% | Default / debt distress |  |
| 133 | [Cote d'Ivoire](paises/CIV.md) | 54,1 | Intermédio | 80% |  |  |
| 134 | [Jordan](paises/JOR.md) | 54,1 | Frágil | 82% | Dívida pública/PIB acima do limiar e crescente |  |
| 135 | [Senegal](paises/SEN.md) | 53,4 | Frágil | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 136 | [Libya](paises/LBY.md) | 52,8 | Intermédio | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 137 | [Lao PDR](paises/LAO.md) | 52,7 | Frágil | 75% | Dívida pública/PIB acima do limiar e crescente |  |
| 138 | [Papua New Guinea](paises/PNG.md) | 52,4 | Intermédio | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 139 | [Gambia, The](paises/GMB.md) | 51,8 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 140 | [Burkina Faso](paises/BFA.md) | 51,6 | Frágil | 78% | Conflito armado ativo |  |
| 141 | [Bangladesh](paises/BGD.md) | 51,3 | Intermédio | 81% |  |  |
| 142 | [Bolivia](paises/BOL.md) | 51,2 | Crítico | 84% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 143 | [Dominica](paises/DMA.md) | 51,1 | Frágil | 65% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 144 | [Sao Tome and Principe](paises/STP.md) | 50,9 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 145 | [Comoros](paises/COM.md) | 50,5 | Intermédio | 79% |  |  |
| 146 | [Eswatini](paises/SWZ.md) | 50,2 | Frágil | 82% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 147 | [Tanzania](paises/TZA.md) | 50,0 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 148 | [Djibouti](paises/DJI.md) | 49,9 | Frágil | 75% | Reservas < 2 meses de importações |  |
| 149 | [Mali](paises/MLI.md) | 49,6 | Frágil | 79% | Conflito armado ativo |  |
| 150 | [Kenya](paises/KEN.md) | 49,1 | Frágil | 82% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 151 | [Zambia](paises/ZMB.md) | 48,8 | Intermédio | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 152 | [Niger](paises/NER.md) | 47,4 | Intermédio | 78% |  | Conflito armado ativo |
| 153 | [Iran, Islamic Rep.](paises/IRN.md) | 46,8 | Crítico | 72% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 154 | [Rwanda](paises/RWA.md) | 46,8 | Intermédio | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 155 | [Chad](paises/TCD.md) | 46,6 | Intermédio | 77% |  |  |
| 156 | [Iraq](paises/IRQ.md) | 46,4 | Intermédio | 81% |  | Conflito armado ativo |
| 157 | [Mauritania](paises/MRT.md) | 46,1 | Intermédio | 72% |  |  |
| 158 | [Liberia](paises/LBR.md) | 45,7 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 159 | [Venezuela, RB](paises/VEN.md) | 45,7 | Crítico | 60% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 160 | [Egypt, Arab Rep.](paises/EGY.md) | 45,6 | Intermédio | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 161 | [Uganda](paises/UGA.md) | 45,3 | Intermédio | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 162 | [Benin](paises/BEN.md) | 44,9 | Intermédio | 79% |  | Conflito armado ativo |
| 163 | [Nigeria](paises/NGA.md) | 44,9 | Frágil | 82% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 164 | [Gabon](paises/GAB.md) | 43,5 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 165 | [Pakistan](paises/PAK.md) | 43,2 | Frágil | 84% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 166 | [Myanmar](paises/MMR.md) | 43,1 | Frágil | 67% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 167 | [Ukraine](paises/UKR.md) | 43,1 | Crítico | 81% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 168 | [Togo](paises/TGO.md) | 42,6 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 169 | [Congo, Dem. Rep.](paises/COD.md) | 42,5 | Crítico | 83% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 170 | [Lebanon](paises/LBN.md) | 42,4 | Frágil | 79% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 171 | [Ethiopia](paises/ETH.md) | 42,1 | Crítico | 78% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 172 | [Madagascar](paises/MDG.md) | 42,1 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 173 | [Haiti](paises/HTI.md) | 42,0 | Crítico | 76% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 174 | [Cameroon](paises/CMR.md) | 41,9 | Intermédio | 82% |  | Conflito armado ativo |
| 175 | [Sierra Leone](paises/SLE.md) | 41,7 | Crítico | 77% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 176 | [Equatorial Guinea](paises/GNQ.md) | 41,4 | Intermédio | 73% |  |  |
| 177 | [Central African Republic](paises/CAF.md) | 40,3 | Intermédio | 74% |  | Conflito armado ativo |
| 178 | [Guinea](paises/GIN.md) | 39,4 | Frágil | 73% | Reservas < 2 meses de importações |  |
| 179 | [Malawi](paises/MWI.md) | 39,4 | Crítico | 75% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 180 | [Burundi](paises/BDI.md) | 38,8 | Crítico | 79% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 181 | [Zimbabwe](paises/ZWE.md) | 36,9 | Crítico | 77% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 182 | [Angola](paises/AGO.md) | 35,4 | Frágil | 83% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 183 | [Congo, Rep.](paises/COG.md) | 34,4 | Frágil | 76% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 184 | [Guinea-Bissau](paises/GNB.md) | 32,3 | Frágil | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 185 | [Mozambique](paises/MOZ.md) | 31,2 | Crítico | 80% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 186 | [Afghanistan](paises/AFG.md) | 30,7 | Frágil | 66% |  | Conflito armado ativo |
| 187 | [South Sudan](paises/SSD.md) | 30,0 | Crítico | 63% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 188 | [Yemen, Rep.](paises/YEM.md) | 24,2 | Crítico | 60% |  | Conflito armado ativo |
| 189 | [Sudan](paises/SDN.md) | 22,8 | Crítico | 64% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |

## Sem dados suficientes (28)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Monaco, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
