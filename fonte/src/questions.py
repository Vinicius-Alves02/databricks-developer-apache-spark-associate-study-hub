"""QUESTION_BANK — questões de fixação (1–2 por tema). Originais; não são itens reais do exame.
Campos: id, module, topic, domain, level (basico|intermediario|avancado), stem (markdown), opts, ans (índice), exp, why (explicação por alternativa; "" na correta)."""

QUESTIONS = []


def Q(id, module, topic, domain, level, stem, opts, ans, exp, why=None):
    QUESTIONS.append(dict(id=id, module=module, topic=topic, domain=domain, level=level, stem=stem, opts=opts, ans=ans, exp=exp,
                          why=why or [""] * len(opts)))


# ---------------- M01 / M02 ----------------
Q("ARC-001", "m02", "mapreduce", "arch", "basico",
  "Qual característica explica **melhor** por que o Spark costuma ser mais rápido que o Hadoop MapReduce em pipelines com várias etapas?",
  ["O Spark replica cada resultado intermediário três vezes no HDFS.",
   "O Spark mantém dados intermediários em memória quando possível e otimiza o DAG inteiro antes de executar.",
   "O Spark dispensa o shuffle em operações de agregação.",
   "O Spark executa todo o processamento no driver, evitando tráfego de rede."],
  1, "Processamento em memória + DAG otimizado como um todo (graças à lazy evaluation) evita gravar cada etapa em disco, como fazia o MapReduce.",
  ["Replicar intermediários em HDFS é o comportamento do MapReduce, e é justamente o que o torna lento.", "",
   "Agregações por chave continuam exigindo shuffle no Spark.", "O driver coordena; quem processa os dados são os executors."])

# ---------------- M03 ----------------
Q("ARC-002", "m03", "cluster-overview", "arch", "basico",
  "Em uma aplicação Spark rodando em um cluster YARN, qual componente é responsável por **dividir um job em stages e enviar tasks** aos executors?",
  ["O cluster manager (YARN ResourceManager).", "Os worker nodes.", "O driver.", "O executor com mais memória livre."],
  2, "O driver contém o DAG Scheduler (divide o job em stages) e o Task Scheduler (envia tasks aos executors).",
  ["O cluster manager só aloca recursos (CPU/memória) e lança processos; não agenda tasks.", "Workers apenas hospedam executors.", "",
   "Executors executam tasks; não fazem o agendamento."])
Q("ARC-003", "m03", "driver-executors", "arch", "intermediario",
  "Um cluster tem 5 executors, cada um com `spark.executor.cores=4` e `spark.task.cpus=1`. Uma stage processa um DataFrame com **10 partições**. O que acontece?",
  ["As 10 tasks rodam ao mesmo tempo e 10 slots ficam ociosos.",
   "O Spark divide automaticamente as 10 partições em 20 para usar todos os slots.",
   "Só 5 tasks rodam por vez, uma por executor.",
   "A stage falha porque o número de partições é menor que o de cores."],
  0, "Há 5 × 4 = 20 slots. Uma task por partição → 10 tasks simultâneas; os outros 10 slots ficam sem trabalho (subutilização).",
  ["", "O Spark não reparticiona sozinho uma stage de leitura para ocupar slots (AQE atua sobre partições pós-shuffle).",
   "Cada executor roda até `executor.cores / task.cpus` tasks simultâneas, não só uma.", "Menos partições que cores é ineficiente, mas não é erro."])
Q("ARC-004", "m03", "session-context", "arch", "basico",
  "Qual trecho cria (ou reaproveita) corretamente uma SparkSession em PySpark?",
  ["`spark = SparkSession.builder().appName(\"app\").getOrCreate()`",
   "`spark = SparkSession.builder.appName(\"app\").getOrCreate()`",
   "`spark = SparkContext.builder.appName(\"app\").create()`",
   "`spark = SparkSession(\"app\").getOrCreate()`"],
  1, "`builder` é um **atributo** de classe (sem parênteses) que retorna um `Builder`; `getOrCreate()` devolve a sessão ativa ou cria uma.",
  ["Em Python, `builder()` com parênteses gera `TypeError`: `builder` não é chamável.", "", "`SparkContext` não tem `builder` nem `create()`.",
   "Não se constrói a sessão passando o nome da aplicação ao construtor; e o construtor não tem `getOrCreate`."])
Q("ARC-005", "m03", "databricks-intro", "arch", "basico",
  "Qual destes itens é um recurso **específico da plataforma Databricks**, e não do Apache Spark open source?",
  ["Catalyst Optimizer", "Structured Streaming", "Unity Catalog", "Spark Connect"],
  2, "Unity Catalog é a camada de governança da Databricks. Os demais fazem parte do Apache Spark.",
  ["Catalyst é o otimizador do Spark SQL, open source.", "Structured Streaming é um módulo do Apache Spark.", "", "Spark Connect foi introduzido no Apache Spark 3.4."])

# ---------------- M04 ----------------
Q("ARC-006", "m04", "transformations-actions", "arch", "basico",
  "Quantas das linhas abaixo **disparam execução** no cluster?\n\n```python\ndf2 = df.filter(df.valor > 100)      # 1\ndf3 = df2.withColumn(\"x\", df2.valor * 2)  # 2\ndf3.cache()                           # 3\nn = df3.count()                       # 4\ndf3.show(5)                           # 5\n```",
  ["Uma (linha 4).", "Duas (linhas 4 e 5).", "Três (linhas 3, 4 e 5).", "Cinco."],
  1, "`filter`, `withColumn` e `cache()` são lazy. `count()` e `show()` são actions. O `count()` também materializa o cache, e o `show()` lê do cache.",
  ["`show()` também é uma action.", "", "`cache()` só marca o DataFrame; não executa nada.", "Transformations não executam."])
Q("ARC-007", "m04", "narrow-wide", "arch", "basico",
  "Qual operação **não** provoca shuffle?",
  ["`df.groupBy(\"loja\").count()`", "`df.distinct()`", "`df.coalesce(4)` (reduzindo de 100 para 4 partições)", "`df.orderBy(\"data\")`"],
  2, "`coalesce` reduz partições juntando partições existentes sem redistribuir os dados: é uma transformation **narrow**.",
  ["Agrupar por chave exige shuffle.", "`distinct` é uma agregação sobre todas as colunas: shuffle.", "", "Ordenação global exige range partitioning: shuffle."])
