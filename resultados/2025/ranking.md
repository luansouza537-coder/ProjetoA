# Ranking automático — ano de referência 2025 (método v6.9)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 35 · Moderado 72 · Intermédio 40 · Frágil 28 · Crítico 18 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 87,6 | Forte | 77% |  |  |
| 2 | [Czechia](paises/CZE.md) | 86,4 | Forte | 77% |  |  |
| 3 | [Ireland](paises/IRL.md) | 86,3 | Forte | 79% |  |  |
| 4 | [Andorra](paises/AND.md) | 85,6 | Forte | 56% |  |  |
| 5 | [Lithuania](paises/LTU.md) | 84,6 | Forte | 80% |  |  |
| 6 | [Switzerland](paises/CHE.md) | 84,4 | Forte | 80% |  |  |
| 7 | [Sweden](paises/SWE.md) | 83,9 | Forte | 79% |  |  |
| 8 | [Norway](paises/NOR.md) | 83,6 | Forte | 80% |  |  |
| 9 | [Seychelles](paises/SYC.md) | 83,3 | Forte | 67% |  |  |
| 10 | [Australia](paises/AUS.md) | 82,8 | Forte | 79% |  |  |
| 11 | [Netherlands](paises/NLD.md) | 82,3 | Forte | 79% |  |  |
| 12 | [Estonia](paises/EST.md) | 81,7 | Forte | 79% |  |  |
| 13 | [Canada](paises/CAN.md) | 81,5 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 14 | [Germany](paises/DEU.md) | 80,7 | Forte | 79% |  |  |
| 15 | [Iceland](paises/ISL.md) | 80,3 | Forte | 74% |  |  |
| 16 | [Aruba](paises/ABW.md) | 79,9 | Forte | 57% |  | Dívida pública/PIB acima do limiar e crescente |
| 17 | [Israel](paises/ISR.md) | 79,9 | Moderado / Intermédio | 75% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Slovenia](paises/SVN.md) | 79,8 | Forte | 79% |  |  |
| 19 | [Korea, Rep.](paises/KOR.md) | 79,5 | Forte | 78% |  |  |
| 20 | [Portugal](paises/PRT.md) | 79,0 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 21 | [Malta](paises/MLT.md) | 78,7 | Forte | 79% |  |  |
| 22 | [Austria](paises/AUT.md) | 78,6 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 23 | [Cabo Verde](paises/CPV.md) | 78,6 | Forte | 70% |  | Dívida pública/PIB acima do limiar e crescente |
| 24 | [Spain](paises/ESP.md) | 78,5 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 25 | [Cyprus](paises/CYP.md) | 77,8 | Forte | 79% |  |  |
| 26 | [Finland](paises/FIN.md) | 77,6 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 27 | [Croatia](paises/HRV.md) | 77,1 | Forte | 79% |  |  |
| 28 | [Italy](paises/ITA.md) | 76,9 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 29 | [Palau](paises/PLW.md) | 76,4 | Forte | 57% |  |  |
| 30 | [Poland](paises/POL.md) | 76,3 | Forte | 76% |  |  |
| 31 | [Uruguay](paises/URY.md) | 76,2 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [France](paises/FRA.md) | 75,8 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 33 | [Japan](paises/JPN.md) | 75,6 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 34 | [Antigua and Barbuda](paises/ATG.md) | 75,3 | Forte | 63% |  | Dívida pública/PIB acima do limiar e crescente |
| 35 | [New Zealand](paises/NZL.md) | 75,2 | Forte | 75% |  |  |
| 36 | [Chile](paises/CHL.md) | 75,0 | Forte | 77% |  |  |
| 37 | [Latvia](paises/LVA.md) | 74,9 | Moderado | 79% |  |  |
| 38 | [Barbados](paises/BRB.md) | 74,6 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 39 | [Luxembourg](paises/LUX.md) | 74,6 | Moderado | 79% |  |  |
| 40 | [Samoa](paises/WSM.md) | 74,1 | Moderado | 69% |  |  |
| 41 | [Qatar](paises/QAT.md) | 73,8 | Moderado | 71% |  |  |
| 42 | [Belgium](paises/BEL.md) | 73,6 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 43 | [United Arab Emirates](paises/ARE.md) | 73,3 | Moderado | 69% |  |  |
| 44 | [Peru](paises/PER.md) | 73,1 | Moderado | 78% |  |  |
| 45 | [Oman](paises/OMN.md) | 72,7 | Moderado | 72% |  |  |
| 46 | [Panama](paises/PAN.md) | 72,7 | Moderado | 78% |  |  |
| 47 | [United Kingdom](paises/GBR.md) | 72,6 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 48 | [San Marino](paises/SMR.md) | 72,2 | Moderado | 62% |  |  |
| 49 | [Indonesia](paises/IDN.md) | 71,7 | Moderado | 79% |  | Conflito armado ativo |
| 50 | [Mongolia](paises/MNG.md) | 71,4 | Moderado | 79% |  |  |
| 51 | [Malaysia](paises/MYS.md) | 71,4 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 52 | [Costa Rica](paises/CRI.md) | 71,2 | Moderado | 76% |  |  |
| 53 | [Paraguay](paises/PRY.md) | 71,2 | Moderado | 78% |  |  |
| 54 | [Botswana](paises/BWA.md) | 71,1 | Moderado | 78% |  |  |
| 55 | [Micronesia, Fed. Sts.](paises/FSM.md) | 70,8 | Moderado | 56% |  |  |
| 56 | [Saudi Arabia](paises/SAU.md) | 70,8 | Moderado | 74% |  |  |
| 57 | [Slovak Republic](paises/SVK.md) | 70,7 | Moderado | 79% |  |  |
| 58 | [Tuvalu](paises/TUV.md) | 70,2 | Moderado | 52% |  |  |
| 59 | [Bulgaria](paises/BGR.md) | 70,1 | Moderado | 78% |  |  |
| 60 | [United States](paises/USA.md) | 70,1 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 61 | [Macao SAR, China](paises/MAC.md) | 69,9 | Moderado | 61% |  |  |
| 62 | [Mauritius](paises/MUS.md) | 69,7 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 63 | [Tonga](paises/TON.md) | 69,4 | Moderado | 74% |  |  |
| 64 | [Albania](paises/ALB.md) | 68,3 | Moderado | 79% |  |  |
| 65 | [Ecuador](paises/ECU.md) | 68,2 | Moderado | 81% |  |  |
| 66 | [Fiji](paises/FJI.md) | 67,6 | Intermédio | 76% | Dívida pública/PIB acima do limiar e crescente |  |
| 67 | [Trinidad and Tobago](paises/TTO.md) | 67,3 | Moderado | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 68 | [Puerto Rico (US)](paises/PRI.md) | 67,2 | Moderado | 53% |  |  |
| 69 | [Viet Nam](paises/VNM.md) | 67,1 | Moderado | 77% |  | Reservas < 2 meses de importações |
| 70 | [South Africa](paises/ZAF.md) | 66,9 | Intermédio | 80% | Dívida pública/PIB acima do limiar e crescente |  |
| 71 | [Brunei Darussalam](paises/BRN.md) | 66,8 | Moderado | 69% |  |  |
| 72 | [Marshall Islands](paises/MHL.md) | 66,6 | Moderado | 61% |  |  |
| 73 | [Singapore](paises/SGP.md) | 66,4 | Intermédio | 67% | Dívida pública/PIB acima do limiar e crescente |  |
| 74 | [Bhutan](paises/BTN.md) | 66,0 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 75 | [Vanuatu](paises/VUT.md) | 65,8 | Moderado | 67% |  |  |
| 76 | [Dominican Republic](paises/DOM.md) | 65,7 | Moderado | 80% |  |  |
| 77 | [Philippines](paises/PHL.md) | 65,7 | Moderado | 80% |  | Conflito armado ativo |
| 78 | [Belize](paises/BLZ.md) | 65,4 | Moderado | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 79 | [St. Kitts and Nevis](paises/KNA.md) | 65,3 | Moderado | 60% |  |  |
| 80 | [Bahamas, The](paises/BHS.md) | 65,2 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 81 | [Brazil](paises/BRA.md) | 64,9 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 82 | [Montenegro](paises/MNE.md) | 64,9 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 83 | [Greece](paises/GRC.md) | 63,7 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 84 | [Jamaica](paises/JAM.md) | 63,3 | Intermédio | 74% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 85 | [Kuwait](paises/KWT.md) | 63,3 | Moderado | 73% |  |  |
| 86 | [Nepal](paises/NPL.md) | 63,2 | Moderado | 76% |  |  |
| 87 | [Guatemala](paises/GTM.md) | 62,9 | Moderado | 79% |  |  |
| 88 | [Mexico](paises/MEX.md) | 62,9 | Moderado | 81% |  |  |
| 89 | [Maldives](paises/MDV.md) | 62,8 | Intermédio | 75% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 90 | [Guyana](paises/GUY.md) | 62,5 | Intermédio | 73% | Reservas < 2 meses de importações |  |
| 91 | [Georgia](paises/GEO.md) | 62,2 | Moderado | 81% |  |  |
| 92 | [Hong Kong SAR, China](paises/HKG.md) | 62,2 | Moderado | 72% |  |  |
| 93 | [Solomon Islands](paises/SLB.md) | 62,1 | Moderado | 73% |  |  |
| 94 | [Timor-Leste](paises/TLS.md) | 62,1 | Moderado | 76% |  |  |
| 95 | [St. Vincent and the Grenadines](paises/VCT.md) | 61,9 | Intermédio | 69% | Dívida pública/PIB acima do limiar e crescente |  |
| 96 | [Bosnia and Herzegovina](paises/BIH.md) | 61,8 | Moderado | 78% |  |  |
| 97 | [Argentina](paises/ARG.md) | 61,7 | Intermédio | 79% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 98 | [North Macedonia](paises/MKD.md) | 61,4 | Moderado | 79% |  |  |
| 99 | [India](paises/IND.md) | 60,9 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 100 | [Thailand](paises/THA.md) | 60,9 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 101 | [Nicaragua](paises/NIC.md) | 60,8 | Moderado | 77% |  |  |
| 102 | [Grenada](paises/GRD.md) | 60,7 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 103 | [Bahrain](paises/BHR.md) | 60,4 | Crítico | 70% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 104 | [Romania](paises/ROU.md) | 60,4 | Moderado | 77% |  |  |
| 105 | [Suriname](paises/SUR.md) | 60,1 | Crítico | 72% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 106 | [China](paises/CHN.md) | 60,0 | Intermédio | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 107 | [Hungary](paises/HUN.md) | 60,0 | Moderado | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 108 | [Cambodia](paises/KHM.md) | 60,0 | Moderado | 77% |  | Conflito armado ativo |
| 109 | [Lesotho](paises/LSO.md) | 59,9 | Moderado | 76% |  |  |
| 110 | [Morocco](paises/MAR.md) | 59,8 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 111 | [Honduras](paises/HND.md) | 59,3 | Moderado | 78% |  |  |
| 112 | [Moldova](paises/MDA.md) | 58,9 | Moderado | 80% |  |  |
| 113 | [Namibia](paises/NAM.md) | 58,9 | Intermédio | 75% | Dívida pública/PIB acima do limiar e crescente |  |
| 114 | [Serbia](paises/SRB.md) | 58,9 | Moderado | 75% |  |  |
| 115 | [Ghana](paises/GHA.md) | 58,3 | Intermédio | 78% | Default / debt distress |  |
| 116 | [Colombia](paises/COL.md) | 58,2 | Intermédio | 80% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 117 | [Kazakhstan](paises/KAZ.md) | 57,9 | Intermédio | 79% | Serviço da dívida/exportações > 40% |  |
| 118 | [Turkiye](paises/TUR.md) | 57,4 | Intermédio | 78% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 119 | [Tajikistan](paises/TJK.md) | 57,3 | Moderado | 76% |  |  |
| 120 | [Dominica](paises/DMA.md) | 56,9 | Intermédio | 64% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 121 | [Armenia](paises/ARM.md) | 56,8 | Moderado | 80% |  |  |
| 122 | [Kosovo](paises/XKX.md) | 56,5 | Moderado | 50% |  |  |
| 123 | [St. Lucia](paises/LCA.md) | 56,3 | Moderado | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 124 | [Kiribati](paises/KIR.md) | 56,2 | Moderado | 58% |  |  |
| 125 | [Russian Federation](paises/RUS.md) | 56,2 | Crítico | 76% | Conflito armado ativo; Default / debt distress |  |
| 126 | [Azerbaijan](paises/AZE.md) | 56,1 | Moderado | 78% |  |  |
| 127 | [Sri Lanka](paises/LKA.md) | 55,3 | Intermédio | 75% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 128 | [Djibouti](paises/DJI.md) | 54,9 | Frágil | 73% | Reservas < 2 meses de importações |  |
| 129 | [Tunisia](paises/TUN.md) | 54,9 | Frágil | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 130 | [Belarus](paises/BLR.md) | 54,8 | Frágil | 76% | Default / debt distress |  |
| 131 | [El Salvador](paises/SLV.md) | 54,4 | Frágil | 82% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 132 | [Uzbekistan](paises/UZB.md) | 54,3 | Intermédio | 78% |  |  |
| 133 | [Libya](paises/LBY.md) | 53,5 | Intermédio | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 134 | [Turkmenistan](paises/TKM.md) | 53,4 | Intermédio | 59% |  |  |
| 135 | [Kyrgyz Republic](paises/KGZ.md) | 53,2 | Intermédio | 79% |  |  |
| 136 | [Algeria](paises/DZA.md) | 53,1 | Intermédio | 79% |  |  |
| 137 | [Jordan](paises/JOR.md) | 53,0 | Frágil | 76% | Dívida pública/PIB acima do limiar e crescente |  |
| 138 | [Senegal](paises/SEN.md) | 52,7 | Frágil | 74% | Dívida pública/PIB acima do limiar e crescente |  |
| 139 | [Eswatini](paises/SWZ.md) | 51,6 | Frágil | 77% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 140 | [Lao PDR](paises/LAO.md) | 51,1 | Frágil | 72% | Dívida pública/PIB acima do limiar e crescente |  |
| 141 | [Papua New Guinea](paises/PNG.md) | 50,7 | Intermédio | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 142 | [Cote d'Ivoire](paises/CIV.md) | 50,5 | Frágil | 75% | Dívida pública/PIB acima do limiar e crescente |  |
| 143 | [Comoros](paises/COM.md) | 49,6 | Intermédio | 74% |  |  |
| 144 | [Bolivia](paises/BOL.md) | 49,1 | Crítico | 79% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 145 | [Sao Tome and Principe](paises/STP.md) | 48,5 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 146 | [Gambia, The](paises/GMB.md) | 48,0 | Intermédio | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 147 | [Tanzania](paises/TZA.md) | 48,0 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 148 | [Mali](paises/MLI.md) | 47,6 | Frágil | 72% | Conflito armado ativo |  |
| 149 | [Bangladesh](paises/BGD.md) | 47,1 | Intermédio | 77% |  |  |
| 150 | [Kenya](paises/KEN.md) | 47,0 | Frágil | 79% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 151 | [Mauritania](paises/MRT.md) | 46,5 | Intermédio | 69% |  |  |
| 152 | [Burkina Faso](paises/BFA.md) | 45,6 | Frágil | 73% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 153 | [Venezuela, RB](paises/VEN.md) | 45,4 | Crítico | 59% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 154 | [Zambia](paises/ZMB.md) | 45,3 | Frágil | 78% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 155 | [Rwanda](paises/RWA.md) | 45,2 | Intermédio | 77% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 156 | [West Bank and Gaza](paises/PSE.md) | 44,4 | Intermédio | 49% |  |  |
| 157 | [Iraq](paises/IRQ.md) | 44,3 | Intermédio | 77% |  | Conflito armado ativo |
| 158 | [Chad](paises/TCD.md) | 44,1 | Intermédio | 69% |  |  |
| 159 | [Ethiopia](paises/ETH.md) | 44,0 | Crítico | 73% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações |  |
| 160 | [Lebanon](paises/LBN.md) | 43,8 | Frágil | 74% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 161 | [Niger](paises/NER.md) | 43,1 | Intermédio | 73% |  | Conflito armado ativo |
| 162 | [Egypt, Arab Rep.](paises/EGY.md) | 42,7 | Intermédio | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Liberia](paises/LBR.md) | 42,6 | Intermédio | 70% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 164 | [Nigeria](paises/NGA.md) | 42,6 | Frágil | 76% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 165 | [Gabon](paises/GAB.md) | 42,1 | Intermédio | 70% |  | Dívida pública/PIB acima do limiar e crescente |
| 166 | [Equatorial Guinea](paises/GNQ.md) | 42,1 | Intermédio | 70% |  |  |
| 167 | [Iran, Islamic Rep.](paises/IRN.md) | 42,0 | Crítico | 70% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 168 | [Myanmar](paises/MMR.md) | 41,8 | Frágil | 64% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 169 | [Haiti](paises/HTI.md) | 41,5 | Crítico | 72% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 170 | [Benin](paises/BEN.md) | 41,0 | Frágil | 74% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 171 | [Congo, Dem. Rep.](paises/COD.md) | 40,5 | Crítico | 79% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 172 | [Cameroon](paises/CMR.md) | 40,3 | Intermédio | 77% |  | Conflito armado ativo |
| 173 | [Uganda](paises/UGA.md) | 40,2 | Intermédio | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 174 | [Zimbabwe](paises/ZWE.md) | 40,2 | Crítico | 75% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 175 | [Sierra Leone](paises/SLE.md) | 39,7 | Crítico | 73% | Default / debt distress; Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente |
| 176 | [Malawi](paises/MWI.md) | 39,6 | Crítico | 74% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 177 | [Burundi](paises/BDI.md) | 39,5 | Crítico | 75% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 178 | [Madagascar](paises/MDG.md) | 39,4 | Frágil | 77% |  |  |
| 179 | [Pakistan](paises/PAK.md) | 39,2 | Frágil | 78% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 180 | [Ukraine](paises/UKR.md) | 38,8 | Crítico | 76% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 181 | [Togo](paises/TGO.md) | 37,5 | Frágil | 70% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 182 | [Congo, Rep.](paises/COG.md) | 36,9 | Frágil | 69% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 183 | [Central African Republic](paises/CAF.md) | 36,8 | Frágil | 69% |  | Conflito armado ativo |
| 184 | [Guinea](paises/GIN.md) | 36,2 | Frágil | 71% | Reservas < 2 meses de importações |  |
| 185 | [Somalia, Fed. Rep.](paises/SOM.md) | 33,1 | Frágil | 58% | Conflito armado ativo |  |
| 186 | [Guinea-Bissau](paises/GNB.md) | 32,7 | Frágil | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 187 | [Angola](paises/AGO.md) | 32,1 | Frágil | 79% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 188 | [Afghanistan](paises/AFG.md) | 30,6 | Frágil | 63% |  | Conflito armado ativo |
| 189 | [South Sudan](paises/SSD.md) | 27,7 | Crítico | 59% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 190 | [Mozambique](paises/MOZ.md) | 27,5 | Crítico | 76% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 191 | [Sudan](paises/SDN.md) | 27,5 | Crítico | 64% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 192 | [Cuba](paises/CUB.md) | 27,4 | Frágil | 45% |  |  |
| 193 | [Yemen, Rep.](paises/YEM.md) | 23,9 | Crítico | 57% |  | Conflito armado ativo |

## Sem dados suficientes (24)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Liechtenstein, Monaco, Naoero, New Caledonia, Northern Mariana Islands, Sint Maarten (Dutch part), St. Martin (French part), Syrian Arab Republic, Turks and Caicos Islands, Virgin Islands (U.S.)
