"""API_REF — catálogo PySpark. Campos: id, name, cat, kind, sig, desc, params, ret, ex, notes, compat, domains, ref."""
API = []


def A(id, name, cat, kind, sig, desc, params, ret, ex="", notes="", compat="Spark 4.x", domains=("df",), ref=""):
    API.append(dict(id=id, name=name, cat=cat, kind=kind, sig=sig, desc=desc, params=params, ret=ret, ex=ex, notes=notes, compat=compat,
                    domains=list(domains), ref=ref))

N, W, AC, FN, IO, SS = "Transformation (narrow)", "Transformation (wide)", "Action", "Função (Column)", "Leitura/Escrita", "Sessão/Catálogo"


def ex(code):
    return "```python\n" + code.strip("\n") + "\n```"


# ---- Sessão ----
A("spark-builder", "SparkSession.builder", "Sessão", SS, "SparkSession.builder.appName(name).master(url).config(key, value).getOrCreate()",
  "Cria ou reaproveita a SparkSession.", "`appName`, `master` (ex.: `local[*]`), `config(chave, valor)`; `remote(url)` para Spark Connect.",
  "`SparkSession`", ex('spark = SparkSession.builder.appName("app").getOrCreate()'), "`builder` é atributo, sem parênteses.", domains=("arch",), ref="m03/session-context")
A("spark-conf", "spark.conf.set / get", "Sessão", SS, "spark.conf.set(key, value); spark.conf.get(key, default=None)",
  "Lê e altera configurações de runtime.", "`key`: nome da config; `value`: valor.", "`None` / `str`",
  ex('spark.conf.set("spark.sql.shuffle.partitions", 64)'), "Configs estáticas (ex.: memória do executor) não mudam em runtime.", domains=("arch", "tune"), ref="m11/partitions")
A("createDataFrame", "spark.createDataFrame", "Sessão", SS, "spark.createDataFrame(data, schema=None, samplingRatio=None, verifySchema=True)",
  "Cria um DataFrame a partir de lista, Rows, pandas DataFrame ou RDD.", "`data`: lista de tuplas/Row/dict, pandas DataFrame; `schema`: lista de nomes, `StructType` ou string DDL.",
  "`DataFrame`", ex('df = spark.createDataFrame([(1, "Ana")], "id INT, nome STRING")'), ref="m05/union-actions")
A("spark-sql", "spark.sql", "Sessão", SS, "spark.sql(sqlQuery, args=None, **kwargs)",
  "Executa SQL e retorna um DataFrame.", "`sqlQuery`; `args`: parâmetros nomeados (`:p`); `kwargs`: DataFrames referenciados como `{nome}`.",
  "`DataFrame`", ex('spark.sql("SELECT * FROM vendas WHERE valor > :v", args={"v": 10})'), "SELECT é lazy; DDL/DML executam imediatamente.", domains=("sql",), ref="m06/views")
A("spark-table", "spark.table", "Sessão", SS, "spark.table(tableName)", "Lê uma tabela ou view do catálogo como DataFrame.", "`tableName`: nome (pode incluir banco).",
  "`DataFrame`", ex('spark.table("global_temp.vendas_g")'), domains=("sql",), ref="m06/views")
A("catalog", "spark.catalog.*", "Catálogo", SS, "spark.catalog.listTables(dbName=None); tableExists(name); cacheTable(name); dropTempView(name)",
  "Consulta e gerencia metadados: bancos, tabelas, views, cache.", "Variam por método.", "Listas de objetos de catálogo / bool",
  ex('spark.catalog.tableExists("vendas")\nspark.catalog.dropGlobalTempView("vendas_g")'), "Também: `listDatabases`, `currentDatabase`, `isCached`, `clearCache`.", domains=("sql",), ref="m06/tables")
# ---- Leitura / escrita ----
A("read", "spark.read (DataFrameReader)", "Leitura", IO, "spark.read.format(source).schema(schema).option(key, value).load(path)",
  "Lê dados em lote de arquivos, tabelas e JDBC.", "`format`: csv, json, parquet, orc, text, jdbc, delta; `schema`: StructType/DDL; `option`: opções da fonte.",
  "`DataFrame`", ex('spark.read.option("header", True).schema("id INT, v DOUBLE").csv("/d.csv")'), "Atalhos: `csv`, `json`, `parquet`, `orc`, `text`, `jdbc`, `table`.", domains=("df", "sql"), ref="m05/read")