Q("ARC-008", "m04", "execution-hierarchy", "arch", "intermediario",
  "Com AQE desligado e `spark.sql.shuffle.partitions=50`, o código abaixo lê dados que geram 8 partições de entrada. Considerando uma única action, quantas **stages** e **tasks** são esperadas?\n\n```python\n(spark.read.parquet(\"/vendas\")\n   .where(\"valor > 0\")\n   .groupBy(\"loja\").sum(\"valor\")\n   .write.mode(\"overwrite\").parquet(\"/out\"))\n```",
  ["1 stage, 8 tasks", "2 stages, 58 tasks", "2 stages, 16 tasks", "3 stages, 108 tasks"],
  1, "Há um shuffle (`groupBy`), logo 2 stages: a 1ª com 8 tasks (partições de entrada) e a 2ª com 50 tasks (`shuffle.partitions`). Total 58.",
  ["O `groupBy` cria uma fronteira de stage.", "", "A 2ª stage tem uma task por partição pós-shuffle (50), não 8.", "Só existe um shuffle, portanto duas stages."])
Q("ARC-009", "m04", "rdd-df-ds", "arch", "basico",
  "Sobre a API **Dataset**, qual afirmação é correta?",
  ["É a API recomendada em PySpark para tipagem estática.", "Está disponível apenas em Scala e Java.",
   "Não é otimizada pelo Catalyst.", "É sinônimo de RDD a partir do Spark 4."],
  1, "Dataset tipado existe só em Scala/Java. Em Python usa-se DataFrame (em Scala, `DataFrame = Dataset[Row]`).",
  ["Python não tem a API Dataset tipada.", "", "Datasets usam Catalyst e Tungsten.", "RDD e Dataset são abstrações diferentes."])
Q("ARC-010", "m04", "catalyst", "arch", "intermediario",
  "Um desenvolvedor executa `df2 = df.select(\"colunaQueNaoExiste\")` sem nenhuma action depois. O que acontece?",
  ["Nada, porque transformations são lazy; o erro só aparece na action.",
   "Uma `AnalysisException` é lançada imediatamente, na fase de análise do plano.",
   "A coluna é criada com valores nulos.",
   "O Catalyst remove a coluna do plano por column pruning."],
  1, "A análise (resolução de nomes contra o schema/catálogo) acontece quando o DataFrame é definido. Coluna inexistente → `AnalysisException` imediata.",
  ["Lazy evaluation adia a **execução**, não a **análise** do plano.", "", "Spark não cria colunas inexistentes.", "Column pruning remove colunas não usadas; não ignora colunas inválidas."])
Q("ARC-011", "m04", "catalyst", "arch", "intermediario",
  "No plano físico de `df.explain()`, qual operador indica que haverá **shuffle**?",
  ["`Project`", "`Filter`", "`Exchange`", "`FileScan ... PushedFilters`"],
  2, "`Exchange` (ex.: `Exchange hashpartitioning(...)`) representa a redistribuição de dados — o shuffle e a fronteira de stage.",
  ["`Project` é uma projeção (select).", "`Filter` é narrow.", "", "`PushedFilters` indica filtros empurrados para a fonte de dados."])
Q("ARC-012", "m04", "fault-tolerance", "arch", "basico",
  "Um executor falha no meio de um job. Como o Spark recupera as partições que estavam sendo processadas nele?",
  ["Restaura cópias que o driver mantém de todas as partições.",
   "Reexecuta as tasks em outros executors, recalculando os dados a partir da lineage.",
   "Interrompe a aplicação, pois a falha de executor é irrecuperável.",
   "Lê as partições do checkpoint que todo job grava automaticamente."],
  1, "O Spark guarda a lineage (DAG de transformations). Tasks perdidas são reenviadas a outros executors e recalculam os dados.",
  ["O driver não guarda cópias das partições.", "", "Falha de executor é recuperável; falha do driver é que derruba a aplicação.", "Checkpoint não é automático em batch."])
Q("ARC-013", "m04", "spark-modules", "arch", "basico",
  "Qual módulo do Spark é usado para **machine learning distribuído** com API baseada em DataFrame?",
  ["`pyspark.ml` (MLlib)", "`pyspark.mllib` como API principal", "`pyspark.pandas`", "`pyspark.sql.streaming`"],
  0, "`pyspark.ml` é a API baseada em DataFrame do MLlib.",
  ["", "`pyspark.mllib` (RDD) está em modo de manutenção.", "É a Pandas API on Spark.", "É o Structured Streaming."])

# ---------------- M05 DataFrame API ----------------
Q("DF-001", "m05", "read", "df", "basico",
  "Um arquivo `clientes.csv` tem uma linha de cabeçalho. O desenvolvedor executa `df = spark.read.csv(\"clientes.csv\")`. Qual é o resultado?",
  ["Colunas nomeadas pelo cabeçalho, com tipos inferidos.",
   "Colunas `_c0`, `_c1`, ... do tipo string, e a linha de cabeçalho aparece como um registro.",
   "Erro, porque `header` é obrigatório.",
   "Colunas nomeadas pelo cabeçalho, todas do tipo string."],
  1, "Os defaults do CSV são `header=False` e `inferSchema=False`: nomes genéricos `_cN`, tudo string, e o cabeçalho vira dado.",
  ["Exigiria `header=True, inferSchema=True`.", "", "`header` é opcional.", "Exigiria `header=True`."])
Q("DF-002", "m05", "read", "df", "intermediario",
  "Qual opção de leitura faz o Spark **lançar uma exceção** ao encontrar a primeira linha malformada em um JSON?",
  ["`.option(\"mode\", \"PERMISSIVE\")`", "`.option(\"mode\", \"DROPMALFORMED\")`", "`.option(\"mode\", \"FAILFAST\")`", "`.option(\"badRecords\", \"error\")`"],
  2, "`FAILFAST` interrompe com erro. `PERMISSIVE` (padrão) coloca nulls/_corrupt_record e `DROPMALFORMED` descarta a linha.",
  ["É o padrão: tolera e coloca nulls.", "Descarta silenciosamente.", "", "Não é uma opção válida do Spark open source."])
Q("DF-003", "m05", "columns", "df", "basico",
  "Qual linha adiciona corretamente uma coluna `pais` com o valor constante `\"BR\"`?",
  ["`df.withColumn(\"pais\", \"BR\")`", "`df.withColumn(\"pais\", lit(\"BR\"))`", "`df.withColumn(lit(\"BR\"), \"pais\")`", "`df.addColumn(\"pais\", \"BR\")`"],
  1, "O segundo argumento de `withColumn` precisa ser um `Column`; `lit()` cria uma coluna constante.",
  ["Uma string solta não é `Column`: gera erro de tipo.", "", "Ordem invertida: primeiro o nome, depois a expressão.", "`addColumn` não existe."])
Q("DF-004", "m05", "columns", "df", "intermediario",
  "O DataFrame `df` tem as colunas `id` e `nome`. O que acontece em `df.withColumnRenamed(\"idade\", \"anos\")`?",
  ["`AnalysisException` porque `idade` não existe.", "Cria a coluna `anos` com nulls.",
   "Retorna um DataFrame com as mesmas colunas, sem erro.", "Renomeia a primeira coluna para `anos`."],
  2, "`withColumnRenamed` é no-op quando a coluna de origem não existe.",
  ["Não há verificação: é no-op.", "Não cria colunas.", "", "Não renomeia por posição."])
