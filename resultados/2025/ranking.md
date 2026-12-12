# Ranking automático — ano de referência 2025 (método v7.1)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 33 · Moderado 74 · Intermédio 38 · Frágil 24 · Crítico 18 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,5 | Forte | 82% |  |  |
| 2 | [Ireland](paises/IRL.md) | 86,2 | Forte | 83% |  |  |
| 3 | [Lithuania](paises/LTU.md) | 86,2 | Forte | 84% |  |  |
| 4 | [Czechia](paises/CZE.md) | 86,0 | Forte | 82% |  |  |
| 5 | [Andorra](paises/AND.md) | 85,0 | Forte | 57% |  |  |
| 6 | [Sweden](paises/SWE.md) | 84,5 | Forte | 83% |  |  |
| 7 | [Australia](paises/AUS.md) | 83,6 | Forte | 83% |  |  |
| 8 | [Seychelles](paises/SYC.md) | 83,6 | Forte | 72% |  |  |
| 9 | [Switzerland](paises/CHE.md) | 82,9 | Forte | 82% |  |  |
| 10 | [Norway](paises/NOR.md) | 81,8 | Forte | 84% |  |  |
| 11 | [Canada](paises/CAN.md) | 80,9 | Forte | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 12 | [Estonia](paises/EST.md) | 80,8 | Forte | 83% |  |  |
| 13 | [Germany](paises/DEU.md) | 80,2 | Forte | 83% |  |  |
| 14 | [Iceland](paises/ISL.md) | 80,2 | Forte | 80% |  |  |
| 15 | [Israel](paises/ISR.md) | 80,0 | Moderado / Intermédio | 81% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 16 | [Aruba](paises/ABW.md) | 79,5 | Forte | 55% |  | Dívida pública/PIB acima do limiar e crescente |
| 17 | [Netherlands](paises/NLD.md) | 79,5 | Forte | 83% |  |  |
| 18 | [Slovenia](paises/SVN.md) | 78,9 | Forte | 83% |  |  |
| 19 | [Croatia](paises/HRV.md) | 78,8 | Forte | 83% |  |  |
| 20 | [Finland](paises/FIN.md) | 78,6 | Forte | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 21 | [Spain](paises/ESP.md) | 78,4 | Forte | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 22 | [Portugal](paises/PRT.md) | 78,4 | Forte | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 23 | [Poland](paises/POL.md) | 77,9 | Forte | 82% |  |  |
| 24 | [Korea, Rep.](paises/KOR.md) | 77,7 | Forte | 82% |  |  |
| 25 | [Malta](paises/MLT.md) | 77,3 | Forte | 82% |  |  |
| 26 | [France](paises/FRA.md) | 76,8 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 27 | [Cyprus](paises/CYP.md) | 76,5 | Forte | 83% |  |  |
| 28 | [Cabo Verde](paises/CPV.md) | 76,3 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 29 | [Austria](paises/AUT.md) | 76,1 | Forte | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 30 | [Italy](paises/ITA.md) | 75,9 | Forte | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 31 | [Uruguay](paises/URY.md) | 75,9 | Forte | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [Chile](paises/CHL.md) | 75,7 | Forte | 82% |  |  |
| 33 | [New Zealand](paises/NZL.md) | 75,2 | Forte | 80% |  |  |
| 34 | [Latvia](paises/LVA.md) | 75,1 | Forte | 83% |  |  |
| 35 | [Japan](paises/JPN.md) | 74,9 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 36 | [Samoa](paises/WSM.md) | 74,1 | Moderado | 73% |  |  |
| 37 | [Indonesia](paises/IDN.md) | 73,8 | Moderado | 85% |  | Conflito armado ativo |
| 38 | [Barbados](paises/BRB.md) | 73,5 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 39 | [Bulgaria](paises/BGR.md) | 73,0 | Moderado | 84% |  |  |
| 40 | [United States](paises/USA.md) | 73,0 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 41 | [Antigua and Barbuda](paises/ATG.md) | 72,9 | Moderado | 64% |  | Dívida pública/PIB acima do limiar e crescente |
| 42 | [United Kingdom](paises/GBR.md) | 72,8 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 43 | [Paraguay](paises/PRY.md) | 72,4 | Moderado | 84% |  |  |
| 44 | [Belgium](paises/BEL.md) | 72,3 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente |
| 45 | [Peru](paises/PER.md) | 72,2 | Moderado | 85% |  |  |
| 46 | [San Marino](paises/SMR.md) | 72,2 | Moderado | 64% |  |  |
| 47 | [Luxembourg](paises/LUX.md) | 71,9 | Moderado | 82% |  |  |
| 48 | [Macao SAR, China](paises/MAC.md) | 71,1 | Moderado | 63% |  |  |
| 49 | [Albania](paises/ALB.md) | 70,8 | Moderado | 85% |  |  |
| 50 | [Qatar](paises/QAT.md) | 70,7 | Moderado | 74% |  |  |
| 51 | [Mongolia](paises/MNG.md) | 70,3 | Moderado | 84% |  |  |
| 52 | [Costa Rica](paises/CRI.md) | 70,2 | Moderado | 82% |  |  |
| 53 | [Tonga](paises/TON.md) | 70,1 | Moderado | 76% |  |  |
| 54 | [Panama](paises/PAN.md) | 70,0 | Moderado | 81% |  |  |
| 55 | [United Arab Emirates](paises/ARE.md) | 69,7 | Moderado | 74% |  |  |
| 56 | [Saudi Arabia](paises/SAU.md) | 69,6 | Moderado | 78% |  |  |
| 57 | [Slovak Republic](paises/SVK.md) | 69,4 | Moderado | 83% |  |  |
| 58 | [Mauritius](paises/MUS.md) | 69,2 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 59 | [Malaysia](paises/MYS.md) | 69,2 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 60 | [Oman](paises/OMN.md) | 68,9 | Moderado | 75% |  |  |
| 61 | [Singapore](paises/SGP.md) | 68,7 | Intermédio | 72% | Dívida pública/PIB acima do limiar e crescente |  |
| 62 | [Tuvalu](paises/TUV.md) | 68,2 | Moderado | 52% |  |  |
| 63 | [Botswana](paises/BWA.md) | 67,6 | Moderado | 84% |  |  |
| 64 | [Micronesia, Fed. Sts.](paises/FSM.md) | 67,4 | Moderado | 57% |  |  |
| 65 | [Brunei Darussalam](paises/BRN.md) | 67,3 | Moderado | 70% |  |  |
| 66 | [Brazil](paises/BRA.md) | 66,8 | Moderado | 87% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 67 | [Puerto Rico (US)](paises/PRI.md) | 66,7 | Moderado | 54% |  |  |
| 68 | [Marshall Islands](paises/MHL.md) | 66,6 | Moderado | 61% |  |  |
| 69 | [Viet Nam](paises/VNM.md) | 66,2 | Moderado | 84% |  | Reservas < 2 meses de importações |
| 70 | [Fiji](paises/FJI.md) | 65,9 | Intermédio | 82% | Dívida pública/PIB acima do limiar e crescente |  |
| 71 | [Bhutan](paises/BTN.md) | 65,8 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 72 | [Ecuador](paises/ECU.md) | 65,8 | Moderado | 84% |  |  |
| 73 | [South Africa](paises/ZAF.md) | 65,8 | Intermédio | 87% | Dívida pública/PIB acima do limiar e crescente |  |
| 74 | [Dominican Republic](paises/DOM.md) | 65,7 | Moderado | 86% |  |  |
| 75 | [Trinidad and Tobago](paises/TTO.md) | 65,7 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 76 | [Belize](paises/BLZ.md) | 65,4 | Moderado | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 77 | [Vanuatu](paises/VUT.md) | 65,4 | Moderado | 74% |  |  |
| 78 | [Montenegro](paises/MNE.md) | 65,1 | Moderado | 86% |  | Dívida pública/PIB acima do limiar e crescente |
| 79 | [St. Kitts and Nevis](paises/KNA.md) | 65,0 | Moderado | 60% |  |  |
| 80 | [Philippines](paises/PHL.md) | 64,9 | Moderado | 86% |  | Conflito armado ativo |
| 81 | [Mexico](paises/MEX.md) | 64,7 | Moderado | 88% |  |  |
| 82 | [Greece](paises/GRC.md) | 64,6 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 83 | [Nepal](paises/NPL.md) | 64,5 | Moderado | 83% |  |  |
| 84 | [Hong Kong SAR, China](paises/HKG.md) | 64,2 | Moderado | 76% |  |  |
| 85 | [Guyana](paises/GUY.md) | 63,8 | Intermédio | 78% | Reservas < 2 meses de importações |  |
| 86 | [Bosnia and Herzegovina](paises/BIH.md) | 63,7 | Moderado | 84% |  |  |
| 87 | [Bahamas, The](paises/BHS.md) | 63,4 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 88 | [India](paises/IND.md) | 63,1 | Moderado | 86% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 89 | [Argentina](paises/ARG.md) | 62,8 | Intermédio | 85% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 90 | [Georgia](paises/GEO.md) | 62,8 | Moderado | 86% |  |  |
| 91 | [Kuwait](paises/KWT.md) | 62,8 | Moderado | 79% |  |  |
| 92 | [North Macedonia](paises/MKD.md) | 62,8 | Moderado | 86% |  |  |
| 93 | [Serbia](paises/SRB.md) | 62,5 | Moderado | 82% |  |  |
| 94 | [Hungary](paises/HUN.md) | 62,4 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 95 | [Thailand](paises/THA.md) | 62,2 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 96 | [China](paises/CHN.md) | 62,1 | Intermédio | 85% | Dívida pública/PIB acima do limiar e crescente |  |
| 97 | [Suriname](paises/SUR.md) | 61,9 | Crítico | 79% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 98 | [Jamaica](paises/JAM.md) | 61,7 | Intermédio | 81% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 99 | [Maldives](paises/MDV.md) | 61,7 | Intermédio | 79% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 100 | [Bahrain](paises/BHR.md) | 61,3 | Crítico | 72% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 101 | [Romania](paises/ROU.md) | 61,3 | Moderado | 83% |  |  |
| 102 | [Solomon Islands](paises/SLB.md) | 61,3 | Moderado | 78% |  |  |
| 103 | [Moldova](paises/MDA.md) | 61,1 | Moderado | 86% |  |  |
| 104 | [Kazakhstan](paises/KAZ.md) | 60,9 | Intermédio | 86% | Serviço da dívida/exportações > 40% |  |
| 105 | [Guatemala](paises/GTM.md) | 60,8 | Moderado | 85% |  |  |
| 106 | [Lesotho](paises/LSO.md) | 60,8 | Moderado | 81% |  |  |
| 107 | [Morocco](paises/MAR.md) | 60,8 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente |
| 108 | [Nicaragua](paises/NIC.md) | 60,8 | Moderado | 82% |  |  |
| 109 | [St. Vincent and the Grenadines](paises/VCT.md) | 60,6 | Intermédio | 72% | Dívida pública/PIB acima do limiar e crescente |  |
| 110 | [Tajikistan](paises/TJK.md) | 60,5 | Moderado | 83% |  |  |
| 111 | [Timor-Leste](paises/TLS.md) | 59,6 | Moderado | 79% |  |  |
| 112 | [Cambodia](paises/KHM.md) | 59,5 | Moderado | 82% |  | Conflito armado ativo |
| 113 | [Grenada](paises/GRD.md) | 59,4 | Moderado | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 114 | [Russian Federation](paises/RUS.md) | 59,2 | Crítico | 82% | Conflito armado ativo; Default / debt distress |  |
| 115 | [Ghana](paises/GHA.md) | 58,9 | Intermédio | 84% | Default / debt distress |  |
| 116 | [Namibia](paises/NAM.md) | 58,6 | Intermédio | 80% | Dívida pública/PIB acima do limiar e crescente |  |
| 117 | [Colombia](paises/COL.md) | 58,2 | Intermédio | 87% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 118 | [Azerbaijan](paises/AZE.md) | 57,7 | Moderado | 85% |  |  |
| 119 | [Honduras](paises/HND.md) | 57,7 | Moderado | 85% |  |  |
| 120 | [Armenia](paises/ARM.md) | 57,0 | Moderado | 85% |  |  |
| 121 | [Sri Lanka](paises/LKA.md) | 56,5 | Intermédio | 80% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 122 | [Turkiye](paises/TUR.md) | 56,5 | Intermédio | 85% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 123 | [Kyrgyz Republic](paises/KGZ.md) | 56,2 | Moderado | 85% |  |  |
| 124 | [St. Lucia](paises/LCA.md) | 56,2 | Moderado | 71% |  | Dívida pública/PIB acima do limiar e crescente |
| 125 | [Kiribati](paises/KIR.md) | 56,1 | Moderado | 58% |  |  |
| 126 | [Uzbekistan](paises/UZB.md) | 56,1 | Moderado | 85% |  |  |
| 127 | [Tunisia](paises/TUN.md) | 55,7 | Intermédio | 84% | Dívida pública/PIB acima do limiar e crescente |  |
| 128 | [Dominica](paises/DMA.md) | 55,3 | Intermédio | 68% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 129 | [Belarus](paises/BLR.md) | 54,9 | Frágil | 81% | Default / debt distress |  |
| 130 | [Algeria](paises/DZA.md) | 54,7 | Intermédio | 84% |  |  |
| 131 | [El Salvador](paises/SLV.md) | 53,8 | Frágil | 86% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 132 | [Jordan](paises/JOR.md) | 52,3 | Frágil | 83% | Dívida pública/PIB acima do limiar e crescente |  |
| 133 | [Lao PDR](paises/LAO.md) | 52,0 | Frágil | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 134 | [Libya](paises/LBY.md) | 51,7 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 135 | [Senegal](paises/SEN.md) | 51,0 | Frágil | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 136 | [Comoros](paises/COM.md) | 50,9 | Intermédio | 80% |  |  |
| 137 | [Eswatini](paises/SWZ.md) | 50,7 | Frágil | 83% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 138 | [Papua New Guinea](paises/PNG.md) | 50,4 | Intermédio | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 139 | [Bolivia](paises/BOL.md) | 49,8 | Crítico | 85% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 140 | [Sao Tome and Principe](paises/STP.md) | 49,7 | Intermédio | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 141 | [Djibouti](paises/DJI.md) | 49,5 | Frágil | 76% | Reservas < 2 meses de importações |  |
| 142 | [Cote d'Ivoire](paises/CIV.md) | 49,0 | Frágil | 78% | Dívida pública/PIB acima do limiar e crescente |  |
| 143 | [Bangladesh](paises/BGD.md) | 48,9 | Intermédio | 82% |  |  |
| 144 | [Gambia, The](paises/GMB.md) | 48,8 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 145 | [Tanzania](paises/TZA.md) | 47,7 | Intermédio | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 146 | [Mali](paises/MLI.md) | 47,2 | Frágil | 75% | Conflito armado ativo |  |
| 147 | [Kenya](paises/KEN.md) | 46,7 | Frágil | 84% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 148 | [Rwanda](paises/RWA.md) | 46,2 | Intermédio | 84% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 149 | [Zambia](paises/ZMB.md) | 46,2 | Frágil | 83% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 150 | [Chad](paises/TCD.md) | 46,0 | Intermédio | 75% |  |  |
| 151 | [Burkina Faso](paises/BFA.md) | 45,6 | Frágil | 74% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 152 | [Iran, Islamic Rep.](paises/IRN.md) | 45,5 | Crítico | 74% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 153 | [Venezuela, RB](paises/VEN.md) | 45,4 | Crítico | 62% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 154 | [Mauritania](paises/MRT.md) | 45,3 | Intermédio | 73% |  |  |
| 155 | [Iraq](paises/IRQ.md) | 45,0 | Intermédio | 83% |  | Conflito armado ativo |
| 156 | [Lebanon](paises/LBN.md) | 44,0 | Frágil | 81% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 157 | [Ethiopia](paises/ETH.md) | 43,8 | Crítico | 79% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 158 | [Gabon](paises/GAB.md) | 43,6 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 159 | [Liberia](paises/LBR.md) | 43,6 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 160 | [Niger](paises/NER.md) | 43,5 | Intermédio | 74% |  | Conflito armado ativo |
| 161 | [Nigeria](paises/NGA.md) | 43,5 | Frágil | 83% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 162 | [Egypt, Arab Rep.](paises/EGY.md) | 43,4 | Intermédio | 84% |  | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Myanmar](paises/MMR.md) | 43,4 | Frágil | 69% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 164 | [Ukraine](paises/UKR.md) | 43,1 | Crítico | 81% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 165 | [Equatorial Guinea](paises/GNQ.md) | 42,5 | Intermédio | 73% |  |  |
| 166 | [Uganda](paises/UGA.md) | 42,5 | Intermédio | 84% |  | Dívida pública/PIB acima do limiar e crescente |
| 167 | [Cameroon](paises/CMR.md) | 42,4 | Intermédio | 83% |  | Conflito armado ativo |
| 168 | [Haiti](paises/HTI.md) | 42,1 | Crítico | 78% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 169 | [Congo, Dem. Rep.](paises/COD.md) | 41,9 | Crítico | 85% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 170 | [Pakistan](paises/PAK.md) | 41,6 | Frágil | 85% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 171 | [Madagascar](paises/MDG.md) | 41,3 | Intermédio | 83% |  |  |
| 172 | [Sierra Leone](paises/SLE.md) | 40,9 | Crítico | 79% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 173 | [Benin](paises/BEN.md) | 40,4 | Frágil | 76% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 174 | [Central African Republic](paises/CAF.md) | 39,6 | Frágil | 74% |  | Conflito armado ativo |
| 175 | [Malawi](paises/MWI.md) | 39,6 | Crítico | 76% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 176 | [Burundi](paises/BDI.md) | 38,4 | Crítico | 80% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp |  |
| 177 | [Togo](paises/TGO.md) | 38,4 | Frágil | 73% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 178 | [Congo, Rep.](paises/COG.md) | 38,0 | Frágil | 75% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 179 | [Guinea](paises/GIN.md) | 38,0 | Frágil | 74% | Reservas < 2 meses de importações |  |
| 180 | [Zimbabwe](paises/ZWE.md) | 37,7 | Crítico | 78% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 181 | [Angola](paises/AGO.md) | 33,6 | Frágil | 84% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 182 | [Afghanistan](paises/AFG.md) | 30,9 | Frágil | 67% |  | Conflito armado ativo |
| 183 | [Guinea-Bissau](paises/GNB.md) | 30,3 | Frágil | 71% |  | Dívida pública/PIB acima do limiar e crescente |
| 184 | [South Sudan](paises/SSD.md) | 30,3 | Crítico | 65% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 185 | [Mozambique](paises/MOZ.md) | 29,8 | Crítico | 82% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 186 | [Sudan](paises/SDN.md) | 27,4 | Crítico | 66% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 187 | [Yemen, Rep.](paises/YEM.md) | 23,4 | Crítico | 60% |  | Conflito armado ativo |

## Sem dados suficientes (30)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Liechtenstein, Monaco, Naoero, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
