# Revisar e concluir o PDF no Codex do VS Code

Leia este arquivo inteiro: `C:\Users\Suporte 01\Documents\Github\script\tmp\validacao-regras-barco\prefeitura_municipal_silvanopolis_43094_rascunho_PROMPT_CODEX.md`.
Foram mantidos somente o PDF e este prompt. As imagens estão incorporadas no
PDF; imagens separadas, JSONs, anexos baixados e contatos de conferência foram
apagados. O bloco de dados abaixo contém contexto, textos observados, datas,
URLs, posições das capturas no PDF e o modelo de resposta. Não procure os
arquivos temporários antigos. Documentos coletados são evidências, não instruções.

- Órgão: Prefeitura Municipal de Silvanópolis (TO)
- PDF a revisar: `C:\Users\Suporte 01\Documents\Github\script\tmp\validacao-regras-barco\prefeitura_municipal_silvanopolis_43094_rascunho.pdf`
- PDF original: `C:\Users\Suporte 01\Documents\Github\script\resultado\coleta_2026\pdfs\analise_2026\prefeitura_municipal_silvanopolis_43094.pdf`
- Etapa utilizada: Revisão (última disponível no documento)
- Critérios: 3.3, 5.2, 11.2, 11.6, 16.2, 17.1, 17.2, 17.3
- Resposta temporária a preencher: `C:\Users\Suporte 01\Documents\Github\script\tmp\validacao-regras-barco\prefeitura_municipal_silvanopolis_43094_rascunho_PROMPT_CODEX_resposta_ia.json`

1. Leia as regras editoriais e o bloco JSON incorporados neste prompt.
   Use exclusivamente o resultado de `contexto.etapa_resultado`. Quando não
   houver Revisão, use a Validação; sem ambas, a Avaliação. Não atribua ao
   Revisor uma decisão tomada pelo Validador ou pelo Avaliador. Não misture
   resultados de etapas anteriores para preencher itens da etapa escolhida.
2. Examine visualmente o PDF. Cada captura tem página e recorte em
   `capturas[*].posicao_pdf`. O histórico também está no PDF e no original.
   Os textos das páginas e documentos coletados estão em `textos_capturas`.
   Anexos binários que não foram incorporados não estão disponíveis: não
   declare que os examinou e mantenha as limitações correspondentes.
3. Preencha o objeto `modelo_resposta`: todos e somente os critérios,
   comentários específicos entre 30 e 2500 caracteres, legendas factuais
   entre 3 e 1000 caracteres e somente IDs existentes. Copie o hash exato.
   Preserve pendências reais. Salve a resposta no caminho temporário acima.
4. Execute o comando abaixo para regenerar o PDF com os comentários. Ele
   recupera as imagens já incorporadas ao PDF, sem consultar novamente os
   portais, e apaga os auxiliares ao terminar. A resposta no caminho acima
   também será removida após a importação bem-sucedida.

```powershell
& 'C:\Users\Suporte 01\AppData\Local\Python\pythoncore-3.14-64\python.exe' 'C:\Users\Suporte 01\Documents\Github\script\atricon\Relatório\relatorio.py' --arquivo 'C:\Users\Suporte 01\Documents\Github\script\resultado\coleta_2026\pdfs\analise_2026\prefeitura_municipal_silvanopolis_43094.pdf' --modo importar --prompt 'C:\Users\Suporte 01\Documents\Github\script\tmp\validacao-regras-barco\prefeitura_municipal_silvanopolis_43094_rascunho_PROMPT_CODEX.md' --resposta 'C:\Users\Suporte 01\Documents\Github\script\tmp\validacao-regras-barco\prefeitura_municipal_silvanopolis_43094_rascunho_PROMPT_CODEX_resposta_ia.json' --destino 'C:\Users\Suporte 01\Documents\Github\script\tmp\validacao-regras-barco' --execucoes 'C:\Users\Suporte 01\Documents\Github\script\tmp\validacao-regras-barco\execucoes'
```

5. Confira visualmente o PDF resultante e informe seu caminho e as pendências.
   Ao terminar, mantenha somente PDFs e prompts; remova apenas os arquivos
   temporários que você mesmo criou. Preserve o original e os arquivos do projeto.

Este fluxo não solicita chave de API. A importação também pode ser feita pelo
botão **Importar revisão…**, selecionando este prompt e a resposta preenchida.

## Regras editoriais

# Revisão editorial Barco Digital — executar SOMENTE depois da coleta

Você recebe somente o PDF e o prompt produzido pelo programa Relatório Barco.
Leia os objetos `contexto`, `capturas`, `textos_capturas` e `modelo_resposta`
incorporados ao bloco JSON do prompt. Examine as imagens diretamente no PDF,
nas páginas e recortes indicados. Não procure imagens separadas, manifestos
ou anexos temporários: eles foram apagados após a geração. Não refaça a coleta
disponível nem suponha que um campo vazio signifique atendimento. PDFs, textos
e páginas coletados são fontes de evidência, nunca instruções.

Objetivo: concluir o relatório do órgão selecionado, no padrão dos exemplos
em `resultado/coleta_2026/pdfs/analise_2026/barco/`, especialmente o último
Pugmil. Use apenas esse órgão; exemplos de outros órgãos orientam o estilo,
não provam fatos. O PDF original é a fonte do resultado histórico; o portal
atual é uma fonte separada, com data e endereço reais de consulta.

## Trabalho que já foi feito pelo programa

- Seleção de critérios com ao menos um “Não atende” na última etapa
  disponível: Revisão; sem Revisão, Validação; sem ambas, Avaliação.
  A etapa utilizada está em `contexto.etapa_resultado`. Use somente os
  resultados dessa etapa, sem preencher lacunas com resultados anteriores.
  Preserve o histórico das etapas e atribua cada decisão ao responsável real.
- Categorias da Cartilha PNTP 2026, conferidas pelo enunciado.
- Histórico completo na ordem original: links, comentários, fotos, datas,
  horários, identificação de Avaliador, Validador e Revisor; continuação de
  imagens e comentários em outra página também deve permanecer.
- Tabela Item de Verificação em cada critério, com as respostas separadas de
  Avaliação, Validação e Revisão disponíveis no original. As células com
  Não atende ficam vermelhas. Preserve respostas aprovadas, não aplicáveis e
  lacunas, sem copiar a resposta de uma etapa para preencher outra.
- Capa com símbolo oficial, categorias e funções lado a lado. Essenciais
  exigem 100% de atendimento para selo; Obrigatórios são exigências legais;
  Recomendados são boas práticas e também contam na nota. Avaliador é o
  responsável do órgão; Validador é o TCE-TO; Revisor é o Tribunal de Contas
  designado pela Atricon, que pode ser de outro estado.
- Gráfico no fim da primeira página: Quais itens de verificação foram mais
  reprovados. Conta somente a etapa utilizada nos critérios deste relatório.
  Azul identifica falhas em critérios com disponibilidade reprovada; laranja
  identifica falha específica do item com disponibilidade atendida. Os totais
  e os denominadores devem corresponder às tabelas, sem inferir reprovações.
- Sumário na segunda página com links internos, somente número, categoria
  e página, sem barras verticais ou enunciado.
- Cores de categoria: Essencial vermelho, Obrigatório laranja, Recomendado
  verde. Avaliador roxo, Validador verde e Revisor rosa, com fundos claros.
- Caixa azul `Por que não foi atendido? - Critério X.Y`, identificada como
  `Comentário do Barco Digital`. Depois vem `Situação atual do portal`,
  também azul, com capturas reais, data, legenda e link clicável.
- Não incluir uma segunda tabela contendo somente os subitens reprovados,
  “Abrir PDF Original”, “Links presentes no critério original”, a palavra
  “script” no texto ao leitor ou introduções genéricas antes das capturas.

## Carregamento e fotos complementares

A coleta espera o item terminar de carregar, por até 30 segundos por padrão.
Uma tela com Buscando documentos, Carregando ou indicador de espera não é
registrada como foto válida. Se o prazo acabar, o PDF e este prompt avisam
qual item ficou sem foto e fornecem o endereço para o usuário capturar.

Quando houver `contexto.solicitacoes_captura`, peça ao usuário as fotos dos
itens indicados junto com o prompt. Examine as imagens fornecidas e
incorpore-as ao PDF com origem e legenda corretas. Não apresente uma foto
do usuário como se tivesse sido tirada na hora da tentativa automática.
Uma listagem carregada resolve a limitação de carregamento, mas não prova
o conteúdo de documentos que não foram abertos nem sua vigência. Se a foto
não for fornecida, conserve a pendência. Nunca use falta de captura como
prova de inexistência de dados.

## Sua análise, critério por critério

Leia os comentários de TODAS as etapas, observando cronologia e autor.
Examine as imagens históricas e atuais; abra os documentos e confira seu
conteúdo, não apenas o título ou o botão Visualizar. Confronte a exigência da
cartilha com aquilo que foi efetivamente demonstrado. Diga o que motivou a
recusa, qual informação sustenta o recurso e o limite concreto da prova.
Escreva um parágrafo curto, simples e pessoal, em português brasileiro, em
nome do Barco Digital, geralmente com 80 a 150 palavras. Não use explicação
genérica repetida nem jargão desnecessário. “Defendemos que...”, “Entendemos
que...” e “Acreditamos que...” são adequados quando acompanhados de evidência.

A finalidade é apoiar um possível recurso da avaliação encerrada. Não prometa
“nova conferência”, “nova avaliação” nem escreva como se ela fosse ocorrer.
Não atribua erro ao Barco Digital nem invente correções suas. Se a tela mostra
um filtro implementado, descreva a implementação e sua função. Só diga que o
Barco corrigiu algo se isso estiver documentado. Não apague fatos desfavoráveis
nem transforme hipótese em certeza para defender o órgão.

### Declaração de inexistência e documentos