Q("DF-005", "m05", "filter-sort", "df", "basico",
  "Qual filtro seleciona linhas com `salario` maior que 5000 **e** `depto` igual a \"TI\"?",
  ["`df.filter(col(\"salario\") > 5000 and col(\"depto\") == \"TI\")`",
   "`df.filter(col(\"salario\") > 5000 & col(\"depto\") == \"TI\")`",
   "`df.filter((col(\"salario\") > 5000) & (col(\"depto\") == \"TI\"))`",
   "`df.filter(col(\"salario\") > 5000, col(\"depto\") == \"TI\")`"],
  2, "Em Columns usa-se `&`, e cada comparação precisa de parênteses por causa da precedência de operadores em Python.",
  ["`and` tenta converter Column em bool → `ValueError`.", "Sem parênteses, `&` é avaliado antes de `>` e `==`.", "", "`filter` recebe uma única condição."])
Q("DF-006", "m05", "nulls-dedup", "df", "intermediario",
  "Um DataFrame tem 3 colunas. Qual chamada mantém apenas as linhas com **pelo menos dois valores não nulos**?",
  ["`df.dropna(how=\"all\")`", "`df.dropna(thresh=2)`", "`df.dropna(how=\"any\", thresh=1)`", "`df.na.fill(2)`"],
  1, "`thresh=n` mantém linhas com pelo menos n valores não nulos e, quando informado, prevalece sobre `how`.",
  ["Remove só linhas totalmente nulas.", "", "`thresh=1` mantém qualquer linha com um não nulo.", "`fill` preenche, não remove."])
Q("DF-007", "m05", "nulls-dedup", "df", "basico",
  "Qual afirmação sobre `df.dropDuplicates([\"cliente_id\"])` é correta?",
  ["Retorna apenas a coluna `cliente_id`, sem repetições.",
   "Mantém todas as colunas e uma linha por `cliente_id`; qual linha é mantida não é garantido.",
   "É uma action que retorna a contagem de duplicatas.",
   "Equivale a `df.distinct()`."],
  1, "`dropDuplicates(subset)` considera só as colunas do subset na comparação, mas devolve todas as colunas.",
  ["Isso seria `df.select(\"cliente_id\").distinct()`.", "", "É transformation e retorna DataFrame.", "`distinct()` compara todas as colunas; equivale a `dropDuplicates()` sem argumentos."])
Q("DF-008", "m05", "union-actions", "df", "intermediario",
  "`a` tem colunas `(id, nome)` e `b` tem `(nome, id)`, com os mesmos tipos de dados compatíveis. Qual operação junta as linhas casando as colunas **pelo nome**?",
  ["`a.union(b)`", "`a.unionAll(b)`", "`a.unionByName(b)`", "`a.join(b, \"id\", \"outer\")`"],
  2, "`union`/`unionAll` casam por posição; `unionByName` casa por nome.",
  ["Casa por posição.", "Alias de `union`: também por posição.", "", "Join combina horizontalmente, não empilha linhas."])
Q("DF-009", "m05", "union-actions", "df", "basico",
  "Qual método retorna uma **lista Python** com as 5 primeiras linhas, como objetos `Row`?",
  ["`df.show(5)`", "`df.limit(5)`", "`df.take(5)`", "`df.first(5)`"],
  2, "`take(n)` é action e retorna `list[Row]`.",
  ["`show` imprime e retorna `None`.", "`limit` é transformation e retorna DataFrame.", "", "`first()` não recebe argumento e retorna uma única `Row`."])
Q("DF-010", "m05", "string-functions", "df", "basico",
  "Para `nome = \"Ana\"`, `meio = null` e `sobrenome = \"Silva\"`, qual é o resultado de `concat_ws(\" \", \"nome\", \"meio\", \"sobrenome\")`?",
  ["`null`", "`\"Ana  Silva\"` (dois espaços)", "`\"Ana Silva\"`", "`\"Ana null Silva\"`"],
  2, "`concat_ws` ignora valores nulos. Já `concat` retornaria null.",
  ["Seria o resultado de `concat`.", "Os nulls são pulados, sem separador extra.", "", "Null não vira texto."])
Q("DF-011", "m05", "date-functions", "df", "intermediario",
  "A coluna `epoch` contém segundos desde 1970. Qual expressão produz uma coluna do tipo **timestamp**?",
  ["`F.from_unixtime(\"epoch\")`", "`F.timestamp_seconds(\"epoch\")`", "`F.unix_timestamp(\"epoch\")`", "`F.date_format(\"epoch\", \"yyyy-MM-dd\")`"],
  1, "`timestamp_seconds` converte segundos em timestamp. `from_unixtime` retorna uma **string** formatada.",
  ["Retorna string, não timestamp.", "", "Faz o caminho inverso (timestamp/string → segundos).", "Retorna string e espera data/timestamp."])
Q("DF-012", "m05", "date-functions", "df", "basico",
  "Qual expressão calcula quantos dias se passaram de `inicio` até `fim`?",
  ["`F.datediff(\"inicio\", \"fim\")`", "`F.datediff(\"fim\", \"inicio\")`", "`F.date_sub(\"fim\", \"inicio\")`", "`F.months_between(\"inicio\", \"fim\")`"],
  1, "`datediff(end, start)`: o primeiro argumento é a data final.",
  ["Ordem invertida: resultado negativo.", "", "`date_sub` subtrai um número de dias de uma data.", "Retorna meses (double), na ordem invertida."])
Q("DF-013", "m05", "complex-types", "df", "basico",
  "Um DataFrame tem 3 linhas com a coluna `tags`: `[\"a\",\"b\"]`, `[]` e `null`. Quantas linhas `df.select(F.explode(\"tags\"))` retorna?",
  ["2", "3", "4", "Erro, por causa do valor null."],
  0, "`explode` gera uma linha por elemento e descarta arrays vazios e nulos. `explode_outer` retornaria 4.",
  ["", "Arrays vazios/nulos não geram linha.", "Seria o resultado de `explode_outer`.", "Null não causa erro."])
Q("DF-014", "m05", "conditional", "df", "basico",
  "Qual é o valor de `faixa` para uma linha com `salario = null`?\n\n```python\nF.when(col(\"salario\") >= 5000, \"alta\").when(col(\"salario\") < 5000, \"baixa\")\n```",
  ["`\"baixa\"`", "`\"alta\"`", "`null`", "Erro de execução."],
  2, "Comparações com null resultam em null, que não é verdadeiro; nenhum `when` casa e, sem `otherwise`, o resultado é null.",
  ["`null < 5000` não é verdadeiro.", "`null >= 5000` não é verdadeiro.", "", "Não há erro."])