A("read-csv", "DataFrameReader.csv", "Leitura", IO, "spark.read.csv(path, schema=None, sep=None, header=None, inferSchema=None, mode=None, ...)",
  "Lê CSV.", "`header` (padrão False), `inferSchema` (padrão False), `sep` (\",\"), `mode` (PERMISSIVE, DROPMALFORMED, FAILFAST), `nullValue`, `dateFormat`.",
  "`DataFrame`", ex('spark.read.csv("/d.csv", header=True, inferSchema=True)'), "Sem header/inferSchema: colunas `_c0..` todas string.", domains=("df", "sql"), ref="m05/read")
A("read-json", "DataFrameReader.json", "Leitura", IO, "spark.read.json(path, schema=None, multiLine=None, mode=None, ...)",
  "Lê JSON (JSON Lines por padrão).", "`multiLine=True` para JSON com objetos em várias linhas.", "`DataFrame`", ex('spark.read.json("/eventos/", multiLine=True)'), domains=("df", "sql"), ref="m05/read")
A("read-parquet", "DataFrameReader.parquet", "Leitura", IO, "spark.read.parquet(*paths, **options)", "Lê Parquet (schema embutido).", "`paths`: um ou mais caminhos; `mergeSchema`.",
  "`DataFrame`", ex('spark.read.parquet("/vendas")'), "Formato padrão do Spark.", domains=("df", "sql"), ref="m05/read")
A("readStream", "spark.readStream", "Streaming", IO, "spark.readStream.format(source).schema(schema).option(k, v).load(path)",
  "Cria um streaming DataFrame.", "Fontes: file (csv/json/parquet...), kafka, rate, socket, delta. Arquivos exigem schema.", "`DataFrame` (isStreaming=True)",
  ex('spark.readStream.schema(s).json("/landing")'), domains=("stream",), ref="m14/sources-sinks")
A("write", "df.write (DataFrameWriter)", "Escrita", IO, "df.write.format(f).mode(m).option(k, v).partitionBy(*cols).save(path)",
  "Grava o DataFrame (action).", "`mode`: errorifexists (padrão), append, overwrite, ignore; `partitionBy`; `bucketBy`/`sortBy` (só com saveAsTable).",
  "`None`", ex('df.write.mode("overwrite").partitionBy("ano").parquet("/out")'), "Gera uma pasta com arquivos part-*.", domains=("df", "sql"), ref="m05/write")
A("saveAsTable", "DataFrameWriter.saveAsTable", "Escrita", IO, "df.write.saveAsTable(name, format=None, mode=None, partitionBy=None, **options)",
  "Grava como tabela persistente no catálogo.", "`name`; `option(\"path\", ...)` torna a tabela externa.", "`None`",
  ex('df.write.bucketBy(8, "id").sortBy("id").saveAsTable("t")'), "Casa colunas por nome em append; `insertInto` casa por posição.", domains=("sql",), ref="m06/tables")
A("writeStream", "df.writeStream", "Streaming", IO, "df.writeStream.format(f).outputMode(m).option(\"checkpointLocation\", p).trigger(...).start(path=None)",
  "Inicia uma query de streaming.", "`outputMode`: append (padrão), complete, update; `trigger`: processingTime, availableNow, once, continuous; `foreachBatch(func)`.",
  "`StreamingQuery`", ex('q = df.writeStream.format("parquet").option("path", "/o").option("checkpointLocation", "/c").start()'), domains=("stream",), ref="m14/output-modes-triggers")
# ---- Colunas ----
A("select", "DataFrame.select", "Colunas", N, "df.select(*cols)", "Projeta colunas/expressões.", "`cols`: strings, `Column`, lista ou `\"*\"`.", "`DataFrame`",
  ex('df.select("nome", (col("sal") * 1.1).alias("novo"))'), ref="m05/columns")
A("selectExpr", "DataFrame.selectExpr", "Colunas", N, "df.selectExpr(*expr)", "Projeta usando expressões SQL em string.", "`expr`: strings SQL.", "`DataFrame`",
  ex('df.selectExpr("nome", "sal * 1.1 AS novo")'), ref="m05/columns")
