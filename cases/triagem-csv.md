# Triagem local de inscrições CSV

**Contexto:** protótipo pessoal MDu desenvolvido com apoio de IA. Demonstração local com registros fictícios.

## Problema

Arquivos de inscrição podem chegar com campos incompletos, valores fora das opções esperadas e registros repetidos. A rotina precisa separar esses casos sem apagar ocorrências nem apresentar um rótulo como confirmação financeira.

## Solução implementada

Um programa Python de linha de comando lê de um a três CSVs com esquema fixo e classifica cada linha em três saídas: pronta, para revisão ou duplicada. As regras verificam nome, formato básico do email, oferta e status; duplicidade é identificada por email + oferta. O resultado guarda a origem, número da linha, motivo e hash SHA-256 dos arquivos de entrada.

Os arquivos originais não são alterados. Saídas são criadas em uma nova pasta; se ela já existir, o programa recusa continuar para evitar sobrescrever resultados anteriores. Células que podem ser interpretadas como fórmulas recebem proteção na exportação.

## Evidência e estágio

O exemplo público tem oito linhas sintéticas. Na verificação anterior do protótipo, cenários sintéticos com três arquivos e 5.000 registros passaram; a entrada com 5.001 foi rejeitada. Esses resultados são evidência histórica do protótipo, sem nova execução declarada nesta publicação e sem benchmark de produção.

## Limites

O sistema aplica regras determinísticas; não usa modelo de IA nem opera como agente autônomo. Não acessa internet ou contas, não envia mensagens e não verifica existência de email, consentimento, matrícula ou pagamento. O valor `confirmado` é apenas texto recebido na entrada. Duplicatas permanecem disponíveis para decisão humana.

É um exemplo de esquema fixo, não um importador universal. Dados reais de clientes não pertencem ao repositório público. Uma adaptação comercial requer acordo sobre regras, ambiente, proteção de dados e critérios de aceite.

## Acesso ao projeto

Código, instruções, testes existentes e CSV fictício estão em [projetos/triagem-csv-mdu](../projetos/triagem-csv-mdu/README.md).

**Tecnologias:** Python padrão, CSV e JSON.
