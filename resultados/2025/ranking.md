# Ranking automático — ano de referência 2025 (método v7.2)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 34 · Moderado 76 · Intermédio 40 · Frágil 21 · Crítico 17 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,5 | Forte | 78% |  |  |
| 2 | [Czechia](paises/CZE.md) | 86,4 | Forte | 78% |  |  |
| 3 | [Lithuania](paises/LTU.md) | 86,4 | Forte | 79% |  |  |
| 4 | [Ireland](paises/IRL.md) | 86,2 | Forte | 78% |  |  |
| 5 | [Andorra](paises/AND.md) | 85,5 | Forte | 56% |  |  |
| 6 | [Sweden](paises/SWE.md) | 84,5 | Forte | 78% |  |  |
| 7 | [Australia](paises/AUS.md) | 83,6 | Forte | 78% |  |  |
| 8 | [Seychelles](paises/SYC.md) | 83,6 | Forte | 67% |  |  |
| 9 | [Switzerland](paises/CHE.md) | 82,9 | Forte | 77% |  |  |
| 10 | [Norway](paises/NOR.md) | 81,8 | Forte | 79% |  |  |
| 11 | [Estonia](paises/EST.md) | 81,6 | Forte | 78% |  |  |
| 12 | [Canada](paises/CAN.md) | 80,9 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 13 | [Germany](paises/DEU.md) | 80,2 | Forte | 78% |  |  |
| 14 | [Iceland](paises/ISL.md) | 80,2 | Forte | 75% |  |  |
| 15 | [Israel](paises/ISR.md) | 80,0 | Moderado / Intermédio | 76% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 16 | [Liechtenstein](paises/LIE.md) | 79,9 | Forte | 41% |  |  |
| 17 | [Aruba](paises/ABW.md) | 79,5 | Forte | 50% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Netherlands](paises/NLD.md) | 79,5 | Forte | 78% |  |  |
| 19 | [Croatia](paises/HRV.md) | 79,0 | Forte | 78% |  |  |
| 20 | [Slovenia](paises/SVN.md) | 78,9 | Forte | 78% |  |  |
| 21 | [Finland](paises/FIN.md) | 78,6 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 22 | [Spain](paises/ESP.md) | 78,4 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 23 | [Portugal](paises/PRT.md) | 78,4 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 24 | [Poland](paises/POL.md) | 77,9 | Forte | 77% |  |  |
| 25 | [Korea, Rep.](paises/KOR.md) | 77,7 | Forte | 77% |  |  |
| 26 | [Uruguay](paises/URY.md) | 77,6 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 27 | [Malta](paises/MLT.md) | 77,3 | Forte | 77% |  |  |
| 28 | [Latvia](paises/LVA.md) | 77,2 | Forte | 78% |  |  |
| 29 | [France](paises/FRA.md) | 76,8 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 30 | [Cyprus](paises/CYP.md) | 76,5 | Forte | 78% |  |  |
| 31 | [Cabo Verde](paises/CPV.md) | 76,3 | Forte | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [Austria](paises/AUT.md) | 76,1 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 33 | [Italy](paises/ITA.md) | 75,9 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 34 | [Chile](paises/CHL.md) | 75,7 | Forte | 78% |  |  |
| 35 | [New Zealand](paises/NZL.md) | 75,2 | Forte | 75% |  |  |
| 36 | [Antigua and Barbuda](paises/ATG.md) | 74,9 | Moderado | 59% |  | Dívida pública/PIB acima do limiar e crescente |
| 37 | [Japan](paises/JPN.md) | 74,9 | Moderado | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 38 | [Samoa](paises/WSM.md) | 74,1 | Moderado | 69% |  |  |
| 39 | [San Marino](paises/SMR.md) | 73,9 | Moderado | 58% |  |  |
| 40 | [Indonesia](paises/IDN.md) | 73,8 | Moderado | 80% |  | Conflito armado ativo |
| 41 | [Bulgaria](paises/BGR.md) | 73,7 | Moderado | 78% |  |  |
| 42 | [Barbados](paises/BRB.md) | 73,5 | Moderado | 61% |  | Dívida pública/PIB acima do limiar e crescente |
| 43 | [United States](paises/USA.md) | 73,0 | Moderado | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 44 | [United Kingdom](paises/GBR.md) | 72,8 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 45 | [Belgium](paises/BEL.md) | 72,3 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 46 | [Peru](paises/PER.md) | 72,2 | Moderado | 80% |  |  |
| 47 | [Luxembourg](paises/LUX.md) | 71,9 | Moderado | 77% |  |  |
| 48 | [Macao SAR, China](paises/MAC.md) | 71,1 | Moderado | 58% |  |  |
| 49 | [Slovak Republic](paises/SVK.md) | 71,1 | Moderado | 78% |  |  |
| 50 | [Albania](paises/ALB.md) | 70,8 | Moderado | 80% |  |  |
| 51 | [Qatar](paises/QAT.md) | 70,7 | Moderado | 69% |  |  |
| 52 | [Paraguay](paises/PRY.md) | 70,5 | Moderado | 79% |  |  |
| 53 | [Costa Rica](paises/CRI.md) | 70,2 | Moderado | 77% |  |  |
| 54 | [Panama](paises/PAN.md) | 70,0 | Moderado | 76% |  |  |
| 55 | [Tonga](paises/TON.md) | 69,8 | Moderado | 72% |  |  |
| 56 | [United Arab Emirates](paises/ARE.md) | 69,7 | Moderado | 69% |  |  |
| 57 | [Saudi Arabia](paises/SAU.md) | 69,6 | Moderado | 73% |  |  |
| 58 | [Mauritius](paises/MUS.md) | 69,2 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 59 | [Malaysia](paises/MYS.md) | 69,2 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 60 | [Tuvalu](paises/TUV.md) | 69,1 | Moderado | 50% |  |  |
| 61 | [Oman](paises/OMN.md) | 68,9 | Moderado | 71% |  |  |
| 62 | [Singapore](paises/SGP.md) | 68,7 | Intermédio | 67% | Dívida pública/PIB acima do limiar e crescente |  |
| 63 | [Botswana](paises/BWA.md) | 67,6 | Moderado | 79% |  |  |
| 64 | [Mongolia](paises/MNG.md) | 67,6 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 65 | [Puerto Rico (US)](paises/PRI.md) | 67,5 | Moderado | 53% |  |  |
| 66 | [Micronesia, Fed. Sts.](paises/FSM.md) | 67,4 | Moderado | 52% |  |  |
| 67 | [Brunei Darussalam](paises/BRN.md) | 67,3 | Moderado | 65% |  |  |
| 68 | [Brazil](paises/BRA.md) | 66,8 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 69 | [Marshall Islands](paises/MHL.md) | 66,6 | Moderado | 56% |  |  |
| 70 | [Viet Nam](paises/VNM.md) | 66,2 | Moderado | 79% |  | Reservas < 2 meses de importações |
| 71 | [Fiji](paises/FJI.md) | 65,9 | Intermédio | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 72 | [Bhutan](paises/BTN.md) | 65,8 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 73 | [Ecuador](paises/ECU.md) | 65,8 | Moderado | 79% |  |  |
| 74 | [South Africa](paises/ZAF.md) | 65,8 | Intermédio | 82% | Dívida pública/PIB acima do limiar e crescente |  |
| 75 | [Dominican Republic](paises/DOM.md) | 65,7 | Moderado | 81% |  |  |
| 76 | [Trinidad and Tobago](paises/TTO.md) | 65,7 | Moderado | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 77 | [Montenegro](paises/MNE.md) | 65,1 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 78 | [Belize](paises/BLZ.md) | 64,9 | Moderado | 71% |  | Dívida pública/PIB acima do limiar e crescente |
| 79 | [Philippines](paises/PHL.md) | 64,9 | Moderado | 81% |  | Conflito armado ativo |
| 80 | [Mexico](paises/MEX.md) | 64,7 | Moderado | 83% |  |  |
| 81 | [Greece](paises/GRC.md) | 64,6 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 82 | [Nepal](paises/NPL.md) | 64,5 | Moderado | 78% |  |  |
| 83 | [St. Kitts and Nevis](paises/KNA.md) | 64,4 | Moderado | 55% |  |  |
| 84 | [Hong Kong SAR, China](paises/HKG.md) | 64,2 | Moderado | 71% |  |  |
| 85 | [Vanuatu](paises/VUT.md) | 64,1 | Moderado | 69% |  |  |
| 86 | [Kuwait](paises/KWT.md) | 64,0 | Moderado | 73% |  |  |
| 87 | [Guyana](paises/GUY.md) | 63,8 | Intermédio | 74% | Reservas < 2 meses de importações |  |
| 88 | [Bahamas, The](paises/BHS.md) | 63,4 | Moderado | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 89 | [Bosnia and Herzegovina](paises/BIH.md) | 63,2 | Moderado | 79% |  |  |
| 90 | [India](paises/IND.md) | 63,1 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 91 | [Argentina](paises/ARG.md) | 62,8 | Intermédio | 80% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 92 | [Romania](paises/ROU.md) | 62,7 | Moderado | 79% |  |  |
| 93 | [Hungary](paises/HUN.md) | 62,4 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 94 | [Georgia](paises/GEO.md) | 62,2 | Moderado | 82% |  |  |
| 95 | [Thailand](paises/THA.md) | 62,2 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 96 | [China](paises/CHN.md) | 62,1 | Intermédio | 80% | Dívida pública/PIB acima do limiar e crescente |  |
| 97 | [Suriname](paises/SUR.md) | 61,9 | Intermédio | 74% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 98 | [Jamaica](paises/JAM.md) | 61,7 | Intermédio | 76% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 99 | [Maldives](paises/MDV.md) | 61,7 | Intermédio | 74% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 100 | [Moldova](paises/MDA.md) | 61,1 | Moderado | 81% |  |  |
| 101 | [Kazakhstan](paises/KAZ.md) | 61,0 | Intermédio | 81% | Serviço da dívida/exportações > 40% |  |
| 102 | [Guatemala](paises/GTM.md) | 60,8 | Moderado | 80% |  |  |
| 103 | [Morocco](paises/MAR.md) | 60,8 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 104 | [Grenada](paises/GRD.md) | 60,7 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente |
| 105 | [Solomon Islands](paises/SLB.md) | 60,7 | Moderado | 74% |  |  |
| 106 | [Tajikistan](paises/TJK.md) | 60,5 | Moderado | 78% |  |  |
| 107 | [Bahrain](paises/BHR.md) | 60,1 | Crítico | 66% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 108 | [Serbia](paises/SRB.md) | 60,1 | Moderado | 77% |  |  |
| 109 | [St. Vincent and the Grenadines](paises/VCT.md) | 60,1 | Intermédio | 68% | Dívida pública/PIB acima do limiar e crescente |  |
| 110 | [Lesotho](paises/LSO.md) | 60,0 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 111 | [North Macedonia](paises/MKD.md) | 60,0 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 112 | [Nicaragua](paises/NIC.md) | 59,6 | Moderado | 78% |  |  |
| 113 | [Timor-Leste](paises/TLS.md) | 59,6 | Moderado | 74% |  | Risco bancário: crédito > 10 p.p. do PIB acima da tendência |
| 114 | [Cambodia](paises/KHM.md) | 59,4 | Moderado | 78% |  | Conflito armado ativo |
| 115 | [Ghana](paises/GHA.md) | 58,9 | Moderado | 79% |  |  |
| 116 | [Namibia](paises/NAM.md) | 58,6 | Intermédio | 75% | Dívida pública/PIB acima do limiar e crescente |  |
| 117 | [Colombia](paises/COL.md) | 58,2 | Intermédio | 82% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 118 | [Azerbaijan](paises/AZE.md) | 57,8 | Moderado | 80% |  |  |
| 119 | [Honduras](paises/HND.md) | 57,7 | Moderado | 80% |  |  |
| 120 | [St. Lucia](paises/LCA.md) | 57,5 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 121 | [Armenia](paises/ARM.md) | 57,0 | Moderado | 80% |  |  |
| 122 | [Sri Lanka](paises/LKA.md) | 56,5 | Moderado | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 123 | [Russian Federation](paises/RUS.md) | 56,5 | Crítico | 78% | Conflito armado ativo; Default / debt distress |  |
| 124 | [Turkiye](paises/TUR.md) | 56,5 | Intermédio | 80% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 125 | [Kyrgyz Republic](paises/KGZ.md) | 56,2 | Moderado | 80% |  |  |
| 126 | [Kiribati](paises/KIR.md) | 56,2 | Moderado | 57% |  |  |
| 127 | [Uzbekistan](paises/UZB.md) | 56,2 | Moderado | 80% |  |  |
| 128 | [Tunisia](paises/TUN.md) | 55,7 | Intermédio | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 129 | [Algeria](paises/DZA.md) | 54,7 | Intermédio | 79% |  |  |
| 130 | [El Salvador](paises/SLV.md) | 53,8 | Frágil | 81% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 131 | [Belarus](paises/BLR.md) | 52,9 | Frágil | 76% | Default / debt distress |  |
| 132 | [Dominica](paises/DMA.md) | 52,3 | Frágil | 63% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 133 | [Jordan](paises/JOR.md) | 52,3 | Frágil | 78% | Dívida pública/PIB acima do limiar e crescente |  |
| 134 | [Libya](paises/LBY.md) | 51,7 | Intermédio | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 135 | [Cote d'Ivoire](paises/CIV.md) | 51,6 | Intermédio | 77% |  |  |
| 136 | [Senegal](paises/SEN.md) | 51,5 | Frágil | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 137 | [Eswatini](paises/SWZ.md) | 50,7 | Frágil | 79% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 138 | [Lao PDR](paises/LAO.md) | 50,4 | Frágil | 71% | Dívida pública/PIB acima do limiar e crescente |  |
| 139 | [Papua New Guinea](paises/PNG.md) | 50,4 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 140 | [Bolivia](paises/BOL.md) | 49,8 | Crítico | 80% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 141 | [Comoros](paises/COM.md) | 49,8 | Intermédio | 75% |  |  |
| 142 | [Burkina Faso](paises/BFA.md) | 49,7 | Frágil | 74% | Conflito armado ativo |  |
| 143 | [Sao Tome and Principe](paises/STP.md) | 49,7 | Intermédio | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 144 | [Bangladesh](paises/BGD.md) | 48,9 | Intermédio | 78% |  |  |
| 145 | [Mali](paises/MLI.md) | 48,9 | Frágil | 75% | Conflito armado ativo |  |
| 146 | [Gambia, The](paises/GMB.md) | 48,8 | Intermédio | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 147 | [Djibouti](paises/DJI.md) | 48,7 | Frágil | 72% | Reservas < 2 meses de importações |  |
| 148 | [Tanzania](paises/TZA.md) | 46,9 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 149 | [Kenya](paises/KEN.md) | 46,7 | Frágil | 79% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 150 | [Niger](paises/NER.md) | 46,3 | Intermédio | 74% |  | Conflito armado ativo |
| 151 | [Rwanda](paises/RWA.md) | 46,2 | Intermédio | 79% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 152 | [Zambia](paises/ZMB.md) | 46,2 | Intermédio | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 153 | [Chad](paises/TCD.md) | 46,1 | Intermédio | 73% |  |  |
| 154 | [Iran, Islamic Rep.](paises/IRN.md) | 45,5 | Crítico | 69% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 155 | [Venezuela, RB](paises/VEN.md) | 45,4 | Crítico | 57% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 156 | [Iraq](paises/IRQ.md) | 45,0 | Intermédio | 78% |  | Conflito armado ativo |
| 157 | [Mauritania](paises/MRT.md) | 44,0 | Intermédio | 69% |  |  |
| 158 | [Liberia](paises/LBR.md) | 43,6 | Intermédio | 70% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 159 | [Nigeria](paises/NGA.md) | 43,5 | Frágil | 78% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 160 | [Egypt, Arab Rep.](paises/EGY.md) | 43,4 | Intermédio | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 161 | [Myanmar](paises/MMR.md) | 43,4 | Frágil | 64% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 162 | [Uganda](paises/UGA.md) | 42,5 | Intermédio | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Gabon](paises/GAB.md) | 42,2 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 164 | [Benin](paises/BEN.md) | 42,1 | Intermédio | 76% |  | Conflito armado ativo |
| 165 | [Haiti](paises/HTI.md) | 42,1 | Crítico | 73% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 166 | [Congo, Dem. Rep.](paises/COD.md) | 41,9 | Crítico | 80% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 167 | [Pakistan](paises/PAK.md) | 41,6 | Frágil | 80% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 168 | [Equatorial Guinea](paises/GNQ.md) | 41,2 | Intermédio | 70% |  |  |
| 169 | [Cameroon](paises/CMR.md) | 41,0 | Intermédio | 78% |  | Conflito armado ativo |
| 170 | [Lebanon](paises/LBN.md) | 41,0 | Frágil | 76% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 171 | [Ukraine](paises/UKR.md) | 40,7 | Crítico | 77% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 172 | [Madagascar](paises/MDG.md) | 40,4 | Intermédio | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 173 | [Central African Republic](paises/CAF.md) | 40,2 | Intermédio | 70% |  | Conflito armado ativo |
| 174 | [Ethiopia](paises/ETH.md) | 39,8 | Crítico | 75% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 175 | [Togo](paises/TGO.md) | 39,4 | Frágil | 72% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 176 | [Burundi](paises/BDI.md) | 38,4 | Crítico | 75% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp |  |
| 177 | [Sierra Leone](paises/SLE.md) | 38,2 | Crítico | 74% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 178 | [Guinea](paises/GIN.md) | 38,0 | Frágil | 69% | Reservas < 2 meses de importações |  |
| 179 | [Malawi](paises/MWI.md) | 36,8 | Crítico | 71% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 180 | [Zimbabwe](paises/ZWE.md) | 36,1 | Crítico | 74% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 181 | [Congo, Rep.](paises/COG.md) | 34,0 | Frágil | 73% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 182 | [Angola](paises/AGO.md) | 33,3 | Frágil | 80% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 183 | [Guinea-Bissau](paises/GNB.md) | 31,0 | Frágil | 71% |  | Dívida pública/PIB acima do limiar e crescente |
| 184 | [Afghanistan](paises/AFG.md) | 30,9 | Frágil | 62% |  | Conflito armado ativo |
| 185 | [South Sudan](paises/SSD.md) | 30,3 | Crítico | 60% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 186 | [Mozambique](paises/MOZ.md) | 29,8 | Crítico | 77% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 187 | [Sudan](paises/SDN.md) | 23,9 | Crítico | 61% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 188 | [Yemen, Rep.](paises/YEM.md) | 23,4 | Crítico | 56% |  | Conflito armado ativo |

## Sem dados suficientes (29)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Monaco, Naoero, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
