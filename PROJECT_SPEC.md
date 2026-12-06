# APACHE SPARK ASSOCIATE STUDY HUB
## Especificação Funcional, Técnica e Pedagógica

| Propriedade | Definição |
|---|---|
| Produto | Apache Spark Associate Study Hub |
| Versão da especificação | 1.0 |
| Certificação | Databricks Certified Associate Developer for Apache Spark |
| Versão tecnológica de referência | Apache Spark 4.x |
| Linguagem principal | Português brasileiro |
| Linguagens técnicas | Python, PySpark e Spark SQL |
| Formato | Single-page application (SPA) |
| Entrega | Arquivo HTML único e autocontido |
| Execução | Local, por `file://`, sem servidor |
| Público | Profissionais em preparação para certificação Databricks |

---

# 1. OBJETIVO DO PROJETO

Desenvolver uma aplicação educacional interativa, em formato OnePage, para auxiliar na preparação para a certificação Databricks Certified Associate Developer for Apache Spark.

A aplicação deverá funcionar como um ambiente completo de estudos, revisão e prática, reunindo conteúdo técnico, exemplos de código, diagramas, comparações, exercícios e simulados.

Não se pretende desenvolver apenas uma página com resumos.

O produto deverá funcionar como uma ferramenta de aprendizagem e consulta técnica, permitindo que o estudante:

- Compreenda os conceitos fundamentais do Apache Spark.
- Entenda a arquitetura e o funcionamento interno do Spark.
- Aprenda a utilizar PySpark DataFrame API.
- Desenvolva domínio sobre Spark SQL.
- Compreenda otimização e troubleshooting.
- Estude Structured Streaming.
- Conheça Spark Connect.
- Compreenda Pandas API on Spark.
- Consulte rapidamente assinaturas e comportamentos das APIs.
- Pratique com questões semelhantes em estilo e dificuldade às da certificação.
- Identifique seus pontos fracos.
- Acompanhe sua evolução.

**Objetivo principal:** desenvolver compreensão técnica e capacidade de interpretar e resolver problemas utilizando Apache Spark, com foco nos objetivos oficiais do exame.

# 2. REFERÊNCIAS E AUTORIDADE DAS INFORMAÇÕES

A definição do conteúdo deverá seguir esta hierarquia:

1. Guia oficial da certificação Databricks.
2. Documentação oficial do Apache Spark 4.x.
3. Documentação oficial da Databricks.
4. Curso Udemy utilizado como material complementar.
5. Outras fontes técnicas confiáveis, quando necessário.

## 2.1. Referências oficiais

**Certificação:**

https://www.databricks.com/learn/certification/apache-spark-developer-associate

**Documentação Apache Spark:**

https://spark.apache.org/docs/latest/

**Documentação PySpark:**

https://spark.apache.org/docs/latest/api/python/

**Documentação Spark SQL:**

https://spark.apache.org/docs/latest/sql-programming-guide.html

**Documentação Structured Streaming:**

https://spark.apache.org/docs/latest/streaming/index.html

**Documentação Spark Connect:**

https://spark.apache.org/docs/latest/spark-connect-overview.html

**Documentação Pandas API on Spark:**

https://spark.apache.org/docs/latest/api/python/user_guide/pandas_on_spark/index.html

**Documentação Databricks:**

https://docs.databricks.com/

**Curso de referência:**

https://www.udemy.com/course/databricks-certified-associate-developer-for-apache-spark-4/?couponCode=KEEPLEARNING

## 2.2. Precisão e validação

Não inventar APIs, parâmetros, comportamentos ou limitações.

Sempre validar:

- Nome dos métodos.
- Assinaturas.
- Argumentos.
- Valores padrão.
- Tipos de retorno.
- Compatibilidade com Spark 4.x.
- Diferenças entre versões.
- Disponibilidade de funcionalidades.
- Comportamento de operações distribuídas.

Quando uma funcionalidade depender de uma configuração ou ambiente específico, informar explicitamente.

Não utilizar exemplos de Spark 2.x ou 3.x como se fossem necessariamente equivalentes ao Spark 4.x.

Quando houver diferenças relevantes, criar notas de compatibilidade.

Não apresentar conteúdos complementares como se fossem necessariamente cobrados na certificação.

# 3. MATRIZ OFICIAL DO EXAME

A aplicação deverá refletir a distribuição de domínios do guia oficial utilizado como referência.

| Domínio | Peso | Prioridade |
|---|---:|---|
| DataFrame/Dataset API Applications | 30% | Máxima |
| Apache Spark Architecture and Components | 20% | Muito alta |
| Using Spark SQL | 20% | Muito alta |
| Troubleshooting and Tuning | 10% | Alta |
| Structured Streaming | 10% | Alta |
| Spark Connect | 5% | Alta dentro do domínio |
| Pandas API on Spark | 5% | Alta dentro do domínio |

Total: 100%.

Referência de exame: 45 questões pontuadas, 90 minutos, questões de múltipla escolha e exemplos utilizando Python, conforme o guia adotado.

