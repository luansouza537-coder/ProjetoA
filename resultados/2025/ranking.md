# Ranking automático — ano de referência 2025 (método v7.7)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 32 · Moderado 79 · Intermédio 42 · Frágil 19 · Crítico 17 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,6 | Forte | 79% |  |  |
| 2 | [Czechia](paises/CZE.md) | 86,3 | Forte | 80% |  |  |
| 3 | [Ireland](paises/IRL.md) | 86,3 | Forte | 80% |  |  |
| 4 | [Lithuania](paises/LTU.md) | 85,1 | Forte | 81% |  |  |
| 5 | [Sweden](paises/SWE.md) | 83,8 | Forte | 79% |  |  |
| 6 | [Seychelles](paises/SYC.md) | 83,6 | Forte | 69% |  |  |
| 7 | [Australia](paises/AUS.md) | 83,3 | Forte | 79% |  |  |
| 8 | [Switzerland](paises/CHE.md) | 82,9 | Forte | 79% |  |  |
| 9 | [Andorra](paises/AND.md) | 81,9 | Moderado | 57% |  |  |
| 10 | [Canada](paises/CAN.md) | 81,9 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 11 | [Norway](paises/NOR.md) | 81,8 | Forte | 81% |  |  |
| 12 | [Estonia](paises/EST.md) | 81,3 | Forte | 80% |  |  |
| 13 | [Israel](paises/ISR.md) | 80,4 | Moderado / Intermédio | 78% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 14 | [Germany](paises/DEU.md) | 80,3 | Forte | 80% |  |  |
| 15 | [Iceland](paises/ISL.md) | 80,2 | Forte | 77% |  |  |
| 16 | [Netherlands](paises/NLD.md) | 79,6 | Forte | 80% |  |  |
| 17 | [Portugal](paises/PRT.md) | 79,4 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 18 | [Spain](paises/ESP.md) | 78,8 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 19 | [Croatia](paises/HRV.md) | 78,8 | Forte | 80% |  |  |
| 20 | [Aruba](paises/ABW.md) | 78,4 | Moderado | 50% |  | Dívida pública/PIB acima do limiar e crescente |
| 21 | [Poland](paises/POL.md) | 78,4 | Forte | 78% |  |  |
| 22 | [Slovenia](paises/SVN.md) | 78,4 | Forte | 80% |  |  |
| 23 | [Latvia](paises/LVA.md) | 78,1 | Forte | 80% |  |  |
| 24 | [Finland](paises/FIN.md) | 77,9 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 25 | [Malta](paises/MLT.md) | 77,5 | Forte | 79% |  |  |
| 26 | [Cyprus](paises/CYP.md) | 77,4 | Forte | 80% |  |  |
| 27 | [France](paises/FRA.md) | 77,2 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 28 | [Korea, Rep.](paises/KOR.md) | 77,2 | Forte | 79% |  |  |
| 29 | [Uruguay](paises/URY.md) | 77,0 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 30 | [Italy](paises/ITA.md) | 76,5 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 31 | [Chile](paises/CHL.md) | 76,2 | Forte | 79% |  |  |
| 32 | [Austria](paises/AUT.md) | 76,0 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 33 | [Liechtenstein](paises/LIE.md) | 75,8 | Moderado | 41% |  |  |
| 34 | [Cabo Verde](paises/CPV.md) | 75,7 | Forte | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 35 | [Japan](paises/JPN.md) | 75,3 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 36 | [New Zealand](paises/NZL.md) | 75,2 | Forte | 76% |  |  |
| 37 | [Antigua and Barbuda](paises/ATG.md) | 74,9 | Moderado | 61% |  | Dívida pública/PIB acima do limiar e crescente |
| 38 | [Indonesia](paises/IDN.md) | 74,6 | Moderado | 82% |  | Conflito armado ativo |
| 39 | [Bulgaria](paises/BGR.md) | 74,3 | Moderado | 80% |  |  |
| 40 | [Samoa](paises/WSM.md) | 73,7 | Moderado | 72% |  |  |
| 41 | [Peru](paises/PER.md) | 73,4 | Moderado | 82% |  |  |
| 42 | [United States](paises/USA.md) | 73,0 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 43 | [United Kingdom](paises/GBR.md) | 72,5 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 44 | [San Marino](paises/SMR.md) | 72,3 | Moderado | 58% |  |  |
| 45 | [Luxembourg](paises/LUX.md) | 72,2 | Moderado | 79% |  |  |
| 46 | [Barbados](paises/BRB.md) | 72,0 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 47 | [Belgium](paises/BEL.md) | 71,9 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 48 | [Slovak Republic](paises/SVK.md) | 71,9 | Moderado | 80% |  |  |
| 49 | [Paraguay](paises/PRY.md) | 71,5 | Moderado | 81% |  |  |
| 50 | [Qatar](paises/QAT.md) | 71,1 | Moderado | 71% |  |  |
| 51 | [Albania](paises/ALB.md) | 71,0 | Moderado | 82% |  |  |
| 52 | [Costa Rica](paises/CRI.md) | 71,0 | Moderado | 79% |  |  |
| 53 | [Panama](paises/PAN.md) | 70,9 | Moderado | 78% |  |  |
| 54 | [Singapore](paises/SGP.md) | 70,9 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 55 | [Macao SAR, China](paises/MAC.md) | 70,7 | Moderado | 58% |  |  |
| 56 | [Saudi Arabia](paises/SAU.md) | 70,5 | Moderado | 74% |  |  |
| 57 | [Malaysia](paises/MYS.md) | 70,3 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 58 | [United Arab Emirates](paises/ARE.md) | 70,0 | Moderado | 71% |  |  |
| 59 | [Tonga](paises/TON.md) | 70,0 | Moderado | 74% |  |  |
| 60 | [Mauritius](paises/MUS.md) | 69,2 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 61 | [Mongolia](paises/MNG.md) | 68,0 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 62 | [Oman](paises/OMN.md) | 67,9 | Moderado | 72% |  |  |
| 63 | [Botswana](paises/BWA.md) | 67,8 | Moderado | 81% |  |  |
| 64 | [Brazil](paises/BRA.md) | 67,7 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 65 | [Brunei Darussalam](paises/BRN.md) | 67,3 | Moderado | 67% |  |  |
| 66 | [Viet Nam](paises/VNM.md) | 67,2 | Moderado | 81% |  | Reservas < 2 meses de importações |
| 67 | [Ecuador](paises/ECU.md) | 66,9 | Moderado | 81% |  |  |
| 68 | [Dominican Republic](paises/DOM.md) | 66,4 | Moderado | 83% |  |  |
| 69 | [Tuvalu](paises/TUV.md) | 66,3 | Moderado | 51% |  |  |
| 70 | [Fiji](paises/FJI.md) | 66,2 | Intermédio | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 71 | [Puerto Rico (US)](paises/PRI.md) | 66,2 | Moderado | 53% |  |  |
| 72 | [Trinidad and Tobago](paises/TTO.md) | 66,1 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 73 | [Bhutan](paises/BTN.md) | 65,7 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 74 | [Philippines](paises/PHL.md) | 65,7 | Moderado | 83% |  | Conflito armado ativo |
| 75 | [Greece](paises/GRC.md) | 65,6 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 76 | [South Africa](paises/ZAF.md) | 65,6 | Intermédio | 84% | Dívida pública/PIB acima do limiar e crescente |  |
| 77 | [Montenegro](paises/MNE.md) | 65,4 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 78 | [Belize](paises/BLZ.md) | 65,2 | Moderado | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 79 | [Mexico](paises/MEX.md) | 65,2 | Moderado | 85% |  |  |
| 80 | [Nepal](paises/NPL.md) | 64,9 | Moderado | 80% |  |  |
| 81 | [Marshall Islands](paises/MHL.md) | 64,8 | Moderado | 56% |  |  |
| 82 | [Micronesia, Fed. Sts.](paises/FSM.md) | 64,7 | Moderado | 54% |  |  |
| 83 | [Naoero](paises/NRU.md) | 64,5 | Moderado | 50% |  |  |
| 84 | [Hong Kong SAR, China](paises/HKG.md) | 64,0 | Moderado | 71% |  |  |
| 85 | [Bosnia and Herzegovina](paises/BIH.md) | 63,9 | Moderado | 81% |  |  |
| 86 | [St. Kitts and Nevis](paises/KNA.md) | 63,9 | Moderado | 56% |  |  |
| 87 | [Kuwait](paises/KWT.md) | 63,7 | Moderado | 75% |  |  |
| 88 | [Romania](paises/ROU.md) | 63,7 | Moderado | 80% |  |  |
| 89 | [India](paises/IND.md) | 63,6 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 90 | [Georgia](paises/GEO.md) | 63,4 | Moderado | 83% |  |  |
| 91 | [Argentina](paises/ARG.md) | 63,2 | Intermédio | 82% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 92 | [Vanuatu](paises/VUT.md) | 63,2 | Moderado | 71% |  |  |
| 93 | [Maldives](paises/MDV.md) | 62,9 | Intermédio | 76% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 94 | [Guyana](paises/GUY.md) | 62,8 | Intermédio | 75% | Reservas < 2 meses de importações |  |
| 95 | [Hungary](paises/HUN.md) | 62,8 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 96 | [Kazakhstan](paises/KAZ.md) | 62,7 | Intermédio | 83% | Serviço da dívida/exportações > 40% |  |
| 97 | [Jamaica](paises/JAM.md) | 62,6 | Intermédio | 78% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 98 | [Bahamas, The](paises/BHS.md) | 62,5 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 99 | [China](paises/CHN.md) | 62,2 | Intermédio | 82% | Dívida pública/PIB acima do limiar e crescente | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 100 | [Morocco](paises/MAR.md) | 62,1 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 101 | [Guatemala](paises/GTM.md) | 62,0 | Moderado | 82% |  |  |
| 102 | [Thailand](paises/THA.md) | 62,0 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 103 | [Tajikistan](paises/TJK.md) | 61,6 | Moderado | 80% |  |  |
| 104 | [Moldova](paises/MDA.md) | 61,4 | Moderado | 83% |  |  |
| 105 | [North Macedonia](paises/MKD.md) | 61,4 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 106 | [Serbia](paises/SRB.md) | 61,1 | Moderado | 78% |  |  |
| 107 | [Suriname](paises/SUR.md) | 61,0 | Intermédio | 76% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 108 | [Grenada](paises/GRD.md) | 60,5 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 109 | [St. Vincent and the Grenadines](paises/VCT.md) | 60,4 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 110 | [Cambodia](paises/KHM.md) | 60,0 | Moderado | 80% |  | Conflito armado ativo |
| 111 | [Timor-Leste](paises/TLS.md) | 60,0 | Moderado | 76% |  | Risco bancário: crédito > 10 p.p. do PIB acima da tendência; Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 112 | [Nicaragua](paises/NIC.md) | 59,8 | Moderado | 79% |  |  |
| 113 | [Bahrain](paises/BHR.md) | 59,3 | Crítico | 68% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 114 | [Colombia](paises/COL.md) | 59,3 | Intermédio | 84% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 115 | [Ghana](paises/GHA.md) | 59,2 | Moderado | 81% |  |  |
| 116 | [Solomon Islands](paises/SLB.md) | 59,0 | Moderado | 75% |  |  |
| 117 | [Armenia](paises/ARM.md) | 58,8 | Moderado | 82% |  |  |
| 118 | [Azerbaijan](paises/AZE.md) | 58,7 | Moderado | 82% |  |  |
| 119 | [Lesotho](paises/LSO.md) | 58,7 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 120 | [Uzbekistan](paises/UZB.md) | 58,2 | Moderado | 82% |  |  |
| 121 | [Honduras](paises/HND.md) | 58,0 | Moderado | 82% |  |  |
| 122 | [Kyrgyz Republic](paises/KGZ.md) | 58,0 | Moderado | 82% |  |  |
| 123 | [St. Lucia](paises/LCA.md) | 58,0 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 124 | [Namibia](paises/NAM.md) | 57,9 | Intermédio | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 125 | [Turkiye](paises/TUR.md) | 57,7 | Intermédio | 82% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 126 | [Tunisia](paises/TUN.md) | 57,3 | Intermédio | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 127 | [Russian Federation](paises/RUS.md) | 57,2 | Crítico | 79% | Conflito armado ativo; Default / debt distress |  |
| 128 | [Sri Lanka](paises/LKA.md) | 57,1 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 129 | [Algeria](paises/DZA.md) | 56,0 | Moderado | 81% |  |  |
| 130 | [Belarus](paises/BLR.md) | 55,0 | Intermédio | 78% | Default / debt distress |  |
| 131 | [El Salvador](paises/SLV.md) | 54,8 | Frágil | 83% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 132 | [Kiribati](paises/KIR.md) | 54,6 | Intermédio | 59% |  |  |
| 133 | [Jordan](paises/JOR.md) | 54,3 | Frágil | 80% | Dívida pública/PIB acima do limiar e crescente |  |
| 134 | [Libya](paises/LBY.md) | 52,4 | Intermédio | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 135 | [Cote d'Ivoire](paises/CIV.md) | 52,3 | Intermédio | 79% |  |  |
| 136 | [Senegal](paises/SEN.md) | 52,2 | Frágil | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 137 | [Dominica](paises/DMA.md) | 51,9 | Frágil | 64% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 138 | [Burkina Faso](paises/BFA.md) | 51,0 | Frágil | 76% | Conflito armado ativo |  |
| 139 | [Bolivia](paises/BOL.md) | 50,8 | Crítico | 82% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 140 | [Lao PDR](paises/LAO.md) | 50,7 | Frágil | 73% | Dívida pública/PIB acima do limiar e crescente |  |
| 141 | [Eswatini](paises/SWZ.md) | 50,6 | Frágil | 81% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 142 | [Bangladesh](paises/BGD.md) | 50,3 | Intermédio | 80% |  |  |
| 143 | [Gambia, The](paises/GMB.md) | 50,1 | Intermédio | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 144 | [Papua New Guinea](paises/PNG.md) | 50,0 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 145 | [Mali](paises/MLI.md) | 49,5 | Frágil | 77% | Conflito armado ativo |  |
| 146 | [Sao Tome and Principe](paises/STP.md) | 49,4 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 147 | [Comoros](paises/COM.md) | 49,2 | Intermédio | 77% |  |  |
| 148 | [Djibouti](paises/DJI.md) | 48,5 | Frágil | 73% | Reservas < 2 meses de importações |  |
| 149 | [Tanzania](paises/TZA.md) | 47,7 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 150 | [Kenya](paises/KEN.md) | 47,6 | Frágil | 81% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 151 | [Niger](paises/NER.md) | 47,1 | Intermédio | 76% |  | Conflito armado ativo |
| 152 | [Iran, Islamic Rep.](paises/IRN.md) | 46,6 | Crítico | 71% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 153 | [Rwanda](paises/RWA.md) | 46,6 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 154 | [Zambia](paises/ZMB.md) | 46,6 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 155 | [Chad](paises/TCD.md) | 46,3 | Intermédio | 75% |  |  |
| 156 | [Egypt, Arab Rep.](paises/EGY.md) | 45,9 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 157 | [Iraq](paises/IRQ.md) | 45,9 | Intermédio | 80% |  | Conflito armado ativo |
| 158 | [Venezuela, RB](paises/VEN.md) | 45,1 | Crítico | 59% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 159 | [Mauritania](paises/MRT.md) | 44,3 | Intermédio | 70% |  |  |
| 160 | [Liberia](paises/LBR.md) | 44,2 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 161 | [Nigeria](paises/NGA.md) | 44,2 | Frágil | 80% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 162 | [Myanmar](paises/MMR.md) | 44,1 | Frágil | 66% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 163 | [Uganda](paises/UGA.md) | 43,4 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 164 | [Benin](paises/BEN.md) | 43,0 | Intermédio | 78% |  | Conflito armado ativo |
| 165 | [Pakistan](paises/PAK.md) | 42,7 | Frágil | 82% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 166 | [Gabon](paises/GAB.md) | 42,5 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 167 | [Congo, Dem. Rep.](paises/COD.md) | 42,1 | Crítico | 82% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 168 | [Haiti](paises/HTI.md) | 42,1 | Crítico | 75% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 169 | [Cameroon](paises/CMR.md) | 41,8 | Intermédio | 80% |  | Conflito armado ativo |
| 170 | [Ukraine](paises/UKR.md) | 41,8 | Crítico | 79% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 171 | [Lebanon](paises/LBN.md) | 41,7 | Frágil | 78% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 172 | [Equatorial Guinea](paises/GNQ.md) | 41,2 | Intermédio | 72% |  |  |
| 173 | [Togo](paises/TGO.md) | 40,7 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 174 | [Ethiopia](paises/ETH.md) | 40,6 | Crítico | 77% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 175 | [Madagascar](paises/MDG.md) | 40,6 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 176 | [Central African Republic](paises/CAF.md) | 40,3 | Intermédio | 72% |  | Conflito armado ativo |
| 177 | [Sierra Leone](paises/SLE.md) | 39,8 | Crítico | 76% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 178 | [Burundi](paises/BDI.md) | 38,4 | Crítico | 77% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 179 | [Guinea](paises/GIN.md) | 38,2 | Frágil | 71% | Reservas < 2 meses de importações |  |
| 180 | [Malawi](paises/MWI.md) | 37,5 | Crítico | 73% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 181 | [Zimbabwe](paises/ZWE.md) | 36,9 | Crítico | 75% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 182 | [Congo, Rep.](paises/COG.md) | 34,1 | Frágil | 75% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 183 | [Angola](paises/AGO.md) | 33,6 | Frágil | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 184 | [Guinea-Bissau](paises/GNB.md) | 31,8 | Frágil | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 185 | [Afghanistan](paises/AFG.md) | 30,7 | Frágil | 64% |  | Conflito armado ativo |
| 186 | [Mozambique](paises/MOZ.md) | 30,5 | Crítico | 79% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 187 | [South Sudan](paises/SSD.md) | 30,3 | Crítico | 62% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 188 | [Sudan](paises/SDN.md) | 24,3 | Crítico | 62% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 189 | [Yemen, Rep.](paises/YEM.md) | 23,8 | Crítico | 58% |  | Conflito armado ativo |

## Sem dados suficientes (28)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Monaco, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
