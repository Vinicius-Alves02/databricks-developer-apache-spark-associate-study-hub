"""Domínios oficiais do exame e página de referências.
Fonte: Databricks Certified Associate Developer for Apache Spark — Exam Guide (edição "August 2026", atualizada em 08/10/2026).
Os objetivos abaixo são resumos em português dos objetivos oficiais, não citações literais."""

DOMAINS = [
    {
        "id": "df", "name": "Developing Apache Spark DataFrame/DataSet API Applications", "short": "DataFrame/Dataset API",
        "weight": 30, "approxQ": "13–14",
        "desc": "O domínio de maior peso. Manipulação de colunas e linhas, deduplicação, agregações, datas, joins, uniões, leitura e escrita com schema, UDFs, broadcast variables e accumulators.",
        "objectives": [
            "Adicionar, remover, dividir e renomear colunas; filtrar linhas; explodir arrays.",
            "Deduplicar e validar dados.",
            "Agregações: count, approx_count_distinct, mean, summary.",
            "Datas: conversão de Unix epoch e extração de componentes de data.",
            "Combinar DataFrames: inner, left, broadcast, múltiplas chaves, cross, union e union all.",
            "Ler e escrever DataFrames com schema.",
            "Ordenar, iterar, imprimir o schema e converter entre DataFrame e listas.",
            "UDFs, com e sem operadores com estado (incluindo StateStores).",
            "Broadcast variables, accumulators e o propósito de broadcast joins.",
        ],
    },
    {
        "id": "arch", "name": "Apache Spark Architecture and Components", "short": "Architecture & Components",
        "weight": 20, "approxQ": "9", "hubTitle": "Architecture & Execution",
        "desc": "Como o Spark executa: driver, executors, cluster manager, hierarquia Job → Stage → Task, lazy evaluation, particionamento, cache, storage levels e GC.",
        "objectives": [
            "Vantagens e desafios de usar Spark.",
            "Papel de cluster, driver, worker nodes/executors, CPU cores e memória.",
            "DataFrames e Datasets, ciclo de vida da SparkSession, caching, storage levels e garbage collection.",
            "Hierarquia de execução (Application → Job → Stage → Task).",
            "Configurar particionamento, incluindo shuffles e partições.",
            "Padrões de execução: actions, transformations e lazy evaluation.",
            "Recursos de Spark Core, Spark SQL, DataFrames, Pandas API on Spark, Structured Streaming e MLlib.",
        ],
    },
    {
        "id": "sql", "name": "Using Spark SQL", "short": "Spark SQL",
        "weight": 20, "approxQ": "9",
        "desc": "Spark SQL sobre DataFrames, arquivos e tabelas: leitura e escrita (JDBC, arquivos), save modes, partitionBy, tabelas persistentes e temporary views.",
        "objectives": [
            "Ler e escrever DataFrames com Spark SQL (JDBC, arquivos), incluindo overwrite e particionamento por coluna.",
            "Consultar arquivos ORC, JSON, CSV, texto e Delta diretamente e escolher save modes.",
            "Salvar tabelas persistentes com ordenação e particionamento.",
            "Registrar DataFrames como temporary views para consultas SQL.",
        ],
    },
    {
        "id": "tune", "name": "Troubleshooting and Tuning Apache Spark DataFrame API Applications", "short": "Troubleshooting & Tuning",
        "weight": 10, "approxQ": "4–5", "hubTitle": "Performance & Troubleshooting",
        "desc": "Particionamento, repartition/coalesce, data skew, redução de shuffle, AQE, logs de driver e executor, OOM e subutilização.",
        "objectives": [
            "Tuning de particionamento, repartition, coalesce, data skew e redução de shuffle.",
            "Adaptive Query Execution (AQE) e seus benefícios.",
            "Logs e monitoramento de driver e executors; diagnóstico de out-of-memory e subutilização.",
        ],
    },
    {
        "id": "stream", "name": "Structured Streaming", "short": "Structured Streaming",
        "weight": 10, "approxQ": "4–5",
        "desc": "Modelo de micro-batch, exactly-once e tolerância a falhas, streaming DataFrames, output modes, sinks, janelas, agregações e deduplicação com/sem watermark.",
        "objectives": [
            "Modelo do engine: micro-batches, exactly-once e tolerância a falhas.",
            "Criar streaming DataFrames/Datasets; output modes e sinks.",
            "Operações básicas: seleção, projeção, janelas e agregações.",
            "Deduplicação em streaming com e sem watermark.",
        ],
    },
    {
        "id": "connect", "name": "Using Spark Connect to Deploy Applications", "short": "Spark Connect",
        "weight": 5, "approxQ": "2",
        "desc": "Arquitetura cliente-servidor desacoplada do Spark Connect e modos de deployment (client, cluster, local).",
        "objectives": [
            "Recursos do Spark Connect.",
            "Modos de deployment: client, cluster e local.",
        ],
    },
    {
        "id": "pandas", "name": "Using Pandas API on Spark", "short": "Pandas API on Spark",
        "weight": 5, "approxQ": "2",
        "desc": "API pandas distribuída (pyspark.pandas) e Pandas UDFs vetorizadas com Apache Arrow.",
        "objectives": [
            "Vantagens da Pandas API on Spark.",
            "Criar e invocar Pandas UDFs.",
        ],
    },
]