Q("DF-015", "m05", "aggregations", "df", "intermediario",
  "A coluna `bonus` tem 10 linhas, 3 delas nulas. Quais são os resultados de `F.count(\"bonus\")` e `F.count(\"*\")`?",
  ["10 e 10", "7 e 10", "7 e 7", "10 e 7"],
  1, "`count(coluna)` ignora nulos; `count(\"*\")` conta linhas.",
  ["`count(col)` não conta nulos.", "", "`count(\"*\")` conta todas as linhas.", "Invertido."])
Q("DF-016", "m05", "aggregations", "df", "intermediario",
  "Qual afirmação sobre `approx_count_distinct` está correta?",
  ["Retorna o valor exato, mas usa menos memória que `countDistinct`.",
   "É uma action que retorna um inteiro.",
   "Estima o número de distintos com erro relativo máximo controlado pelo parâmetro `rsd` (padrão 0,05).",
   "Só pode ser usado em Spark SQL."],
  2, "Usa HyperLogLog++; `rsd` é o desvio padrão relativo máximo permitido (padrão 5%).",
  ["É aproximado.", "É uma função de agregação (Column) usada em `agg`/`select`.", "", "Existe em `pyspark.sql.functions`."])
Q("DF-017", "m05", "joins", "df", "intermediario",
  "`emp` tem colunas `(id, nome, dept_id)` e `dept` tem `(dept_id, depto)`. O que `emp.join(dept, \"dept_id\", \"left_semi\")` retorna?",
  ["Linhas de `emp` com par em `dept`, só com as colunas de `emp`.",
   "Linhas de `emp` com par em `dept`, com as colunas dos dois DataFrames.",
   "Linhas de `emp` sem par em `dept`.",
   "Todas as linhas de `emp`, com `depto` nulo quando não há par."],
  0, "Left semi = `WHERE EXISTS`: filtra a esquerda pelos pares, sem trazer colunas da direita e sem duplicar.",
  ["", "Isso é um inner join.", "Isso é `left_anti`.", "Isso é `left` (outer)."])
Q("DF-018", "m05", "joins", "df", "intermediario",
  "Após `j = a.join(b, a.id == b.id)`, o comando `j.select(\"id\")` falha. Qual alternativa resolve **na própria chamada de join**?",
  ["`a.join(b, \"id\")`", "`a.join(b, a.id == b.id, \"cross\")`", "`a.join(broadcast(b), a.id == b.id)`", "`a.join(b, a.id == b.id).distinct()`"],
  0, "Passar a chave como string (ou lista de strings) faz o Spark manter uma única coluna `id` no resultado.",
  ["", "Cross join não resolve a duplicidade de coluna.", "Broadcast muda a estratégia física, não o schema.", "`distinct` não remove colunas."])
Q("DF-019", "m05", "window-functions", "df", "intermediario",
  "Salários ordenados de forma decrescente em um departamento: 9000, 7000, 7000, 5000. Qual sequência `dense_rank()` produz?",
  ["1, 2, 3, 4", "1, 2, 2, 4", "1, 2, 2, 3", "1, 1, 2, 3"],
  2, "`dense_rank` dá o mesmo valor a empates e não pula números. `rank` daria 1, 2, 2, 4 e `row_number` 1, 2, 3, 4.",
  ["É `row_number`.", "É `rank`.", "", "9000 e 7000 não estão empatados."])
Q("DF-020", "m05", "window-functions", "df", "avancado",
  "Qual janela calcula um total acumulado **linha a linha** por conta, ordenado por data, mesmo quando há datas repetidas?",
  ["`Window.partitionBy(\"conta\").orderBy(\"data\")`",
   "`Window.partitionBy(\"conta\").orderBy(\"data\").rowsBetween(Window.unboundedPreceding, Window.currentRow)`",
   "`Window.partitionBy(\"conta\")`",
   "`Window.orderBy(\"conta\").rangeBetween(-1, 0)`"],
  1, "`rowsBetween` usa a posição das linhas. O frame padrão com `orderBy` é `RANGE`, que agrupa linhas empatadas na data.",
  ["Frame padrão RANGE: datas iguais recebem o mesmo total.", "", "Sem `orderBy`, soma a partição inteira.", "Não particiona por conta e usa um range de valores."])
Q("DF-021", "m05", "udf", "df", "intermediario",
  "Um desenvolvedor cria `f = F.udf(lambda x: x * 2)` e aplica em uma coluna inteira. O que acontece com o tipo do resultado?",
  ["É inferido como `IntegerType`.", "É `StringType`, o tipo de retorno padrão de `udf`.", "A criação falha por falta de `returnType`.", "É `DoubleType`."],
  1, "O `returnType` padrão de `F.udf` é `StringType()`. Declare o tipo correto (ex.: `\"int\"`).",
  ["O Spark não infere o retorno de UDFs Python comuns.", "", "`returnType` é opcional.", "Não há conversão para double."])
Q("DF-022", "m05", "udf", "df", "basico",
  "Por que funções nativas de `pyspark.sql.functions` costumam ser mais rápidas que uma Python UDF equivalente?",
  ["Porque rodam no driver.", "Porque executam na JVM e são otimizadas pelo Catalyst, sem serializar dados para processos Python.",
   "Porque usam Apache Arrow obrigatoriamente.", "Porque são executadas apenas uma vez por partição."],
  1, "Python UDFs são caixas-pretas para o Catalyst e exigem enviar dados linha a linha entre JVM e Python.",
  ["Executam nos executors.", "", "Arrow é usado por Pandas UDFs, não pelas funções nativas.", "São avaliadas por linha, dentro do código gerado."])
Q("DF-023", "m05", "write", "df", "basico",
  "Qual é o save mode **padrão** do `DataFrameWriter` quando o destino já existe?",
  ["`append`", "`overwrite`", "`ignore`", "`errorifexists` — lança erro"],
  3, "O padrão é `errorifexists` (alias `error`).",
  ["Precisa ser explícito.", "Precisa ser explícito.", "Precisa ser explícito.", ""])
Q("DF-024", "m05", "write", "df", "intermediario",
  "O que `df.write.mode(\"ignore\").parquet(\"/out\")` faz se `/out` já contém dados?",
  ["Substitui os dados.", "Acrescenta os dados.", "Não grava nada e não lança erro.", "Lança `AnalysisException`."],
  2, "`ignore` é como `CREATE TABLE IF NOT EXISTS`: se já existe, não faz nada.",
  ["Isso é `overwrite`.", "Isso é `append`.", "", "Isso é o padrão `errorifexists`."])
Q("DF-025", "m05", "delta", "df", "basico",
  "Sobre Delta Lake, qual afirmação é correta?",
  ["É um módulo interno do Apache Spark, disponível sem pacotes extras.",
   "É um formato de tabela open source que adiciona log de transações (ACID) sobre arquivos Parquet.",
   "É um recurso exclusivo do Databricks, inexistente fora da plataforma.",
   "Substitui o Catalyst na otimização de consultas."],
  1, "Delta Lake é um projeto open source; no Spark OSS requer o pacote `delta-spark`; no Databricks é o formato padrão.",
  ["Não faz parte do Apache Spark.", "", "É open source e roda fora do Databricks.", "Não substitui o otimizador."])