A("withColumn", "DataFrame.withColumn", "Colunas", N, "df.withColumn(colName, col)", "Adiciona ou substitui uma coluna.", "`colName`: str; `col`: **Column** (use `lit()` para constantes).",
  "`DataFrame`", ex('df.withColumn("pais", lit("BR"))'), "Substitui se o nome já existir. Para várias: `withColumns(dict)` (3.3+).", ref="m05/columns")
A("withColumnRenamed", "DataFrame.withColumnRenamed", "Colunas", N, "df.withColumnRenamed(existing, new)", "Renomeia uma coluna.", "`existing`, `new`: str.", "`DataFrame`",
  ex('df.withColumnRenamed("sal", "salario")'), "No-op se a coluna não existir. Várias: `withColumnsRenamed(dict)` (3.4+).", ref="m05/columns")
A("drop", "DataFrame.drop", "Colunas", N, "df.drop(*cols)", "Remove colunas.", "`cols`: nomes ou Column.", "`DataFrame`", ex('df.drop("a", "b")'), "Nome inexistente (string): no-op.", ref="m05/columns")
A("cast", "Column.cast", "Colunas", FN, "col.cast(dataType)", "Converte o tipo da coluna.", "`dataType`: string (\"int\") ou DataType.", "`Column`",
  ex('df.withColumn("v", col("v").cast("double"))'), "Spark 4 (ANSI): valor inválido gera erro; `try_cast` retorna null.", ref="m05/columns")
A("alias", "Column.alias", "Colunas", FN, "col.alias(*alias)", "Renomeia uma expressão.", "`alias`: str.", "`Column`", ex('F.sum("v").alias("total")'), "Também `name()`.", ref="m05/columns")
A("lit", "functions.lit", "Colunas", FN, "F.lit(col)", "Cria uma coluna constante.", "`col`: valor Python.", "`Column`", ex('df.withColumn("um", F.lit(1))'), ref="m05/columns")
A("expr", "functions.expr", "Colunas", FN, "F.expr(str)", "Converte uma expressão SQL em Column.", "`str`: expressão SQL.", "`Column`", ex('df.select(F.expr("upper(nome) AS n"))'), ref="m05/columns")
# ---- Filtro / ordenação ----
A("filter", "DataFrame.filter / where", "Filtro", N, "df.filter(condition)  # where é alias", "Filtra linhas.", "`condition`: Column booleana ou string SQL.", "`DataFrame`",
  ex('df.filter((col("a") > 1) & (col("b") == "x"))'), "Use `&`, `|`, `~` com parênteses.", ref="m05/filter-sort")
A("orderBy", "DataFrame.orderBy / sort", "Ordenação", W, "df.orderBy(*cols, ascending=True)", "Ordenação global.", "`cols`; `ascending`: bool ou lista.", "`DataFrame`",
  ex('df.orderBy(col("v").desc(), "nome")'), "Asc: nulls first; desc: nulls last. `sortWithinPartitions` ordena localmente.", ref="m05/filter-sort")
A("limit", "DataFrame.limit", "Filtro", N, "df.limit(num)", "Limita o número de linhas.", "`num`: int.", "`DataFrame`", ex("df.limit(10)"), "Transformation (≠ `take`).", ref="m05/filter-sort")
A("isin", "Column.isin / between / like / isNull", "Filtro", FN, "col.isin(*vals); col.between(lo, hi); col.like(p); col.isNull()", "Predicados de coluna.", "Valores ou padrões.", "`Column` booleana",
  ex('df.filter(col("uf").isin("SP", "RJ"))'), "`between` é inclusivo.", ref="m05/filter-sort")
# ---- Nulos / dedup ----
A("dropna", "DataFrame.dropna / na.drop", "Nulos", N, "df.dropna(how='any', thresh=None, subset=None)", "Remove linhas com nulos.", "`how`: any/all; `thresh`: mínimo de não nulos (prevalece sobre how); `subset`.",
  "`DataFrame`", ex('df.dropna(thresh=2, subset=["a", "b", "c"])'), ref="m05/nulls-dedup")
A("fillna", "DataFrame.fillna / na.fill", "Nulos", N, "df.fillna(value, subset=None)", "Preenche nulos.", "`value`: escalar (só colunas de tipo compatível) ou dict por coluna.", "`DataFrame`",
  ex('df.fillna({"idade": 0, "cidade": "N/D"})'), ref="m05/nulls-dedup")
