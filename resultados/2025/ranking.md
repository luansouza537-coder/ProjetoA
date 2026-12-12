# Ranking automático — ano de referência 2025 (método v7.0)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 36 · Moderado 73 · Intermédio 41 · Frágil 26 · Crítico 18 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,3 | Forte | 81% |  |  |
| 2 | [Ireland](paises/IRL.md) | 87,8 | Forte | 82% |  |  |
| 3 | [Czechia](paises/CZE.md) | 87,3 | Forte | 81% |  |  |
| 4 | [Andorra](paises/AND.md) | 86,1 | Forte | 58% |  |  |
| 5 | [Lithuania](paises/LTU.md) | 86,1 | Forte | 83% |  |  |
| 6 | [Switzerland](paises/CHE.md) | 84,4 | Forte | 81% |  |  |
| 7 | [Sweden](paises/SWE.md) | 84,3 | Forte | 81% |  |  |
| 8 | [Norway](paises/NOR.md) | 83,8 | Forte | 83% |  |  |
| 9 | [Australia](paises/AUS.md) | 83,3 | Forte | 81% |  |  |
| 10 | [Seychelles](paises/SYC.md) | 83,1 | Forte | 72% |  |  |
| 11 | [Estonia](paises/EST.md) | 82,3 | Forte | 82% |  |  |
| 12 | [Netherlands](paises/NLD.md) | 81,9 | Forte | 82% |  |  |
| 13 | [Germany](paises/DEU.md) | 81,5 | Forte | 82% |  |  |
| 14 | [Iceland](paises/ISL.md) | 81,3 | Forte | 79% |  |  |
| 15 | [Israel](paises/ISR.md) | 81,2 | Moderado / Intermédio | 80% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 16 | [Slovenia](paises/SVN.md) | 80,9 | Forte | 82% |  |  |
| 17 | [Canada](paises/CAN.md) | 80,4 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Portugal](paises/PRT.md) | 80,0 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 19 | [Aruba](paises/ABW.md) | 79,8 | Forte | 57% |  | Dívida pública/PIB acima do limiar e crescente |
| 20 | [Spain](paises/ESP.md) | 79,8 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 21 | [Malta](paises/MLT.md) | 79,8 | Forte | 81% |  |  |
| 22 | [Korea, Rep.](paises/KOR.md) | 79,6 | Forte | 81% |  |  |
| 23 | [Austria](paises/AUT.md) | 79,4 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 24 | [Cyprus](paises/CYP.md) | 78,7 | Forte | 82% |  |  |
| 25 | [Italy](paises/ITA.md) | 78,5 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 26 | [Cabo Verde](paises/CPV.md) | 78,4 | Forte | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 27 | [Finland](paises/FIN.md) | 78,3 | Forte | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 28 | [Croatia](paises/HRV.md) | 78,0 | Forte | 82% |  |  |
| 29 | [Poland](paises/POL.md) | 78,0 | Forte | 81% |  |  |
| 30 | [Latvia](paises/LVA.md) | 77,4 | Forte | 82% |  |  |
| 31 | [Uruguay](paises/URY.md) | 77,3 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [Chile](paises/CHL.md) | 77,2 | Forte | 81% |  |  |
| 33 | [Japan](paises/JPN.md) | 76,7 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 34 | [France](paises/FRA.md) | 76,4 | Forte | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 35 | [New Zealand](paises/NZL.md) | 75,9 | Forte | 78% |  |  |
| 36 | [Palau](paises/PLW.md) | 75,8 | Forte | 58% |  |  |
| 37 | [Luxembourg](paises/LUX.md) | 75,1 | Forte | 81% |  |  |
| 38 | [Barbados](paises/BRB.md) | 74,9 | Moderado | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 39 | [Belgium](paises/BEL.md) | 74,6 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 40 | [Antigua and Barbuda](paises/ATG.md) | 74,5 | Moderado | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 41 | [San Marino](paises/SMR.md) | 73,9 | Moderado | 65% |  |  |
| 42 | [Samoa](paises/WSM.md) | 73,8 | Moderado | 74% |  |  |
| 43 | [United Kingdom](paises/GBR.md) | 73,4 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 44 | [Indonesia](paises/IDN.md) | 73,1 | Moderado | 84% |  | Conflito armado ativo |
| 45 | [Peru](paises/PER.md) | 73,0 | Moderado | 84% |  |  |
| 46 | [Mongolia](paises/MNG.md) | 72,7 | Moderado | 83% |  |  |
| 47 | [Bulgaria](paises/BGR.md) | 72,4 | Moderado | 82% |  |  |
| 48 | [Panama](paises/PAN.md) | 72,4 | Moderado | 80% |  |  |
| 49 | [Slovak Republic](paises/SVK.md) | 72,0 | Moderado | 82% |  |  |
| 50 | [United States](paises/USA.md) | 72,0 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 51 | [Costa Rica](paises/CRI.md) | 71,9 | Moderado | 80% |  |  |
| 52 | [Paraguay](paises/PRY.md) | 71,9 | Moderado | 83% |  |  |
| 53 | [Qatar](paises/QAT.md) | 71,9 | Moderado | 72% |  |  |
| 54 | [Macao SAR, China](paises/MAC.md) | 71,8 | Moderado | 65% |  |  |
| 55 | [United Arab Emirates](paises/ARE.md) | 71,6 | Moderado | 72% |  |  |
| 56 | [Oman](paises/OMN.md) | 70,9 | Moderado | 74% |  |  |
| 57 | [Mauritius](paises/MUS.md) | 70,6 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 58 | [Malaysia](paises/MYS.md) | 70,6 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 59 | [Albania](paises/ALB.md) | 70,3 | Moderado | 84% |  |  |
| 60 | [Saudi Arabia](paises/SAU.md) | 70,2 | Moderado | 76% |  |  |
| 61 | [Micronesia, Fed. Sts.](paises/FSM.md) | 69,6 | Moderado | 56% |  |  |
| 62 | [Botswana](paises/BWA.md) | 69,5 | Moderado | 83% |  |  |
| 63 | [Tonga](paises/TON.md) | 69,1 | Moderado | 78% |  |  |
| 64 | [Tuvalu](paises/TUV.md) | 69,0 | Moderado | 53% |  |  |
| 65 | [Singapore](paises/SGP.md) | 68,8 | Intermédio | 72% | Dívida pública/PIB acima do limiar e crescente |  |
| 66 | [Ecuador](paises/ECU.md) | 67,9 | Moderado | 83% |  |  |
| 67 | [Brunei Darussalam](paises/BRN.md) | 67,8 | Moderado | 71% |  |  |
| 68 | [Fiji](paises/FJI.md) | 67,2 | Intermédio | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 69 | [Puerto Rico (US)](paises/PRI.md) | 67,2 | Moderado | 56% |  |  |
| 70 | [Trinidad and Tobago](paises/TTO.md) | 67,2 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 71 | [Dominican Republic](paises/DOM.md) | 67,1 | Moderado | 85% |  |  |
| 72 | [Viet Nam](paises/VNM.md) | 67,0 | Moderado | 82% |  | Reservas < 2 meses de importações |
| 73 | [Brazil](paises/BRA.md) | 66,7 | Moderado | 86% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 74 | [Bhutan](paises/BTN.md) | 66,6 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 75 | [Montenegro](paises/MNE.md) | 66,6 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente |
| 76 | [Greece](paises/GRC.md) | 66,4 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 77 | [Vanuatu](paises/VUT.md) | 66,4 | Moderado | 72% |  |  |
| 78 | [South Africa](paises/ZAF.md) | 66,3 | Intermédio | 86% | Dívida pública/PIB acima do limiar e crescente |  |
| 79 | [Marshall Islands](paises/MHL.md) | 65,8 | Moderado | 62% |  |  |
| 80 | [Bermuda](paises/BMU.md) | 65,5 | Moderado | 38% |  |  |
| 81 | [Belize](paises/BLZ.md) | 65,2 | Moderado | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 82 | [Bahamas, The](paises/BHS.md) | 65,1 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 83 | [St. Kitts and Nevis](paises/KNA.md) | 65,1 | Moderado | 61% |  |  |
| 84 | [Philippines](paises/PHL.md) | 65,0 | Moderado | 85% |  | Conflito armado ativo |
| 85 | [Hong Kong SAR, China](paises/HKG.md) | 64,8 | Moderado | 77% |  |  |
| 86 | [Mexico](paises/MEX.md) | 64,5 | Moderado | 86% |  |  |
| 87 | [Bosnia and Herzegovina](paises/BIH.md) | 64,1 | Moderado | 83% |  |  |
| 88 | [Maldives](paises/MDV.md) | 63,8 | Intermédio | 78% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 89 | [Georgia](paises/GEO.md) | 63,6 | Moderado | 85% |  |  |
| 90 | [Guyana](paises/GUY.md) | 63,6 | Intermédio | 77% | Reservas < 2 meses de importações |  |
| 91 | [Kuwait](paises/KWT.md) | 63,3 | Moderado | 77% |  |  |
| 92 | [Argentina](paises/ARG.md) | 63,2 | Intermédio | 83% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 93 | [Nepal](paises/NPL.md) | 63,0 | Moderado | 82% |  |  |
| 94 | [Solomon Islands](paises/SLB.md) | 63,0 | Moderado | 77% |  |  |
| 95 | [Hungary](paises/HUN.md) | 62,9 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 96 | [Romania](paises/ROU.md) | 62,9 | Moderado | 82% |  |  |
| 97 | [Jamaica](paises/JAM.md) | 62,8 | Intermédio | 79% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 98 | [North Macedonia](paises/MKD.md) | 62,5 | Moderado | 85% |  |  |
| 99 | [India](paises/IND.md) | 62,3 | Moderado | 85% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 100 | [Suriname](paises/SUR.md) | 62,3 | Crítico | 77% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 101 | [Guatemala](paises/GTM.md) | 61,9 | Moderado | 84% |  |  |
| 102 | [Lesotho](paises/LSO.md) | 61,7 | Moderado | 80% |  |  |
| 103 | [Nicaragua](paises/NIC.md) | 61,7 | Moderado | 81% |  |  |
| 104 | [Thailand](paises/THA.md) | 61,7 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 105 | [St. Vincent and the Grenadines](paises/VCT.md) | 61,7 | Intermédio | 71% | Dívida pública/PIB acima do limiar e crescente |  |
| 106 | [Serbia](paises/SRB.md) | 61,6 | Moderado | 80% |  |  |
| 107 | [China](paises/CHN.md) | 61,4 | Intermédio | 84% | Dívida pública/PIB acima do limiar e crescente |  |
| 108 | [Bahrain](paises/BHR.md) | 61,3 | Crítico | 72% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 109 | [Kazakhstan](paises/KAZ.md) | 61,1 | Intermédio | 84% | Serviço da dívida/exportações > 40% |  |
| 110 | [Timor-Leste](paises/TLS.md) | 60,9 | Moderado | 78% |  |  |
| 111 | [Grenada](paises/GRD.md) | 60,8 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 112 | [Morocco](paises/MAR.md) | 60,8 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente |
| 113 | [Moldova](paises/MDA.md) | 60,5 | Moderado | 85% |  |  |
| 114 | [Tajikistan](paises/TJK.md) | 60,1 | Moderado | 82% |  |  |
| 115 | [Cambodia](paises/KHM.md) | 59,4 | Moderado | 81% |  | Conflito armado ativo |
| 116 | [Namibia](paises/NAM.md) | 59,3 | Intermédio | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 117 | [Colombia](paises/COL.md) | 59,2 | Intermédio | 86% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 118 | [Honduras](paises/HND.md) | 59,0 | Moderado | 84% |  |  |
| 119 | [Russian Federation](paises/RUS.md) | 59,0 | Crítico | 81% | Conflito armado ativo; Default / debt distress |  |
| 120 | [Ghana](paises/GHA.md) | 58,7 | Intermédio | 83% | Default / debt distress |  |
| 121 | [Armenia](paises/ARM.md) | 58,5 | Moderado | 84% |  |  |
| 122 | [Azerbaijan](paises/AZE.md) | 57,8 | Moderado | 84% |  |  |
| 123 | [Turkiye](paises/TUR.md) | 57,5 | Intermédio | 84% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 124 | [St. Lucia](paises/LCA.md) | 57,0 | Moderado | 71% |  | Dívida pública/PIB acima do limiar e crescente |
| 125 | [Kiribati](paises/KIR.md) | 56,0 | Moderado | 59% |  |  |
| 126 | [Sri Lanka](paises/LKA.md) | 56,0 | Intermédio | 79% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 127 | [Dominica](paises/DMA.md) | 55,8 | Intermédio | 66% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 128 | [Uzbekistan](paises/UZB.md) | 55,7 | Moderado | 83% |  |  |
| 129 | [Kyrgyz Republic](paises/KGZ.md) | 55,6 | Moderado | 84% |  |  |
| 130 | [Tunisia](paises/TUN.md) | 55,3 | Intermédio | 83% | Dívida pública/PIB acima do limiar e crescente |  |
| 131 | [Algeria](paises/DZA.md) | 55,0 | Intermédio | 83% |  |  |
| 132 | [Kosovo](paises/XKX.md) | 54,4 | Intermédio | 53% |  |  |
| 133 | [Belarus](paises/BLR.md) | 54,0 | Frágil | 80% | Default / debt distress |  |
| 134 | [Turkmenistan](paises/TKM.md) | 54,0 | Intermédio | 60% |  |  |
| 135 | [El Salvador](paises/SLV.md) | 53,7 | Frágil | 85% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 136 | [Jordan](paises/JOR.md) | 53,3 | Frágil | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 137 | [Libya](paises/LBY.md) | 53,3 | Intermédio | 70% |  | Dívida pública/PIB acima do limiar e crescente |
| 138 | [Djibouti](paises/DJI.md) | 52,3 | Frágil | 74% | Reservas < 2 meses de importações |  |
| 139 | [Lao PDR](paises/LAO.md) | 52,2 | Frágil | 76% | Dívida pública/PIB acima do limiar e crescente |  |
| 140 | [Eswatini](paises/SWZ.md) | 51,9 | Frágil | 82% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 141 | [Senegal](paises/SEN.md) | 51,7 | Frágil | 76% | Dívida pública/PIB acima do limiar e crescente |  |
| 142 | [Papua New Guinea](paises/PNG.md) | 51,4 | Intermédio | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 143 | [Sao Tome and Principe](paises/STP.md) | 51,4 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 144 | [Comoros](paises/COM.md) | 50,7 | Intermédio | 78% |  |  |
| 145 | [Cote d'Ivoire](paises/CIV.md) | 49,9 | Frágil | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 146 | [Gambia, The](paises/GMB.md) | 49,6 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 147 | [Bolivia](paises/BOL.md) | 49,0 | Crítico | 83% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 148 | [Bangladesh](paises/BGD.md) | 48,1 | Intermédio | 81% |  |  |
| 149 | [Kenya](paises/KEN.md) | 48,1 | Frágil | 83% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 150 | [Tanzania](paises/TZA.md) | 47,8 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 151 | [Mali](paises/MLI.md) | 47,0 | Frágil | 73% | Conflito armado ativo |  |
| 152 | [Mauritania](paises/MRT.md) | 46,8 | Intermédio | 72% |  |  |
| 153 | [Zambia](paises/ZMB.md) | 46,4 | Frágil | 81% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 154 | [Chad](paises/TCD.md) | 45,9 | Intermédio | 73% |  |  |
| 155 | [Burkina Faso](paises/BFA.md) | 45,8 | Frágil | 73% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 156 | [Rwanda](paises/RWA.md) | 45,5 | Intermédio | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 157 | [Iraq](paises/IRQ.md) | 45,3 | Intermédio | 82% |  | Conflito armado ativo |
| 158 | [Liberia](paises/LBR.md) | 45,1 | Intermédio | 73% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 159 | [Lebanon](paises/LBN.md) | 44,7 | Frágil | 79% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 160 | [Venezuela, RB](paises/VEN.md) | 44,2 | Crítico | 60% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 161 | [Gabon](paises/GAB.md) | 44,1 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 162 | [Egypt, Arab Rep.](paises/EGY.md) | 43,4 | Intermédio | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Iran, Islamic Rep.](paises/IRN.md) | 43,3 | Crítico | 72% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 164 | [Niger](paises/NER.md) | 43,2 | Intermédio | 73% |  | Conflito armado ativo |
| 165 | [Equatorial Guinea](paises/GNQ.md) | 43,1 | Intermédio | 73% |  |  |
| 166 | [Nigeria](paises/NGA.md) | 43,1 | Frágil | 81% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 167 | [Ethiopia](paises/ETH.md) | 43,0 | Crítico | 78% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 168 | [Haiti](paises/HTI.md) | 42,9 | Crítico | 76% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 169 | [Myanmar](paises/MMR.md) | 42,4 | Frágil | 67% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 170 | [West Bank and Gaza](paises/PSE.md) | 42,4 | Intermédio | 50% |  |  |
| 171 | [Ukraine](paises/UKR.md) | 42,2 | Crítico | 80% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 172 | [Cameroon](paises/CMR.md) | 42,1 | Intermédio | 82% |  | Conflito armado ativo |
| 173 | [Congo, Dem. Rep.](paises/COD.md) | 41,9 | Crítico | 83% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 174 | [Uganda](paises/UGA.md) | 41,7 | Intermédio | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 175 | [Benin](paises/BEN.md) | 41,3 | Frágil | 75% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 176 | [Pakistan](paises/PAK.md) | 41,1 | Frágil | 84% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 177 | [Madagascar](paises/MDG.md) | 40,9 | Intermédio | 82% |  |  |
| 178 | [Sierra Leone](paises/SLE.md) | 40,8 | Crítico | 77% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 179 | [Central African Republic](paises/CAF.md) | 39,8 | Frágil | 73% |  | Conflito armado ativo |
| 180 | [Malawi](paises/MWI.md) | 39,3 | Crítico | 75% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 181 | [Zimbabwe](paises/ZWE.md) | 39,0 | Crítico | 77% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 182 | [Congo, Rep.](paises/COG.md) | 38,9 | Frágil | 73% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 183 | [Burundi](paises/BDI.md) | 38,1 | Crítico | 79% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp |  |
| 184 | [Togo](paises/TGO.md) | 37,2 | Frágil | 71% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 185 | [Guinea](paises/GIN.md) | 37,1 | Frágil | 73% | Reservas < 2 meses de importações |  |
| 186 | [Angola](paises/AGO.md) | 33,5 | Frágil | 83% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 187 | [Somalia, Fed. Rep.](paises/SOM.md) | 32,3 | Frágil | 60% | Conflito armado ativo |  |
| 188 | [Guinea-Bissau](paises/GNB.md) | 32,2 | Frágil | 70% |  | Dívida pública/PIB acima do limiar e crescente |
| 189 | [Afghanistan](paises/AFG.md) | 30,4 | Frágil | 65% |  | Conflito armado ativo |
| 190 | [Mozambique](paises/MOZ.md) | 29,6 | Crítico | 80% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 191 | [Cuba](paises/CUB.md) | 29,3 | Frágil | 47% |  |  |
| 192 | [South Sudan](paises/SSD.md) | 29,3 | Crítico | 63% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 193 | [Sudan](paises/SDN.md) | 27,2 | Crítico | 65% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 194 | [Yemen, Rep.](paises/YEM.md) | 24,3 | Crítico | 58% |  | Conflito armado ativo |

## Sem dados suficientes (23)

American Samoa, British Virgin Islands, Cayman Islands, Channel Islands, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Liechtenstein, Monaco, Naoero, New Caledonia, Northern Mariana Islands, Sint Maarten (Dutch part), St. Martin (French part), Syrian Arab Republic, Turks and Caicos Islands, Virgin Islands (U.S.)
