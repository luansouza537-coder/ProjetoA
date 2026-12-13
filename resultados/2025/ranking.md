# Ranking automático — ano de referência 2025 (método v7.5)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 32 · Moderado 79 · Intermédio 40 · Frágil 20 · Crítico 17 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,5 | Forte | 79% |  |  |
| 2 | [Ireland](paises/IRL.md) | 86,4 | Forte | 79% |  |  |
| 3 | [Czechia](paises/CZE.md) | 86,2 | Forte | 79% |  |  |
| 4 | [Lithuania](paises/LTU.md) | 85,6 | Forte | 80% |  |  |
| 5 | [Sweden](paises/SWE.md) | 84,3 | Forte | 79% |  |  |
| 6 | [Australia](paises/AUS.md) | 83,7 | Forte | 79% |  |  |
| 7 | [Seychelles](paises/SYC.md) | 83,7 | Forte | 68% |  |  |
| 8 | [Andorra](paises/AND.md) | 83,6 | Moderado | 56% |  |  |
| 9 | [Switzerland](paises/CHE.md) | 82,7 | Forte | 78% |  |  |
| 10 | [Canada](paises/CAN.md) | 81,9 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 11 | [Norway](paises/NOR.md) | 81,7 | Forte | 80% |  |  |
| 12 | [Estonia](paises/EST.md) | 81,3 | Forte | 79% |  |  |
| 13 | [Iceland](paises/ISL.md) | 80,2 | Forte | 76% |  |  |
| 14 | [Israel](paises/ISR.md) | 80,2 | Moderado / Intermédio | 77% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 15 | [Germany](paises/DEU.md) | 80,1 | Forte | 79% |  |  |
| 16 | [Netherlands](paises/NLD.md) | 79,6 | Forte | 79% |  |  |
| 17 | [Portugal](paises/PRT.md) | 79,2 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Croatia](paises/HRV.md) | 79,0 | Forte | 79% |  |  |
| 19 | [Spain](paises/ESP.md) | 78,6 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 20 | [Finland](paises/FIN.md) | 78,4 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 21 | [Slovenia](paises/SVN.md) | 78,3 | Forte | 79% |  |  |
| 22 | [Aruba](paises/ABW.md) | 78,1 | Moderado | 50% |  | Dívida pública/PIB acima do limiar e crescente |
| 23 | [Poland](paises/POL.md) | 78,1 | Forte | 78% |  |  |
| 24 | [Latvia](paises/LVA.md) | 77,6 | Forte | 79% |  |  |
| 25 | [Malta](paises/MLT.md) | 77,5 | Forte | 78% |  |  |
| 26 | [Korea, Rep.](paises/KOR.md) | 77,0 | Forte | 78% |  |  |
| 27 | [Cyprus](paises/CYP.md) | 76,8 | Forte | 79% |  |  |
| 28 | [Uruguay](paises/URY.md) | 76,8 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 29 | [France](paises/FRA.md) | 76,4 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 30 | [Italy](paises/ITA.md) | 76,2 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 31 | [Liechtenstein](paises/LIE.md) | 76,2 | Moderado | 41% |  |  |
| 32 | [Cabo Verde](paises/CPV.md) | 76,0 | Forte | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 33 | [Austria](paises/AUT.md) | 75,9 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 34 | [Chile](paises/CHL.md) | 75,9 | Forte | 79% |  |  |
| 35 | [New Zealand](paises/NZL.md) | 75,3 | Forte | 76% |  |  |
| 36 | [Antigua and Barbuda](paises/ATG.md) | 75,1 | Moderado | 60% |  | Dívida pública/PIB acima do limiar e crescente |
| 37 | [Japan](paises/JPN.md) | 75,1 | Forte | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 38 | [Samoa](paises/WSM.md) | 74,2 | Moderado | 70% |  |  |
| 39 | [Indonesia](paises/IDN.md) | 74,1 | Moderado | 81% |  | Conflito armado ativo |
| 40 | [Bulgaria](paises/BGR.md) | 74,0 | Moderado | 79% |  |  |
| 41 | [United Kingdom](paises/GBR.md) | 73,1 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 42 | [Barbados](paises/BRB.md) | 73,0 | Moderado | 61% |  | Dívida pública/PIB acima do limiar e crescente |
| 43 | [United States](paises/USA.md) | 72,8 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 44 | [Peru](paises/PER.md) | 72,6 | Moderado | 81% |  |  |
| 45 | [San Marino](paises/SMR.md) | 72,4 | Moderado | 58% |  |  |
| 46 | [Luxembourg](paises/LUX.md) | 72,1 | Moderado | 78% |  |  |
| 47 | [Belgium](paises/BEL.md) | 71,7 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 48 | [Slovak Republic](paises/SVK.md) | 71,3 | Moderado | 79% |  |  |
| 49 | [Albania](paises/ALB.md) | 71,1 | Moderado | 81% |  |  |
| 50 | [Qatar](paises/QAT.md) | 70,9 | Moderado | 70% |  |  |
| 51 | [Macao SAR, China](paises/MAC.md) | 70,8 | Moderado | 58% |  |  |
| 52 | [Paraguay](paises/PRY.md) | 70,8 | Moderado | 80% |  |  |
| 53 | [Tonga](paises/TON.md) | 70,7 | Moderado | 73% |  |  |
| 54 | [Costa Rica](paises/CRI.md) | 70,5 | Moderado | 78% |  |  |
| 55 | [Panama](paises/PAN.md) | 70,3 | Moderado | 77% |  |  |
| 56 | [Saudi Arabia](paises/SAU.md) | 70,0 | Moderado | 74% |  |  |
| 57 | [United Arab Emirates](paises/ARE.md) | 69,5 | Moderado | 70% |  |  |
| 58 | [Mauritius](paises/MUS.md) | 69,5 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 59 | [Malaysia](paises/MYS.md) | 69,5 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 60 | [Singapore](paises/SGP.md) | 69,1 | Intermédio | 68% | Dívida pública/PIB acima do limiar e crescente |  |
| 61 | [Oman](paises/OMN.md) | 68,4 | Moderado | 71% |  |  |
| 62 | [Botswana](paises/BWA.md) | 67,9 | Moderado | 80% |  |  |
| 63 | [Brunei Darussalam](paises/BRN.md) | 67,7 | Moderado | 66% |  |  |
| 64 | [Brazil](paises/BRA.md) | 67,2 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 65 | [Mongolia](paises/MNG.md) | 67,1 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 66 | [Micronesia, Fed. Sts.](paises/FSM.md) | 66,7 | Moderado | 53% |  |  |
| 67 | [Viet Nam](paises/VNM.md) | 66,6 | Moderado | 80% |  | Reservas < 2 meses de importações |
| 68 | [Puerto Rico (US)](paises/PRI.md) | 66,4 | Moderado | 54% |  |  |
| 69 | [Fiji](paises/FJI.md) | 66,3 | Intermédio | 78% | Dívida pública/PIB acima do limiar e crescente |  |
| 70 | [Ecuador](paises/ECU.md) | 66,2 | Moderado | 80% |  |  |
| 71 | [Tuvalu](paises/TUV.md) | 66,2 | Moderado | 50% |  |  |
| 72 | [Bhutan](paises/BTN.md) | 66,1 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 73 | [Dominican Republic](paises/DOM.md) | 66,0 | Moderado | 82% |  |  |
| 74 | [Trinidad and Tobago](paises/TTO.md) | 65,8 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 75 | [Montenegro](paises/MNE.md) | 65,4 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 76 | [Philippines](paises/PHL.md) | 65,4 | Moderado | 83% |  | Conflito armado ativo |
| 77 | [Belize](paises/BLZ.md) | 65,2 | Moderado | 71% |  | Dívida pública/PIB acima do limiar e crescente |
| 78 | [Mexico](paises/MEX.md) | 65,2 | Moderado | 84% |  |  |
| 79 | [Marshall Islands](paises/MHL.md) | 65,2 | Moderado | 56% |  |  |
| 80 | [South Africa](paises/ZAF.md) | 65,2 | Intermédio | 83% | Dívida pública/PIB acima do limiar e crescente |  |
| 81 | [Greece](paises/GRC.md) | 65,0 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 82 | [Nepal](paises/NPL.md) | 64,6 | Moderado | 79% |  |  |
| 83 | [Kuwait](paises/KWT.md) | 64,4 | Moderado | 74% |  |  |
| 84 | [Hong Kong SAR, China](paises/HKG.md) | 64,2 | Moderado | 71% |  |  |
| 85 | [St. Kitts and Nevis](paises/KNA.md) | 64,2 | Moderado | 55% |  |  |
| 86 | [Bahamas, The](paises/BHS.md) | 63,7 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente |
| 87 | [Vanuatu](paises/VUT.md) | 63,7 | Moderado | 70% |  |  |
| 88 | [Bosnia and Herzegovina](paises/BIH.md) | 63,6 | Moderado | 80% |  |  |
| 89 | [Argentina](paises/ARG.md) | 63,2 | Intermédio | 81% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 90 | [Guyana](paises/GUY.md) | 63,2 | Intermédio | 74% | Reservas < 2 meses de importações |  |
| 91 | [India](paises/IND.md) | 63,2 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 92 | [Romania](paises/ROU.md) | 63,1 | Moderado | 79% |  |  |
| 93 | [Georgia](paises/GEO.md) | 62,6 | Moderado | 82% |  |  |
| 94 | [China](paises/CHN.md) | 62,5 | Intermédio | 81% | Dívida pública/PIB acima do limiar e crescente | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 95 | [Hungary](paises/HUN.md) | 62,2 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 96 | [Jamaica](paises/JAM.md) | 62,1 | Intermédio | 77% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 97 | [Maldives](paises/MDV.md) | 62,1 | Intermédio | 75% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 98 | [Kazakhstan](paises/KAZ.md) | 61,7 | Intermédio | 82% | Serviço da dívida/exportações > 40% |  |
| 99 | [Thailand](paises/THA.md) | 61,4 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 100 | [Suriname](paises/SUR.md) | 61,3 | Intermédio | 75% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 101 | [Morocco](paises/MAR.md) | 61,2 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 102 | [Guatemala](paises/GTM.md) | 61,1 | Moderado | 81% |  |  |
| 103 | [Moldova](paises/MDA.md) | 61,1 | Moderado | 82% |  |  |
| 104 | [Grenada](paises/GRD.md) | 61,0 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 105 | [Tajikistan](paises/TJK.md) | 61,0 | Moderado | 79% |  |  |
| 106 | [St. Vincent and the Grenadines](paises/VCT.md) | 60,6 | Intermédio | 69% | Dívida pública/PIB acima do limiar e crescente |  |
| 107 | [North Macedonia](paises/MKD.md) | 60,4 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 108 | [Solomon Islands](paises/SLB.md) | 60,2 | Moderado | 74% |  |  |
| 109 | [Nicaragua](paises/NIC.md) | 59,9 | Moderado | 79% |  |  |
| 110 | [Serbia](paises/SRB.md) | 59,9 | Moderado | 78% |  |  |
| 111 | [Timor-Leste](paises/TLS.md) | 59,9 | Moderado | 75% |  | Risco bancário: crédito > 10 p.p. do PIB acima da tendência; Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 112 | [Cambodia](paises/KHM.md) | 59,8 | Moderado | 79% |  | Conflito armado ativo |
| 113 | [Bahrain](paises/BHR.md) | 59,6 | Crítico | 67% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 114 | [Lesotho](paises/LSO.md) | 59,3 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 115 | [Ghana](paises/GHA.md) | 59,2 | Moderado | 80% |  |  |
| 116 | [Namibia](paises/NAM.md) | 59,1 | Intermédio | 76% | Dívida pública/PIB acima do limiar e crescente |  |
| 117 | [Colombia](paises/COL.md) | 58,6 | Intermédio | 83% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 118 | [Azerbaijan](paises/AZE.md) | 58,2 | Moderado | 81% |  |  |
| 119 | [Honduras](paises/HND.md) | 58,0 | Moderado | 81% |  |  |
| 120 | [St. Lucia](paises/LCA.md) | 57,9 | Moderado | 67% |  | Dívida pública/PIB acima do limiar e crescente |
| 121 | [Armenia](paises/ARM.md) | 57,4 | Moderado | 81% |  |  |
| 122 | [Turkiye](paises/TUR.md) | 56,9 | Intermédio | 81% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 123 | [Kyrgyz Republic](paises/KGZ.md) | 56,7 | Moderado | 81% |  |  |
| 124 | [Uzbekistan](paises/UZB.md) | 56,7 | Moderado | 81% |  |  |
| 125 | [Sri Lanka](paises/LKA.md) | 56,4 | Moderado | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 126 | [Tunisia](paises/TUN.md) | 56,2 | Intermédio | 80% | Dívida pública/PIB acima do limiar e crescente |  |
| 127 | [Russian Federation](paises/RUS.md) | 56,0 | Crítico | 78% | Conflito armado ativo; Default / debt distress |  |
| 128 | [Kiribati](paises/KIR.md) | 55,3 | Moderado | 58% |  |  |
| 129 | [Algeria](paises/DZA.md) | 55,1 | Moderado | 80% |  |  |
| 130 | [El Salvador](paises/SLV.md) | 54,2 | Frágil | 82% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 131 | [Belarus](paises/BLR.md) | 53,5 | Frágil | 77% | Default / debt distress |  |
| 132 | [Jordan](paises/JOR.md) | 53,0 | Frágil | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 133 | [Dominica](paises/DMA.md) | 52,3 | Frágil | 63% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 134 | [Libya](paises/LBY.md) | 52,1 | Intermédio | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 135 | [Cote d'Ivoire](paises/CIV.md) | 51,9 | Intermédio | 78% |  |  |
| 136 | [Senegal](paises/SEN.md) | 51,7 | Frágil | 78% | Dívida pública/PIB acima do limiar e crescente |  |
| 137 | [Papua New Guinea](paises/PNG.md) | 50,9 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 138 | [Lao PDR](paises/LAO.md) | 50,5 | Frágil | 73% | Dívida pública/PIB acima do limiar e crescente |  |
| 139 | [Bolivia](paises/BOL.md) | 50,4 | Crítico | 81% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 140 | [Eswatini](paises/SWZ.md) | 50,4 | Frágil | 80% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 141 | [Comoros](paises/COM.md) | 50,1 | Intermédio | 76% |  |  |
| 142 | [Sao Tome and Principe](paises/STP.md) | 50,1 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 143 | [Burkina Faso](paises/BFA.md) | 50,0 | Frágil | 75% | Conflito armado ativo |  |
| 144 | [Bangladesh](paises/BGD.md) | 49,3 | Intermédio | 79% |  |  |
| 145 | [Gambia, The](paises/GMB.md) | 49,2 | Intermédio | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 146 | [Mali](paises/MLI.md) | 49,1 | Frágil | 76% | Conflito armado ativo |  |
| 147 | [Djibouti](paises/DJI.md) | 48,9 | Frágil | 72% | Reservas < 2 meses de importações |  |
| 148 | [Tanzania](paises/TZA.md) | 47,2 | Intermédio | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 149 | [Kenya](paises/KEN.md) | 47,1 | Frágil | 80% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 150 | [Rwanda](paises/RWA.md) | 46,8 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 151 | [Niger](paises/NER.md) | 46,6 | Intermédio | 75% |  | Conflito armado ativo |
| 152 | [Chad](paises/TCD.md) | 46,6 | Intermédio | 74% |  |  |
| 153 | [Zambia](paises/ZMB.md) | 46,6 | Intermédio | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 154 | [Iran, Islamic Rep.](paises/IRN.md) | 46,1 | Crítico | 70% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 155 | [Venezuela, RB](paises/VEN.md) | 45,7 | Crítico | 58% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 156 | [Iraq](paises/IRQ.md) | 45,5 | Intermédio | 79% |  | Conflito armado ativo |
| 157 | [Liberia](paises/LBR.md) | 44,2 | Intermédio | 71% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 158 | [Egypt, Arab Rep.](paises/EGY.md) | 44,0 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 159 | [Myanmar](paises/MMR.md) | 43,9 | Frágil | 65% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 160 | [Nigeria](paises/NGA.md) | 43,9 | Frágil | 79% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 161 | [Mauritania](paises/MRT.md) | 43,8 | Intermédio | 69% |  |  |
| 162 | [Uganda](paises/UGA.md) | 43,0 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Gabon](paises/GAB.md) | 42,8 | Intermédio | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 164 | [Haiti](paises/HTI.md) | 42,6 | Crítico | 74% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 165 | [Benin](paises/BEN.md) | 42,5 | Intermédio | 77% |  | Conflito armado ativo |
| 166 | [Congo, Dem. Rep.](paises/COD.md) | 42,4 | Crítico | 81% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 167 | [Pakistan](paises/PAK.md) | 42,1 | Frágil | 81% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 168 | [Equatorial Guinea](paises/GNQ.md) | 41,7 | Intermédio | 70% |  |  |
| 169 | [Lebanon](paises/LBN.md) | 41,6 | Frágil | 77% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 170 | [Cameroon](paises/CMR.md) | 41,5 | Intermédio | 79% |  | Conflito armado ativo |
| 171 | [Madagascar](paises/MDG.md) | 40,9 | Intermédio | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 172 | [Central African Republic](paises/CAF.md) | 40,8 | Intermédio | 71% |  | Conflito armado ativo |
| 173 | [Ethiopia](paises/ETH.md) | 40,4 | Crítico | 76% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 174 | [Ukraine](paises/UKR.md) | 40,4 | Crítico | 78% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 175 | [Togo](paises/TGO.md) | 40,0 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 176 | [Burundi](paises/BDI.md) | 39,0 | Crítico | 76% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 177 | [Sierra Leone](paises/SLE.md) | 38,7 | Crítico | 75% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 178 | [Guinea](paises/GIN.md) | 38,6 | Frágil | 70% | Reservas < 2 meses de importações |  |
| 179 | [Malawi](paises/MWI.md) | 37,4 | Crítico | 72% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 180 | [Zimbabwe](paises/ZWE.md) | 36,0 | Crítico | 75% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 181 | [Congo, Rep.](paises/COG.md) | 34,7 | Frágil | 73% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 182 | [Angola](paises/AGO.md) | 33,8 | Frágil | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 183 | [Guinea-Bissau](paises/GNB.md) | 31,6 | Frágil | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 184 | [South Sudan](paises/SSD.md) | 30,9 | Crítico | 61% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 185 | [Afghanistan](paises/AFG.md) | 30,6 | Frágil | 63% |  | Conflito armado ativo |
| 186 | [Mozambique](paises/MOZ.md) | 30,4 | Crítico | 78% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 187 | [Sudan](paises/SDN.md) | 24,6 | Crítico | 62% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 188 | [Yemen, Rep.](paises/YEM.md) | 24,2 | Crítico | 57% |  | Conflito armado ativo |

## Sem dados suficientes (29)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Monaco, Naoero, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