A("replace", "DataFrame.na.replace", "Nulos", N, "df.na.replace(to_replace, value, subset=None)", "Substitui valores.", "`to_replace`: valor, lista ou dict; `value`.", "`DataFrame`",
  ex('df.na.replace(["N/A"], None, subset=["c"])'), ref="m05/nulls-dedup")
A("dropDuplicates", "DataFrame.dropDuplicates / distinct", "Deduplicação", W, "df.dropDuplicates(subset=None); df.distinct()", "Remove linhas duplicadas.", "`subset`: colunas consideradas.", "`DataFrame`",
  ex('df.dropDuplicates(["cliente_id"])'), "Linha mantida não determinística. Em streaming, combine com watermark.", domains=("df", "stream"), ref="m05/nulls-dedup")
A("coalesce-fn", "functions.coalesce", "Nulos", FN, "F.coalesce(*cols)", "Primeiro valor não nulo.", "`cols`.", "`Column`", ex('F.coalesce("cel", "fixo", F.lit("-"))'), "Não confundir com `DataFrame.coalesce(n)`.", ref="m05/nulls-dedup")
# ---- Combinação ----
A("union", "DataFrame.union / unionAll", "Combinação", N, "df.union(other)", "Empilha linhas por posição (UNION ALL).", "`other`: DataFrame com o mesmo nº de colunas.", "`DataFrame`",
  ex("a.union(b)"), "Não remove duplicatas. `unionAll` é alias.", ref="m05/union-actions")
A("unionByName", "DataFrame.unionByName", "Combinação", N, "df.unionByName(other, allowMissingColumns=False)", "Empilha linhas casando colunas por nome.", "`allowMissingColumns` (3.1+): preenche ausentes com null.",
  "`DataFrame`", ex("a.unionByName(b, allowMissingColumns=True)"), ref="m05/union-actions")
A("join", "DataFrame.join", "Combinação", W, "df.join(other, on=None, how=None)", "Junta dois DataFrames.", "`on`: str, lista ou expressão; `how`: inner (padrão), left, right, full, left_semi, left_anti, cross.",
  "`DataFrame`", ex('emp.join(dept, ["dept_id"], "left")'), "`on` como string evita coluna duplicada. Broadcast evita shuffle.", ref="m05/joins")
A("crossJoin", "DataFrame.crossJoin", "Combinação", W, "df.crossJoin(other)", "Produto cartesiano.", "`other`.", "`DataFrame`", ex("a.crossJoin(b)"), ref="m05/joins")
A("broadcast-fn", "functions.broadcast", "Combinação", FN, "F.broadcast(df)", "Marca um DataFrame para broadcast join.", "`df`: lado pequeno.", "`DataFrame`",
  ex('vendas.join(F.broadcast(lojas), "loja_id")'), "Limiar automático: `spark.sql.autoBroadcastJoinThreshold` (10 MB).", domains=("df", "tune"), ref="m07/broadcast-join")
# ---- Agregação ----
A("groupBy", "DataFrame.groupBy().agg()", "Agregação", W, "df.groupBy(*cols).agg(*exprs)", "Agrupa e agrega.", "`exprs`: funções de agregação ou dict.", "`DataFrame`",
  ex('df.groupBy("d").agg(F.count("*").alias("n"), F.avg("v"))'), "Atalhos: `count()`, `sum()`, `avg()`, `min()`, `max()`, `pivot()`.", ref="m05/aggregations")
A("count-fn", "functions.count / count_distinct", "Agregação", FN, "F.count(col); F.count_distinct(col, *cols)", "Conta valores não nulos / distintos.", "`\"*\"` conta linhas.", "`Column`",
  ex('F.count("*"), F.countDistinct("cargo")'), "`countDistinct` é alias.", ref="m05/aggregations")
A("approx_count_distinct", "functions.approx_count_distinct", "Agregação", FN, "F.approx_count_distinct(col, rsd=None)", "Distintos aproximados (HyperLogLog++).", "`rsd`: erro relativo máximo (padrão 0,05).",
  "`Column`", ex('df.agg(F.approx_count_distinct("cliente"))'), ref="m05/aggregations")
