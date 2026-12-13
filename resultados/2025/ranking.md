# Ranking automático — ano de referência 2025 (método v7.6)

Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**

**Distribuição:** Forte 32 · Moderado 79 · Intermédio 42 · Frágil 19 · Crítico 17 (com duas saídas conta a pior)

- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.
- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano (BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.
- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar mostram-se as duas saídas (funcional / não funcional).
- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.

| # | País | Score | Classe | Fit share | Vetos | Alertas |
|---|---|---|---|---|---|---|
| 1 | [Denmark](paises/DNK.md) | 88,7 | Forte | 79% |  |  |
| 2 | [Ireland](paises/IRL.md) | 86,5 | Forte | 80% |  |  |
| 3 | [Czechia](paises/CZE.md) | 86,4 | Forte | 80% |  |  |
| 4 | [Lithuania](paises/LTU.md) | 85,8 | Forte | 81% |  |  |
| 5 | [Sweden](paises/SWE.md) | 84,5 | Forte | 79% |  |  |
| 6 | [Australia](paises/AUS.md) | 83,7 | Forte | 79% |  |  |
| 7 | [Seychelles](paises/SYC.md) | 83,3 | Forte | 69% |  |  |
| 8 | [Switzerland](paises/CHE.md) | 82,9 | Forte | 79% |  |  |
| 9 | [Andorra](paises/AND.md) | 82,3 | Moderado | 57% |  |  |
| 10 | [Canada](paises/CAN.md) | 82,0 | Forte | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 11 | [Norway](paises/NOR.md) | 81,8 | Forte | 81% |  |  |
| 12 | [Estonia](paises/EST.md) | 81,5 | Forte | 80% |  |  |
| 13 | [Israel](paises/ISR.md) | 80,4 | Moderado / Intermédio | 78% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 14 | [Germany](paises/DEU.md) | 80,3 | Forte | 80% |  |  |
| 15 | [Iceland](paises/ISL.md) | 80,2 | Forte | 77% |  |  |
| 16 | [Netherlands](paises/NLD.md) | 79,8 | Forte | 80% |  |  |
| 17 | [Croatia](paises/HRV.md) | 79,6 | Forte | 80% |  |  |
| 18 | [Portugal](paises/PRT.md) | 79,4 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 19 | [Spain](paises/ESP.md) | 78,8 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 20 | [Finland](paises/FIN.md) | 78,5 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 21 | [Poland](paises/POL.md) | 78,5 | Forte | 79% |  |  |
| 22 | [Slovenia](paises/SVN.md) | 78,4 | Forte | 80% |  |  |
| 23 | [Malta](paises/MLT.md) | 78,2 | Forte | 79% |  |  |
| 24 | [Aruba](paises/ABW.md) | 78,1 | Moderado | 50% |  | Dívida pública/PIB acima do limiar e crescente |
| 25 | [Latvia](paises/LVA.md) | 78,0 | Forte | 80% |  |  |
| 26 | [Cyprus](paises/CYP.md) | 77,4 | Forte | 80% |  |  |
| 27 | [Korea, Rep.](paises/KOR.md) | 77,1 | Forte | 79% |  |  |
| 28 | [Uruguay](paises/URY.md) | 77,0 | Forte | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 29 | [France](paises/FRA.md) | 76,6 | Forte | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 30 | [Italy](paises/ITA.md) | 76,5 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 31 | [Liechtenstein](paises/LIE.md) | 76,2 | Moderado | 41% |  |  |
| 32 | [Austria](paises/AUT.md) | 76,1 | Forte | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 33 | [Chile](paises/CHL.md) | 76,1 | Forte | 79% |  |  |
| 34 | [Cabo Verde](paises/CPV.md) | 75,7 | Forte | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 35 | [Japan](paises/JPN.md) | 75,4 | Forte | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 36 | [New Zealand](paises/NZL.md) | 75,4 | Forte | 77% |  |  |
| 37 | [Bulgaria](paises/BGR.md) | 74,9 | Moderado | 80% |  |  |
| 38 | [Antigua and Barbuda](paises/ATG.md) | 74,8 | Moderado | 61% |  | Dívida pública/PIB acima do limiar e crescente |
| 39 | [Indonesia](paises/IDN.md) | 74,8 | Moderado | 82% |  | Conflito armado ativo |
| 40 | [Samoa](paises/WSM.md) | 74,6 | Moderado | 72% |  |  |
| 41 | [Peru](paises/PER.md) | 73,6 | Moderado | 82% |  |  |
| 42 | [United Kingdom](paises/GBR.md) | 73,4 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 43 | [United States](paises/USA.md) | 73,0 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 44 | [Barbados](paises/BRB.md) | 72,7 | Moderado | 62% |  | Dívida pública/PIB acima do limiar e crescente |
| 45 | [San Marino](paises/SMR.md) | 72,4 | Moderado | 58% |  |  |
| 46 | [Luxembourg](paises/LUX.md) | 72,3 | Moderado | 79% |  |  |
| 47 | [Belgium](paises/BEL.md) | 71,9 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 48 | [Slovak Republic](paises/SVK.md) | 71,8 | Moderado | 79% |  |  |
| 49 | [Albania](paises/ALB.md) | 71,7 | Moderado | 82% |  |  |
| 50 | [Paraguay](paises/PRY.md) | 71,6 | Moderado | 81% |  |  |
| 51 | [Costa Rica](paises/CRI.md) | 71,0 | Moderado | 79% |  |  |
| 52 | [Panama](paises/PAN.md) | 70,9 | Moderado | 78% |  |  |
| 53 | [Qatar](paises/QAT.md) | 70,9 | Moderado | 71% |  |  |
| 54 | [Macao SAR, China](paises/MAC.md) | 70,8 | Moderado | 58% |  |  |
| 55 | [Tonga](paises/TON.md) | 70,7 | Moderado | 73% |  |  |
| 56 | [Saudi Arabia](paises/SAU.md) | 70,5 | Moderado | 74% |  |  |
| 57 | [Singapore](paises/SGP.md) | 70,2 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 58 | [Malaysia](paises/MYS.md) | 70,1 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 59 | [United Arab Emirates](paises/ARE.md) | 70,0 | Moderado | 71% |  |  |
| 60 | [Mauritius](paises/MUS.md) | 69,9 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 61 | [Mongolia](paises/MNG.md) | 68,1 | Moderado | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 62 | [Oman](paises/OMN.md) | 67,8 | Moderado | 72% |  |  |
| 63 | [Brazil](paises/BRA.md) | 67,7 | Moderado | 84% |  | Dívida pública/PIB acima do limiar e crescente; Serviço da dívida/exportações > 40% |
| 64 | [Botswana](paises/BWA.md) | 67,6 | Moderado | 81% |  |  |
| 65 | [Brunei Darussalam](paises/BRN.md) | 67,2 | Moderado | 67% |  |  |
| 66 | [Viet Nam](paises/VNM.md) | 67,1 | Moderado | 81% |  | Reservas < 2 meses de importações |
| 67 | [Ecuador](paises/ECU.md) | 67,0 | Moderado | 81% |  |  |
| 68 | [Dominican Republic](paises/DOM.md) | 66,5 | Moderado | 83% |  |  |
| 69 | [Fiji](paises/FJI.md) | 66,4 | Intermédio | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 70 | [Puerto Rico (US)](paises/PRI.md) | 66,4 | Moderado | 54% |  |  |
| 71 | [Philippines](paises/PHL.md) | 66,2 | Moderado | 83% |  | Conflito armado ativo |
| 72 | [Tuvalu](paises/TUV.md) | 66,0 | Moderado | 51% |  |  |
| 73 | [Micronesia, Fed. Sts.](paises/FSM.md) | 65,9 | Moderado | 53% |  |  |
| 74 | [Mexico](paises/MEX.md) | 65,9 | Moderado | 85% |  |  |
| 75 | [Bhutan](paises/BTN.md) | 65,8 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 76 | [Montenegro](paises/MNE.md) | 65,8 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 77 | [Trinidad and Tobago](paises/TTO.md) | 65,6 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 78 | [South Africa](paises/ZAF.md) | 65,6 | Intermédio | 84% | Dívida pública/PIB acima do limiar e crescente |  |
| 79 | [Greece](paises/GRC.md) | 65,5 | Moderado | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 80 | [Belize](paises/BLZ.md) | 65,4 | Moderado | 72% |  | Dívida pública/PIB acima do limiar e crescente |
| 81 | [Nepal](paises/NPL.md) | 65,0 | Moderado | 80% |  |  |
| 82 | [Marshall Islands](paises/MHL.md) | 64,8 | Moderado | 57% |  |  |
| 83 | [Kuwait](paises/KWT.md) | 64,5 | Moderado | 74% |  |  |
| 84 | [Bosnia and Herzegovina](paises/BIH.md) | 64,3 | Moderado | 81% |  |  |
| 85 | [Hong Kong SAR, China](paises/HKG.md) | 64,2 | Moderado | 71% |  |  |
| 86 | [Romania](paises/ROU.md) | 64,0 | Moderado | 80% |  |  |
| 87 | [Argentina](paises/ARG.md) | 63,9 | Intermédio | 82% | Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 88 | [Naoero](paises/NRU.md) | 63,8 | Moderado | 49% |  |  |
| 89 | [St. Kitts and Nevis](paises/KNA.md) | 63,7 | Moderado | 56% |  |  |
| 90 | [India](paises/IND.md) | 63,6 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 91 | [Vanuatu](paises/VUT.md) | 63,5 | Moderado | 71% |  |  |
| 92 | [Georgia](paises/GEO.md) | 63,3 | Moderado | 83% |  |  |
| 93 | [Bahamas, The](paises/BHS.md) | 63,1 | Moderado | 65% |  | Dívida pública/PIB acima do limiar e crescente |
| 94 | [Guyana](paises/GUY.md) | 63,0 | Intermédio | 75% | Reservas < 2 meses de importações |  |
| 95 | [Hungary](paises/HUN.md) | 62,8 | Moderado | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 96 | [Maldives](paises/MDV.md) | 62,8 | Intermédio | 76% | Reservas < 2 meses de importações | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 97 | [Jamaica](paises/JAM.md) | 62,7 | Intermédio | 78% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 98 | [Kazakhstan](paises/KAZ.md) | 62,7 | Intermédio | 83% | Serviço da dívida/exportações > 40% |  |
| 99 | [China](paises/CHN.md) | 62,3 | Intermédio | 82% | Dívida pública/PIB acima do limiar e crescente | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 100 | [Guatemala](paises/GTM.md) | 62,2 | Moderado | 82% |  |  |
| 101 | [Thailand](paises/THA.md) | 62,2 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 102 | [Morocco](paises/MAR.md) | 62,1 | Moderado | 82% |  | Dívida pública/PIB acima do limiar e crescente |
| 103 | [Moldova](paises/MDA.md) | 62,0 | Moderado | 83% |  |  |
| 104 | [North Macedonia](paises/MKD.md) | 61,5 | Moderado | 83% |  | Dívida pública/PIB acima do limiar e crescente |
| 105 | [Tajikistan](paises/TJK.md) | 61,5 | Moderado | 80% |  |  |
| 106 | [Suriname](paises/SUR.md) | 61,3 | Intermédio | 76% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 107 | [Serbia](paises/SRB.md) | 61,2 | Moderado | 78% |  |  |
| 108 | [Grenada](paises/GRD.md) | 60,6 | Moderado | 66% |  | Dívida pública/PIB acima do limiar e crescente |
| 109 | [Timor-Leste](paises/TLS.md) | 60,4 | Moderado | 76% |  | Risco bancário: crédito > 10 p.p. do PIB acima da tendência; Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 110 | [Cambodia](paises/KHM.md) | 60,3 | Moderado | 80% |  | Conflito armado ativo |
| 111 | [St. Vincent and the Grenadines](paises/VCT.md) | 60,3 | Intermédio | 70% | Dívida pública/PIB acima do limiar e crescente |  |
| 112 | [Nicaragua](paises/NIC.md) | 60,0 | Moderado | 79% |  |  |
| 113 | [Bahrain](paises/BHR.md) | 59,6 | Crítico | 68% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 114 | [Solomon Islands](paises/SLB.md) | 59,6 | Moderado | 75% |  |  |
| 115 | [Ghana](paises/GHA.md) | 59,5 | Moderado | 81% |  |  |
| 116 | [Colombia](paises/COL.md) | 59,3 | Intermédio | 84% | Serviço da dívida/exportações > 40% | Conflito armado ativo |
| 117 | [Lesotho](paises/LSO.md) | 59,2 | Moderado | 79% |  | Dívida pública/PIB acima do limiar e crescente |
| 118 | [Azerbaijan](paises/AZE.md) | 58,7 | Moderado | 82% |  |  |
| 119 | [Armenia](paises/ARM.md) | 58,6 | Moderado | 82% |  |  |
| 120 | [Honduras](paises/HND.md) | 58,5 | Moderado | 82% |  |  |
| 121 | [Namibia](paises/NAM.md) | 58,5 | Intermédio | 77% | Dívida pública/PIB acima do limiar e crescente |  |
| 122 | [Uzbekistan](paises/UZB.md) | 58,1 | Moderado | 82% |  |  |
| 123 | [Kyrgyz Republic](paises/KGZ.md) | 58,0 | Moderado | 82% |  |  |
| 124 | [Turkiye](paises/TUR.md) | 57,8 | Intermédio | 82% | Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 125 | [St. Lucia](paises/LCA.md) | 57,7 | Moderado | 68% |  | Dívida pública/PIB acima do limiar e crescente |
| 126 | [Sri Lanka](paises/LKA.md) | 57,3 | Moderado | 77% |  | Dívida pública/PIB acima do limiar e crescente |
| 127 | [Russian Federation](paises/RUS.md) | 57,2 | Crítico | 79% | Conflito armado ativo; Default / debt distress |  |
| 128 | [Tunisia](paises/TUN.md) | 57,2 | Intermédio | 81% | Dívida pública/PIB acima do limiar e crescente |  |
| 129 | [Algeria](paises/DZA.md) | 55,5 | Moderado | 81% |  |  |
| 130 | [El Salvador](paises/SLV.md) | 55,1 | Intermédio | 83% | Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente |
| 131 | [Belarus](paises/BLR.md) | 54,9 | Frágil | 78% | Default / debt distress |  |
| 132 | [Kiribati](paises/KIR.md) | 54,9 | Intermédio | 59% |  |  |
| 133 | [Jordan](paises/JOR.md) | 53,9 | Frágil | 80% | Dívida pública/PIB acima do limiar e crescente |  |
| 134 | [Senegal](paises/SEN.md) | 52,6 | Frágil | 79% | Dívida pública/PIB acima do limiar e crescente |  |
| 135 | [Cote d'Ivoire](paises/CIV.md) | 52,5 | Intermédio | 79% |  |  |
| 136 | [Libya](paises/LBY.md) | 52,2 | Intermédio | 69% |  | Dívida pública/PIB acima do limiar e crescente |
| 137 | [Dominica](paises/DMA.md) | 51,9 | Frágil | 64% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 138 | [Bolivia](paises/BOL.md) | 51,1 | Crítico | 82% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |  |
| 139 | [Lao PDR](paises/LAO.md) | 51,1 | Frágil | 73% | Dívida pública/PIB acima do limiar e crescente |  |
| 140 | [Burkina Faso](paises/BFA.md) | 50,9 | Frágil | 76% | Conflito armado ativo |  |
| 141 | [Eswatini](paises/SWZ.md) | 50,8 | Frágil | 80% | Reservas < 2 meses de importações | Reservas < 2 meses de importações |
| 142 | [Papua New Guinea](paises/PNG.md) | 50,5 | Intermédio | 76% |  | Dívida pública/PIB acima do limiar e crescente |
| 143 | [Bangladesh](paises/BGD.md) | 50,3 | Intermédio | 80% |  |  |
| 144 | [Comoros](paises/COM.md) | 50,0 | Intermédio | 77% |  |  |
| 145 | [Gambia, The](paises/GMB.md) | 49,9 | Intermédio | 78% |  | Dívida pública/PIB acima do limiar e crescente |
| 146 | [Sao Tome and Principe](paises/STP.md) | 49,8 | Intermédio | 75% |  | Dívida pública/PIB acima do limiar e crescente |
| 147 | [Mali](paises/MLI.md) | 49,7 | Frágil | 77% | Conflito armado ativo |  |
| 148 | [Djibouti](paises/DJI.md) | 48,8 | Frágil | 73% | Reservas < 2 meses de importações |  |
| 149 | [Tanzania](paises/TZA.md) | 47,8 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 150 | [Kenya](paises/KEN.md) | 47,6 | Frágil | 81% | Dívida pública/PIB acima do limiar e crescente | Conflito armado ativo |
| 151 | [Rwanda](paises/RWA.md) | 47,2 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 152 | [Niger](paises/NER.md) | 47,1 | Intermédio | 76% |  | Conflito armado ativo |
| 153 | [Zambia](paises/ZMB.md) | 46,8 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 154 | [Iran, Islamic Rep.](paises/IRN.md) | 46,5 | Crítico | 71% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 155 | [Chad](paises/TCD.md) | 46,4 | Intermédio | 75% |  |  |
| 156 | [Iraq](paises/IRQ.md) | 45,6 | Intermédio | 80% |  | Conflito armado ativo |
| 157 | [Venezuela, RB](paises/VEN.md) | 45,6 | Crítico | 59% | Default / debt distress; Inflação > 25% ou deflação persistente com recessão |  |
| 158 | [Egypt, Arab Rep.](paises/EGY.md) | 45,2 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 159 | [Myanmar](paises/MMR.md) | 44,6 | Frágil | 66% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 160 | [Nigeria](paises/NGA.md) | 44,4 | Frágil | 80% | Conflito armado ativo | Inflação > 25% ou deflação persistente com recessão |
| 161 | [Liberia](paises/LBR.md) | 44,3 | Intermédio | 72% |  | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações |
| 162 | [Mauritania](paises/MRT.md) | 44,1 | Intermédio | 70% |  |  |
| 163 | [Uganda](paises/UGA.md) | 43,5 | Intermédio | 81% |  | Dívida pública/PIB acima do limiar e crescente |
| 164 | [Benin](paises/BEN.md) | 43,2 | Intermédio | 78% |  | Conflito armado ativo |
| 165 | [Gabon](paises/GAB.md) | 42,9 | Intermédio | 74% |  | Dívida pública/PIB acima do limiar e crescente |
| 166 | [Pakistan](paises/PAK.md) | 42,9 | Frágil | 82% | Conflito armado ativo | Dívida pública/PIB acima do limiar e crescente |
| 167 | [Haiti](paises/HTI.md) | 42,2 | Crítico | 75% | Conflito armado ativo; Inflação > 25% ou deflação persistente com recessão |  |
| 168 | [Congo, Dem. Rep.](paises/COD.md) | 42,1 | Crítico | 82% | Conflito armado ativo; Reservas < 2 meses de importações |  |
| 169 | [Cameroon](paises/CMR.md) | 42,0 | Intermédio | 80% |  | Conflito armado ativo |
| 170 | [Lebanon](paises/LBN.md) | 41,9 | Frágil | 78% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 171 | [Ukraine](paises/UKR.md) | 41,6 | Crítico | 79% | Conflito armado ativo; Default / debt distress; Dívida pública/PIB acima do limiar e crescente |  |
| 172 | [Equatorial Guinea](paises/GNQ.md) | 41,3 | Intermédio | 71% |  |  |
| 173 | [Ethiopia](paises/ETH.md) | 40,7 | Crítico | 76% | Conflito armado ativo; Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp |  |
| 174 | [Madagascar](paises/MDG.md) | 40,7 | Intermédio | 80% |  | Dívida pública/PIB acima do limiar e crescente |
| 175 | [Togo](paises/TGO.md) | 40,6 | Intermédio | 73% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 176 | [Central African Republic](paises/CAF.md) | 40,3 | Intermédio | 72% |  | Conflito armado ativo |
| 177 | [Sierra Leone](paises/SLE.md) | 39,2 | Crítico | 75% | Default / debt distress; Reservas < 2 meses de importações; EMP > 2 dp | Dívida pública/PIB acima do limiar e crescente |
| 178 | [Burundi](paises/BDI.md) | 38,6 | Crítico | 77% | Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão; EMP > 2 dp | Crédito a subir depressa: > 20 p.p. do PIB em 5 anos |
| 179 | [Guinea](paises/GIN.md) | 38,5 | Frágil | 71% | Reservas < 2 meses de importações |  |
| 180 | [Malawi](paises/MWI.md) | 37,6 | Crítico | 73% | Default / debt distress; Dívida pública/PIB acima do limiar e crescente; Inflação > 25% ou deflação persistente com recessão |  |
| 181 | [Zimbabwe](paises/ZWE.md) | 36,7 | Crítico | 75% | Default / debt distress; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão |  |
| 182 | [Congo, Rep.](paises/COG.md) | 34,4 | Frágil | 74% | Default / debt distress | Dívida pública/PIB acima do limiar e crescente |
| 183 | [Angola](paises/AGO.md) | 33,8 | Frágil | 81% |  | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 184 | [Guinea-Bissau](paises/GNB.md) | 31,6 | Frágil | 73% |  | Dívida pública/PIB acima do limiar e crescente |
| 185 | [Mozambique](paises/MOZ.md) | 30,7 | Crítico | 79% | Default / debt distress; Serviço da dívida/exportações > 40% | Dívida pública/PIB acima do limiar e crescente; Conflito armado ativo |
| 186 | [Afghanistan](paises/AFG.md) | 30,6 | Frágil | 64% |  | Conflito armado ativo |
| 187 | [South Sudan](paises/SSD.md) | 30,4 | Crítico | 62% | Dívida pública/PIB acima do limiar e crescente; Reservas < 2 meses de importações; Inflação > 25% ou deflação persistente com recessão | Conflito armado ativo |
| 188 | [Sudan](paises/SDN.md) | 24,4 | Crítico | 62% | Conflito armado ativo; Default / debt distress; Inflação > 25% ou deflação persistente com recessão | Dívida pública/PIB acima do limiar e crescente |
| 189 | [Yemen, Rep.](paises/YEM.md) | 24,2 | Crítico | 58% |  | Conflito armado ativo |

## Sem dados suficientes (28)

American Samoa, Bermuda, British Virgin Islands, Cayman Islands, Channel Islands, Cuba, Curacao, Eritrea, Faroe Islands, French Polynesia, Gibraltar, Greenland, Guam, Isle of Man, Korea, Dem. People's Rep., Kosovo, Monaco, New Caledonia, Northern Mariana Islands, Palau, Sint Maarten (Dutch part), Somalia, Fed. Rep., St. Martin (French part), Syrian Arab Republic, Turkmenistan, Turks and Caicos Islands, Virgin Islands (U.S.), West Bank and Gaza