A versão mais recente do Exam Guide deverá ser conferida antes da conclusão do produto.

## 3.1. Diretriz de priorização

O conteúdo não deverá ser distribuído igualmente entre os módulos.

A profundidade pedagógica deverá considerar:

- Peso oficial.
- Complexidade técnica.
- Importância prática.
- Relação com outros objetivos.
- Potencial de interpretação incorreta.
- Relevância para resolução de questões.

Os módulos de DataFrame API, Architecture e Spark SQL deverão receber a maior profundidade.

Os domínios menores também deverão possuir cobertura integral dos objetivos oficiais.

# 4. MATRIZ DE CONTEÚDO

Preservar os 18 módulos do curso utilizado como referência.

Adicionar conteúdos exigidos pelo exame que não estejam suficientemente desenvolvidos na ementa.

Classificar cada assunto com uma das seguintes categorias:

- ESSENCIAL: diretamente relacionado aos objetivos oficiais.
- ALTA: conteúdo importante para compreender e aplicar os objetivos.
- COMPLEMENTAR: conhecimento útil, com menor prioridade para o exame.
- DATABRICKS: funcionalidade específica ou fortemente relacionada à plataforma.

A classificação não deve ser interpretada como previsão da incidência de questões.

---

# 5. CONTEÚDO PROGRAMÁTICO DETALHADO

## MÓDULO 01 — COURSE INTRODUCTION & RESOURCES

Prioridade: COMPLEMENTAR.

Conteúdo:

- Introdução ao Apache Spark.
- Objetivos da certificação.
- Estrutura do exame.
- Distribuição dos domínios.
- Formato das questões.
- Materiais de referência.
- Estratégia de estudo.
- Diferença entre conhecimento teórico e aplicação prática.

Objetivo: contextualizar o estudante e apresentar o escopo da certificação.

## MÓDULO 02 — BIG DATA AND 3Vs

Prioridade: COMPLEMENTAR.

Conteúdo:

- Big Data.
- Volume, Velocity e Variety.
- Arquiteturas monolíticas.
- Arquiteturas distribuídas.
- Distributed File Systems.
- MapReduce.
- Processamento paralelo.
- Motivação para utilização do Spark.

Objetivo: compreender os problemas que motivaram o desenvolvimento de mecanismos de processamento distribuído.

Evitar aprofundamento histórico desnecessário.

## MÓDULO 03 — APACHE SPARK ARCHITECTURE & SETUP

Prioridade: MUITO ALTA.

Conteúdo:

- Arquitetura Apache Spark.
- SparkSession.
- SparkContext.
- Driver.
- Workers.
- Executors.
- Cluster Manager.
- CPU Cores.
- Memória.
- Aplicações Spark.
- Execução local e distribuída.
- Introdução ao Databricks.
- Databricks Runtime.
- Unity Catalog.
- Configuração inicial.
- Primeiro código Spark.
- Importação de notebooks e arquivos DBC.

Aprofundar:

- Responsabilidades do Driver.
- Responsabilidades dos Executors.
- Relação entre Worker e Executor.
- Relação entre SparkSession e SparkContext.
- Ciclo de vida de uma aplicação.
- Execução de tarefas distribuídas.
- Diferenças entre ambiente local e cluster.
- Spark Modules.

Unity Catalog, Runtime e notebooks Databricks deverão ser identificados como componentes do ecossistema Databricks, não como funcionalidades genéricas do Apache Spark.

## MÓDULO 04 — APACHE SPARK COMPONENTS

Prioridade: MÁXIMA.

Conteúdo:

- Driver e Workers.
- Narrow Transformations.
- Wide Transformations.
- Lazy Evaluation.
- Catalyst Optimizer.
- RDD.
- DataFrame.
- Dataset.
- Jobs.
- Stages.
- Tasks.
- DAG Scheduler.
- Task Scheduler.
- Spark UI.
- spark-submit.
- Coalesce.
- Repartition.
- Query Plans.
- Logical Plans.
- Physical Plans.
- Tungsten.
- Fault Tolerance.
- Lineage.

Aprofundar especialmente:

### Execution Hierarchy

Application → Job → Stage → Task.

Explicar visualmente a relação entre os componentes.

Demonstrar como uma Action pode iniciar um Job e como operações que exigem Shuffle podem dividir a execução em Stages.

### Transformations e Actions

Explicar:

- Transformations.
- Actions.
- Lazy Evaluation.
- Narrow Dependencies.
- Wide Dependencies.
- Shuffle.

Apresentar exemplos e identificar a classificação das operações.

### Query Optimization

Explicar:

- Logical Plan.
- Analyzed Logical Plan.
- Optimized Logical Plan.
- Physical Plan.
- Catalyst Optimizer.
- Tungsten.
- explain().

Demonstrar a interpretação de planos de execução.

### Fault Tolerance

Acrescentar:

- Lineage.
- Recomputation.
- Recuperação de Tasks.
- Tolerância a falhas.
- Recuperação de partições perdidas.