REFERENCES_MD = r"""
# Official References

Hierarquia de autoridade adotada: **guia oficial da certificação → documentação do Apache Spark 4.x → documentação Databricks → curso de referência → outras fontes**. Links externos são opcionais: a aplicação funciona totalmente offline.

### Certificação

- [Página oficial da certificação](https://www.databricks.com/learn/certification/apache-spark-developer-associate) — confira o Exam Guide mais recente antes da prova.
- Exam Guide consultado para montar este app: edição “August 2026” (atualizada em 08/10/2026): 45 questões pontuadas, 90 minutos, 7 domínios.

### Apache Spark (documentação oficial)

| Área | Link |
|---|---|
| Visão geral | [spark.apache.org/docs/latest](https://spark.apache.org/docs/latest/) |
| PySpark API | [api/python](https://spark.apache.org/docs/latest/api/python/) |
| Spark SQL Guide | [sql-programming-guide](https://spark.apache.org/docs/latest/sql-programming-guide.html) |
| SQL Reference | [sql-ref](https://spark.apache.org/docs/latest/sql-ref.html) |
| Performance Tuning / AQE | [sql-performance-tuning](https://spark.apache.org/docs/latest/sql-performance-tuning.html) |
| Structured Streaming | [streaming/index](https://spark.apache.org/docs/latest/streaming/index.html) |
| Spark Connect | [spark-connect-overview](https://spark.apache.org/docs/latest/spark-connect-overview.html) |
| Pandas API on Spark | [pandas_on_spark](https://spark.apache.org/docs/latest/api/python/user_guide/pandas_on_spark/index.html) |
| Cluster Mode Overview | [cluster-overview](https://spark.apache.org/docs/latest/cluster-overview.html) |
| Configuração | [configuration](https://spark.apache.org/docs/latest/configuration.html) |
| Tuning (memória, GC) | [tuning](https://spark.apache.org/docs/latest/tuning.html) |
| Guia de migração (3.5 → 4.0) | [sql-migration-guide](https://spark.apache.org/docs/latest/sql-migration-guide.html) |

### Databricks e Delta Lake

- [Documentação Databricks](https://docs.databricks.com/)
- [Delta Lake](https://docs.delta.io/latest/index.html)

### Curso complementar

- [Udemy — Databricks Certified Associate Developer for Apache Spark 4](https://www.udemy.com/course/databricks-certified-associate-developer-for-apache-spark-4/) (material de apoio; não é autoridade superior à documentação oficial).

### Legenda dos selos

| Selo | Significado |
|---|---|
| [[spark]] | Funcionalidade nativa do projeto Apache Spark (open source) |
| [[dbx]] | Específico da plataforma Databricks (não existe no Spark open source) |
| [[delta]] | Ecossistema Delta Lake (projeto open source, integrado ao Spark; padrão no Databricks) |
| [[v:Spark 4.0+]] | Comportamento ou API dependente de versão |

### Sobre as simulações

Nenhum código PySpark é executado neste app. Blocos marcados como **Simulação didática** mostram uma saída pré-definida, escrita para explicar o comportamento — não uma execução real do Spark. Para executar de verdade, use um ambiente com PySpark 4.x (local com `pip install pyspark`) ou Databricks.
"""