# ---------------- M06 Spark SQL ----------------
Q("SQL-001", "m06", "views", "sql", "basico",
  "Após `df.createOrReplaceGlobalTempView(\"vendas\")`, qual consulta funciona?",
  ["`spark.sql(\"SELECT * FROM vendas\")`", "`spark.sql(\"SELECT * FROM global.vendas\")`",
   "`spark.sql(\"SELECT * FROM global_temp.vendas\")`", "`spark.sql(\"SELECT * FROM temp.vendas\")`"],
  2, "Global temp views ficam no banco de sistema `global_temp`.",
  ["Sem o prefixo, a view não é encontrada.", "O banco se chama `global_temp`.", "", "Não existe o banco `temp`."])
Q("SQL-002", "m06", "views", "sql", "intermediario",
  "Qual é a diferença de escopo entre temporary view e global temporary view?",
  ["Temp view vale para a aplicação; global vale para todo o cluster, entre aplicações.",
   "Temp view vale para a sessão que a criou; global vale para todas as sessões da mesma aplicação.",
   "Ambas são persistidas no metastore.",
   "Global temp view guarda uma cópia dos dados; temp view não."],
  1, "Temp view: sessão. Global temp view: aplicação (driver), até ela terminar.",
  ["Nenhuma das duas sobrevive entre aplicações.", "", "Nenhuma é persistida no metastore.", "Nenhuma copia dados; são apenas nomes para planos."])
Q("SQL-003", "m06", "sql-queries", "sql", "intermediario",
  "Qual é o equivalente na DataFrame API para `GROUP BY loja HAVING SUM(valor) > 1000`?",
  ["`df.filter(\"valor > 1000\").groupBy(\"loja\").sum(\"valor\")`",
   "`df.groupBy(\"loja\").agg(F.sum(\"valor\").alias(\"t\")).filter(\"t > 1000\")`",
   "`df.groupBy(\"loja\").having(F.sum(\"valor\") > 1000)`",
   "`df.where(F.sum(\"valor\") > 1000).groupBy(\"loja\")`"],
  1, "HAVING filtra **depois** da agregação: agregue e então aplique `filter`.",
  ["Filtra valores individuais antes de agregar: lógica diferente.", "", "`having` não existe no `GroupedData`.", "Função de agregação no `where` sem agrupamento gera erro."])
Q("SQL-004", "m06", "files-direct", "sql", "basico",
  "Como consultar diretamente, em SQL, os arquivos Parquet da pasta `/data/vendas`?",
  ["`` SELECT * FROM parquet.`/data/vendas` ``", "`SELECT * FROM '/data/vendas' USING parquet`",
   "`SELECT * FROM parquet(\"/data/vendas\")`", "`READ PARQUET '/data/vendas'`"],
  0, "Sintaxe `formato.` seguida do caminho entre crases.",
  ["", "Sintaxe inválida.", "Não é uma função de tabela.", "Comando inexistente."])
Q("SQL-005", "m06", "tables", "sql", "intermediario",
  "Uma tabela foi criada com `df.write.option(\"path\", \"/ext/vendas\").saveAsTable(\"vendas\")`. O que acontece em `DROP TABLE vendas`?",
  ["Apaga metadados e arquivos.", "Apaga só os metadados; os arquivos em `/ext/vendas` permanecem.",
   "Falha, pois tabelas externas não podem ser removidas.", "Apaga os arquivos e mantém os metadados."],
  1, "Com `path` informado, a tabela é **externa** (unmanaged): o DROP remove só a entrada do catálogo.",
  ["Esse é o comportamento de tabela gerenciada.", "", "Tabelas externas podem ser removidas.", "Comportamento inexistente."])
Q("SQL-006", "m06", "tables", "sql", "avancado",
  "Qual código grava uma tabela persistente **com buckets ordenados** por data?",
  ["`df.write.sortBy(\"data\").parquet(\"/out\")`",
   "`df.write.bucketBy(8, \"cliente_id\").sortBy(\"data\").saveAsTable(\"vendas\")`",
   "`df.write.bucketBy(8, \"cliente_id\").sortBy(\"data\").parquet(\"/out\")`",
   "`df.write.partitionBy(\"data\").sortBy(\"cliente_id\").save()`"],
  1, "`sortBy` só funciona com `bucketBy`, e bucketing só com `saveAsTable`.",
  ["`sortBy` sem `bucketBy` gera erro.", "", "`bucketBy` não é suportado com `save`/`parquet` por caminho.", "`sortBy` exige `bucketBy`."])
Q("SQL-007", "m06", "sql-explain-cache", "sql", "intermediario",
  "Qual é a diferença entre `CACHE TABLE vendas` (SQL) e `spark.table(\"vendas\").cache()`?",
  ["Nenhuma: ambos são lazy.", "`CACHE TABLE` é eager por padrão; `.cache()` é lazy.",
   "`CACHE TABLE` grava em disco; `.cache()` só em memória.", "`.cache()` é eager; `CACHE TABLE` é lazy."],
  1, "`CACHE TABLE` materializa imediatamente (use `CACHE LAZY TABLE` para lazy). `cache()` espera a próxima action.",
  ["O SQL é eager.", "", "Ambos usam MEMORY_AND_DISK (com variações); não é essa a diferença.", "Invertido."])

# ---------------- M07 Joins físicos ----------------
Q("TUN-001", "m07", "broadcast-join", "tune", "basico",
  "`vendas` tem 2 TB e `lojas` tem 3 MB. Qual alteração tende a **eliminar o shuffle de `vendas`** no join por `loja_id`?",
  ["`vendas.repartition(1000).join(lojas, \"loja_id\")`", "`vendas.join(broadcast(lojas), \"loja_id\")`",
   "`vendas.join(lojas.coalesce(1), \"loja_id\")`", "`vendas.join(lojas, \"loja_id\", \"cross\")`"],
  1, "No broadcast hash join, a tabela pequena é copiada para todos os executors e a grande não precisa ser redistribuída.",
  ["`repartition` acrescenta um shuffle.", "", "`coalesce` em lojas não muda a necessidade de redistribuir vendas em um sort merge join.", "Cross join é um produto cartesiano: resultado diferente e muito mais caro."])
Q("TUN-002", "m07", "smj-shj", "tune", "intermediario",
  "No plano físico de um join aparecem `Exchange hashpartitioning` nos dois lados, seguidos de `Sort` e de um operador de join. Qual estratégia é essa?",
  ["Broadcast Hash Join", "Sort Merge Join", "Broadcast Nested Loop Join", "Cartesian Product"],
  1, "Shuffle dos dois lados + ordenação + merge = Sort Merge Join, padrão para equi-joins entre tabelas grandes.",
  ["Teria `BroadcastExchange` e nenhum shuffle do lado grande.", "", "Usado para condições sem igualdade, com broadcast.", "Sem chave de junção; não ordena."])