A("summary", "DataFrame.summary / describe", "Agregação", W, "df.summary(*statistics); df.describe(*cols)", "Estatísticas descritivas.", "`statistics`: count, mean, stddev, min, max, percentis (\"25%\").",
  "`DataFrame` (valores string)", ex('df.summary("count", "min", "max").show()'), "Transformations. `describe` não traz percentis.", ref="m05/aggregations")
A("pivot", "GroupedData.pivot", "Agregação", W, "df.groupBy(*cols).pivot(pivot_col, values=None).agg(...)", "Transforma valores de uma coluna em colunas.", "`values`: lista explícita evita job extra.", "`GroupedData`",
  ex('df.groupBy("ano").pivot("tri", [1, 2, 3, 4]).sum("v")'), ref="m05/aggregations")
A("collect_list", "functions.collect_list / collect_set", "Agregação", FN, "F.collect_list(col); F.collect_set(col)", "Agrega valores em array (com / sem duplicatas).", "`col`.", "`Column` (array)",
  ex('df.groupBy("c").agg(F.collect_set("p"))'), "Ignoram nulos; ordem não garantida.", ref="m05/complex-types")
# ---- Window ----
A("window-spec", "Window.partitionBy().orderBy()", "Janela", W, "Window.partitionBy(*cols).orderBy(*cols).rowsBetween(start, end)", "Define uma janela.", "`rowsBetween`/`rangeBetween` com `Window.unboundedPreceding`, `currentRow`, `unboundedFollowing`.",
  "`WindowSpec`", ex('w = Window.partitionBy("d").orderBy(F.desc("sal"))'), "Com orderBy e sem frame: RANGE até a linha atual.", ref="m05/window-functions")
A("ranking", "row_number / rank / dense_rank", "Janela", FN, "F.row_number().over(w); F.rank().over(w); F.dense_rank().over(w)", "Funções de ranking.", "Exigem janela ordenada.", "`Column`",
  ex('df.withColumn("rk", F.dense_rank().over(w))'), "Empates: rank pula, dense_rank não.", ref="m05/window-functions")
A("lag", "functions.lag / lead", "Janela", FN, "F.lag(col, offset=1, default=None); F.lead(col, offset=1, default=None)", "Valor da linha anterior / seguinte.", "`offset`, `default`.", "`Column`",
  ex('F.lag("v").over(w)'), ref="m05/window-functions")
# ---- Strings ----
A("concat", "functions.concat / concat_ws", "String", FN, "F.concat(*cols); F.concat_ws(sep, *cols)", "Concatena strings.", "`sep` vem primeiro em concat_ws.", "`Column`",
  ex('F.concat_ws("-", "a", "b")'), "`concat` com null → null; `concat_ws` ignora null.", ref="m05/string-functions")
A("split", "functions.split", "String", FN, "F.split(str, pattern, limit=-1)", "Divide string em array.", "`pattern`: regex.", "`Column` (array<string>)", ex('F.split("tags", ",")'), ref="m05/string-functions")
A("substring", "functions.substring", "String", FN, "F.substring(str, pos, len)", "Substring.", "`pos`: 1-based.", "`Column`", ex('F.substring("cpf", 1, 3)'), ref="m05/string-functions")
A("regexp_replace", "functions.regexp_replace / regexp_extract", "String", FN, "F.regexp_replace(string, pattern, replacement); F.regexp_extract(str, pattern, idx)", "Regex: substituir / extrair.", "`idx`: grupo.", "`Column`",
  ex('F.regexp_replace("tel", r"\\D", "")'), "`regexp_extract` sem match retorna \"\".", ref="m05/string-functions")
A("trim-upper", "trim / upper / lower / length", "String", FN, "F.trim(col); F.upper(col); F.lower(col); F.length(col)", "Limpeza e caixa.", "`col`.", "`Column`", ex('F.upper(F.trim("uf"))'), ref="m05/string-functions")
# ---- Datas ----
A("to_date", "functions.to_date / to_timestamp", "Data", FN, "F.to_date(col, format=None); F.to_timestamp(col, format=None)", "String → date/timestamp.", "`format`: padrão Java (`dd/MM/yyyy`).", "`Column`",
  ex('F.to_date("d", "dd/MM/yyyy")'), "ANSI (Spark 4): inválido gera erro; use `try_to_timestamp`.", ref="m05/date-functions")
