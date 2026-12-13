# Ranking automático — ano de referência 2025 (método v7.9)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 34 · Moderado 78 · Intermédio 42 · Frágil 18 · Crítico 17 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,7 | Forte | 80% |  |  |
| 2 | [Ireland](paises/IRL.md) | 86,3 | Forte | 81% |  |  |
| 3 | [Czechia](paises/CZE.md) | 86,0 | Forte | 81% |  |  |
| 4 | [Lithuania](paises/LTU.md) | 84,9 | Forte | 82% |  |  |
| 5 | [Sweden](paises/SWE.md) | 83,8 | Forte | 80% |  |  |
| 6 | [Australia](paises/AUS.md) | 83,4 | Forte | 79% |  |  |
| 7 | [Seychelles](paises/SYC.md) | 83,4 | Forte | 70% |  |  |
| 8 | [Switzerland](paises/CHE.md) | 82,8 | Forte | 80% |  |  |
| 9 | [Canada](paises/CAN.md) | 82,0 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 10 | [Norway](paises/NOR.md) | 81,8 | Forte | 82% |  |  |
| 11 | [Andorra](paises/AND.md) | 81,7 | Moderado | 57% |  |  |
| 12 | [Estonia](paises/EST.md) | 81,4 | Forte | 81% |  |  |
| 13 | [Germany](paises/DEU.md) | 80,5 | Forte | 80% |  |  |
| 14 | [Iceland](paises/ISL.md) | 80,2 | Forte | 77% |  |  |
| 15 | [Israel](paises/ISR.md) | 80,1 | Moderado / Intermédio | 78% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 16 | [Netherlands](paises/NLD.md) | 79,8 | Forte | 80% |  |  |
| 17 | [Portugal](paises/PRT.md) | 79,3 | Forte | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Spain](paises/ESP.md) | 78,9 | Forte | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 19 | [Croatia](paises/HRV.md) | 78,8 | Forte | 80% |  |  |
| 20 | [Poland](paises/POL.md) | 78,6 | Forte | 79% |  |  |
| 21 | [Slovenia](paises/SVN.md) | 78,2 | Forte | 81% |  |  |
| 22 | [Aruba](paises/ABW.md) | 77,8 | Moderado | 50% |  | Dívida pública/PIB acima do limiar e crescente |
| 23 | [Finland](paises/FIN.md) | 77,8 | Forte | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 24 | [Malta](paises/MLT.md) | 77,6 | Forte | 79% |  |  |
| 25 | [Cyprus](paises/CYP.md) | 77,4 | Forte | 81% |  |  |
| 26 | [Latvia](paises/LVA.md) | 77,4 | Forte | 81% |  |  |
| 27 | [France](paises/FRA.md) | 77,1 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 28 | [Chile](paises/CHL.md) | 76,5 | Forte | 80% |  |  |
| 29 | [Italy](paises/ITA.md) | 76,5 | Forte | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 30 | [Korea, Rep.](paises/KOR.md) | 76,5 | Forte | 79% |  |  |
| 31 | [Uruguay](paises/URY.md) | 76,2 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [Cabo Verde](paises/CPV.md) | 76,0 | Forte | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 33 | [Austria](paises/AUT.md) | 75,7 | Forte | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 34 | [Bulgaria](paises/BGR.md) | 75,6 | Forte | 80% |  |  |
| 35 | [Liechtenstein](paises/LIE.md) | 75,6 | Moderado | 41% |  |  |
| 36 | [Indonesia](paises/IDN.md) | 75,4 | Forte | 82% |  | Conflito armado ativo |
| 37 | [New Zealand](paises/NZL.md) | 75,2 | Forte | 77% |  |  |
| 38 | [Japan](paises/JPN.md) | 75,1 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 39 | [Antigua and Barbuda](paises/ATG.md) | 74,9 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 40 | [Peru](paises/PER.md) | 74,7 | Moderado | 83% |  |  |
| 41 | [Samoa](paises/WSM.md) | 74,3 | Moderado | 72% |  |  |
| 42 | [United States](paises/USA.md) | 73,1 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 43 | [Slovak Republic](paises/SVK.md) | 72,6 | Moderado | 80% |  |  |
| 44 | [Albania](paises/ALB.md) | 72,3 | Moderado | 82% |  |  |
| 45 | [Paraguay](paises/PRY.md) | 72,3 | Moderado | 82% |  |  |
| 46 | [United Kingdom](paises/GBR.md) | 72,2 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 47 | [Luxembourg](paises/LUX.md) | 72,1 | Moderado | 79% |  |  |
| 48 | [Belgium](paises/BEL.md) | 71,9 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 49 | [San Marino](paises/SMR.md) | 71,9 | Moderado | 58% |  |  |
| 50 | [Panama](paises/PAN.md) | 71,4 | Moderado | 78% |  |  |
| 51 | [Barbados](paises/BRB.md) | 71,3 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 52 | [Saudi Arabia](paises/SAU.md) | 71,3 | Moderado | 75% |  |  |
| 53 | [Singapore](paises/SGP.md) | 71,3 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 54 | [Tonga](paises/TON.md) | 71,1 | Moderado | 74% |  |  |
| 55 | [Costa Rica](paises/CRI.md) | 70,9 | Moderado | 79% |  |  |
| 56 | [Qatar](paises/QAT.md) | 70,9 | Moderado | 71% |  |  |
| 57 | [Macao SAR, China](paises/MAC.md) | 70,7 | Moderado | 58% |  |  |
| 58 | [Malaysia](paises/MYS.md) | 70,7 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 59 | [United Arab Emirates](paises/ARE.md) | 70,4 | Moderado | 71% |  |  |
| 60 | [Mongolia](paises/MNG.md) | 70,2 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 61 | [Mauritius](paises/MUS.md) | 70,0 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 62 | [Brazil](paises/BRA.md) | 69,4 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 63 | [Tuvalu](paises/TUV.md) | 68,8 | Moderado | 52% |  |  |
| 64 | [Oman](paises/OMN.md) | 68,5 | Moderado | 73% |  |  |
| 65 | [Ecuador](paises/ECU.md) | 68,2 | Moderado | 82% |  |  |
| 66 | [Viet Nam](paises/VNM.md) | 68,2 | Moderado | 81% |  | Reservas < 2 meses de importações |
| 67 | [Philippines](paises/PHL.md) | 67,4 | Moderado | 84% |  | Conflito armado ativo |
| 68 | [Puerto Rico (US)](paises/PRI.md) | 67,4 | Moderado | 53% |  |  |
| 69 | [Trinidad and Tobago](paises/TTO.md) | 67,4 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 70 | [Belize](paises/BLZ.md) | 67,2 | Moderado | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 71 | [Nepal](paises/NPL.md) | 67,2 | Moderado | 81% |  |  |
| 72 | [Brunei Darussalam](paises/BRN.md) | 66,9 | Moderado | 68% |  |  |
| 73 | [Marshall Islands](paises/MHL.md) | 66,9 | Moderado | 57% |  |  |
| 74 | [Dominican Republic](paises/DOM.md) | 66,5 | Moderado | 84% |  |  |
| 75 | [Botswana](paises/BWA.md) | 66,4 | Moderado | 82% |  |  |
| 76 | [Greece](paises/GRC.md) | 66,3 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 77 | [Bosnia and Herzegovina](paises/BIH.md) | 66,2 | Moderado | 81% |  |  |
| 78 | [South Africa](paises/ZAF.md) | 66,1 | Intermédio | 84% | Dívida pública/PIB acima do limiar e crescente |  |
| 79 | [Montenegro](paises/MNE.md) | 66,0 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 80 | [Fiji](paises/FJI.md) | 65,9 | Intermédio | 80% | Dívida pública/PIB acima do limiar e crescente |  |
| 81 | [Bhutan](paises/BTN.md) | 65,8 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 82 | [Mexico](paises/MEX.md) | 65,5 | Moderado | 85% |  |  |
| 83 | [India](paises/IND.md) | 65,4 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 84 | [Naoero](paises/NRU.md) | 65,4 | Moderado | 50% |  |  |
| 85 | [Micronesia, Fed. Sts.](paises/FSM.md) | 65,2 | Moderado | 54% |  |  |
| 86 | [Hong Kong SAR, China](paises/HKG.md) | 64,7 | Moderado | 71% |  |  |
| 87 | [Kuwait](paises/KWT.md) | 64,7 | Moderado | 75% |  |  |
| 88 | [Romania](paises/ROU.md) | 64,7 | Moderado | 81% |  |  |
| 89 | [Kazakhstan](paises/KAZ.md) | 64,3 | Intermédio | 83% | Serviço da dívida/exportações > 40% |  |
| 90 | [Morocco](paises/MAR.md) | 64,1 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 91 | [Hungary](paises/HUN.md) | 63,8 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 92 | [Maldives](paises/MDV.md) | 63,8 | Intermédio | 77% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 93 | [Georgia](paises/GEO.md) | 63,7 | Moderado | 84% |  |  |
| 94 | [Guyana](paises/GUY.md) | 63,7 | Intermédio | 76% | Reservas < 2 meses de importações |  |
| 95 | [Vanuatu](paises/VUT.md) | 63,6 | Moderado | 72% |  |  |
| 96 | [Argentina](paises/ARG.md) | 63,4 | Intermédio | 82% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 97 | [Bahamas, The](paises/BHS.md) | 63,4 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 98 | [China](paises/CHN.md) | 63,4 | Intermédio | 82% | Dívida pública/PIB acima do limiar e crescente | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 99 | [Moldova](paises/MDA.md) | 63,1 | Moderado | 84% |  |  |
| 100 | [St. Kitts and Nevis](paises/KNA.md) | 63,0 | Moderado | 56% |  |  |
| 101 | [Tajikistan](paises/TJK.md) | 63,0 | Moderado | 80% |  |  |
| 102 | [Guatemala](paises/GTM.md) | 62,9 | Moderado | 83% |  |  |
| 103 | [Serbia](paises/SRB.md) | 62,9 | Moderado | 79% |  |  |
| 104 | [Suriname](paises/SUR.md) | 62,9 | Intermédio | 76% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 105 | [Thailand](paises/THA.md) | 62,8 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 106 | [North Macedonia](paises/MKD.md) | 62,6 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 107 | [Jamaica](paises/JAM.md) | 62,2 | Intermédio | 79% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 108 | [Timor-Leste](paises/TLS.md) | 61,8 | Moderado | 76% |  | Risco bancário: crédito > 10 p.p. do PIB acima da tendência; Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 109 | [Ghana](paises/GHA.md) | 61,2 | Moderado | 82% |  |  |
| 110 | [Cambodia](paises/KHM.md) | 61,2 | Moderado | 80% |  | Conflito armado ativo |
| 111 | [Uzbekistan](paises/UZB.md) | 60,7 | Moderado | 82% |  |  |
| 112 | [Armenia](paises/ARM.md) | 60,5 | Moderado | 82% |  |  |
| 113 | [Nicaragua](paises/NIC.md) | 60,5 | Moderado | 80% |  |  |
| 114 | [Bahrain](paises/BHR.md) | 60,4 | Crítico | 68% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 115 | [St. Vincent and the Grenadines](paises/VCT.md) | 60,4 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 116 | [Azerbaijan](paises/AZE.md) | 60,3 | Moderado | 82% |  |  |
| 117 | [Colombia](paises/COL.md) | 60,3 | Intermédio | 84% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 118 | [Grenada](paises/GRD.md) | 60,3 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 119 | [Honduras](paises/HND.md) | 60,0 | Moderado | 82% |  |  |
| 120 | [Kyrgyz Republic](paises/KGZ.md) | 60,0 | Moderado | 82% |  |  |
| 121 | [Lesotho](paises/LSO.md) | 60,0 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 122 | [Turkiye](paises/TUR.md) | 59,8 | Intermédio | 83% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 123 | [Solomon Islands](paises/SLB.md) | 59,7 | Moderado | 76% |  |  |
| 124 | [Tunisia](paises/TUN.md) | 59,3 | Intermédio | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 125 | [Namibia](paises/NAM.md) | 58,7 | Intermédio | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 126 | [St. Lucia](paises/LCA.md) | 58,2 | Moderado | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 127 | [Sri Lanka](paises/LKA.md) | 58,2 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 128 | [Algeria](paises/DZA.md) | 58,1 | Moderado | 81% |  |  |
| 129 | [Russian Federation](paises/RUS.md) | 57,7 | Crítico | 80% | Conflito armado ativo; Default / debt distress |  |
| 130 | [Belarus](paises/BLR.md) | 55,8 | Intermédio | 78% | Default / debt distress |  |
| 131 | [El Salvador](paises/SLV.md) | 55,7 | Intermédio | 83% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 132 | [Kiribati](paises/KIR.md) | 55,3 | Moderado | 60% |  |  |
| 133 | [Jordan](paises/JOR.md) | 54,6 | Frágil | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 134 | [Cote d'Ivoire](paises/CIV.md) | 54,5 | Intermédio | 79% |  |  |
| 135 | [Senegal](paises/SEN.md) | 53,9 | Frágil | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 136 | [Lao PDR](paises/LAO.md) | 52,9 | Frágil | 74% | Dívida pública/PIB acima do limiar e crescente |  |
| 137 | [Libya](paises/LBY.md) | 52,8 | Intermédio | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 138 | [Burkina Faso](paises/BFA.md) | 52,7 | Frágil | 77% | Conflito armado ativo |  |
| 139 | [Gambia, The](paises/GMB.md) | 52,2 | Intermédio | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 140 | [Papua New Guinea](paises/PNG.md) | 52,2 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 141 | [Bangladesh](paises/BGD.md) | 51,9 | Intermédio | 80% |  |  |
| 142 | [Bolivia](paises/BOL.md) | 51,8 | Crítico | 83% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 143 | [Sao Tome and Principe](paises/STP.md) | 50,9 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 144 | [Comoros](paises/COM.md) | 50,6 | Intermédio | 78% |  |  |
| 145 | [Eswatini](paises/SWZ.md) | 50,5 | Frágil | 81% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 146 | [Dominica](paises/DMA.md) | 50,4 | Frágil | 65% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 147 | [Tanzania](paises/TZA.md) | 50,4 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 148 | [Mali](paises/MLI.md) | 50,3 | Frágil | 78% | Conflito armado ativo |  |
| 149 | [Kenya](paises/KEN.md) | 49,5 | Frágil | 81% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 150 | [Djibouti](paises/DJI.md) | 49,4 | Frágil | 74% | Reservas < 2 meses de importações |  |
| 151 | [Zambia](paises/ZMB.md) | 49,0 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 152 | [Niger](paises/NER.md) | 48,2 | Intermédio | 77% |  | Conflito armado ativo |
| 153 | [Iran, Islamic Rep.](paises/IRN.md) | 47,1 | Crítico | 71% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 154 | [Rwanda](paises/RWA.md) | 46,9 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 155 | [Chad](paises/TCD.md) | 46,8 | Intermédio | 75% |  |  |
| 156 | [Iraq](paises/IRQ.md) | 46,5 | Intermédio | 80% |  | Conflito armado ativo |
| 157 | [Mauritania](paises/MRT.md) | 46,3 | Intermédio | 71% |  |  |
| 158 | [Egypt, Arab Rep.](paises/EGY.md) | 46,2 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 159 | [Liberia](paises/LBR.md) | 46,1 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 160 | [Nigeria](paises/NGA.md) | 45,7 | Frágil | 80% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 161 | [Venezuela, RB](paises/VEN.md) | 45,7 | Crítico | 59% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 162 | [Uganda](paises/UGA.md) | 45,6 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Benin](paises/BEN.md) | 45,3 | Intermédio | 78% |  | Conflito armado ativo |
| 164 | [Myanmar](paises/MMR.md) | 43,7 | Frágil | 66% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 165 | [Pakistan](paises/PAK.md) | 43,7 | Frágil | 82% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 166 | [Ukraine](paises/UKR.md) | 43,7 | Crítico | 79% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 167 | [Gabon](paises/GAB.md) | 43,2 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 168 | [Togo](paises/TGO.md) | 43,2 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 169 | [Lebanon](paises/LBN.md) | 42,7 | Frágil | 78% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 170 | [Congo, Dem. Rep.](paises/COD.md) | 42,5 | Crítico | 82% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 171 | [Ethiopia](paises/ETH.md) | 42,5 | Crítico | 77% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 172 | [Cameroon](paises/CMR.md) | 42,4 | Intermédio | 80% |  | Conflito armado ativo |
| 173 | [Madagascar](paises/MDG.md) | 42,4 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 174 | [Sierra Leone](paises/SLE.md) | 42,1 | Crítico | 76% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 175 | [Haiti](paises/HTI.md) | 42,0 | Crítico | 75% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 176 | [Equatorial Guinea](paises/GNQ.md) | 41,4 | Intermédio | 72% |  |  |
| 177 | [Central African Republic](paises/CAF.md) | 40,3 | Intermédio | 72% |  | Conflito armado ativo |
| 178 | [Malawi](paises/MWI.md) | 39,8 | Crítico | 74% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 179 | [Guinea](paises/GIN.md) | 39,4 | Frágil | 71% | Reservas < 2 meses de importações |  |
| 180 | [Burundi](paises/BDI.md) | 38,8 | Crítico | 77% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 181 | [Zimbabwe](paises/ZWE.md) | 37,5 | Crítico | 76% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 182 | [Angola](paises/AGO.md) | 35,5 | Frágil | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 183 | [Congo, Rep.](paises/COG.md) | 34,4 | Frágil | 75% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 184 | [Guinea-Bissau](paises/GNB.md) | 32,3 | Frágil | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 185 | [Mozambique](paises/MOZ.md) | 31,8 | Crítico | 79% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 186 | [Afghanistan](paises/AFG.md) | 31,0 | Frágil | 65% |  | Conflito armado ativo |
| 187 | [South Sudan](paises/SSD.md) | 30,0 | Crítico | 62% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 188 | [Yemen, Rep.](paises/YEM.md) | 24,2 | Crítico | 58% |  | Conflito armado ativo |
| 189 | [Sudan](paises/SDN.md) | 22,8 | Crítico | 63% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |

## Sem dados suficientes (28)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Monaco, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