### Spark Modules

Apresentar:

- Spark Core.
- Spark SQL.
- DataFrames.
- Structured Streaming.
- Pandas API on Spark.
- MLlib.

## MÓDULO 05 — PYSPARK TRANSFORMATIONS

Prioridade: MÁXIMA.

Este módulo deverá receber a maior profundidade técnica da plataforma.

Cada operação deverá possuir documentação individual.

### 5.1. Leitura de arquivos

- spark.read.
- CSV.
- JSON.
- Parquet.
- ORC.
- Text.
- JDBC.
- Schema.
- inferSchema.
- StructType.
- StructField.
- Data Types.
- Permissive.
- Drop Malformed.
- Fail Fast.
- Opções de leitura.
- Schema explícito e inferido.

### 5.2. Manipulação de colunas

- select().
- col().
- alias().
- withColumn().
- withColumnRenamed().
- drop().
- cast().
- lit().
- expr().
- selectExpr().

### 5.3. Filtros e ordenação

- filter().
- where().
- orderBy().
- sort().
- asc().
- desc().
- limit().

### 5.4. Nulos e deduplicação

- distinct().
- dropDuplicates().
- na.drop().
- dropna().
- na.fill().
- fillna().
- na.replace().
- isNull().
- isNotNull().
- coalesce().

Explicar os diferentes comportamentos de remoção de valores nulos.

### 5.5. Operações entre DataFrames

- union().
- unionAll().
- unionByName().
- printSchema().
- show().
- collect().
- take().
- first().
- count().
- toLocalIterator().
- Conversão para listas.
- Row objects.

Alertar sobre operações que coletam dados no Driver.

### 5.6. Funções de String

- concat().
- concat_ws().
- split().
- substring().
- trim().
- upper().
- lower().
- length().
- regexp_replace().

### 5.7. Funções de Data e Hora

- to_date().
- to_timestamp().
- date_format().
- year().
- month().
- dayofmonth().
- datediff().
- date_add().
- date_sub().
- unix_timestamp().
- from_unixtime().

### 5.8. Arrays, Structs e Maps

- Array.
- Struct.
- Map.
- explode().
- explode_outer().
- posexplode().
- array_contains().
- collect_list().
- collect_set().
- getItem().

### 5.9. Conditional Expressions

- when().
- otherwise().
- greatest().
- least().
- coalesce().

### 5.10. Aggregations

- groupBy().
- agg().
- count().
- sum().
- avg().
- mean().
- min().
- max().
- countDistinct().
- approx_count_distinct().
- collect_list().
- collect_set().
- pivot().
- summary().

### 5.11. Joins

- Inner Join.
- Left Join.
- Right Join.
- Full Outer Join.
- Left Semi Join.
- Left Anti Join.
- Cross Join.
- Multiple Join Keys.
- Broadcast Join.

Explicar:

- Sintaxe.
- Condições de junção.
- Duplicação de colunas.
- Ambiguous Columns.
- Null handling.
- Estratégias físicas.

### 5.12. Window Functions

- Window.partitionBy().
- Window.orderBy().
- rowsBetween().
- rangeBetween().
- row_number().
- rank().
- dense_rank().
- lag().
- lead().
- sum() over().
- Running Total.
- Moving Aggregations.

### 5.13. User Defined Functions

- UDF.
- UDTF.
- Python UDF.
- Pandas UDF.
- Registro.
- Tipos de retorno.
- Limitações.
- Comparação com funções nativas.

### 5.14. Escrita de arquivos

- DataFrameWriter.
- format().
- mode().
- save().
- parquet().
- csv().
- json().
- partitionBy().
- append.
- overwrite.
- ignore.
- errorifexists.
- Save Modes.

### 5.15. Delta Lake

- Delta Tables.
- ACID.
- MERGE.
- UPSERT.
- UPDATE.
- DELETE.
- Leitura e escrita.

Apresentar como tecnologia do ecossistema Delta Lake, distinguindo-a do núcleo Apache Spark.

## MÓDULO 06 — SPARK SQL OBJECTS

Prioridade: MUITO ALTA.

Conteúdo:

- Spark SQL.
- SQL Queries.
- Temporary Views.
- Global Temporary Views.
- CTEs.
- DDL.
- DML.
- SELECT.
- WHERE.
- GROUP BY.
- HAVING.
- ORDER BY.
- JOIN.
- UNION.
- Window Functions.
- Arrays.
- Structs.
- Maps.
- Date Functions.
- String Functions.
- EXPLAIN.
- UDF.
- Persistent Tables.
- Leitura de arquivos.
- Conectores.
- Partitioning.
- INSERT INTO.
- INSERT OVERWRITE.
- CREATE TABLE.
- MERGE, quando suportado pelo formato.

Aprofundar:

- spark.sql().
- createOrReplaceTempView().
- createOrReplaceGlobalTempView().
- spark.catalog.
- Integração SQL e DataFrame API.
- Otimização Catalyst.
- Logical e Physical Plans.