A("date_format", "functions.date_format", "Data", FN, "F.date_format(date, format)", "Date/timestamp → string formatada.", "`format`: `yyyy-MM-dd`, `MM` mês, `mm` minuto.", "`Column` (string)",
  ex('F.date_format("dt", "MM/yyyy")'), ref="m05/date-functions")
A("date-parts", "year / month / dayofmonth / dayofweek", "Data", FN, "F.year(c); F.month(c); F.dayofmonth(c); F.dayofweek(c); F.hour(c)", "Extrai componentes.", "`c`: date/timestamp.", "`Column` (int)",
  ex('F.year("dt")'), "`dayofweek`: domingo = 1.", ref="m05/date-functions")
A("datediff", "functions.datediff / date_add / date_sub", "Data", FN, "F.datediff(end, start); F.date_add(start, days); F.date_sub(start, days)", "Aritmética de datas.", "Ordem de datediff: fim, início.", "`Column`",
  ex('F.datediff(F.current_date(), "dt")'), ref="m05/date-functions")
A("unix_timestamp", "unix_timestamp / from_unixtime / timestamp_seconds", "Data", FN, "F.unix_timestamp(ts=None, format='yyyy-MM-dd HH:mm:ss'); F.from_unixtime(sec, format=...); F.timestamp_seconds(sec)",
  "Conversões com Unix epoch.", "`sec`: segundos desde 1970.", "long / **string** / timestamp", ex('F.timestamp_seconds("epoch")'), "`from_unixtime` retorna string.", ref="m05/date-functions")
A("window-fn", "functions.window / session_window", "Data", FN, "F.window(timeColumn, windowDuration, slideDuration=None); F.session_window(timeColumn, gapDuration)",
  "Janelas de tempo (batch ou streaming).", "Durações como \"10 minutes\".", "`Column` (struct start/end)", ex('df.groupBy(F.window("ts", "10 minutes", "5 minutes")).count()'), domains=("stream",), ref="m14/windows-watermark")
A("withWatermark", "DataFrame.withWatermark", "Streaming", N, "df.withWatermark(eventTime, delayThreshold)", "Define o atraso tolerado para event time.", "`eventTime`: coluna; `delayThreshold`: \"10 minutes\".",
  "`DataFrame`", ex('df.withWatermark("ts", "10 minutes")'), "Limita estado de agregações e dedup.", domains=("stream",), ref="m14/windows-watermark")
# ---- Complexos / condicional ----
A("explode", "functions.explode / explode_outer / posexplode", "Arrays/Maps", FN, "F.explode(col); F.explode_outer(col); F.posexplode(col)", "Uma linha por elemento.", "`col`: array ou map.", "`Column`",
  ex('df.select("id", F.explode("tags").alias("tag"))'), "`explode` descarta arrays vazios/nulos.", ref="m05/complex-types")
A("array_contains", "array_contains / size / element_at / getItem", "Arrays/Maps", FN, "F.array_contains(col, value); F.size(col); F.element_at(col, idx); col.getItem(k)", "Acesso a arrays e maps.", "`element_at` 1-based; `getItem` 0-based.",
  "`Column`", ex('F.element_at("tags", -1)'), ref="m05/complex-types")
A("when", "functions.when / otherwise", "Condicional", FN, "F.when(condition, value).when(...).otherwise(value)", "Expressão condicional (CASE WHEN).", "`condition`: Column booleana.", "`Column`",
  ex('F.when(col("v") > 10, "alto").otherwise("baixo")'), "Sem otherwise → null.", ref="m05/conditional")
A("greatest", "functions.greatest / least", "Condicional", FN, "F.greatest(*cols); F.least(*cols)", "Maior / menor valor entre colunas.", "≥ 2 colunas.", "`Column`", ex('F.greatest("q1", "q2")'), "Ignoram nulos.", ref="m05/conditional")
# ---- UDF ----
A("udf", "functions.udf", "UDF", FN, "F.udf(f=None, returnType=StringType(), useArrow=None)", "Cria uma Python UDF.", "`returnType`: padrão StringType.", "função que retorna `Column`",
  ex('@F.udf("int")\ndef dobro(x): return x * 2 if x is not None else None'), "Lenta: linha a linha, sem Catalyst.", ref="m05/udf")
