# MDu · Triagem local de inscrições CSV

Protótipo Python para organizar arquivos CSV de inscrições com regras verificáveis e encaminhar exceções para revisão humana.

## Demonstração

O exemplo contém somente registros fictícios. Com Python 3, na pasta do projeto:

```powershell
python organizar.py exemplo-ficticio.csv --saida resultado-demo
```

O programa gera `prontos.csv`, `revisar.csv`, `duplicados.csv` e `relatorio.json`. A pasta de saída precisa ainda não existir. Os arquivos de entrada não são alterados.

Para executar a suíte já existente:

```powershell
python -m unittest -v test_organizar
```

## O que o protótipo faz

- Lê de um a três arquivos CSV UTF-8 com o cabeçalho `nome,email,oferta,status`.
- Aplica validações de campos e listas de opções definidas no código.
- Identifica repetições pela combinação email + oferta, preservando cada ocorrência.
- Registra motivo de revisão, linha de origem e hash SHA-256 dos arquivos de entrada.
- Escapa células que poderiam ser interpretadas como fórmula ao abrir CSV.

## Limites

É uma demonstração local de esquema fixo, não um importador universal nem um agente autônomo. Não usa modelo de IA, internet, contas ou integrações; não envia mensagens e não confirma existência de email, consentimento, pagamento ou matrícula. `confirmado` é apenas um rótulo da entrada. Duplicatas e inconsistências pedem decisão humana.

O arquivo de exemplo é sintético. Não use dados pessoais reais nesta demonstração pública. Antes de uma adaptação comercial, devem ser definidos e aprovados escopo, regras, proteção dos dados, ambiente de execução e critérios de aceite com o cliente.

## Evidência

Este código foi extraído do protótipo pessoal MDu já existente e organizado para consulta pública. A suíte foi executada anteriormente com cenários sintéticos, incluindo três arquivos e o limite de registros; essa referência não constitui benchmark de produção nem experiência de cliente. Esta publicação não declara uma nova execução dos testes.

Desenvolvido por Matheus Duarte com apoio de IA.