Demonstrar consultas SQL sobre DataFrames e arquivos.

Comparar a implementação de operações equivalentes em PySpark e SQL.

## MÓDULO 07 — SHUFFLE SORT MERGE VS HASH VS BROADCAST JOINS

Prioridade: ALTA.

Conteúdo:

- Shuffle.
- Sort Merge Join.
- Broadcast Hash Join.
- Shuffled Hash Join.
- Broadcast Exchange.
- Auto Broadcast Threshold.
- Join Strategies.
- Spark UI.
- SQL Hints.
- explain().

Aprofundar:

- Funcionamento de cada estratégia.
- Custos de Shuffle.
- Distribuição de dados.
- Tamanho das tabelas.
- Broadcast de tabelas pequenas.
- Problemas de memória.
- Reconhecimento de estratégias nos Physical Plans.

Demonstrar cenários comparativos.

## MÓDULO 08 — MEMORY MANAGEMENT & DEPLOYMENT MODES

Prioridade: MÉDIA.

Conteúdo:

- Driver Memory.
- Executor Memory.
- Out of Memory.
- Unified Memory Management.
- Execution Memory.
- Storage Memory.
- Spill.
- Off-Heap Memory.
- PySpark Memory.
- Edge Node.
- Deployment Modes.

Aprofundar:

- OOM no Driver.
- OOM nos Executors.
- Spill para disco.
- Memory Pressure.
- Distribuição de memória.
- Local Mode.
- Client Mode.
- Cluster Mode.

## MÓDULO 09 — ADAPTIVE QUERY EXECUTION

Prioridade: ALTA.

Conteúdo:

- Adaptive Query Execution.
- Coalescing Shuffle Partitions.
- Skew Join Optimization.
- Alteração de estratégias de Join.
- Otimização durante a execução.

Explicar:

- Funcionamento.
- Benefícios.
- Limitações.
- Relação com Shuffle.
- Relação com estatísticas.
- Efeitos sobre a execução.

## MÓDULO 10 — CACHE AND PERSIST

Prioridade: ALTA.

Conteúdo:

- cache().
- persist().
- unpersist().
- Storage Levels.
- MEMORY_ONLY.
- MEMORY_AND_DISK.
- MEMORY_ONLY_SER.
- MEMORY_AND_DISK_SER.
- DISK_ONLY.

Validar os Storage Levels disponíveis na versão de referência.

Explicar:

- Diferenças.
- Comportamento.
- Reutilização.
- Quando utilizar.
- Quando evitar.
- Relação com memória e disco.

## MÓDULO 11 — PARTITIONING

Prioridade: MUITO ALTA.

Conteúdo:

- Partitions.
- repartition().
- coalesce().
- Shuffle Partitions.
- Partition Pruning.
- Dynamic Partition Pruning.
- partitionBy().
- Distribuição dos dados.

Aprofundar:

- Partições físicas versus partições de armazenamento.
- Repartition versus Coalesce.
- Quando ocorre Shuffle.
- spark.sql.shuffle.partitions.
- Paralelismo.
- Partition Pruning.
- Efeitos sobre leitura e escrita.

## MÓDULO 12 — DATA SKEW & ADVANCED OPTIMIZATION

Prioridade: ALTA.

Conteúdo:

- Data Skew.
- Salting.
- SQL Hints.
- Broadcast Variables.
- Accumulators.
- Bucketing.

Aprofundar:

- Causas de Data Skew.
- Identificação.
- Impacto nas Tasks.
- Estratégias de mitigação.
- Broadcast Variables versus Broadcast Join.
- Accumulators.
- Hints.

Bucketing como conteúdo complementar.

## MÓDULO 13 — GARBAGE COLLECTION

Prioridade: MÉDIA.

Conteúdo:

- Garbage Collection.
- JVM Heap.
- Memory Pressure.
- Executor GC.
- Pausas de GC.
- Impacto na performance.
- Logs e métricas.

Manter profundidade conceitual compatível com Associate.

## MÓDULO 14 — STRUCTURED STREAMING

Prioridade: ALTA.

Conteúdo:

### Arquitetura

- Streaming Architecture.
- Streaming DataFrames.
- Micro-batch Processing.
- Continuous Processing.
- Stateless Processing.
- Stateful Processing.
- Fault Tolerance.
- Exactly-once Semantics.

### Operações

- Select.
- Filter.
- Projection.
- Aggregations.
- Window Operations.
- Deduplication.

### Execução

- writeStream.
- Trigger.
- Checkpoint.
- Output Modes.
- Sinks.
- foreachBatch.

### Tempo e eventos

- Event Time.
- Processing Time.
- Watermark.
- Late-arriving Events.
- Tumbling Windows.
- Sliding Windows.
- Session Windows.

### State Management

- State Stores.
- Stateful Operators.
- Deduplicação com watermark.
- Deduplicação sem watermark.
- Recuperação de estado.

Aprofundar:

