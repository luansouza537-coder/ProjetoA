# Alterações da v7.6 (face à v7.5)

**Motivo.** Testei os dados que existem nas fontes abertas e ainda não estavam no método. Para entrar na nota, um
dado tinha de medir o que diz medir, cobrir muitos países e não repetir outro indicador. O teste empírico foi a
crise nos 3 anos seguintes, 1995–2021. Configuração: `config/v7.6.yaml`.

## Entram na nota

| Dado | Fonte | Onde entra | Porquê |
|---|---|---|---|
| Qualidade das estatísticas (SPI, 0–100) | Banco Mundial `IQ.SPI.OVRL`, 188 países | F1, no lugar do PEFA (que não tinha fonte aberta), como substituição; verde 80, vermelho 50 | Mede a capacidade do Estado de medir o que faz e diz quanto se pode confiar nos outros números. Andorra tem 45, a Dinamarca 95. |
| Juros da dívida em % da receita, governo central | Banco Mundial `GC.XPN.INTP.RV.ZS` | C, como recurso quando o FMI não tem o dado ou o seu último dado tem 2+ anos a menos | Correlação de 0,93 com o dado do FMI onde há os dois; AUC de 0,70 para defaults. Ganham o dado Nauru, Samoa, Singapura e Somália. |

O mecanismo é geral: `alternativa` em `pipeline/fontes.yaml` e `usar_alternativas` na configuração.

## Testados e deixados de fora da nota

- **Reservas líquidas dos bancos (% dos ativos).** Baixas antes de crises bancárias (mediana de 9% contra 17%), mas
  por uma razão errada: os bancos dos países ricos financiam-se nos mercados e têm pouca liquidez parada (Dinamarca
  4%, Nigéria 55%). Na nota, premiariam os sistemas bancários pouco desenvolvidos.
- **Dívida privada total (FMI).** Repete o crédito privado: AUC de 0,77 para crises bancárias nos dois casos.
- **Diferença entre juros de empréstimos e de depósitos.** Sinal fraco (AUC de 0,58–0,63).

Ficam como **contexto** nas fichas e nas descargas, sem entrar na nota, com mais 13 séries: massa monetária,
poupança, rendas de recursos naturais, ajuda externa, exportações de alta tecnologia, bolsa, adultos com conta
bancária, crianças que não sabem ler aos 10 anos, desnutrição crónica, rendimento dos 10% mais ricos, poluição do
ar, stress hídrico e energia renovável.

## Efeito em 2025

- As notas mudam entre −1,3 e +1,9 pontos (média +0,3). O fit share médio passa de 69,0% para 69,8%.
- Andorra desce de 83,6 para 82,3: as suas estatísticas são fracas (SPI 45).
- Mudam de classe:
  - Kiribati: Moderado → Intermédio;
  - El Salvador: Frágil → Intermédio;
  - Nauru: passa a ter classe (Moderado, com «dados limitados»), porque ganha um dado fiscal.
- **Backtest:** AUC de 0,75 para default (igual), 0,72 para crise cambial (0,71) e 0,72 para default ou cambial
  (igual). O SPI só existe desde 2016, por isso pesa pouco no backtest.

## Reprodutibilidade

Todas as versões anteriores têm `pefa` em `ignorar_dados` e não usam a alternativa dos juros. O backtest da v7.5
dá um resultado idêntico ao de antes.