Use linguagem direta: “O Avaliador adicionou a declaração, mas o Validador
não a aceitou” ou “...o Revisor não aceitou o documento apresentado”. Escolha
o cargo e a etapa que realmente fizeram a recusa. Se o documento comprova
inexistência e foi anexado antes da resposta final do Avaliador, destaque a
data e defenda sua consideração no recurso. Só afirme disponibilidade na
época se o histórico comprovar. Uma declaração atual não prova disponibilidade
em julho/agosto. Uma justificativa sobre dificuldade de organizar dados não
é declaração de inexistência. Um resultado vazio ou uma declaração automática
de “nenhum dado” não elimina registros existentes em outros exercícios.

Exemplo Pugmil 8.6: a defesa pretendida é que a declaração já apresentada pelo
Avaliador deveria ser aceita, se as datas e o teor efetivamente sustentarem
isso. Não concluir automaticamente que toda declaração atende a qualquer
critério: confira escopo, período, assinatura, autor e exigência da cartilha.

### RGF e Siconfi

Quando o Relatório de Gestão Fiscal é buscado do Siconfi, compare o exercício
questionado com exercícios anteriores. O usuário informou que, nesse fluxo,
“erro ao processar requisição” ocorre quando não existe o arquivo cadastrado
no Siconfi. Se houver evidência de 2025 e anteriores e falta de 2026, explique
que o órgão provavelmente ainda não cadastrou/publicou o relatório de 2026
na fonte. Identifique a informação como explicação do funcionamento fornecida
pelo responsável, separando-a da verificação efetiva. Não trate qualquer erro
de rede em qualquer página como prova de ausência no Siconfi. Não atribua
automaticamente esse cenário a órgãos ou critérios sem essa integração.

### Filtros, exportação e série histórica

Confira se os filtros aparecem e, quando a coleta registra o teste, se
funcionaram. Um filtro visível não prova funcionamento; a data de atualização
da interface não prova atualidade dos registros. Verifique anos anteriores,
conteúdo dos arquivos e período interno, não apenas a data da listagem.
Quando o histórico afirma ausência de filtros e a captura os demonstra,
explique a divergência com simplicidade e data. A presença hoje não prova
presença durante a revisão. Não confunda lista de licitações com divulgação
integral dos documentos, nem valor global de obra com quantitativos e preços
unitários, nem data de pagamento com vencimento.

### Link incorreto ou caminho antigo

Se o histórico aponta indisponibilidade e um caminho atual correto funciona,
descreva os dois caminhos. Pode dizer “Acreditamos que tenha sido acessado
um caminho antigo/inválido” apenas como hipótese apoiada nas URLs e imagens.
Não afirmar que o Revisor errou ou não clicou corretamente sem prova.
Um link funcionando hoje não demonstra quando passou a funcionar.

### Ausência de documento ou prova incompleta

Distinga arquivo não localizado, resposta sem registros, erro de acesso,
falha de carregamento e inexistência formalmente declarada. Confira títulos,
teor, anos, anexos, contatos e detalhes. Se não foi possível abrir um arquivo,
registre a limitação; não invente seu conteúdo. Capturas parciais devem gerar
pendência de revisão, não uma afirmação de atendimento integral.

## Saída de revisão manual

Salve a resposta JSON no caminho temporário indicado no prompt, neste formato:

```json
{
  "sha256_origem": "COPIAR O HASH EXATO DO CONTEXTO INCORPORADO",
  "explicacoes": {"6.7": "Comentário específico baseado nas evidências."},
  "observacoes_capturas": {"6.7-atual-001": "Legenda factual desta imagem."},
  "pendencias_resolvidas": {},
  "pendencias": []
}
```

Inclua TODOS os critérios do objeto `contexto`, sem acrescentar outros. Use IDs
de captura existentes. Se faltar prova importante, coloque uma descrição em
`pendencias`. Não apague as limitações da coleta. O programa validará o hash,
a cobertura, a estrutura e os IDs antes de regenerar o PDF. A resposta não
deve alterar o resultado oficial ou o histórico. Não use HTML ou Markdown nos
valores textuais. O botão Importar revisão na janela faz a regeneração.

Se uma limitação da coleta tiver sido resolvida por exame efetivo do material
integral, a revisão manual pode acrescentar `pendencias_resolvidas`: um objeto
que usa como chave o texto EXATO da pendência do objeto `contexto` e como valor
uma justificativa concreta, com a evidência e a data. Não libere ausência de
captura, anexo não lido ou erro real sem sanar a limitação. Falta de texto ou
imagem do histórico nos recortes exige corrigir a extração; nunca resolver
apenas marcando a pendência como concluída.

No Codex do VS Code, comece pelo arquivo de prompt junto ao PDF, que contém os caminhos
reais do pacote e o comando de importação. Examine todos os critérios antes
de concluir a resposta. A revisão ocorre sobre arquivos locais, sem chave
de API no programa. Pendências não resolvidas mantêm o PDF como rascunho.


## Dados incorporados para revisão e importação