- Batch versus Streaming.
- Append, Complete e Update.
- Micro-batch.
- Checkpoint.
- Watermark.
- Exactly-once e condições necessárias.
- Stateless versus Stateful.

## MÓDULO 15 — SPARK CONNECT

Prioridade: ALTA dentro do domínio de 5%.

Conteúdo:

- Spark Connect.
- Client-Server Architecture.
- Remote Execution.
- DataFrame API.
- Comunicação cliente-servidor.
- Diferenças entre Spark Connect e Spark tradicional.
- Deployment Modes.

Aprofundar:

- Responsabilidades do cliente.
- Responsabilidades do servidor.
- Envio de planos de execução.
- Execução remota.
- Vantagens e limitações.

## MÓDULO 16 — PANDAS API ON SPARK

Prioridade: ALTA dentro do domínio de 5%.

Conteúdo:

- Pandas API on Spark.
- Series.
- DataFrame.
- Conversão Pandas/Spark.
- Pandas UDF.
- Vectorized UDF.
- Series to Series.
- Iterator of Series.
- Series to Scalar.
- Apache Arrow.

Aprofundar:

- Diferenças entre Pandas e Pandas API on Spark.
- Distribuição de dados.
- Limitações.
- Vantagens.
- Pandas UDF versus Python UDF.
- Casos de uso.

## MÓDULO 17 — SMALL FILES OPTIMIZATION

Prioridade: COMPLEMENTAR.

Conteúdo:

- Small Files Problem.
- Overhead de leitura.
- Metadados.
- Compaction.
- Estratégias de otimização.
- Relação com particionamento.

Contextualizar com Delta Lake e Databricks.

## MÓDULO 18 — DELTA LAKE ADVANCED OPTIMIZATION

Prioridade: COMPLEMENTAR / DATABRICKS.

Conteúdo:

- Z-Ordering.
- Liquid Clustering.
- Data Skipping.
- OPTIMIZE.
- File Compaction.
- Organização física dos dados.

Identificar corretamente as dependências de versão e de plataforma.

---

# 6. REQUISITOS PEDAGÓGICOS

## 6.1. Estrutura padronizada de cada assunto

Cada conteúdo deverá seguir a estrutura:

1. Conceito.
2. Por que existe.
3. Problema que resolve.
4. Funcionamento interno.
5. Sintaxe.
6. Parâmetros.
7. Tipo de retorno.
8. Exemplo PySpark ou Spark SQL.
9. Dataset de entrada.
10. Resultado esperado.
11. Explicação da execução.
12. Erros comuns.
13. Pegadinhas de certificação.
14. Questão de validação.

Não é necessário utilizar todos os itens para assuntos muito simples, mas nenhum tópico essencial deverá ficar superficial.

## 6.2. Exemplos de código

Todos os exemplos deverão ser tecnicamente válidos.

Requisitos:

- Python/PySpark como linguagem principal.
- Spark SQL quando aplicável.
- Imports necessários.
- Comentários explicativos.
- Pequenos datasets de demonstração.
- Saídas esperadas.
- Identificação de Actions.
- Identificação de Transformations.
- Identificação de operações que provocam Shuffle.
- Identificação de operações que coletam dados ao Driver.

Não misturar sintaxe Scala com Python.

## 6.3. Comparações obrigatórias

Criar quadros comparativos para:

- RDD vs DataFrame vs Dataset.
- Transformation vs Action.
- Narrow vs Wide Transformation.
- Job vs Stage vs Task.
- SparkSession vs SparkContext.
- repartition() vs coalesce().
- cache() vs persist().
- collect() vs take() vs show().
- union() vs unionByName().
- dropDuplicates() vs distinct().
- filter() vs where().
- GroupBy vs Window Functions.
- Python UDF vs Pandas UDF vs Built-in Functions.
- Broadcast Join vs Broadcast Variables.
- Sort Merge Join vs Hash Join vs Broadcast Join.
- Batch Processing vs Structured Streaming.
- Processing Time vs Event Time.
- Append vs Complete vs Update.
- Spark SQL vs DataFrame API.
- Pandas vs Pandas API on Spark.
- Spark tradicional vs Spark Connect.
- Apache Spark vs Databricks.

## 6.4. Diagramas

Utilizar SVG nativo para representar:

- Arquitetura Spark.
- Driver, Executors e Workers.
- Application, Job, Stage e Task.
- Fluxo de Lazy Evaluation.
- DAG.
- Narrow e Wide Transformations.
- Shuffle.
- Catalyst Optimizer.
- Broadcast Join.
- Sort Merge Join.
- AQE.
- Structured Streaming.
- Checkpoint e Watermark.
- Spark Connect.

Diagramas deverão explicar conceitos, e não funcionar apenas como elementos decorativos.

---

# 7. ARQUITETURA DA APLICAÇÃO

## 7.1. Entrega

Arquivo obrigatório:

`apache_spark_associate_study.html`

Toda a aplicação deverá estar contida nesse único arquivo.