# ---------------- M08 Memória e deploy ----------------
Q("TUN-003", "m08", "spill-oom", "tune", "intermediario",
  "Uma aplicação falha com `OutOfMemoryError` **no driver** logo após `pdf = df.toPandas()` em um DataFrame de 50 GB. Qual é a causa mais provável?",
  ["Partições pós-shuffle em excesso.", "Todos os dados estão sendo trazidos para a memória do driver.",
   "O AQE está desligado.", "Os executors estão com pouca memória de overhead."],
  1, "`toPandas()`, assim como `collect()`, materializa o DataFrame inteiro no driver.",
  ["O número de partições não explica OOM no driver nesse cenário.", "", "AQE não muda o fato de coletar 50 GB no driver.", "O erro é no driver, não nos executors."])
Q("TUN-004", "m08", "deploy-modes", "arch", "basico",
  "Em qual modo de deployment o **driver** roda em um nó dentro do cluster, permitindo que a máquina que submeteu o job se desconecte?",
  ["Local mode", "Client mode", "Cluster mode", "Standalone mode"],
  2, "Em cluster mode, o cluster manager lança o driver dentro do cluster.",
  ["Tudo roda em um único processo local.", "O driver roda na máquina que submeteu.", "", "Standalone é um **cluster manager**, não um deploy mode."])
Q("TUN-005", "m08", "unified-memory", "arch", "avancado",
  "Sobre a memória unificada do executor, qual afirmação é correta?",
  ["Execution e storage têm tamanhos fixos e não compartilham espaço.",
   "A execution memory pode despejar blocos em cache (além da fração protegida), mas o storage não pode despejar a execution.",
   "Dados em cache ficam na user memory.",
   "A memória de overhead fica dentro do heap da JVM."],
  1, "Desde o 1.6 as duas regiões compartilham espaço; `storageFraction` protege parte do cache, e a execução tem prioridade.",
  ["Esse era o modelo estático antigo.", "", "Cache fica na storage memory.", "Overhead é fora do heap."])
# ---------------- M09 AQE ----------------
Q("TUN-006", "m09", "aqe-features", "tune", "basico",
  "Qual destas **não** é uma otimização feita pelo Adaptive Query Execution?",
  ["Juntar partições pequenas após um shuffle.", "Converter sort merge join em broadcast join com base no tamanho real.",
   "Dividir partições com skew em joins.", "Escolher o formato de arquivo de saída mais eficiente."],
  3, "AQE atua no plano físico em tempo de execução (partições, estratégia de join, skew). Não escolhe formato de saída.",
  ["É a coalescência de partições pós-shuffle.", "É a troca dinâmica de estratégia de join.", "É a otimização de skew join.", ""])
Q("TUN-007", "m09", "aqe-how", "tune", "intermediario",
  "Por que o AQE consegue tomar decisões melhores que o Catalyst sozinho?",
  ["Porque executa a query duas vezes e escolhe a mais rápida.",
   "Porque usa estatísticas reais coletadas ao fim de cada query stage (shuffle/broadcast).",
   "Porque desliga o Catalyst.",
   "Porque lê todas as estatísticas do metastore antes de começar."],
  1, "O AQE reotimiza o restante do plano com o tamanho real dos dados materializados nos shuffles.",
  ["Não reexecuta a query.", "", "Trabalha junto com o Catalyst.", "Estatísticas de metastore são estimativas, que é justamente o que o AQE complementa."])
# ---------------- M10 Cache ----------------
Q("ARC-014", "m10", "cache-persist", "arch", "intermediario",
  "Qual é o storage level usado por `DataFrame.cache()` no PySpark 4?",
  ["`MEMORY_ONLY`", "`MEMORY_AND_DISK_DESER`", "`DISK_ONLY`", "`MEMORY_ONLY_SER`"],
  1, "`DataFrame.cache()` = `persist()` com `MEMORY_AND_DISK_DESER` (memória, com fallback para disco). `RDD.cache()` usa `MEMORY_ONLY`.",
  ["É o padrão de `RDD.cache()`.", "", "Não é o padrão.", "Não existe em PySpark."])
Q("ARC-015", "m10", "storage-levels", "arch", "intermediario",
  "Um DataFrame é persistido com `StorageLevel.MEMORY_ONLY` e algumas partições não cabem na memória. O que acontece com elas?",
  ["São gravadas em disco.", "A action falha com OOM.", "Não são guardadas e são recalculadas quando necessárias.", "São replicadas em outro executor."],
  2, "Em `MEMORY_ONLY`, o que não cabe não é cacheado e é recomputado a partir da lineage.",
  ["Isso é `MEMORY_AND_DISK`.", "Não causa falha.", "", "Replicação é o sufixo `_2`."])
# ---------------- M11 Partitioning ----------------
Q("TUN-008", "m11", "repartition-coalesce", "tune", "basico",
  "Um DataFrame tem 10 partições. Quantas partições tem `df.coalesce(20)`?",
  ["20", "10", "200", "Erro"],
  1, "`coalesce` só reduz. Pedir mais partições que as existentes não muda nada; para aumentar, use `repartition`.",
  ["Só `repartition(20)` aumentaria.", "", "200 é o padrão de `shuffle.partitions`, que não se aplica aqui.", "Não gera erro."])
Q("TUN-009", "m11", "repartition-coalesce", "tune", "intermediario",
  "Após um filtro que reduziu muito os dados, um DataFrame tem 400 partições quase vazias. Antes de gravar, você quer cerca de 8 arquivos **sem um shuffle completo**. O que usar?",
  ["`df.repartition(8)`", "`df.coalesce(8)`", "`spark.conf.set(\"spark.sql.shuffle.partitions\", 8)`", "`df.write.option(\"numFiles\", 8)`"],
  1, "`coalesce` junta partições existentes sem shuffle completo.",
  ["Funciona, mas faz shuffle completo.", "", "Só afeta partições geradas por shuffles futuros.", "Essa opção não existe."])
Q("TUN-010", "m11", "partition-pruning", "tune", "intermediario",
  "Uma tabela fato particionada por `data_id` faz join com a dimensão `datas`, e o filtro `d.feriado = true` está só na dimensão. Qual recurso evita ler todas as partições da fato?",
  ["Partition pruning estático", "Dynamic Partition Pruning", "Bucketing", "Whole-stage codegen"],
  1, "O DPP usa, em tempo de execução, os valores filtrados da dimensão para podar partições da fato.",
  ["O estático exige filtro direto na coluna de partição da fato.", "", "Bucketing não poda partições de pasta.", "Codegen é de execução, não de leitura."])