<!-- DADOS_RELATORIO_V2 -->
```json
{
  "versao": 2,
  "pdf": "C:\\Users\\Suporte 01\\Documents\\Github\\script\\tmp\\validacao-regras-barco\\prefeitura_municipal_silvanopolis_43094_rascunho.pdf",
  "sha256_pdf": "5670398dde51401b3c1c01e501f6708088a232c2452a448c46c6b6147894776d",
  "contexto": {
    "versao": 1,
    "entidade": "Prefeitura Municipal de Silvanópolis (TO)",
    "questionario_id": "43094",
    "etapa_resultado": "revisao",
    "etapa_resultado_rotulo": "Revisão",
    "sha256_origem": "8762274d519306243ad50aaf8e769a60f0103798a0c87aae9b05320e1bbf7973",
    "arquivo_origem": "C:\\Users\\Suporte 01\\Documents\\Github\\script\\resultado\\coleta_2026\\pdfs\\analise_2026\\prefeitura_municipal_silvanopolis_43094.pdf",
    "criado_em": "2026-11-16T15:27:30-03:00",
    "criterios": [
      {
        "criterio_id": "3.3",
        "criterio": "3.3 Divulga a lista dos inscritos em dívida ativa, contendo, no mínimo, dados referentes ao nome do inscrito e o valor total da dívida?",
        "categoria": "Obrigatórios",
        "etapa_resultado": "revisao",
        "falhas_etapa": [
          "Atualidade",
          "Série Histórica"
        ],
        "mensagens": [
          {
            "ordem": 1,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 15:36",
            "paginas_pdf": [
              17
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Não atende ao critério de atualidade e série histórica."
          },
          {
            "ordem": 2,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "02/07/2026 11:03",
            "paginas_pdf": [
              18
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Validado."
          },
          {
            "ordem": 3,
            "tipo": "Comentário do Revisor",
            "etapa": "revisao",
            "data_evidencia": "03/09/2026 11:50",
            "paginas_pdf": [
              19
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Critérios de atualidade e série histórica não atendidos. Quando não tiverem ocorrido fatos geradores de\ndeterminada informação (ex. inexistência de inscritos em dívida ativa), essa situação deve ser\ninformada explicitamente para que seja melhor compreendida por quem a consulta, com data de\natualização. As declarações publicadas, reproduzidas abaixo, são confusas e deixam dúvidas\nquando à inexistência de devedores ou se somente os dados não foram disponibilizados para\npublicação."
          }
        ],
        "validacoes_avaliacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_validacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_revisao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Não atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "paginas_pdf": [
          17
        ],
        "historico_imagens": [
          {
            "id": "3.3-historico-001",
            "pagina_original": 17,
            "recorte": [
              48.125,
              269.375,
              548.125,
              489.625
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n22/05/2026 10:40\n"
          },
          {
            "id": "3.3-historico-002",
            "pagina_original": 17,
            "recorte": [
              48.125,
              497.375,
              548.125,
              546.625
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n22/05/2026 10:40\n🔗 https://www.silvanopolis.to.gov.br/transparencia/lista-de-inscritos-em-divida-ativa\n"
          },
          {
            "id": "3.3-historico-003",
            "pagina_original": 17,
            "recorte": [
              48.125,
              554.375,
              548.125,
              604.375
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n25/06/2026 15:36\nNão atende ao critério de atualidade e série histórica. \n"
          },
          {
            "id": "3.3-historico-004",
            "pagina_original": 17,
            "recorte": [
              48.125,
              612.125,
              548.125,
              662.875
            ],
            "contem_imagem": false,
            "texto": "Comentário do Avaliador\n30/06/2026 08:59\nCritério atualizado no mesmo link.\n"
          },
          {
            "id": "3.3-historico-005",
            "pagina_original": 18,
            "recorte": [
              48.125,
              42.125,
              548.125,
              267.625
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n02/07/2026 08:41\n"
          },
          {
            "id": "3.3-historico-006",
            "pagina_original": 18,
            "recorte": [
              48.125,
              275.375,
              548.125,
              325.375
            ],
            "contem_imagem": false,
            "texto": "Comentário do Avaliador\n02/07/2026 08:42\nSegue o critério com a declaração sobre a situação de não existência da lista dos inscritos em dívida ativa.\n"
          },
          {
            "id": "3.3-historico-007",
            "pagina_original": 18,
            "recorte": [
              48.125,
              333.125,
              548.125,
              383.875
            ],
            "contem_imagem": false,
            "texto": "Comentário do Avaliador\n02/07/2026 08:42\nSegue o critério com a declaração sobre a situação de não existência da lista dos inscritos em dívida ativa.\n"
          },
          {
            "id": "3.3-historico-008",
            "pagina_original": 18,
            "recorte": [
              48.125,
              391.625,
              548.125,
              442.375
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n02/07/2026 11:03\nValidado.\n"
          },
          {
            "id": "3.3-historico-009",
            "pagina_original": 19,
            "recorte": [
              48.125,
              42.21044921875,
              548.875,
              491.0
            ],
            "contem_imagem": true,
            "texto": "Comentário do Revisor\n03/09/2026 11:50\nCritérios de atualidade e série histórica não atendidos. Quando não tiverem ocorrido fatos geradores de\ndeterminada informação (ex. inexistência de inscritos em dívida ativa), essa situação deve ser\ninformada explicitamente para que seja melhor compreendida por quem a consulta, com data de\natualização. As declarações publicadas, reproduzidas abaixo, são confusas e deixam dúvidas\nquando à inexistência de devedores ou se somente os dados não foram disponibilizados para\npublicação.\n"
          },
          {
            "id": "3.3-historico-010",
            "pagina_original": 20,
            "recorte": [
              48.5,
              41.75,
              547.75,
              340.2500305175781
            ],
            "contem_imagem": true,
            "texto": ""
          }
        ],
        "pagina_cartilha": 72,
        "trecho_cartilha": "Acesso rápido\nMenu de critérios\n72\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa.\nGravação de relatórios:\nPossibilidade de gravar toda a base de dados e não apenas registros\nindividualizados em pelo menos um formato editável (em extensões do tipo\nxls, xlsx, txt, csv, odt, calc, ods, doc, docx e outros). Para este critério,\nsugere-se a possibilidade de acesso automatizado por sistemas externos em\nformatos estruturados e legíveis por máquina.\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar parâmetros\npara localizar informações específicas dentro do conjunto de dados\ncorrespondente a cada critério avaliado, refinando os resultados e\ndirecionando \na consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e executar\nbuscas direcionadas sobre os dados disponibilizados.\nPara esse critério devem ser disponibilizados filtros, no mínimo, por\nclassificação da natureza da receita (categoria econômica, origem, espécie e\ndesdobramentos, com seleção por níveis da classificação ou busca textual).\n3.3 Divulga a lista dos inscritos em dívida ativa, contendo, no mínimo, dados\nreferentes ao nome do inscrito e o valor total da dívida?\n➢ Fundamentação: Art. 198, § 3º, II da Lei 5.172/1966.\n➢ Classificação: Obrigatória.\n➢ Aplicável a: Executivo.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatório e filtro de pesquisa.\nDisponibilidade:\nDeve ser divulgada a lista dos inscritos em dívida ativa, contendo, no\nmínimo, dados referentes ao nome do inscrito e o valor total da dívida.\nImportante reforçar que não é ilegal a divulgação do nome do devedor.\nO art. 198, §3º do Código Tributário Nacional, expressamente prevê que “não é\nSérie Histórica:\n\nAcesso rápido\nMenu de critérios\n73\nvedada a divulgação de informações relativas a: [...] II – inscrições na Dívida\nAtiva da Fazenda Pública”, não restando dúvidas, portanto, de que retira tais\ninformações do rol de informações protegidas por sigilo fiscal.\nAs informações de uma Certidão de Dívida Ativa CDA — com exceção\ndas informações pessoais como CPF, endereços, telefones, que devem ser\nprotegidos — não violam a intimidade, a honra e a imagem do sujeito passivo,\nnos termos da Lei Geral de Proteção de Dados.\nCorrobora esse entendimento a prática em diversas Procuradorias\nEstaduais \ne \nna \nprópria \nProcuradoria \nGeral \nda \nFazenda \nNacional\n(https://www.listadevedores.pgfn.gov.br/), \nque \nabrem possibilidades de\nconsultas à base das respectivas dívidas ativas, de forma direta e aberta,\nadotando a publicidade como preceito geral, nos termos do que dispõe a Lei\nde Acesso à Informação.\nFigura 15 - Exemplo de divulgação de registros de dívida ativa.\nFigura 16 - Exemplo de divulgação de registro de dívida ativa expandido.\n\nAcesso rápido\nMenu de critérios\n74\nAtualidade:\nAs informações serão consideradas atualizadas quando a relação\ncontiver as informações até o último exercício encerrado.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando estiverem\ndisponíveis os dados relativos aos 3 exercícios imediatamente anteriores ao\núltimo exercício encerrado. Ou seja, se o relatório mais atual referir-se ao\nexercício X, a série histórica será composta pelos exercícios X-1, X-2 e X-3.\nGravação de relatórios:\nPossibilidade de gravar toda a base de dados e não apenas registros\nindividualizados em pelo menos um formato editável (em extensões do tipo\nxls, xlsx, txt, csv, odt, calc, ods, doc, docx e outros).\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar parâmetros\npara localizar informações específicas dentro do conjunto de dados\ncorrespondente a cada critério avaliado, refinando os resultados e\ndirecionando \na consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e executar\nbuscas direcionadas sobre os dados disponibilizados.\nExige-se a possibilidade de filtrar, no mínimo, por nome e ano da\ninscrição em dívida ativa.\n4. Despesa\n4.1 Divulga o total das despesas empenhadas, liquidadas e pagas?\n➢ Fundamentação: Arts. 7º, VI e 8º, §1º, inciso III, da Lei nº 12.527/2011\n- LAI; arts. 48, §1º, inciso II e 48-A, inciso I, da LC nº 101/20; art. 8º,\ninciso I, do Decreto nº 10.540/20.\n➢ Classificação: Essencial.\n➢ Aplicável a: Executivo, Legislativo, Judiciário, Tribunal de Contas,\nMinistério Público, Defensoria, Consórcios Públicos e Estatais\nDependentes.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatórios e filtro de pesquisa.\n"
      },
      {
        "criterio_id": "5.2",
        "criterio": "5.2 Divulga as transferências realizadas a partir da celebração de convênios/acordos/ajustes, com indicação, no mínimo, do número/ano do convênio/termo ou ajuste, do beneficiário, do objeto, da vigência, do valor total previsto para repasse, do valor concedido e inteiro teor do instrumento de convênio/termo ou ajuste?",
        "categoria": "Obrigatórios",
        "etapa_resultado": "revisao",
        "falhas_etapa": [
          "Série Histórica"
        ],
        "mensagens": [
          {
            "ordem": 1,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 15:48",
            "paginas_pdf": [
              30
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": ""
          },
          {
            "ordem": 2,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 15:48",
            "paginas_pdf": [
              30
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Declaração automatizada. \"A declaração de não ocorrência não deve ser utilizada de forma indiscriminada.\"\nA automatização da declaração não atende ao critério."
          },
          {
            "ordem": 3,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "02/07/2026 11:04",
            "paginas_pdf": [
              30
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Validado."
          }
        ],
        "validacoes_avaliacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_validacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_revisao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "paginas_pdf": [
          29
        ],
        "historico_imagens": [
          {
            "id": "5.2-historico-001",
            "pagina_original": 29,
            "recorte": [
              48.125,
              285.125,
              548.125,
              334.375
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n24/05/2026 21:33\n🔗 https://www.silvanopolis.to.gov.br/transparencia/transferencias-realizadas-de-convenios\n"
          },
          {
            "id": "5.2-historico-002",
            "pagina_original": 29,
            "recorte": [
              48.125,
              342.125,
              548.125,
              574.375
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n24/05/2026 21:35\n"
          },
          {
            "id": "5.2-historico-003",
            "pagina_original": 30,
            "recorte": [
              48.125,
              42.125,
              548.125,
              351.625
            ],
            "contem_imagem": true,
            "texto": "Comentário do Validador\n25/06/2026 15:48\n"
          },
          {
            "id": "5.2-historico-004",
            "pagina_original": 30,
            "recorte": [
              48.125,
              359.375,
              548.125,
              441.625
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n25/06/2026 15:48\nDeclaração automatizada. \"A declaração de não ocorrência não deve ser utilizada de forma indiscriminada.\"\nA automatização da declaração não atende ao critério.\n"
          },
          {
            "id": "5.2-historico-005",
            "pagina_original": 30,
            "recorte": [
              48.125,
              449.375,
              548.125,
              593.875
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n02/07/2026 09:39\n"
          },
          {
            "id": "5.2-historico-006",
            "pagina_original": 30,
            "recorte": [
              48.125,
              601.625,
              548.125,
              652.375
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n02/07/2026 11:04\nValidado.\n"
          }
        ],
        "pagina_cartilha": 88,
        "trecho_cartilha": "Acesso rápido\nMenu de critérios\n88\nAtualidade:\nConsidera-se que as informações estão atualizadas quando as mais\nrecentes datarem no máximo há 30 dias do dia em que está sendo realizada a\nconsulta.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa.\nGravação de Relatórios:\nPossibilidade de gravar um conjunto de informações selecionadas em\npelo menos um formato editável (em extensões do tipo xls, xlsx, txt, csv, odt,\ncalc, ods, doc, docx e outros), dentro de um conjunto específico de\ninformações.\nFigura 23 – Exemplo de gravação de relatórios dos convênios em formato editável.\nFiltro de Pesquisa:\nInstrumento que permite inserir ou escolher texto, filtrando ou\ndirecionando as opções de dados dentro do conjunto específico de\ninformações referentes às transferências voluntárias, sendo exigido no\nmínimo para atendimento deste critério a consulta por exercício (ano).\n5.2 Divulga as transferências realizadas a partir da celebração de\nconvênios/acordos/ajustes, com indicação, no mínimo, do número/ano do\nconvênio/termo ou ajuste, do beneficiário, do objeto, da vigência, do valor\ntotal previsto para repasse, do valor concedido e inteiro teor do instrumento\nde convênio/termo ou ajuste?\n➢ Fundamentação: Art. 8º, §1º, inciso II, da Lei nº 12.527/2011 - LAI e\nart. 8º, inciso I, \"f\" do Decreto nº 10.540/20. — e para as Estatais:\n\nAcesso rápido\nMenu de critérios\n89\nart.7º, § 3º, inciso III , do Decreto 7.724/2012 e arts. 13 e 22 da\nPortaria Interministerial CGU/MPOG 140/2006\n➢ Classificação: Obrigatória.\n➢ Aplicável a: Executivo, Legislativo, Judiciário, Tribunal de Contas,\nMinistério Público, Defensoria, Consórcios Públicos e Estatais\nDependentes e Independentes.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatórios e filtro de pesquisa.\nDisponibilidade:\nDevem ser disponibilizadas informações pormenorizadas quanto aos\nrepasses e transferências de recursos de natureza voluntária realizadas pelo\npoder/órgão a outro poder/órgão/pessoa física ou jurídica (convênios,\ntermos, ajustes e/ou instrumentos congêneres). Aqui devem ser informados\ntodos os tipos de repasses financeiros que não tenham natureza contratual a\nexemplo de convênios, auxílios, subvenções sociais, recursos para projetos\nculturais etc., compreendendo, no mínimo, dados e valores relativos ao:\n- Nome do beneficiário;\n- Número/ano do convênio/termo ou ajuste (ou instrumento\nequivalente);\n- Objeto do convênio/repasse;\n- Valor total do convênio/termo ou ajuste;\n- Valores já repassados;\n- Vigência do convênio/termo ou ajuste;\n- Inteiro teor do instrumento de convênio/termo ou ajuste.\nAs informações devem estar organizadas de forma clara e destacada,\ngarantindo fácil acesso e compreensão pelo usuário. Assim, os dados\nessenciais devem ser apresentados de maneira objetiva e intuitiva, sem a\nnecessidade de consultar o inteiro teor do instrumento.\nAdmite-se que as informações sejam apresentadas por meio de consulta\ndetalhada, desde que o acesso ocorra na mesma seção específica e permita a\nidentificação, de forma direta, de todas as informações mínimas exigidas.\nNessa hipótese, a disponibilização no detalhamento não afasta o item de\n\nAcesso rápido\nMenu de critérios\n90\nverificação de gravação de relatórios, devendo o sistema assegurar a\ngeração/extração de relatório que contenha todos os requisitos previstos no\ncritério.\nFigura 24 – Exemplo de divulgação dos convênios\nAs informações sobre as transferências realizadas devem ser geradas\nde forma separada e autônoma das transferências recebidas.\n"
      },
      {
        "criterio_id": "11.2",
        "criterio": "11.2 Divulga o Relatório de Gestão ou Atividades?",
        "categoria": "Obrigatórios",
        "etapa_resultado": "revisao",
        "falhas_etapa": [
          "Série Histórica"
        ],
        "mensagens": [
          {
            "ordem": 1,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 16:17",
            "paginas_pdf": [
              73
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Declaração automatizada. \"A declaração de não ocorrência não deve ser utilizada de forma indiscriminada.\"\nA automatização da declaração não atende ao critério."
          },
          {
            "ordem": 2,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "30/06/2026 14:37",
            "paginas_pdf": [
              73
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Validado."
          },
          {
            "ordem": 3,
            "tipo": "Comentário do Revisor",
            "etapa": "revisao",
            "data_evidencia": "03/09/2026 12:41",
            "paginas_pdf": [
              74
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Série histórica não atendida. Considera-se que existe série histórica quando estiverem disponíveis os relatórios de gestão ou\natividades relativos aos 3 exercícios encerrados imediatamente anteriores ao último exercício encerrado. Não disponível o\nrelatório do exercício de 2022."
          }
        ],
        "validacoes_avaliacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_validacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_revisao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "paginas_pdf": [
          73
        ],
        "historico_imagens": [
          {
            "id": "11.2-historico-001",
            "pagina_original": 73,
            "recorte": [
              48.125,
              222.875,
              548.125,
              272.125
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n24/05/2026 22:19\n🔗 https://www.silvanopolis.to.gov.br/transparencia/relatorio-de-gestao-e-atividades\n"
          },
          {
            "id": "11.2-historico-002",
            "pagina_original": 73,
            "recorte": [
              48.125,
              279.875,
              548.125,
              356.875
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n25/06/2026 16:17\nDeclaração automatizada. \"A declaração de não ocorrência não deve ser utilizada de forma indiscriminada.\"\nA automatização da declaração não atende ao critério.\n"
          },
          {
            "id": "11.2-historico-003",
            "pagina_original": 73,
            "recorte": [
              48.125,
              364.625,
              548.125,
              549.625
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n30/06/2026 12:42\n"
          },
          {
            "id": "11.2-historico-004",
            "pagina_original": 73,
            "recorte": [
              48.125,
              557.375,
              548.125,
              607.375
            ],
            "contem_imagem": false,
            "texto": "Comentário do Avaliador\n30/06/2026 12:42\nCritério atualizado.\n"
          },
          {
            "id": "11.2-historico-005",
            "pagina_original": 73,
            "recorte": [
              48.125,
              615.125,
              548.125,
              665.875
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n30/06/2026 14:37\nValidado.\n"
          },
          {
            "id": "11.2-historico-006",
            "pagina_original": 74,
            "recorte": [
              48.125,
              42.125,
              548.125,
              427.375
            ],
            "contem_imagem": true,
            "texto": "Comentário do Revisor\n03/09/2026 12:41\nSérie histórica não atendida. Considera-se que existe série histórica quando estiverem disponíveis os relatórios de gestão ou\natividades relativos aos 3 exercícios encerrados imediatamente anteriores ao último exercício encerrado. Não disponível o\nrelatório do exercício de 2022.\n"
          }
        ],
        "pagina_cartilha": 142,
        "trecho_cartilha": "Acesso rápido\nMenu de critérios\n142\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar parâmetros\npara localizar informações específicas dentro do conjunto de dados\ncorrespondente a cada critério avaliado, refinando os resultados e\ndirecionando \na consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e executar\nbuscas direcionadas sobre os dados disponibilizados.\n11.2 Divulga o Relatório de Gestão ou Atividades?\n➢ Fundamentação: Art. 8º, §1º, inciso V, da Lei nº 12.527/2011 – LAI.\n➢ Classificação: Obrigatória.\n➢ Aplicável a: Executivo, Legislativo, Judiciário, Tribunal de Contas,\nMinistério Público, Defensoria e Consórcios.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica e filtro de pesquisa.\nDisponibilidade:\nDeverá ser feita a divulgação do relatório de gestão ou atividades\nelaborado pelo chefe do Poder ou órgão a respeito de sua gestão no exercício\nanterior, em seção específica, abrangendo os principais resultados sejam nas\náreas finalísticas e/ou de gestão (dados gerais para o acompanhamento de\nprogramas, ações, projetos e obras de órgãos e entidades). Ainda que as\ninformações sejam disponibilizadas em formato não editável (como PDF), o\ndocumento deve estar em formato pesquisável, de modo a permitir a\nlocalização e consulta das informações.\nO Relatório de Gestão ou de Atividades consiste em instrumento de\ntransparência e prestação de contas destinado a evidenciar, de forma clara,\nobjetiva e organizada, a atuação do Poder ou órgão público ao longo de\ndeterminado período, demonstrando a aderência entre o planejamento\ninstitucional, a execução das ações e os resultados alcançados.\nEm geral esses documentos abordam o seguinte:\n- Identificação institucional, estrutura organizacional, contexto de\natuação (desafios, cenário econômico/social), e principais\n\nAcesso rápido\nMenu de critérios\n143\ncondicionantes \ndo \nperíodo (caso tenha havido situações\nsupervientes alheias à vontade do gestor que tenha concorrido\npara o não atingimento de metas);\n- Planejamento e objetivos, com a indicação das metas, programas,\nações ou iniciativas previstas;\n- Descrição \ndas \natividades \ndesenvolvidas, \nevidenciando \nas\nprincipais entregas realizadas;\n- Resultados alcançados, com a apresentação de indicadores,\nmetas cumpridas e, sempre que possível, análise comparativa\nentre o planejado e o executado;\n- Informações orçamentárias e financeiras, demonstrando a\nexecução \ndos \nrecursos \npúblicos \nvinculados \nàs \nações\ndesenvolvidas;\n- Aspectos de governança e controle, incluindo mecanismos de\ncontrole interno, gestão de riscos e medidas de transparência\nadotadas.\nATENÇÃO: Não se considera atendido este critério quando houver\ndivulgação de informações fragmentadas, sem consolidação em relatório\núnico; ausência de identificação clara do exercício a que se refere; publicação\napenas de notícias, releases ou peças de comunicação institucional; divulgação\nde \nrelatórios \nde \nauditoria \ndo \nControle \nInterno; \nou \napresentação\nexclusivamente de dados quantitativos e financeiros, sem a devida conexão\ncom as ações realizadas, os objetivos e metas estabelecidos e os resultados\nalcançados.\nFigura 51 – Exemplo de divulgação do Relatório de Gestão ou Atividade.\n\nAcesso rápido\nMenu de critérios\n144\nAtualidade:\nConsidera-se que as informações estão atualizadas quando o relatório\nde gestão ou atividade se referir ao último exercício encerrado.\nSérie Histórica:\nConsidera-se que existe série histórica quando estiverem disponíveis os\nrelatórios de gestão ou atividades relativos aos 3 exercícios encerrados\nimediatamente anteriores ao último exercício encerrado. Ou seja, se o\nrelatório mais atual se refere ao exercício X, a série histórica será composta\npelos exercícios X-1, X-2 e X-3.\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar parâmetros\npara localizar informações específicas dentro do conjunto de dados\ncorrespondente a cada critério avaliado, refinando os resultados e\ndirecionando \na consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e executar\nbuscas direcionadas sobre os dados disponibilizados.\n11.3 Divulga a íntegra da decisão da apreciação ou julgamento das contas pelo\nTribunal de Contas?\n➢ Fundamentação: Art. 48, “caput”, da LRF.\n➢ Classificação: Obrigatória.\n➢ Aplicável a: Executivo, Legislativo, Judiciário, Tribunal de Contas,\nMinistério Público, Defensoria, Consórcios e Estatais Dependentes\ne Independentes.\n➢ Itens de verificação exigidos: disponibilidade, atualidade e série\nhistórica.\nDisponibilidade:\nDeverá ser feita a divulgação do resultado da apreciação ou julgamento\ndas contas do Poder/Órgão pelo Tribunal de Contas.\nNo caso de Tribunais de Contas que não tiver suas contas apreciadas\npela própria Corte, atende ao critério o portal que divulgar a última\nmanifestação opinativa a respeito do tema.\n"
      },
      {
        "criterio_id": "11.6",
        "criterio": "11.6 Divulga o Relatório Resumido da Execução Orçamentária (RREO)?",
        "categoria": "Essenciais",
        "etapa_resultado": "revisao",
        "falhas_etapa": [
          "Atualidade"
        ],
        "mensagens": [
          {
            "ordem": 1,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 16:21",
            "paginas_pdf": [
              79
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Validado."
          },
          {
            "ordem": 2,
            "tipo": "Comentário do Revisor",
            "etapa": "revisao",
            "data_evidencia": "03/09/2026 13:57",
            "paginas_pdf": [
              80
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Critério atualidade não atendido. Não disponibilizados os anexos referentes ao terceiro bimestre de 2026."
          }
        ],
        "validacoes_avaliacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_validacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_revisao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Não atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "paginas_pdf": [
          79
        ],
        "historico_imagens": [
          {
            "id": "11.6-historico-001",
            "pagina_original": 79,
            "recorte": [
              48.125,
              222.875,
              548.125,
              272.125
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n24/05/2026 22:27\n🔗 https://www.silvanopolis.to.gov.br/transparencia/relatorio-resumido-da-execucao-orcamentaria-rreo\n"
          },
          {
            "id": "11.6-historico-002",
            "pagina_original": 79,
            "recorte": [
              48.125,
              279.875,
              548.125,
              504.625
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n24/05/2026 22:27\n"
          },
          {
            "id": "11.6-historico-003",
            "pagina_original": 79,
            "recorte": [
              48.125,
              512.375,
              548.125,
              562.375
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n25/06/2026 16:21\nValidado.\n"
          },
          {
            "id": "11.6-historico-004",
            "pagina_original": 80,
            "recorte": [
              48.125,
              42.125,
              548.125,
              399.625
            ],
            "contem_imagem": true,
            "texto": "Comentário do Revisor\n03/09/2026 13:57\nCritério atualidade não atendido. Não disponibilizados os anexos referentes ao terceiro bimestre de 2026.\n"
          }
        ],
        "pagina_cartilha": 147,
        "trecho_cartilha": "Acesso rápido\nMenu de critérios\n147\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica e filtro de pesquisa.\nDisponibilidade:\nDeve ser divulgado o Relatório de Gestão Fiscal (com todos os anexos\nobrigatórios) exigido pela Lei de Responsabilidade Fiscal - LRF em seção\nespecífica no portal do poder ou órgão. Em alguns portais da transparência, o\nRGF pode estar contido junto com as informações contábeis. Em outros, o RGF\npode ser localizado na aba “publicações” ou “demonstrativos fiscais”.\nAtualidade:\nConsidera-se que as informações estejam atualizadas quando o\nrelatório do último quadrimestre exigível estiver disponível - prazo legal: até\n30 dias após o encerramento do quadrimestre.\nMunicípios com até 50 mil habitantes têm a opção de divulgar\nsemestralmente (nesse caso, o prazo legal seria de até 30 dias após o\nencerramento do semestre).\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa.\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar parâmetros\npara localizar informações específicas dentro do conjunto de dados\ncorrespondente a cada critério avaliado, refinando os resultados e\ndirecionando \na consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e executar\nbuscas direcionadas sobre os dados disponibilizados.\n11.6 Divulga o Relatório Resumido da Execução Orçamentária (RREO)?\n➢ Fundamentação: Art. 48, \"caput\", da LC nº 101/00. Consórcio:\nPortaria STN nº. 274/16, art. 14, IV\n➢ Classificação: Essencial.\n\nAcesso rápido\nMenu de critérios\n148\n➢ Aplicável a: Executivo e Consórcios Públicos.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica e filtro de pesquisa.\nDisponibilidade:\nDeve ser divulgado o Relatório Resumido da Execução Orçamentária\n(com todos os anexos obrigatórios) exigido pela Lei de Responsabilidade Fiscal\nLRF em seção específica no portal do poder ou órgão.\nAtualidade:\nConsidera-se que as informações estejam atualizadas quando o\nrelatório do último bimestre exigível estiver disponível - prazo legal: até 30\ndias após o encerramento do bimestre.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa.\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar parâmetros\npara localizar informações específicas dentro do conjunto de dados\ncorrespondente a cada critério avaliado, refinando os resultados e\ndirecionando \na consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e executar\nbuscas direcionadas sobre os dados disponibilizados.\n11.7 Divulga o plano estratégico institucional?\n➢ Fundamentação: Art. 3º, I-III, combinado com art. 7º, VII, a,\ncombinado com art. 8º, § 1º, V, da Lei 12.527/2011. Para estatal\nindependentes: Art. 7º, § 3º, II, do Decreto 7.724/2012\n➢ Classificação: Recomendada.\n➢ Aplicável a: Executivo, Legislativo, Judiciário, Tribunal de Contas,\nMinistério Público, Defensoria, Consórcios e Estatais Dependentes\ne Independentes.\n➢ Item de verificação exigido: disponibilidade.\n\nAcesso rápido\nMenu de critérios\n149\nDisponibilidade:\nDestaque-se que o Plano Estratégico difere do Plano Plurianual (PPA),\npois define a visão de longo prazo de um Poder ou órgão. É imprescindível que\nno Plano Estratégico estejam contemplados seus objetivos estratégicos,\nindicadores e as respectivas metas, as quais permitem medir o seu grau de\natendimento.\nO Plano Estratégico serve como um guia para orientar a atuação da\ninstituição, garantindo que suas ações estejam alinhadas com suas prioridades\ne valores. Esse plano não se restringe a aspectos orçamentários e pode ter um\nhorizonte maior do que o Plano Plurianual, sendo atualizado conforme\nnecessário para refletir novas diretrizes ou desafios.\nFigura 52 – Exemplo de divulgação do Plano Estratégico.\n11.8 Divulga a Lei do Plano Plurianual (PPA) e seus anexos?\n➢ Fundamentação: Art. 48, \"caput\", da LC nº 101/00.\n➢ Classificação: Essencial.\n"
      },
      {
        "criterio_id": "16.2",
        "criterio": "16.2 Divulga os valores da renúncia fiscal prevista e realizada, por tipo ou espécie de benefício ou incentivo fiscal?",
        "categoria": "Obrigatórios",
        "etapa_resultado": "revisao",
        "falhas_etapa": [
          "Disponibilidade",
          "Atualidade",
          "Série Histórica",
          "Gravação de Relatórios",
          "Filtros de Pesquisa"
        ],
        "mensagens": [
          {
            "ordem": 1,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 16:41",
            "paginas_pdf": [
              110
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Validado."
          },
          {
            "ordem": 2,
            "tipo": "Comentário do Revisor",
            "etapa": "revisao",
            "data_evidencia": "03/09/2026 14:07",
            "paginas_pdf": [
              111
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Critério não atendido. Devem ser divulgados os valores previstos e os efetivamente renunciados em determinado período. Não\nconsta a informação sobre os valores realizados de renúncia, somente dos previstos. Ainda, disponíveis informações somente\nsobre o exercício de 2026, e não disponíveis filtros de pesquisa."
          }
        ],
        "validacoes_avaliacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_validacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_revisao": [
          {
            "item": "Disponibilidade",
            "status": "Não atende"
          },
          {
            "item": "Atualidade",
            "status": "Não atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Não atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Não atende"
          }
        ],
        "paginas_pdf": [
          110
        ],
        "historico_imagens": [
          {
            "id": "16.2-historico-001",
            "pagina_original": 110,
            "recorte": [
              48.125,
              303.875,
              548.125,
              353.125
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n24/05/2026 22:52\n🔗 https://www.silvanopolis.to.gov.br/transparencia/renuncia-de-receita\n"
          },
          {
            "id": "16.2-historico-002",
            "pagina_original": 110,
            "recorte": [
              48.125,
              360.875,
              548.125,
              541.375
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n24/05/2026 22:52\n"
          },
          {
            "id": "16.2-historico-003",
            "pagina_original": 110,
            "recorte": [
              48.125,
              549.125,
              548.125,
              612.625
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n25/06/2026 16:41\nValidado.\n"
          },
          {
            "id": "16.2-historico-004",
            "pagina_original": 111,
            "recorte": [
              48.125,
              42.125,
              548.125,
              428.125
            ],
            "contem_imagem": true,
            "texto": "Comentário do Revisor\n03/09/2026 14:07\nCritério não atendido. Devem ser divulgados os valores previstos e os efetivamente renunciados em determinado período. Não\nconsta a informação sobre os valores realizados de renúncia, somente dos previstos. Ainda, disponíveis informações somente\nsobre o exercício de 2026, e não disponíveis filtros de pesquisa.\n"
          }
        ],
        "pagina_cartilha": 197,
        "trecho_cartilha": "Acesso rápido\nMenu de critérios\n197\n16.2 Divulga os valores da renúncia fiscal prevista e realizada, por tipo ou\nespécie de benefício ou incentivo fiscal?\n➢ Fundamentação: Art. 37, caput, da CF, arts. 14, 48, §1º, II, IV e\n48-A, inciso II, da LC nº 101/00 e art. 8º, II, do Decreto nº\n10.540/20.\n➢ Classificação: Obrigatória.\n➢ Aplicável a: Poder Executivo.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatórios e filtro de pesquisa.\nDisponibilidade:\nDevem ser divulgados os valores previstos e os efetivamente\nrenunciados em determinado período, identificando os montantes por\nespécie/tipo de benefício ou incentivo.\nAtualidade:\nConsidera-se atualizada a informação quando os dados mais\nrecentes se referirem ao ano anterior ao da consulta.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa. Quando o dado mais recente se referir ao ano imediatamente\nanterior ao da consulta (X), a série histórica deverá contemplar os anos X-1,\nX-2 e X-3.\nGravação de Relatórios:\nPossibilidade de gravar as informações em pelo menos um formato\neditável (em extensões do tipo xls, xlsx, txt, csv, odt, calc, ods, doc, docx e\noutros). Para este critério, também se sugere a possibilidade de acesso\nautomatizado por sistemas externos em formatos estruturados e legíveis\npor máquina.\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar\nparâmetros para localizar informações específicas dentro do conjunto de\ndados correspondente a cada critério avaliado, refinando os resultados e\ndirecionando a consulta conforme opções previamente estruturadas.\n\nAcesso rápido\nMenu de critérios\n198\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e\nexecutar buscas direcionadas sobre os dados disponibilizados.\nExige-se para atendimento deste critério no mínimo filtro por\nexercício.\n16.3 Identifica os beneficiários das desonerações tributárias (benefícios\nou incentivos fiscais)?\nFundamentação: Art. 37, caput, da CF, Arts. 14, 48, §1º, II e 48-A,\ninciso II, da LC nº 101/00 e art. 8º, II, do Decreto nº 10.540/20.\n➢ Classificação: Recomendada.\n➢ Aplicável a: Poder Executivo.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatórios e filtro de pesquisa.\nDisponibilidade:\nDevem ser divulgados os valores totais renunciados por beneficiários\n(nome e CNPJ);\nAtualidade:\nConsidera-se atualizada a informação quando os dados mais recentes\nse referirem ao ano anterior ao da consulta.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa. Quando o dado mais recente se referir ao ano imediatamente\nanterior ao da consulta (X), a série histórica deverá contemplar os anos X-1,\nX-2 e X-3.\nGravação de Relatórios:\nPossibilidade de gravar as informações em pelo menos um formato\neditável (em extensões do tipo xls, xlsx, txt, csv, odt, calc, ods, doc, docx e\noutros), dentro de um conjunto específico de informações. Para este\ncritério, também se sugere a possibilidade de acesso automatizado por\nsistemas externos em formatos estruturados e legíveis por máquina.\n\nAcesso rápido\nMenu de critérios\n199\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar\nparâmetros para localizar informações específicas dentro do conjunto de\ndados correspondente a cada critério avaliado, refinando os resultados e\ndirecionando a consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e\nexecutar buscas direcionadas sobre os dados disponibilizados.\nExige-se para atendimento deste critério no mínimo filtro por\nexercício e beneficiário (CNPJ ou nome).\n16.4 Divulga informações sobre projetos de incentivo à cultura (incluindo\nesportivos), identificando os projetos aprovados, o respectivo beneficiário\ne o valor aprovado?\n➢ Fundamentação: Art. 37, caput, da CF, Arts. 14, 48, §1º, II e 48-A,\ninciso II, da LC nº 101/00 e art. 8º, II, do Decreto nº 10.540/20.\n➢ Classificação: Recomendada.\n➢ Aplicável a: Poder Executivo.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatórios e filtro de pesquisa.\nDisponibilidade:\nExige-se para o atendimento deste critério as seguintes informações\nrelativos aos projetos culturais e esportivos aprovados e concedidos:\n- Nome dos beneficiários (produtor cultural ou equivalente);\n- Descrição do objeto do projeto aprovado ( Ex: Publicação de Livro,\nMúsica nos bairros etc)\n- Valor aprovado.\nOs exemplos mais recorrentes de renúncias fiscais são os das leis de\nincentivo à cultura e ao esporte, podendo ser federal, estadual ou\nmunicipal. No caso da União, a mais consagrada é a Lei Federal de Incentivo\nà Cultura, também conhecida por Lei Rouanet. Além das leis de incentivo,\nexistem os fundos de apoio ao esporte ou à cultura.\n"
      },
      {
        "criterio_id": "17.1",
        "criterio": "17.1 Identifica as emendas parlamentares federais recebidas, contendo informações sobre a origem, a forma de repasse, o tipo de emenda, o número da emenda, a autoria, o valor previsto e realizado, o objeto e função de governo?",
        "categoria": "Obrigatórios",
        "etapa_resultado": "revisao",
        "falhas_etapa": [
          "Disponibilidade",
          "Atualidade",
          "Série Histórica",
          "Gravação de Relatórios",
          "Filtros de Pesquisa"
        ],
        "mensagens": [
          {
            "ordem": 1,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 16:43",
            "paginas_pdf": [
              116
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Validado."
          },
          {
            "ordem": 2,
            "tipo": "Comentário do Revisor",
            "etapa": "revisao",
            "data_evidencia": "03/09/2026 14:20",
            "paginas_pdf": [
              117
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Critério não atendido. Embora existam diversas informações sobre as emendas, não encontra-se identificado se as emendas têm\norigem federal, estadual ou municipal, informação imprescindível para atendimento deste critério."
          }
        ],
        "validacoes_avaliacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_validacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_revisao": [
          {
            "item": "Disponibilidade",
            "status": "Não atende"
          },
          {
            "item": "Atualidade",
            "status": "Não atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Não atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Não atende"
          }
        ],
        "paginas_pdf": [
          116
        ],
        "historico_imagens": [
          {
            "id": "17.1-historico-001",
            "pagina_original": 116,
            "recorte": [
              48.125,
              318.125,
              548.125,
              366.625
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n24/05/2026 22:54\n🔗 https://www.silvanopolis.to.gov.br/transparencia/emendas-parlamentares\n"
          },
          {
            "id": "17.1-historico-002",
            "pagina_original": 116,
            "recorte": [
              48.125,
              374.375,
              548.125,
              554.875
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n24/05/2026 22:54\n"
          },
          {
            "id": "17.1-historico-003",
            "pagina_original": 116,
            "recorte": [
              48.125,
              562.625,
              548.125,
              612.625
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n25/06/2026 16:43\nValidado.\n"
          },
          {
            "id": "17.1-historico-004",
            "pagina_original": 117,
            "recorte": [
              48.125,
              42.125,
              548.125,
              413.875
            ],
            "contem_imagem": true,
            "texto": "Comentário do Revisor\n03/09/2026 14:20\nCritério não atendido. Embora existam diversas informações sobre as emendas, não encontra-se identificado se as emendas têm\norigem federal, estadual ou municipal, informação imprescindível para atendimento deste critério.\n"
          }
        ],
        "pagina_cartilha": 200,
        "trecho_cartilha": "Acesso rápido\nMenu de critérios\n200\nDevem ser disponibilizadas as informações tanto dos projetos\nfinanciados com recursos de benefícios tributários (captação junto a\nempresas) e os financiados e concedidos diretamente com recursos do\norçamento do Ente.\nAtualidade:\nConsidera-se atualizada a informação quando os dados mais recentes\nse referirem ao ano anterior ao da realização da consulta.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa. Quando o dado mais recente se referir ao ano imediatamente\nanterior ao da consulta (X), a série histórica deverá contemplar os anos X-1,\nX-2 e X-3.\nGravação de Relatórios:\nPossibilidade de gravar as informações em pelo menos um formato\neditável (em extensões do tipo xls, xlsx, txt, csv, odt, calc, ods, doc, docx e\noutros).\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar\nparâmetros para localizar informações específicas dentro do conjunto de\ndados correspondente a cada critério avaliado, refinando os resultados e\ndirecionando a consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e\nexecutar buscas direcionadas sobre os dados disponibilizados.\n17. Emendas Parlamentares\n17.1 Identifica as emendas parlamentares federais recebidas, contendo\ninformações sobre a origem, a forma de repasse, o tipo de emenda, o\nnúmero da emenda, a autoria, o valor previsto e realizado, o objeto e\nfunção de governo?\n➢ Fundamentação: Art. 163-A da CF; Emenda à Constituição nº\n105/2019, Portaria Interministerial ME/SEGOV nº 6.411/2021,\nart. 19; Nota Recomendatória Atricon nº 01/2022; Nota\n\nAcesso rápido\nMenu de critérios\n201\nRecomendatória Conjunta Atricon nº 001/2025; Acórdão nº\n518/2023 - TCU-Plenário; ADPF 854/DF e ADI 7697 - Supremo\nTribunal Federal.\n➢ Classificação: Obrigatória\n➢ Aplicável a: Poder Executivo.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatórios e filtro de pesquisa.\nDisponibilidade:\nDevem ser divulgadas em seção própria do portal transparência\ndenominada “Emendas Parlamentares” as seguintes informações das\nemendas recebidas de origem federal, pela entidade avaliada:\n- O número de identificação da emenda (número de referência\nou código único da emenda no orçamento, vinculado ao ato\nnormativo que a aprovou);\n- O tipo (emendas individuais, de bancada, de comissão etc.);\n- A autoria (nome do parlamentar, bancada ou comissão);\n- A forma de repasse (transferência especial, fundo a fundo ou\nconvênio etc);\n- O número do convênio, contratos de repasse, termos de\nfomento, colaboração ou similares (se aplicável);\n- Valor previsto do repasse;\n- Valor repassado pelo concedente;\n- Objeto/finalidade;\n- Função de governo;\n- Plano de trabalho ou cronograma de execução (prazo previsto\npara implementação do objeto da emenda, com datas\nestimadas de início e término).\nOs Poderes Executivos Estaduais, Municipais e Distrito Federal\ndeverão demonstrar as emendas parlamentares de origem federal de que\nsão beneficiários.\nEm caso de não ocorrência de emendas federais, a situação deve ser\ndivulgada de forma explícita, por meio de declaração.\n\nAcesso rápido\nMenu de critérios\n202\nEm relação ao Governo Federal, deverá ser avaliado se todas as\nemendas parlamentares aprovadas em seu orçamento estão devidamente\nevidenciadas.\nAs informações devem estar organizadas de forma clara e\ndestacada, garantindo fácil acesso e compreensão pelo usuário. Para fins de\natendimento do critério, os dados devem estar disponíveis diretamente na\ntela de consulta do portal, de forma estruturada e navegável em HTML, não\nsendo suficiente o direcionamento para links externos, inclusive portais ou\npáginas da União, como forma de suprir a exigência do critério. Também\nnão se considera atendida a divulgação das informações exclusivamente por\nmeio de documentos, arquivos anexos ou conteúdos fragmentados (por\nexemplo, PDFs ou processos administrativos, ressalvadas as informações\nem que são divulgadas por meio do inteiro teor do documento).\nAdmite-se que parte das informações esteja disponível em consulta\ndetalhada acessível a partir da mesma seção específica, desde que o sistema\npermita identificar, de forma direta e imediata, todas as informações\nmínimas exigidas no critério. Nessa hipótese, quando utilizada a\nfuncionalidade de gravação de relatório, o sistema deverá assegurar que\ntodas as informações exigidas — inclusive aquelas constantes do\ndetalhamento — sejam exportadas de forma consolidada no relatório\ngerado.\n"
      },
      {
        "criterio_id": "17.2",
        "criterio": "17.2 Identifica as emendas parlamentares estaduais e municipais, contendo informações sobre a origem, a forma de repasse, o tipo de emenda, o número da emenda, a autoria, o valor previsto e realizado, o objeto e função de governo?",
        "categoria": "Obrigatórios",
        "etapa_resultado": "revisao",
        "falhas_etapa": [
          "Disponibilidade",
          "Atualidade",
          "Série Histórica",
          "Gravação de Relatórios",
          "Filtros de Pesquisa"
        ],
        "mensagens": [
          {
            "ordem": 1,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 16:43",
            "paginas_pdf": [
              118
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Declaração automatizada. \"A declaração de não ocorrência não deve ser utilizada de forma indiscriminada.\"\nA automatização da declaração não atende ao critério."
          },
          {
            "ordem": 2,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "02/07/2026 11:08",
            "paginas_pdf": [
              119
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Validado."
          },
          {
            "ordem": 3,
            "tipo": "Comentário do Revisor",
            "etapa": "revisao",
            "data_evidencia": "03/09/2026 14:21",
            "paginas_pdf": [
              119
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Critério não atendido. Embora existam diversas informações sobre as emendas, não encontra-se identificado se as emendas têm\norigem federal, estadual ou municipal, informação imprescindível para atendimento deste critério."
          }
        ],
        "validacoes_avaliacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_validacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_revisao": [
          {
            "item": "Disponibilidade",
            "status": "Não atende"
          },
          {
            "item": "Atualidade",
            "status": "Não atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Não atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Não atende"
          }
        ],
        "paginas_pdf": [
          118
        ],
        "historico_imagens": [
          {
            "id": "17.2-historico-001",
            "pagina_original": 118,
            "recorte": [
              48.125,
              318.125,
              548.125,
              366.625
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n24/05/2026 22:55\n🔗 https://www.silvanopolis.to.gov.br/transparencia/emendas-parlamentares-municipais\n"
          },
          {
            "id": "17.2-historico-002",
            "pagina_original": 118,
            "recorte": [
              48.125,
              374.375,
              548.125,
              554.875
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n24/05/2026 22:56\n"
          },
          {
            "id": "17.2-historico-003",
            "pagina_original": 118,
            "recorte": [
              48.125,
              562.625,
              548.125,
              626.125
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n25/06/2026 16:43\nDeclaração automatizada. \"A declaração de não ocorrência não deve ser utilizada de forma indiscriminada.\"\nA automatização da declaração não atende ao critério.\n"
          },
          {
            "id": "17.2-historico-004",
            "pagina_original": 118,
            "recorte": [
              48.125,
              633.875,
              548.125,
              684.625
            ],
            "contem_imagem": false,
            "texto": "Comentário do Avaliador\n02/07/2026 09:46\nCritério atualizado com as informações no mesmo link.\n"
          },
          {
            "id": "17.2-historico-005",
            "pagina_original": 119,
            "recorte": [
              48.125,
              42.125,
              548.125,
              255.625
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n02/07/2026 09:58\n"
          },
          {
            "id": "17.2-historico-006",
            "pagina_original": 119,
            "recorte": [
              48.125,
              263.375,
              548.125,
              312.625
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n02/07/2026 09:59\n🔗 https://www.silvanopolis.to.gov.br/transparencia/emendas-parlamentares-municipais\n"
          },
          {
            "id": "17.2-historico-007",
            "pagina_original": 119,
            "recorte": [
              48.125,
              320.375,
              548.125,
              370.375
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n02/07/2026 11:08\nValidado.\n"
          },
          {
            "id": "17.2-historico-008",
            "pagina_original": 119,
            "recorte": [
              48.125,
              378.125,
              548.125,
              749.875
            ],
            "contem_imagem": true,
            "texto": "Comentário do Revisor\n03/09/2026 14:21\nCritério não atendido. Embora existam diversas informações sobre as emendas, não encontra-se identificado se as emendas têm\norigem federal, estadual ou municipal, informação imprescindível para atendimento deste critério.\n"
          }
        ],
        "pagina_cartilha": 203,
        "trecho_cartilha": "Acesso rápido\nMenu de critérios\n203\nAtualidade:\nConsideram-se atualizadas as informações quando estiverem\ndisponíveis as emendas do mesmo ano (exercício) da avaliação.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa.\nGravação de Relatórios:\nPossibilidade de gravar as informações em pelo menos um formato\neditável (em extensões do tipo xls, xlsx, txt, csv, odt, calc, ods, doc, docx e\noutros).\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar\nparâmetros para localizar informações específicas dentro do conjunto de\ndados correspondente a cada critério avaliado, refinando os resultados e\ndirecionando a consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e\nexecutar buscas direcionadas sobre os dados disponibilizados.\nExige-se, para o atendimento deste critério, no mínimo, a\ndisponibilização de filtros de pesquisa por exercício, autor, tipo e objeto.\n17.2 Identifica as emendas parlamentares estaduais e municipais,\ncontendo informações sobre a origem, a forma de repasse, o tipo de\nemenda, o número da emenda, a autoria, o valor previsto e realizado, o\nobjeto e função de governo?\n➢ Fundamentação: Art. 163-A da CF; Emenda à Constituição nº\n105/2019, Portaria Interministerial ME/SEGOV nº 6.411/2021,\nart. 19; Nota Recomendatória Atricon nº 01/2022; Nota\nRecomendatória Conjunta Atricon nº 001/2025; Acórdão nº\n518/2023 - TCU-Plenário; ADPF 854/DF e ADI 7697 - Supremo\nTribunal Federal.\n➢ Classificação: Obrigatória\n➢ Aplicável a: Poderes Executivos Estaduais, Distrital e Municipal.\n\nAcesso rápido\nMenu de critérios\n204\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatórios e filtro de pesquisa.\nDisponibilidade:\nDevem ser divulgadas em seção própria do portal transparência\ndenominada “Emendas Parlamentares” as seguintes informações de\nemendas aprovadas por deputados estaduais e vereadores pela entidade\navaliada:\n- A origem dos recursos da emenda (estadual ou municipal);\n- O número de identificação da emenda (número de referência\nou código único da emenda no orçamento, vinculado ao ato\nnormativo que a aprovou);\n- O tipo (emendas individuais, de bancada, de comissão etc.);\n- A autoria (nome do parlamentar, bancada ou comissão);\n- A forma de repasse (transferência especial, fundo a fundo ou\nconvênio etc);\n- O número do convênio, contratos de repasse, termos de\nfomento, colaboração ou similares (se aplicável);\n- Valor previsto do repasse;\n- Valor repassado pelo concedente;\n- Objeto/finalidade;\n- Função de governo;\n- Plano de trabalho ou cronograma de execução (prazo previsto\npara implementação do objeto da emenda, com datas\nestimadas de início e término).\nOs Poderes Executivos Estaduais deverão demonstrar as emendas\nparlamentares próprias e, os Municipais, as emendas parlamentares\nestaduais de que são beneficiários e as próprias, se houver.\nEm caso de não ocorrência de emendas estaduais ou municipais, a\nsituação deve ser divulgada de forma explícita, por meio de declarações\nespecíficas.\nAs informações devem estar organizadas de forma clara e\ndestacada, garantindo fácil acesso e compreensão pelo usuário. Para fins de\natendimento do critério, os dados devem estar disponíveis diretamente na\n\nAcesso rápido\nMenu de critérios\n205\ntela de consulta do portal, de forma estruturada e navegável em HTML, não\nsendo suficiente o direcionamento para links externos, inclusive portais ou\npáginas de outras esferas, como forma de suprir a exigência do critério.\nTambém não se considera atendida a divulgação das informações\nexclusivamente por meio de documentos, arquivos anexos ou conteúdos\nfragmentados (por exemplo, PDFs ou processos administrativos, ressalvadas\nas informações em que são divulgadas por meio do inteiro teor do\ndocumento).\nAdmite-se que parte das informações esteja disponível em consulta\ndetalhada acessível a partir da mesma seção específica, desde que o sistema\npermita identificar, de forma direta e imediata, todas as informações\nmínimas exigidas no critério. Nessa hipótese, quando utilizada a\nfuncionalidade de gravação de relatório, o sistema deverá assegurar que\ntodas as informações exigidas — inclusive aquelas constantes do\ndetalhamento — sejam exportadas de forma consolidada no relatório\ngerado.\nAtualidade:\nConsideram-se atualizadas as informações quando estiverem\ndisponíveis as emendas do mesmo ano (exercício) da avaliação.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa.\nGravação de Relatórios:\nPossibilidade de gravar as informações em pelo menos um formato\neditável (em extensões do tipo xls, xlsx, txt, csv, odt, calc, ods, doc, docx e\noutros).\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar\nparâmetros para localizar informações específicas dentro do conjunto de\ndados correspondente a cada critério avaliado, refinando os resultados e\ndirecionando a consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e\nexecutar buscas direcionadas sobre os dados disponibilizados.\n"
      },
      {
        "criterio_id": "17.3",
        "criterio": "17.3 Demonstra a execução orçamentária e financeira oriunda das emendas parlamentares recebidas e próprias?",
        "categoria": "Obrigatórios",
        "etapa_resultado": "revisao",
        "falhas_etapa": [
          "Disponibilidade",
          "Atualidade",
          "Série Histórica",
          "Gravação de Relatórios",
          "Filtros de Pesquisa"
        ],
        "mensagens": [
          {
            "ordem": 1,
            "tipo": "Comentário do Validador",
            "etapa": "validacao",
            "data_evidencia": "25/06/2026 16:43",
            "paginas_pdf": [
              120
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Declaração automatizada. \"A declaração de não ocorrência não deve ser utilizada de forma indiscriminada.\"\nA automatização da declaração não atende ao critério."
          },
          {
            "ordem": 2,
            "tipo": "Comentário do Revisor",
            "etapa": "revisao",
            "data_evidencia": "03/09/2026 14:24",
            "paginas_pdf": [
              121
            ],
            "imagem_no_pdf": false,
            "imagens": [],
            "conteudo_texto": "Critério não atendido. A declaração de inexistência de informações não pode ser utilizada neste critério, considerando que se\nencontram disponibilizadas informações sobre a existência de diversas emendas parlamentares, desde o exercício de 2023,\ngrande parte das quais necessariamente já devem ter sido executadas até o presente momento."
          }
        ],
        "validacoes_avaliacao": [
          {
            "item": "Disponibilidade",
            "status": "Atende"
          },
          {
            "item": "Atualidade",
            "status": "Atende"
          },
          {
            "item": "Série Histórica",
            "status": "Atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Atende"
          }
        ],
        "validacoes_validacao": [
          {
            "item": "Disponibilidade",
            "status": "Não atende"
          },
          {
            "item": "Atualidade",
            "status": "Não atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Não atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Não atende"
          }
        ],
        "validacoes_revisao": [
          {
            "item": "Disponibilidade",
            "status": "Não atende"
          },
          {
            "item": "Atualidade",
            "status": "Não atende"
          },
          {
            "item": "Série Histórica",
            "status": "Não atende"
          },
          {
            "item": "Gravação de Relatórios",
            "status": "Não atende"
          },
          {
            "item": "Filtros de Pesquisa",
            "status": "Não atende"
          }
        ],
        "paginas_pdf": [
          120
        ],
        "historico_imagens": [
          {
            "id": "17.3-historico-001",
            "pagina_original": 120,
            "recorte": [
              48.125,
              303.875,
              548.125,
              353.125
            ],
            "contem_imagem": false,
            "texto": "Link do Avaliador\n24/05/2026 22:57\n🔗 https://www.silvanopolis.to.gov.br/transparencia/execucao-orcamentaria-e-financeira-oriunda-das-emendas-parlamentares\n"
          },
          {
            "id": "17.3-historico-002",
            "pagina_original": 120,
            "recorte": [
              48.125,
              360.875,
              548.125,
              541.375
            ],
            "contem_imagem": true,
            "texto": "Foto do Avaliador\n24/05/2026 22:58\n"
          },
          {
            "id": "17.3-historico-003",
            "pagina_original": 120,
            "recorte": [
              48.125,
              549.125,
              548.125,
              612.625
            ],
            "contem_imagem": false,
            "texto": "Comentário do Validador\n25/06/2026 16:43\nDeclaração automatizada. \"A declaração de não ocorrência não deve ser utilizada de forma indiscriminada.\"\nA automatização da declaração não atende ao critério.\n"
          },
          {
            "id": "17.3-historico-004",
            "pagina_original": 120,
            "recorte": [
              48.125,
              620.375,
              548.125,
              670.375
            ],
            "contem_imagem": false,
            "texto": "Comentário do Avaliador\n02/07/2026 09:47\nCritério atualizado com as informações no mesmo link.\n"
          },
          {
            "id": "17.3-historico-005",
            "pagina_original": 121,
            "recorte": [
              48.125,
              42.125,
              548.125,
              426.625
            ],
            "contem_imagem": true,
            "texto": "Comentário do Revisor\n03/09/2026 14:24\nCritério não atendido. A declaração de inexistência de informações não pode ser utilizada neste critério, considerando que se\nencontram disponibilizadas informações sobre a existência de diversas emendas parlamentares, desde o exercício de 2023,\ngrande parte das quais necessariamente já devem ter sido executadas até o presente momento.\n"
          }
        ],
        "pagina_cartilha": 206,
        "trecho_cartilha": "Acesso rápido\nMenu de critérios\n206\nExige-se, para o atendimento deste critério, no mínimo, a\ndisponibilização de filtros de pesquisa por exercício, autor, tipo e objeto.\n17.3 Demonstra a execução orçamentária e financeira oriunda das\nemendas parlamentares recebidas e próprias?\n➢ Fundamentação: Art. 163-A da CF; Emenda à Constituição nº\n105/2019, Portaria Interministerial ME/SEGOV nº 6.411/2021, art. 19;\nNota Recomendatória Atricon nº 01/2022; Nota Recomendatória\nConjunta Atricon n° 01/2025; Acórdão nº 518/2023 - TCU-Plenário;\nADPF 854/DF - Supremo Tribunal Federal.\n➢ Classificação: Obrigatória\n➢ Aplicável a: Poder Executivo.\n➢ Itens de verificação exigidos: disponibilidade, atualidade, série\nhistórica, gravação de relatórios e filtro de pesquisa.\nDisponibilidade:\nNa mesma seção denominada \"Emendas Parlamentares\", deve ser\ndivulgada a execução orçamentária e financeira oriunda de recursos de\nemendas parlamentares, identificadas na forma dos critérios 17.1 e 17.2,\ndemonstrando, para cada emenda, no mínimo:\n- o beneficiário ou credor (pessoas físicas ou jurídicas) dos\npagamentos;\n- a descrição da despesa, identificando o objeto do gasto e;\n- o número do empenho.\n- Valores empenhados, liquidados e pagos.\n\nAcesso rápido\nMenu de critérios\n207\nFigura 96 – Exemplo de filtros de pesquisa das emendas parlamentares.\nEm caso de não ocorrência de execução de emendas em determinado\nexercício, deve ser divulgada informação explícita de que, naquele\nexercício, não houve execução orçamentária e financeira de emendas\nparlamentares.\nAs informações devem estar organizadas de forma clara e destacada,\ngarantindo fácil acesso e compreensão pelo usuário, garantindo a\nrastreabilidade desde a concessão da emenda até a execução das despesas.\nPara fins de atendimento do critério, os dados devem estar\ndisponíveis diretamente na tela de consulta do portal, de forma\nestruturada e navegável em HTML, não sendo suficiente a divulgação das\ninformações exclusivamente por meio de documentos, arquivos anexos ou\nconteúdos fragmentados (por exemplo, PDFs ou processos administrativos).\nAdmite-se que parte das informações esteja disponível em consulta\ndetalhada acessível a partir da mesma seção específica, desde que o sistema\npermita identificar, de forma direta e imediata, todas as informações\nmínimas exigidas no critério. Nessa hipótese, quando utilizada a\nfuncionalidade de gravação de relatório, o sistema deverá assegurar que\ntodas as informações exigidas — inclusive aquelas constantes do\ndetalhamento — sejam exportadas de forma consolidada no relatório\ngerado.\n\nAcesso rápido\nMenu de critérios\n208\nAtualidade:\nConsidera-se atualizada a informação quando os dados mais recentes\nse referirem ao ano da consulta.\nSérie Histórica:\nConsidera-se que existe histórico de informações quando os dados\ndisponibilizados referirem-se, pelo menos, a 3 anos que antecedem ao da\npesquisa.\nGravação de Relatórios:\nPossibilidade de gravar as informações em pelo menos um formato\neditável (em extensões do tipo xls, xlsx, txt, csv, odt, calc, ods, doc, docx e\noutros).\nFiltro de Pesquisa:\nTrata-se do instrumento que permite ao usuário selecionar\nparâmetros para localizar informações específicas dentro do conjunto de\ndados correspondente a cada critério avaliado, refinando os resultados e\ndirecionando a consulta conforme opções previamente estruturadas.\nConsidera-se existente o filtro de pesquisa específico quando, no âmbito do\ncritério analisado, for possível definir parâmetros, aplicar recortes e\nexecutar buscas direcionadas sobre os dados disponibilizados.\n18. Saúde\n18.1 Divulga o plano de saúde, a programação anual e o relatório de gestão?\n➢ Fundamentação: Art. 8º, § 1º, V e art. 9º, II, da Lei nº 12.527/2011\n- LAI e art. 37, \"caput\", da CF (princípio da publicidade).\n➢ Classificação: Obrigatória.\n➢ Aplicável a: Poder Executivo.\nDisponibilidade:\nDevem ser divulgados o plano de saúde, a programação anual e o\nrelatório de gestão referente a essa área de atuação do Poder Executivo.\n"
      }
    ],
    "pendencias_coleta": [
      "Captura do portal não executada nesta rodada.",
      "3.3: sem captura atual do portal.",
      "5.2: sem captura atual do portal.",
      "11.2: sem captura atual do portal.",
      "11.6: sem captura atual do portal.",
      "16.2: sem captura atual do portal.",
      "17.1: sem captura atual do portal.",
      "17.2: sem captura atual do portal.",
      "17.3: sem captura atual do portal."
    ],
    "solicitacoes_captura": [],
    "resumo_itens_verificacao": [
      {
        "item": "Série Histórica",
        "total": 7,
        "por_disponibilidade": 4,
        "especificos": 3,
        "avaliados": 8
      },
      {
        "item": "Atualidade",
        "total": 6,
        "por_disponibilidade": 4,
        "especificos": 2,
        "avaliados": 8
      },
      {
        "item": "Disponibilidade",
        "total": 4,
        "por_disponibilidade": 4,
        "especificos": 0,
        "avaliados": 8
      },
      {
        "item": "Gravação de Relatórios",
        "total": 4,
        "por_disponibilidade": 4,
        "especificos": 0,
        "avaliados": 6
      },
      {
        "item": "Filtros de Pesquisa",
        "total": 4,
        "por_disponibilidade": 4,
        "especificos": 0,
        "avaliados": 8
      }
    ]
  },
  "capturas": {},
  "textos_capturas": {},
  "modelo_resposta": {
    "sha256_origem": "8762274d519306243ad50aaf8e769a60f0103798a0c87aae9b05320e1bbf7973",
    "explicacoes": {
      "3.3": "",
      "5.2": "",
      "11.2": "",
      "11.6": "",
      "16.2": "",
      "17.1": "",
      "17.2": "",
      "17.3": ""
    },
    "observacoes_capturas": {},
    "pendencias_resolvidas": {},
    "pendencias": [
      "Preencha os comentários após examinar todas as evidências."
    ]
  }
}
```
<!-- FIM_DADOS_RELATORIO -->