Tecnologias permitidas:

- HTML5.
- CSS3.
- JavaScript ES6+.
- SVG.
- Web APIs nativas.

Não utilizar dependências externas obrigatórias.

Não exigir:

- Node.js.
- Python.
- NPM.
- Backend.
- Servidor HTTP.
- Banco de dados.
- Frameworks.
- Bibliotecas via CDN.
- Fontes remotas.
- APIs externas.

## 7.2. Execução local

O HTML deverá funcionar por abertura direta:

`file:///.../apache_spark_associate_study.html`

Não utilizar funcionalidades que dependam obrigatoriamente de servidor.

Evitar fetch() para carregar arquivos locais.

Todos os dados deverão estar incorporados no próprio HTML.

## 7.3. Organização interna

Mesmo sendo um arquivo único, manter separação lógica do código.

Organizar internamente:

- CONTENT_DATA.
- QUESTION_BANK.
- FLASHCARD_DATA.
- APP_STATE.
- NAVIGATION.
- RENDERERS.
- PROGRESS_MANAGER.
- QUIZ_ENGINE.
- MOCK_EXAM_ENGINE.
- STORAGE_MANAGER.
- THEME_MANAGER.

Evitar um único bloco de JavaScript desorganizado.

Utilizar funções reutilizáveis e estruturas de dados consistentes.

## 7.4. Responsividade

Compatibilidade:

- Desktop.
- Notebook.
- Tablet.
- Smartphone.

Implementar:

- Layout adaptável.
- Menu responsivo.
- Navegação confortável.
- Tabelas adaptáveis.
- Código com rolagem horizontal controlada.
- Tipografia legível.
- Botões acessíveis.
- Espaçamento adequado.

## 7.5. Design

Direção visual:

- Profissional.
- Minimalista.
- Moderna.
- Inspirada em ferramentas de documentação técnica.
- Hierarquia visual clara.
- Cards funcionais.
- Blocos de código.
- Tabelas.
- Diagramas.
- Indicadores de progresso.

Implementar:

- Tema claro.
- Tema escuro.
- Navegação lateral em desktop.
- Navegação adaptada em dispositivos móveis.
- Busca global.
- Indicadores de conclusão.
- Estados visuais para conteúdos revisados.

Evitar animações excessivas e efeitos que prejudiquem o desempenho.

---

# 8. ESTRUTURA DE NAVEGAÇÃO

A aplicação deverá possuir as seguintes áreas:

1. Dashboard.
2. Exam Blueprint.
3. Study Modules.
4. PySpark API Reference.
5. Spark SQL Reference.
6. Architecture & Execution.
7. Performance & Troubleshooting.
8. Structured Streaming.
9. Spark Connect.
10. Pandas API on Spark.
11. Flashcards.
12. Practice Questions.
13. Mock Exams.
14. Progress Tracker.
15. Official References.

## 8.1. Dashboard

Apresentar:

- Nome da certificação.
- Distribuição dos domínios.
- Progresso geral.
- Progresso por domínio.
- Progresso por módulo.
- Quantidade de questões respondidas.
- Taxa de acerto.
- Assuntos com maior dificuldade.
- Última sessão de estudos.

## 8.2. Exam Blueprint

Exibir os sete domínios oficiais.

Permitir:

- Consultar pesos.
- Abrir os assuntos.
- Acessar módulos relacionados.
- Consultar progresso por domínio.

## 8.3. Study Modules

Cada módulo deverá conter:

- Índice de assuntos.
- Explicações.
- Exemplos.
- Diagramas.
- Comparações.
- Questões rápidas.
- Botão de conclusão.
- Navegação entre assuntos.

## 8.4. PySpark API Reference

Criar um catálogo pesquisável.

Permitir filtrar por:

- Nome da API.
- Categoria.
- Finalidade.
- Tipo de operação.
- Domínio relacionado.

Cada API deverá apresentar:

- Nome.
- Assinatura.
- Descrição.
- Parâmetros.
- Retorno.
- Exemplo.
- Observações.
- Compatibilidade.

## 8.5. Spark SQL Reference

Criar catálogo equivalente para SQL.

Organizar por:

- SELECT.
- JOIN.
- Aggregations.
- Window Functions.
- CTEs.
- DDL.
- DML.
- Functions.
- Arrays.
- Structs.
- Maps.
- Date and String Functions.

## 8.6. Flashcards

Cada cartão deverá apresentar:

- Pergunta.
- Resposta.
- Explicação.
- Domínio.
- Dificuldade.

Permitir classificar:

- Não sei.
- Preciso revisar.
- Dominei.

Registrar progresso.

## 8.7. Practice Questions

Questões de múltipla escolha.

Cada questão deverá possuir:

- Identificador único.
- Enunciado.
- Quatro alternativas, preferencialmente.
- Resposta correta.
- Explicação da resposta.
- Explicação das alternativas incorretas.
- Domínio.
- Módulo.
- Dificuldade.
- Referência de estudo.

Não revelar a resposta antes da seleção.

