# Ranking automático — ano de referência 2025 (método v7.8)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 34 · Moderado 78 · Intermédio 43 · Frágil 17 · Crítico 17 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,7 | Forte | 79% |  |  |
| 2 | [Ireland](paises/IRL.md) | 86,3 | Forte | 80% |  |  |
| 3 | [Czechia](paises/CZE.md) | 85,9 | Forte | 80% |  |  |
| 4 | [Lithuania](paises/LTU.md) | 84,9 | Forte | 81% |  |  |
| 5 | [Sweden](paises/SWE.md) | 83,7 | Forte | 79% |  |  |
| 6 | [Seychelles](paises/SYC.md) | 83,6 | Forte | 69% |  |  |
| 7 | [Australia](paises/AUS.md) | 83,3 | Forte | 79% |  |  |
| 8 | [Switzerland](paises/CHE.md) | 82,8 | Forte | 79% |  |  |
| 9 | [Canada](paises/CAN.md) | 81,9 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 10 | [Norway](paises/NOR.md) | 81,8 | Forte | 81% |  |  |
| 11 | [Andorra](paises/AND.md) | 81,7 | Moderado | 57% |  |  |
| 12 | [Estonia](paises/EST.md) | 81,4 | Forte | 80% |  |  |
| 13 | [Germany](paises/DEU.md) | 80,4 | Forte | 80% |  |  |
| 14 | [Iceland](paises/ISL.md) | 80,1 | Forte | 77% |  |  |
| 15 | [Israel](paises/ISR.md) | 80,1 | Moderado / Intermédio | 78% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 16 | [Netherlands](paises/NLD.md) | 79,7 | Forte | 80% |  |  |
| 17 | [Portugal](paises/PRT.md) | 79,2 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Spain](paises/ESP.md) | 78,9 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 19 | [Croatia](paises/HRV.md) | 78,7 | Forte | 80% |  |  |
| 20 | [Poland](paises/POL.md) | 78,5 | Forte | 78% |  |  |
| 21 | [Slovenia](paises/SVN.md) | 78,1 | Forte | 80% |  |  |
| 22 | [Aruba](paises/ABW.md) | 77,9 | Moderado | 50% |  | Dívida pública/PIB acima do limiar e crescente |
| 23 | [Finland](paises/FIN.md) | 77,8 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 24 | [Malta](paises/MLT.md) | 77,5 | Forte | 79% |  |  |
| 25 | [Cyprus](paises/CYP.md) | 77,4 | Forte | 80% |  |  |
| 26 | [Latvia](paises/LVA.md) | 77,4 | Forte | 80% |  |  |
| 27 | [France](paises/FRA.md) | 77,1 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 28 | [Uruguay](paises/URY.md) | 76,9 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 29 | [Chile](paises/CHL.md) | 76,5 | Forte | 79% |  |  |
| 30 | [Korea, Rep.](paises/KOR.md) | 76,5 | Forte | 79% |  |  |
| 31 | [Italy](paises/ITA.md) | 76,3 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 32 | [Cabo Verde](paises/CPV.md) | 76,0 | Forte | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 33 | [Indonesia](paises/IDN.md) | 75,9 | Forte | 82% |  | Conflito armado ativo |
| 34 | [Liechtenstein](paises/LIE.md) | 75,8 | Moderado | 41% |  |  |
| 35 | [Austria](paises/AUT.md) | 75,7 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 36 | [Bulgaria](paises/BGR.md) | 75,5 | Forte | 80% |  |  |
| 37 | [Peru](paises/PER.md) | 75,3 | Moderado | 82% |  |  |
| 38 | [Japan](paises/JPN.md) | 75,1 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 39 | [New Zealand](paises/NZL.md) | 75,1 | Forte | 76% |  |  |
| 40 | [Antigua and Barbuda](paises/ATG.md) | 75,0 | Moderado | 61% |  | Dívida pública/PIB acima do limiar e crescente |
| 41 | [Samoa](paises/WSM.md) | 73,8 | Moderado | 72% |  |  |
| 42 | [Paraguay](paises/PRY.md) | 73,3 | Moderado | 81% |  |  |
| 43 | [United States](paises/USA.md) | 73,1 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 44 | [Slovak Republic](paises/SVK.md) | 72,6 | Moderado | 80% |  |  |
| 45 | [Panama](paises/PAN.md) | 72,4 | Moderado | 78% |  |  |
| 46 | [Albania](paises/ALB.md) | 72,2 | Moderado | 82% |  |  |
| 47 | [United Kingdom](paises/GBR.md) | 72,1 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 48 | [Luxembourg](paises/LUX.md) | 72,1 | Moderado | 79% |  |  |
| 49 | [San Marino](paises/SMR.md) | 72,1 | Moderado | 58% |  |  |
| 50 | [Belgium](paises/BEL.md) | 71,9 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 51 | [Barbados](paises/BRB.md) | 71,4 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 52 | [Singapore](paises/SGP.md) | 71,2 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 53 | [Qatar](paises/QAT.md) | 71,1 | Moderado | 71% |  |  |
| 54 | [Saudi Arabia](paises/SAU.md) | 71,1 | Moderado | 74% |  |  |
| 55 | [Costa Rica](paises/CRI.md) | 71,0 | Moderado | 79% |  |  |
| 56 | [Malaysia](paises/MYS.md) | 70,9 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 57 | [Macao SAR, China](paises/MAC.md) | 70,7 | Moderado | 58% |  |  |
| 58 | [Tonga](paises/TON.md) | 70,6 | Moderado | 74% |  |  |
| 59 | [United Arab Emirates](paises/ARE.md) | 70,3 | Moderado | 71% |  |  |
| 60 | [Brazil](paises/BRA.md) | 69,7 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 61 | [Mongolia](paises/MNG.md) | 69,4 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 62 | [Mauritius](paises/MUS.md) | 69,3 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 63 | [Viet Nam](paises/VNM.md) | 68,6 | Moderado | 81% |  | Reservas < 2 meses de importações |
| 64 | [Ecuador](paises/ECU.md) | 68,5 | Moderado | 81% |  |  |
| 65 | [Oman](paises/OMN.md) | 68,5 | Moderado | 72% |  |  |
| 66 | [Botswana](paises/BWA.md) | 68,2 | Moderado | 81% |  |  |
| 67 | [Brunei Darussalam](paises/BRN.md) | 67,5 | Moderado | 67% |  |  |
| 68 | [Trinidad and Tobago](paises/TTO.md) | 67,5 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 69 | [Puerto Rico (US)](paises/PRI.md) | 67,4 | Moderado | 53% |  |  |
| 70 | [Philippines](paises/PHL.md) | 67,3 | Moderado | 83% |  | Conflito armado ativo |
| 71 | [Dominican Republic](paises/DOM.md) | 67,2 | Moderado | 83% |  |  |
| 72 | [Tuvalu](paises/TUV.md) | 67,1 | Moderado | 51% |  |  |
| 73 | [South Africa](paises/ZAF.md) | 67,0 | Intermédio | 84% | Dívida pública/PIB acima do limiar e crescente |  |
| 74 | [Nepal](paises/NPL.md) | 66,9 | Moderado | 80% |  |  |
| 75 | [Fiji](paises/FJI.md) | 66,7 | Intermédio | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 76 | [Belize](paises/BLZ.md) | 66,6 | Moderado | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 77 | [Mexico](paises/MEX.md) | 66,5 | Moderado | 85% |  |  |
| 78 | [Greece](paises/GRC.md) | 66,2 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 79 | [Bosnia and Herzegovina](paises/BIH.md) | 66,0 | Moderado | 81% |  |  |
| 80 | [Bhutan](paises/BTN.md) | 66,0 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 81 | [Montenegro](paises/MNE.md) | 66,0 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 82 | [Naoero](paises/NRU.md) | 65,7 | Moderado | 50% |  |  |
| 83 | [Marshall Islands](paises/MHL.md) | 65,4 | Moderado | 56% |  |  |
| 84 | [India](paises/IND.md) | 65,1 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 85 | [Micronesia, Fed. Sts.](paises/FSM.md) | 65,0 | Moderado | 54% |  |  |
| 86 | [Kuwait](paises/KWT.md) | 64,7 | Moderado | 75% |  |  |
| 87 | [Maldives](paises/MDV.md) | 64,7 | Intermédio | 76% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 88 | [Guyana](paises/GUY.md) | 64,6 | Intermédio | 75% | Reservas < 2 meses de importações |  |
| 89 | [Argentina](paises/ARG.md) | 64,5 | Intermédio | 82% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 90 | [Georgia](paises/GEO.md) | 64,5 | Moderado | 83% |  |  |
| 91 | [Hong Kong SAR, China](paises/HKG.md) | 64,5 | Moderado | 71% |  |  |
| 92 | [Kazakhstan](paises/KAZ.md) | 64,5 | Intermédio | 83% | Serviço da dívida/exportações > 40% |  |
| 93 | [Romania](paises/ROU.md) | 64,5 | Moderado | 80% |  |  |
| 94 | [Vanuatu](paises/VUT.md) | 64,1 | Moderado | 71% |  |  |
| 95 | [Guatemala](paises/GTM.md) | 63,8 | Moderado | 82% |  |  |
| 96 | [Morocco](paises/MAR.md) | 63,8 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 97 | [Hungary](paises/HUN.md) | 63,7 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 98 | [Jamaica](paises/JAM.md) | 63,6 | Intermédio | 78% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 99 | [St. Kitts and Nevis](paises/KNA.md) | 63,6 | Moderado | 56% |  |  |
| 100 | [China](paises/CHN.md) | 63,5 | Intermédio | 82% | Dívida pública/PIB acima do limiar e crescente | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 101 | [Thailand](paises/THA.md) | 63,5 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 102 | [Bahamas, The](paises/BHS.md) | 63,0 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 103 | [Serbia](paises/SRB.md) | 63,0 | Moderado | 78% |  |  |
| 104 | [Moldova](paises/MDA.md) | 62,8 | Moderado | 83% |  |  |
| 105 | [North Macedonia](paises/MKD.md) | 62,5 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 106 | [Suriname](paises/SUR.md) | 62,5 | Intermédio | 76% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 107 | [Tajikistan](paises/TJK.md) | 62,5 | Moderado | 80% |  |  |
| 108 | [Timor-Leste](paises/TLS.md) | 61,9 | Moderado | 76% |  | Risco bancário: crédito > 10 p.p. do PIB acima da tendência; Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 109 | [Cambodia](paises/KHM.md) | 61,3 | Moderado | 80% |  | Conflito armado ativo |
| 110 | [Grenada](paises/GRD.md) | 61,1 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 111 | [Ghana](paises/GHA.md) | 61,0 | Moderado | 81% |  |  |
| 112 | [Colombia](paises/COL.md) | 60,9 | Intermédio | 84% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 113 | [Lesotho](paises/LSO.md) | 60,7 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 114 | [St. Vincent and the Grenadines](paises/VCT.md) | 60,7 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 115 | [Armenia](paises/ARM.md) | 60,4 | Moderado | 82% |  |  |
| 116 | [Uzbekistan](paises/UZB.md) | 60,4 | Moderado | 82% |  |  |
| 117 | [Azerbaijan](paises/AZE.md) | 60,3 | Moderado | 82% |  |  |
| 118 | [Bahrain](paises/BHR.md) | 60,3 | Crítico | 68% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 119 | [Nicaragua](paises/NIC.md) | 60,3 | Moderado | 79% |  |  |
| 120 | [Solomon Islands](paises/SLB.md) | 59,9 | Moderado | 75% |  |  |
| 121 | [Honduras](paises/HND.md) | 59,7 | Moderado | 82% |  |  |
| 122 | [Kyrgyz Republic](paises/KGZ.md) | 59,7 | Moderado | 82% |  |  |
| 123 | [Turkiye](paises/TUR.md) | 59,5 | Intermédio | 82% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 124 | [Tunisia](paises/TUN.md) | 59,2 | Intermédio | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 125 | [Sri Lanka](paises/LKA.md) | 59,1 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 126 | [Namibia](paises/NAM.md) | 58,8 | Intermédio | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 127 | [St. Lucia](paises/LCA.md) | 58,3 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 128 | [Algeria](paises/DZA.md) | 58,0 | Moderado | 81% |  |  |
| 129 | [Russian Federation](paises/RUS.md) | 57,9 | Crítico | 79% | Conflito armado ativo; Default / debt distress |  |
| 130 | [El Salvador](paises/SLV.md) | 56,9 | Intermédio | 83% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 131 | [Belarus](paises/BLR.md) | 55,9 | Intermédio | 78% | Default / debt distress |  |
| 132 | [Jordan](paises/JOR.md) | 55,6 | Intermédio | 80% | Dívida pública/PIB acima do limiar e crescente |  |
| 133 | [Kiribati](paises/KIR.md) | 55,3 | Moderado | 59% |  |  |
| 134 | [Cote d'Ivoire](paises/CIV.md) | 54,4 | Intermédio | 79% |  |  |
| 135 | [Senegal](paises/SEN.md) | 53,8 | Frágil | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 136 | [Lao PDR](paises/LAO.md) | 52,7 | Frágil | 73% | Dívida pública/PIB acima do limiar e crescente |  |
| 137 | [Burkina Faso](paises/BFA.md) | 52,6 | Frágil | 76% | Conflito armado ativo |  |
| 138 | [Libya](paises/LBY.md) | 52,4 | Intermédio | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 139 | [Dominica](paises/DMA.md) | 52,3 | Frágil | 64% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 140 | [Gambia, The](paises/GMB.md) | 52,3 | Intermédio | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 141 | [Papua New Guinea](paises/PNG.md) | 52,3 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 142 | [Eswatini](paises/SWZ.md) | 52,3 | Frágil | 81% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 143 | [Bangladesh](paises/BGD.md) | 51,9 | Intermédio | 80% |  |  |
| 144 | [Bolivia](paises/BOL.md) | 51,8 | Crítico | 82% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 145 | [Sao Tome and Principe](paises/STP.md) | 50,8 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 146 | [Comoros](paises/COM.md) | 50,7 | Intermédio | 77% |  |  |
| 147 | [Djibouti](paises/DJI.md) | 50,3 | Frágil | 73% | Reservas < 2 meses de importações |  |
| 148 | [Mali](paises/MLI.md) | 50,3 | Frágil | 77% | Conflito armado ativo |  |
| 149 | [Tanzania](paises/TZA.md) | 50,3 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 150 | [Kenya](paises/KEN.md) | 49,5 | Frágil | 81% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 151 | [Zambia](paises/ZMB.md) | 48,9 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 152 | [Niger](paises/NER.md) | 48,2 | Intermédio | 76% |  | Conflito armado ativo |
| 153 | [Egypt, Arab Rep.](paises/EGY.md) | 47,7 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 154 | [Rwanda](paises/RWA.md) | 47,6 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 155 | [Iran, Islamic Rep.](paises/IRN.md) | 47,0 | Crítico | 71% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 156 | [Iraq](paises/IRQ.md) | 46,5 | Intermédio | 80% |  | Conflito armado ativo |
| 157 | [Mauritania](paises/MRT.md) | 46,5 | Intermédio | 70% |  |  |
| 158 | [Chad](paises/TCD.md) | 46,5 | Intermédio | 75% |  |  |
| 159 | [Liberia](paises/LBR.md) | 45,8 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 160 | [Nigeria](paises/NGA.md) | 45,7 | Frágil | 80% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 161 | [Uganda](paises/UGA.md) | 45,5 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 162 | [Benin](paises/BEN.md) | 45,2 | Intermédio | 78% |  | Conflito armado ativo |
| 163 | [Venezuela, RB](paises/VEN.md) | 45,1 | Crítico | 59% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 164 | [Gabon](paises/GAB.md) | 44,6 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 165 | [Myanmar](paises/MMR.md) | 44,1 | Frágil | 66% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 166 | [Ukraine](paises/UKR.md) | 44,1 | Crítico | 79% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 167 | [Pakistan](paises/PAK.md) | 43,7 | Frágil | 82% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 168 | [Togo](paises/TGO.md) | 42,9 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 169 | [Cameroon](paises/CMR.md) | 42,7 | Intermédio | 80% |  | Conflito armado ativo |
| 170 | [Lebanon](paises/LBN.md) | 42,5 | Frágil | 78% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 171 | [Congo, Dem. Rep.](paises/COD.md) | 42,3 | Crítico | 82% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 172 | [Madagascar](paises/MDG.md) | 42,2 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 173 | [Ethiopia](paises/ETH.md) | 42,1 | Crítico | 77% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 174 | [Haiti](paises/HTI.md) | 42,1 | Crítico | 75% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 175 | [Equatorial Guinea](paises/GNQ.md) | 41,6 | Intermédio | 72% |  |  |
| 176 | [Sierra Leone](paises/SLE.md) | 41,6 | Crítico | 76% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 177 | [Central African Republic](paises/CAF.md) | 40,6 | Intermédio | 72% |  | Conflito armado ativo |
| 178 | [Malawi](paises/MWI.md) | 39,6 | Crítico | 73% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 179 | [Guinea](paises/GIN.md) | 39,2 | Frágil | 71% | Reservas < 2 meses de importações |  |
| 180 | [Burundi](paises/BDI.md) | 38,6 | Crítico | 77% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 181 | [Zimbabwe](paises/ZWE.md) | 37,4 | Crítico | 75% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 182 | [Angola](paises/AGO.md) | 35,4 | Frágil | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 183 | [Congo, Rep.](paises/COG.md) | 34,7 | Frágil | 75% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 184 | [Guinea-Bissau](paises/GNB.md) | 32,5 | Frágil | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 185 | [Mozambique](paises/MOZ.md) | 31,6 | Crítico | 79% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 186 | [Afghanistan](paises/AFG.md) | 30,7 | Frágil | 64% |  | Conflito armado ativo |
| 187 | [South Sudan](paises/SSD.md) | 30,3 | Crítico | 62% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 188 | [Sudan](paises/SDN.md) | 24,3 | Crítico | 62% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 189 | [Yemen, Rep.](paises/YEM.md) | 23,8 | Crítico | 58% |  | Conflito armado ativo |

## Sem dados suficientes (28)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Monaco, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