# ---------------- M12 Skew / shared vars ----------------
Q("TUN-011", "m12", "data-skew", "tune", "basico",
  "Na Spark UI, uma stage tem 200 tasks: a mediana dura 4 s, mas uma task dura 15 min. Qual é o diagnóstico mais provável?",
  ["Garbage collection no driver.", "Data skew: uma chave concentra grande parte dos dados.", "Poucos executors.", "Falta de cache."],
  1, "Uma task muito acima da mediana, processando muito mais dados, é o sintoma clássico de skew.",
  ["GC no driver não afeta uma única task de executor dessa forma.", "", "Afetaria todas as tasks igualmente.", "Cache não explica uma task isolada."])
Q("DF-026", "m12", "broadcast-accumulators", "df", "intermediario",
  "Sobre accumulators, qual afirmação é correta?",
  ["As tasks podem ler e escrever o valor do accumulator.",
   "Apenas o driver lê o valor; atualizações em actions são aplicadas exatamente uma vez.",
   "Atualizações dentro de transformations são sempre aplicadas exatamente uma vez.",
   "São a forma recomendada de enviar uma tabela de lookup aos executors."],
  1, "Tasks só adicionam; o driver lê `.value`. Em transformations, reexecuções podem contar mais de uma vez.",
  ["Tasks não leem o valor.", "", "Reexecuções podem duplicar as atualizações.", "Isso é broadcast variable."])
Q("DF-027", "m12", "broadcast-accumulators", "df", "basico",
  "Qual é a diferença entre **broadcast variable** e **broadcast join**?",
  ["São a mesma coisa com nomes diferentes.",
   "Broadcast variable envia um valor somente leitura (ex.: dict) a cada executor; broadcast join envia um DataFrame pequeno para evitar shuffle em um join.",
   "Broadcast join funciona só com RDDs.",
   "Broadcast variable pode ser alterada pelas tasks."],
  1, "Ambas usam o mecanismo de broadcast, mas uma é uma variável compartilhada do Spark Core e a outra uma estratégia de join do Spark SQL.",
  ["Têm propósitos diferentes.", "", "Broadcast join é do Spark SQL/DataFrame.", "É somente leitura."])
Q("TUN-012", "m12", "salting", "tune", "avancado",
  "Qual é o objetivo do **salting** em um join com skew?",
  ["Criptografar a chave do join.", "Espalhar uma chave quente por várias partições acrescentando um valor aleatório, replicando o outro lado para cada sal.",
   "Reduzir o número de partições.", "Forçar um broadcast join."],
  1, "O sal transforma uma chave quente em N chaves, distribuindo o trabalho entre várias tasks.",
  ["Nada a ver com segurança.", "", "Aumenta a distribuição, não reduz partições.", "É uma técnica independente do broadcast."])
# ---------------- M13 GC ----------------
Q("ARC-016", "m13", "gc-tuning", "arch", "basico",
  "Onde, na Spark UI, você verifica se os executors estão gastando tempo excessivo com garbage collection?",
  ["Aba Environment", "Aba Executors (coluna GC Time)", "Aba Storage", "Aba SQL"],
  1, "A aba Executors mostra o tempo de GC por executor e destaca valores altos.",
  ["Mostra configurações.", "", "Mostra dados em cache.", "Mostra planos de queries."])
# ---------------- M14 Streaming ----------------
Q("STR-001", "m14", "output-modes-triggers", "stream", "basico",
  "Qual output mode grava **a tabela de resultado inteira** a cada trigger e só é permitido com agregações?",
  ["Append", "Update", "Complete", "Overwrite"],
  2, "Complete reescreve todo o resultado e exige agregação.",
  ["Só linhas novas e finais.", "Só linhas alteradas.", "", "Não é um output mode de streaming."])
Q("STR-002", "m14", "output-modes-triggers", "stream", "intermediario",
  "Uma query faz `groupBy(\"tipo\").count()` sem watermark e grava com `outputMode(\"append\")`. O que acontece?",
  ["Emite cada contagem uma única vez.", "Lança `AnalysisException` ao iniciar: append não é suportado com agregação sem watermark.",
   "Funciona como complete.", "Funciona como update."],
  1, "Em append, uma linha emitida não pode mudar depois. Sem watermark, a contagem nunca é final.",
  ["Contagens sem watermark nunca são finais.", "", "O Spark não troca o modo sozinho.", "O Spark não troca o modo sozinho."])
Q("STR-003", "m14", "checkpoint-exactly-once", "stream", "intermediario",
  "Quais elementos são necessários para a garantia **exactly-once** fim a fim no Structured Streaming?",
  ["Trigger contínuo e sink console.", "Fonte replayable, checkpoint (offsets/WAL) e sink idempotente.",
   "Cache do streaming DataFrame e output mode complete.", "Apenas `spark.sql.streaming.exactlyOnce=true`."],
  1, "A fonte permite reler, o checkpoint registra o progresso e o sink idempotente evita duplicar ao reprocessar.",
  ["Continuous é at-least-once e console não é tolerante a falhas.", "", "Nada disso garante exactly-once.", "Essa configuração não existe."])
Q("STR-004", "m14", "windows-watermark", "stream", "intermediario",
  "Com `withWatermark(\"ts\", \"10 minutes\")`, o maior event time visto até agora é 12:40. Qual é o watermark?",
  ["12:50", "12:40", "12:30", "Depende do horário do relógio do servidor."],
  2, "Watermark = maior event time visto − atraso tolerado = 12:40 − 10 min.",
  ["Seria somar o atraso.", "Ignora o atraso tolerado.", "", "Watermark usa event time, não processing time."])
Q("STR-005", "m14", "streaming-dedup", "stream", "intermediario",
  "Qual é o principal risco de `streamDF.dropDuplicates([\"id\"])` **sem watermark**?",
  ["Duplicatas não são removidas.", "O estado guarda todos os ids já vistos e cresce sem limite.",
   "O Spark lança erro ao iniciar.", "Só funciona com output mode complete."],
  1, "Sem watermark, o engine não sabe quando pode esquecer um id e mantém o estado indefinidamente.",
  ["As duplicatas são removidas.", "", "É uma operação suportada.", "Não exige complete."])
Q("STR-006", "m14", "sources-sinks", "stream", "basico",
  "Como se cria um streaming DataFrame lendo arquivos JSON que chegam em `/landing`?",
  ["`spark.read.json(\"/landing\").stream()`", "`spark.readStream.schema(s).json(\"/landing\")`",
   "`spark.stream.json(\"/landing\")`", "`spark.read.format(\"stream\").load(\"/landing\")`"],
  1, "Use `spark.readStream`. Para arquivos, o schema deve ser informado.",
  ["Não existe `.stream()` em DataFrame.", "", "Não existe `spark.stream`.", "Não existe o formato \"stream\"."])