Permitir revisão das respostas.

## 8.8. Mock Exams

Implementar simulados com:

- 45 questões.
- Cronômetro de 90 minutos.
- Questões de múltipla escolha.
- Navegação.
- Marcação para revisão.
- Controle de respostas.
- Finalização manual.
- Finalização automática ao terminar o tempo.
- Resultado.
- Desempenho por domínio.
- Revisão detalhada.

As questões deverão ser originais.

Não apresentar questões como se fossem itens reais, vazados ou oficiais.

A distribuição deverá respeitar os pesos dos domínios, utilizando arredondamento coerente.

Não inventar nota de aprovação oficial.

## 8.9. Progress Tracker

Registrar:

- Módulos concluídos.
- Assuntos estudados.
- Questões respondidas.
- Taxa de acerto.
- Erros recorrentes.
- Flashcards dominados.
- Simulados realizados.
- Histórico de desempenho.

Permitir reiniciar o progresso mediante confirmação.

---

# 9. SISTEMA DE QUESTÕES

As questões deverão testar aplicação e interpretação, não apenas memorização.

Priorizar:

- Leitura de código.
- Identificação de métodos.
- Interpretação de parâmetros.
- Resultado de operações.
- Comportamento de DataFrames.
- Identificação de erros.
- Arquitetura.
- Performance.
- SQL.
- Streaming.
- Spark Connect.
- Pandas API on Spark.

Cada questão deverá possuir nível:

- Básico.
- Intermediário.
- Avançado dentro do nível Associate.

Não criar questões excessivamente complexas que extrapolem o escopo da certificação.

Cada questão deverá estar associada a pelo menos um objetivo oficial.

A aplicação deverá possuir um banco inicial consistente e permitir expansão futura.

Priorizar questões tecnicamente revisadas em vez de quantidade artificial.

---

# 10. DISTINÇÃO ENTRE APACHE SPARK E DATABRICKS

Criar identificadores visuais padronizados.

### Apache Spark

Funcionalidades nativas do projeto Apache Spark.

Exemplos:

- SparkSession.
- DataFrame API.
- Spark SQL.
- Catalyst Optimizer.
- Structured Streaming.
- Spark Connect.
- Pandas API on Spark.

### Databricks

Funcionalidades específicas da plataforma.

Exemplos:

- Unity Catalog.
- Databricks Runtime.
- Databricks Workflows.
- Recursos específicos do ambiente Databricks.

### Ecossistema complementar

Tecnologias integradas ao Spark ou Databricks.

Exemplos:

- Delta Lake.
- Formatos de armazenamento.
- Ferramentas de governança.
- Tecnologias complementares de processamento.

Não classificar incorretamente todas as funcionalidades disponíveis no Databricks como proprietárias.

Sempre indicar diferenças de suporte e disponibilidade por versão.

---

# 11. PERSISTÊNCIA LOCAL

Utilizar localStorage quando disponível.

Armazenar:

- Progresso.
- Respostas.
- Histórico.
- Flashcards.
- Simulados.
- Preferências.
- Tema visual.

Implementar:

- Salvamento automático.
- Recuperação de estado.
- Exportação JSON.
- Importação JSON.
- Tratamento de erros.
- Validação de dados importados.

Importante:

O comportamento de localStorage sob file:// pode variar entre navegadores.

Portanto:

- Implementar tratamento de exceções.
- Não presumir disponibilidade.
- Oferecer exportação e importação manual.
- Informar ao usuário quando a persistência não estiver disponível.

Não prometer sincronização entre dispositivos.

---

# 12. FUNCIONALIDADES DE USABILIDADE

Implementar:

- Busca global.
- Navegação entre módulos.
- Marcação de conteúdos.
- Favoritos.
- Histórico de estudos.
- Filtros.
- Modo de revisão rápida.
- Modo de estudo completo.
- Atalhos de navegação.
- Feedback visual de respostas.
- Confirmação antes de apagar dados.

O usuário deverá conseguir encontrar rapidamente qualquer API ou conceito sem precisar navegar manualmente por todos os módulos.

---

# 13. SIMULAÇÃO DE EXECUÇÃO DE CÓDIGO

A aplicação não terá ambiente Python, JVM ou Apache Spark instalado.

Portanto, não deverá tentar executar código PySpark real no navegador.

Implementar demonstrações didáticas com:

- DataFrames fictícios.
- Dados de entrada.
- Código correspondente.
- Resultado esperado.
- Explicação da transformação.

Exemplo:

Entrada:

| departamento | salario |
|---|---:|
| TI | 5000 |
| RH | 3500 |
| TI | 6000 |

Código:

```python
df.groupBy("departamento").avg("salario")
```

Resultado esperado:

| departamento | avg(salario) |
|---|---:|
| TI | 5500 |
| RH | 3500 |

O usuário deverá visualizar a transformação.

Deixar claro que a saída é uma simulação didática previamente definida, e não uma execução real do Spark.

---