A("pandas_udf", "functions.pandas_udf", "UDF", FN, "F.pandas_udf(f=None, returnType=None)", "Cria uma Pandas UDF vetorizada (Arrow).", "Tipo pelo `returnType` + type hints.", "função que retorna `Column`",
  ex('@F.pandas_udf("double")\ndef f(s: pd.Series) -> pd.Series: return s * 2'), domains=("df", "pandas"), ref="m16/pandas-udf")
A("udf-register", "spark.udf.register", "UDF", SS, "spark.udf.register(name, f, returnType=None)", "Registra UDF para uso em SQL.", "`name`, `f`, `returnType`.", "função utilizável na DataFrame API",
  ex('spark.udf.register("dobro", lambda x: x * 2, "int")'), domains=("df", "sql"), ref="m05/udf")
A("applyInPandas", "GroupedData.applyInPandas / mapInPandas", "UDF", W, "df.groupBy(...).applyInPandas(func, schema); df.mapInPandas(func, schema)", "Funções pandas sobre grupos / partições.", "`schema` de saída obrigatório.",
  "`DataFrame`", ex('df.groupBy("k").applyInPandas(f, "k string, v double")'), domains=("pandas",), ref="m16/pandas-udf")
# ---- Actions ----
A("show", "DataFrame.show", "Actions", AC, "df.show(n=20, truncate=True, vertical=False)", "Imprime linhas.", "`truncate`: True (20 chars) ou int.", "`None`", ex("df.show(5, truncate=False)"), ref="m05/union-actions")
A("collect", "DataFrame.collect", "Actions", AC, "df.collect()", "Traz todas as linhas ao driver.", "—", "`list[Row]`", ex('nomes = [r.nome for r in df.select("nome").collect()]'), "Risco de OOM no driver.", ref="m05/union-actions")
A("take", "DataFrame.take / head / first / tail", "Actions", AC, "df.take(num); df.head(n=None); df.first(); df.tail(num)", "Primeiras/últimas linhas.", "`num`.", "`list[Row]` ou `Row`", ex("df.take(5)"), "`head()` e `first()` sem n retornam uma Row.", ref="m05/union-actions")
A("count", "DataFrame.count", "Actions", AC, "df.count()", "Conta linhas.", "—", "`int`", ex("n = df.count()"), "`groupBy().count()` é transformation.", ref="m05/aggregations")
A("toPandas", "DataFrame.toPandas", "Actions", AC, "df.toPandas()", "Converte para pandas no driver.", "—", "`pandas.DataFrame`", ex("pdf = df.limit(1000).toPandas()"), "Arrow acelera com `spark.sql.execution.arrow.pyspark.enabled`.", domains=("df", "pandas"), ref="m16/pandas-conversions")
A("toLocalIterator", "DataFrame.toLocalIterator", "Actions", AC, "df.toLocalIterator(prefetchPartitions=False)", "Itera linhas trazendo uma partição por vez.", "—", "iterador de `Row`", ex("for r in df.toLocalIterator(): ..."), ref="m05/union-actions")
A("foreach", "DataFrame.foreach / foreachPartition", "Actions", AC, "df.foreach(f); df.foreachPartition(f)", "Executa uma função nos executors para cada linha/partição.", "`f`.", "`None`", ex("df.foreach(lambda r: acc.add(1))"), domains=("df",), ref="m12/broadcast-accumulators")
A("printSchema", "DataFrame.printSchema / schema / dtypes / columns", "Schema", SS, "df.printSchema(); df.schema; df.dtypes; df.columns", "Inspeciona o schema.", "—", "`None` / StructType / list", ex("df.printSchema()"), "Não dispara jobs (salvo inferência na leitura).", ref="m05/read")
# ---- Partições / cache ----
A("repartition", "DataFrame.repartition", "Partições", W, "df.repartition(numPartitions, *cols)", "Redistribui com shuffle completo.", "`numPartitions` e/ou colunas (hash).", "`DataFrame`",
  ex('df.repartition(50, "loja")'), "Pode aumentar ou diminuir. `repartitionByRange` usa faixas.", domains=("tune", "arch"), ref="m11/repartition-coalesce")
