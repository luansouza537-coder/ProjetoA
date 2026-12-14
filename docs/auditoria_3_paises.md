# Auditoria de três países: Brasil, Noruega e Malaui

Dezembro de 2026, método v8.1 (congelado). Pergunta: a nota distingue prosperidade, pobreza, estabilidade e
vulnerabilidade sem dar classificações enganosas? Conferimos cada indicador fraco ou estranho dos três países com a
fonte e com o que se sabe do país.

## Resultado

| | Brasil | Noruega | Malaui |
|---|---|---|---|
| Nota e classe | 70 · Moderado | 82 · Forte | 39 · Crítico (pela nota seria Frágil) |
| Economia e finanças / sociedade e instituições | 73 / 67 | 79 / 84 | 34 / 43 |
| Área mais fraca | Governança e justiça (32) | População (23) | Preços, moeda e bancos (21) |
| Alertas | Dívida pública e serviço da dívida perto do limite | Risco bancário alto | Calote, inflação de 28%, dívida de 97% do PIB e subindo |

**Conclusão: as três classes são defensáveis.** O Malaui está em calote, com inflação acima de 25% e dívida subindo, e
aparece como o mais frágil. A Noruega aparece como Forte. O Brasil fica no meio, segurado pela governança fraca
(homicídios, Estado de direito, corrupção), e não pela economia. As “duas leituras” separam bem estabilidade econômica e
desenvolvimento social nos três casos.

Mas a auditoria encontrou cinco pontos em que um número é enganoso ou a regra é discutível.

## O que parecia errado e está certo

- **Malaui, serviço da dívida externa de 11% das exportações com nota 0.** É de propósito (regra da v7.2): um país em
  calote paga pouco porque não está pagando, por isso o indicador fica com a nota mínima enquanto o calote durar.
- **Brasil, serviço da dívida de 39% das exportações.** Bate com a fonte (Banco Mundial). Inclui a dívida externa das
  empresas, não só a do governo.
- **Noruega, risco bancário alto (54 em 100).** A dívida das famílias norueguesas é das mais altas do mundo; o FMI
  aponta o mesmo risco.

## O que estava enganoso e foi corrigido agora (sem mudar notas)

1. **Valor estimado sem o dado próprio ao lado.** A pobreza do Malaui aparecia como 42,1% — estimativa a partir dos
   vizinhos. O último dado do próprio Malaui é **75,4% (2019)**, antigo demais para entrar na nota. A nota não muda
   (as duas dão 0), mas o número enganava. Agora todo valor estimado mostra ao lado o último dado do próprio país.
2. **A promessa de que estimar “não dá vantagem”.** Não é sempre verdade: em 27 países, o dado próprio antigo é pior do
   que a estimativa (exemplo: a desigualdade da Namíbia, Gini 0,59 em 2015, contra 0,385 estimado). O efeito na nota é
   pequeno (menos de 1 ponto, porque esses indicadores pesam pouco), mas o texto do site agora diz isso.

## O que fica para a v9 (muda a fórmula; não se aplica enquanto a v8.1 estiver congelada)

1. **População penaliza o envelhecimento.** A Noruega tem 23 em “População” e o Malaui 59, porque 19% de idosos dá
   nota 0 e uma população jovem dá nota alta. No teste histórico, esta área não antecipa crises (AUC 0,48), e tirá-la da
   nota não muda a previsão (0,716 → 0,715 para calote ou desvalorização). Ela só mede um julgamento de valor: tirá-la
   daria cerca de +6 pontos aos países ricos e envelhecidos (Noruega, Japão, Alemanha, Itália, Coreia) e −1 a −2 aos
   pobres e jovens. **Hipótese v9:** mostrar a demografia como sinal de longo prazo, ao lado da nota, sem contar para ela
   (era a proposta do rascunho v7.1).
2. **O fundo soberano não conta.** A posição externa da Noruega é das mais fortes do mundo, mas a área “Relações com o
   exterior” dá 69 (menos do que o Brasil, 75): exportar petróleo pesa contra, e o fundo de mais de 1,5 trilhão de
   dólares não entra (o indicador previsto, “SSFSSR”, ficou sem definição). **Hipótese v9:** usar a posição de
   investimento internacional líquida (FMI) no lugar do indicador pendente.
3. **Estimativa melhor do que o dado próprio.** **Hipótese v9:** quando o país tem um dado próprio antigo, usar o pior
   entre esse dado e a estimativa dos vizinhos.
4. **Juros reais do Brasil de 37%.** O método usa a taxa média dos empréstimos bancários (Banco Mundial) no lugar da
   taxa do banco central, que não tem fonte automática. No Brasil, onde o crédito ao consumidor é caríssimo, a diferença
   é enorme (a Selic real anda perto de 10%). Aqui não muda a nota (as duas dão 0), mas noutros países pode mudar.
   **Hipótese v9:** taxa do banco central (FMI, International Financial Statistics) com a taxa bancária só como recurso.

Cada hipótese tem de ser testada com os anos de 2005 a 2021 antes de entrar, e a v8.1 continua a ser calculada ao lado
até o fim do [teste com anos novos](teste_futuro.md).

## Regra nova: quando as fontes discordam sobre um calote

Achada nesta revisão: a Serra Leoa (atrasos a credores privados de ~2,2% do PIB) estava em calote e a Tanzânia (~2,3%,
segundo o Banco Mundial) não. A diferença vem da fonte, e passa a ser uma regra escrita (README, “Base de eventos”): a
base Bank of Canada / Bank of England define o calote; as outras fontes só confirmam ou encerram casos que ela já
registra, e não criam calotes novos. A única exceção é um calote público de títulos (rating “SD” ou “RD”).