Q("STR-007", "m14", "windows-watermark", "stream", "basico",
  "Qual expressão define uma janela **deslizante** de 10 minutos que avança a cada 5 minutos?",
  ["`window(\"ts\", \"5 minutes\", \"10 minutes\")`", "`window(\"ts\", \"10 minutes\", \"5 minutes\")`",
   "`session_window(\"ts\", \"10 minutes\")`", "`window(\"ts\", \"10 minutes\")`"],
  1, "`window(coluna, duração, deslocamento)`.",
  ["Parâmetros invertidos.", "", "Session window tem tamanho dinâmico.", "Sem deslocamento, é tumbling."])
# ---------------- M15 Spark Connect ----------------
Q("CON-001", "m15", "connect-architecture", "connect", "basico",
  "No Spark Connect, o que o cliente envia ao servidor?",
  ["Bytecode Java compilado.", "Planos lógicos não resolvidos, codificados em protobuf, via gRPC.",
   "Os dados brutos para processamento no servidor.", "Código Python para ser executado pelo driver."],
  1, "O cliente monta o plano não resolvido; o servidor analisa, otimiza e executa. Resultados voltam em Arrow.",
  ["O cliente não compila código.", "", "O cliente envia planos, não dados.", "O cliente envia o plano, não o script."])
Q("CON-002", "m15", "connect-tradeoffs", "connect", "intermediario",
  "Em uma sessão Spark Connect, qual código **não** funciona?",
  ["`spark.read.parquet(\"/x\").groupBy(\"a\").count().show()`", "`spark.sql(\"SELECT 1\").collect()`",
   "`spark.sparkContext.parallelize([1, 2, 3])`", "`df.createOrReplaceTempView(\"t\")`"],
  2, "O Spark Connect não expõe `SparkContext` nem a API de RDD.",
  ["DataFrame API é suportada.", "SQL é suportado.", "", "Temp views são suportadas."])
Q("CON-003", "m15", "connect-tradeoffs", "connect", "basico",
  "Qual é uma vantagem do Spark Connect em relação ao modelo clássico?",
  ["Executa o processamento no laptop do cliente.", "Um OOM na aplicação cliente não derruba o driver compartilhado.",
   "Permite usar RDDs remotamente.", "Dispensa o cluster manager."],
  1, "Cliente e servidor são processos separados: falhas do cliente ficam isoladas.",
  ["O processamento acontece no cluster.", "", "RDDs não são suportados.", "O servidor continua precisando de recursos de um cluster manager (ou modo local)."])
Q("CON-004", "m15", "connect-usage", "connect", "basico",
  "Como uma aplicação PySpark se conecta a um servidor Spark Connect em `spark-host`, porta padrão?",
  ["`SparkSession.builder.master(\"spark://spark-host:7077\").getOrCreate()`",
   "`SparkSession.builder.remote(\"sc://spark-host:15002\").getOrCreate()`",
   "`SparkSession.connect(\"spark-host\")`", "`SparkContext(\"sc://spark-host\")`"],
  1, "`builder.remote()` com a string de conexão `sc://host:porta` (padrão 15002).",
  ["Isso conecta ao master Standalone no modelo clássico.", "", "Método inexistente.", "SparkContext não é usado no Connect."])
# ---------------- M16 Pandas API ----------------
Q("PAN-001", "m16", "pandas-api", "pandas", "basico",
  "Qual é a principal vantagem da Pandas API on Spark?",
  ["Executa pandas mais rápido em uma única máquina.", "Permite usar sintaxe pandas sobre dados distribuídos, maiores que a memória de um nó.",
   "Garante a mesma ordem de linhas do pandas.", "Dispensa o Spark."],
  1, "`pyspark.pandas` oferece a API pandas executada pelo engine distribuído do Spark.",
  ["O ganho é escala, não velocidade em um nó.", "", "A ordem não é garantida sem ordenação.", "Roda sobre o Spark."])
Q("PAN-002", "m16", "pandas-conversions", "pandas", "intermediario",
  "Qual chamada converte um **Spark DataFrame** `sdf` em um DataFrame da Pandas API on Spark, sem coletar para o driver?",
  ["`sdf.toPandas()`", "`sdf.pandas_api()`", "`ps.from_pandas(sdf)`", "`sdf.to_spark()`"],
  1, "`pandas_api()` (3.2+) cria um pandas-on-Spark DataFrame distribuído.",
  ["Coleta para um pandas DataFrame no driver.", "", "Recebe um pandas DataFrame, não um Spark DataFrame.", "Esse método é do pandas-on-Spark e faz o caminho inverso."])
Q("PAN-003", "m16", "pandas-udf", "pandas", "intermediario",
  "Qual assinatura define uma Pandas UDF de **agregação** utilizável em `groupBy().agg()`?",
  ["`def f(s: pd.Series) -> pd.Series`", "`def f(s: pd.Series) -> float`",
   "`def f(it: Iterator[pd.Series]) -> Iterator[pd.Series]`", "`def f(x: int) -> int` com `@udf`"],
  1, "Series → escalar é o tipo de agregação.",
  ["Series → Series retorna o mesmo número de linhas.", "", "Iterator de Series é para inicialização cara por partição.", "É uma Python UDF comum, não vetorizada."])
Q("PAN-004", "m16", "pandas-udf", "pandas", "basico",
  "Por que Pandas UDFs costumam ser mais rápidas que Python UDFs comuns?",
  ["Rodam na JVM.", "Processam lotes de dados transferidos em formato colunar com Apache Arrow.", "São otimizadas pelo Catalyst por dentro.", "Executam no driver."],
  1, "Vetorização + Arrow eliminam a serialização linha a linha.",
  ["Rodam em processos Python.", "", "Continuam caixas-pretas para o Catalyst.", "Executam nos executors."])
# ---------------- M17 / M18 ----------------
Q("TUN-013", "m17", "small-files", "tune", "basico",
  "Um job grava com `partitionBy(\"data\")` um DataFrame com 200 partições em memória, cobrindo 365 datas. Qual mudança reduz o número de arquivos pequenos?",
  ["Aumentar `spark.sql.shuffle.partitions` para 2000.", "Chamar `repartition(\"data\")` antes da escrita.",
   "Usar `mode(\"append\")`.", "Trocar Parquet por CSV."],
  1, "Reparticionar pela coluna de partição coloca cada data em uma partição em memória: cerca de um arquivo por pasta.",
  ["Aumentaria os arquivos.", "", "O save mode não altera o número de arquivos.", "O formato não resolve o problema."])
Q("SQL-008", "m18", "optimize-skipping", "sql", "basico",
  "Qual comando do Delta Lake compacta muitos arquivos pequenos em arquivos maiores?",
  ["`VACUUM tabela`", "`OPTIMIZE tabela`", "`ANALYZE TABLE tabela`", "`REFRESH TABLE tabela`"],
  1, "`OPTIMIZE` faz bin-packing (compaction); com `ZORDER BY` também reorganiza os dados.",
  ["Remove arquivos antigos não referenciados.", "", "Coleta estatísticas para o otimizador.", "Atualiza metadados em cache."])