A("coalesce", "DataFrame.coalesce", "Partições", N, "df.coalesce(numPartitions)", "Reduz partições sem shuffle completo.", "`numPartitions`.", "`DataFrame`", ex("df.coalesce(1).write.csv('/o')"), "Não aumenta partições.", domains=("tune", "arch"), ref="m11/repartition-coalesce")
A("cache", "DataFrame.cache / persist / unpersist", "Cache", N, "df.cache(); df.persist(storageLevel=StorageLevel.MEMORY_AND_DISK_DESER); df.unpersist(blocking=False)", "Guarda o DataFrame para reuso.", "`storageLevel`.", "`DataFrame`",
  ex("df.persist(StorageLevel.DISK_ONLY)"), "Lazy: materializa na próxima action.", domains=("arch", "tune"), ref="m10/cache-persist")
A("explain", "DataFrame.explain", "Planos", SS, "df.explain(extended=None, mode=None)", "Mostra o plano de execução.", "`mode`: simple, extended, codegen, cost, formatted.", "`None`", ex('df.explain(mode="formatted")'), domains=("arch", "tune"), ref="m04/catalyst")
A("hint", "DataFrame.hint", "Planos", N, "df.hint(name, *parameters)", "Dica ao otimizador.", "`name`: broadcast, merge, shuffle_hash, repartition, coalesce, rebalance...", "`DataFrame`", ex('b.hint("shuffle_hash")'), domains=("tune",), ref="m07/join-hints")
A("createTempView", "createOrReplaceTempView / GlobalTempView", "Views", SS, "df.createOrReplaceTempView(name); df.createOrReplaceGlobalTempView(name)", "Registra o DataFrame para SQL.", "`name`.", "`None`",
  ex('df.createOrReplaceGlobalTempView("v")\nspark.sql("SELECT * FROM global_temp.v")'), "Temp: sessão. Global: aplicação, banco global_temp.", domains=("sql",), ref="m06/views")
# ---- Pandas API ----
A("ps-dataframe", "pyspark.pandas.DataFrame", "Pandas API", SS, "ps.DataFrame(data=None, index=None, columns=None, ...)", "DataFrame com API pandas, distribuído.", "Como em pandas.", "`ps.DataFrame`",
  ex('import pyspark.pandas as ps\npsdf = ps.DataFrame({"a": [1, 2]})'), domains=("pandas",), ref="m16/pandas-api")
A("pandas_api", "DataFrame.pandas_api / to_spark", "Pandas API", SS, "sdf.pandas_api(index_col=None); psdf.to_spark(index_col=None)", "Converte entre Spark DataFrame e pandas-on-Spark.", "`index_col`.", "`ps.DataFrame` / `DataFrame`",
  ex("psdf = sdf.pandas_api()\nsdf2 = psdf.to_spark()"), "Sem coletar no driver (≠ `toPandas`).", domains=("pandas",), ref="m16/pandas-conversions")
# ---- Connect ----
A("remote", "SparkSession.builder.remote", "Spark Connect", SS, "SparkSession.builder.remote(url).getOrCreate()", "Conecta a um servidor Spark Connect.", "`url`: `sc://host:15002`.", "`SparkSession` (Connect)",
  ex('spark = SparkSession.builder.remote("sc://h:15002").getOrCreate()'), "Sem SparkContext/RDD.", compat="Spark 3.4+", domains=("connect",), ref="m15/connect-usage")
# ---- Shared vars ----
A("broadcast-var", "SparkContext.broadcast", "Variáveis compartilhadas", SS, "sc.broadcast(value)", "Envia valor somente leitura aos executors.", "`value`.", "`Broadcast` (`.value`)",
  ex('bc = spark.sparkContext.broadcast({"SP": "Sudeste"})'), "Indisponível no Spark Connect.", domains=("df",), ref="m12/broadcast-accumulators")
A("accumulator", "SparkContext.accumulator", "Variáveis compartilhadas", SS, "sc.accumulator(value, accum_param=None)", "Contador que as tasks só incrementam.", "`value` inicial.", "`Accumulator` (`.value` só no driver)",
  ex("acc = spark.sparkContext.accumulator(0)"), "Exatamente uma vez apenas em actions.", domains=("df",), ref="m12/broadcast-accumulators")