# 14. ACESSIBILIDADE E COMPATIBILIDADE

Implementar:

- HTML semântico.
- Navegação por teclado.
- Contraste adequado.
- Estados de foco.
- Labels acessíveis.
- Botões com identificação clara.
- Compatibilidade com navegadores modernos.
- Tratamento de erros JavaScript.

Evitar dependências de recursos experimentais.

Testar especialmente:

- Chrome.
- Edge.
- Firefox.
- Safari, quando disponível.

---

# 15. ESTRATÉGIA DE DESENVOLVIMENTO

Não gerar todo o produto de uma única vez sem validação.

Desenvolver incrementalmente.

### FASE 1 — Estrutura e arquitetura

- Estrutura HTML.
- CSS.
- Navegação.
- Dashboard.
- Tema.
- Responsividade.
- Estrutura de dados.

### FASE 2 — Conteúdo educacional

- Exam Blueprint.
- Módulos 1 a 18.
- Conteúdos adicionais.
- Exemplos.
- Diagramas.
- Comparações.

### FASE 3 — Ferramentas de consulta

- PySpark API Reference.
- Spark SQL Reference.
- Busca.
- Filtros.
- Favoritos.

### FASE 4 — Interatividade

- Flashcards.
- Practice Questions.
- Simulados.
- Cronômetro.
- Correção.
- Revisão de erros.

### FASE 5 — Persistência

- localStorage.
- Exportação.
- Importação.
- Progress Tracker.

### FASE 6 — Validação

- Revisão técnica.
- Revisão pedagógica.
- Testes funcionais.
- Testes de responsividade.
- Testes offline.
- Testes com file://.
- Correção de erros.

Cada fase deverá preservar o que foi desenvolvido anteriormente.

Não substituir funcionalidades existentes por versões simplificadas sem autorização.

---

# 16. CRITÉRIOS DE ACEITAÇÃO

A aplicação será considerada concluída quando:

## Conteúdo

- [ ] Os sete domínios oficiais estão contemplados.
- [ ] Os 18 módulos originais foram preservados.
- [ ] Os conteúdos adicionais foram incorporados.
- [ ] As prioridades refletem os pesos do exame.
- [ ] Os exemplos utilizam PySpark e Spark SQL.
- [ ] As APIs foram tecnicamente validadas.
- [ ] As comparações obrigatórias foram incluídas.
- [ ] Os diagramas são pedagogicamente úteis.
- [ ] Spark e Databricks estão corretamente diferenciados.

## Aplicação

- [ ] Arquivo HTML único.
- [ ] Funcionamento offline.
- [ ] Abertura via file://.
- [ ] Sem dependências externas obrigatórias.
- [ ] Navegação funcional.
- [ ] Busca funcional.
- [ ] Layout responsivo.
- [ ] Tema claro e escuro.
- [ ] Flashcards funcionais.
- [ ] Questões funcionais.
- [ ] Simulados funcionais.
- [ ] Cronômetro funcional.
- [ ] Correção funcional.
- [ ] Histórico funcional.
- [ ] Persistência com tratamento de erros.
- [ ] Exportação e importação JSON.

## Qualidade

- [ ] Sem erros críticos de JavaScript.
- [ ] Sem links externos obrigatórios para funcionamento.
- [ ] Sem APIs fictícias.
- [ ] Sem exemplos incompatíveis não identificados.
- [ ] Sem conteúdo superficial nos tópicos essenciais.
- [ ] Sem questões ambíguas.
- [ ] Sem simulações apresentadas como execução real.

---

# 17. DIRETRIZES FINAIS AO MODELO DESENVOLVEDOR

Você deverá atuar simultaneamente como:

- Engenheiro de software sênior.
- Especialista em Apache Spark 4.
- Especialista em PySpark.
- Especialista em Databricks.
- Especialista em UX/UI.
- Arquiteto de aplicações educacionais.
- Especialista em preparação para certificações técnicas.

Não aceite requisitos tecnicamente inconsistentes sem apontá-los.

Não invente funcionalidades para preencher lacunas.

Não sacrifique precisão técnica por estética.

Não transforme assuntos complexos em resumos superficiais.

Não utilize questões genéricas apenas para aumentar a quantidade.

Não elimine assuntos complementares do curso original.

Não apresente recursos específicos de Databricks como recursos universais do Apache Spark.

Não utilize execução fictícia de PySpark.

A aplicação deverá priorizar conteúdo, clareza, usabilidade e confiabilidade.

**ENTREGA FINAL:**

Um arquivo `apache_spark_associate_study.html`, completo, autocontido, responsivo, interativo e executável offline, funcionando como um ambiente profissional de estudos e preparação para a certificação Databricks Certified Associate Developer for Apache Spark.

O produto deverá ser útil tanto para estudo aprofundado quanto para revisão rápida e simulados antes da prova.

**A especificação é o contrato do produto. Não reduzir seu escopo por conveniência de implementação. Quando houver limitações técnicas, documentá-las e propor uma solução compatível com a execução offline.**