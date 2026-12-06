"""SQL_REF — catálogo Spark SQL. Campos: id, name, cat, desc, syntax (md), notes, df (md), domains, ref."""
SQL = []


def S(id, name, cat, desc, syntax, notes="", df="", domains=("sql",), ref=""):
    SQL.append(dict(id=id, name=name, cat=cat, desc=desc, syntax=syntax, notes=notes, df=df, domains=list(domains), ref=ref))


def sql(code):
    return "```sql\n" + code.strip("\n") + "\n```"


def py(code):
    return "```python\n" + code.strip("\n") + "\n```"


S("select", "SELECT / WHERE / ORDER BY / LIMIT", "SELECT", "Consulta básica.", sql("SELECT loja, valor FROM vendas WHERE valor > 0 ORDER BY valor DESC LIMIT 10;"),
  "`ORDER BY` é ordenação global (shuffle).", py('vendas.select("loja", "valor").filter("valor > 0").orderBy(F.desc("valor")).limit(10)'), ref="m06/sql-queries")
S("groupby", "GROUP BY / HAVING", "Aggregations", "Agrupa e filtra após agregar.", sql("SELECT loja, SUM(valor) AS total FROM vendas GROUP BY loja HAVING SUM(valor) > 1000;"),
  "HAVING filtra grupos; WHERE filtra linhas antes.", py('vendas.groupBy("loja").agg(F.sum("valor").alias("total")).filter("total > 1000")'), ref="m06/sql-queries")
S("agg-fns", "COUNT / SUM / AVG / MIN / MAX / approx_count_distinct", "Aggregations", "Funções de agregação.", sql("SELECT COUNT(*), COUNT(bonus), COUNT(DISTINCT cargo), approx_count_distinct(cliente), AVG(sal) FROM f;"),
  "`COUNT(col)` ignora nulos.", ref="m05/aggregations")
S("joins", "JOIN (INNER, LEFT, RIGHT, FULL, SEMI, ANTI, CROSS)", "JOIN", "Junções.", sql("SELECT * FROM emp e LEFT JOIN dept d ON e.dept_id = d.dept_id;\nSELECT * FROM emp e LEFT SEMI JOIN dept d ON e.dept_id = d.dept_id;\nSELECT * FROM emp e LEFT ANTI JOIN dept d ON e.dept_id = d.dept_id;\nSELECT * FROM a CROSS JOIN b;"),
  "`JOIN` sozinho = INNER. `USING (col)` evita coluna duplicada.", py('emp.join(dept, "dept_id", "left_anti")'), domains=("sql", "df"), ref="m05/joins")
S("join-hints", "Hints de join e particionamento", "JOIN", "Sugere estratégias ao otimizador.", sql("SELECT /*+ BROADCAST(d) */ * FROM f JOIN d ON f.k = d.k;\nSELECT /*+ MERGE(a, b) */ ...;\nSELECT /*+ SHUFFLE_HASH(b) */ ...;\nSELECT /*+ REPARTITION(100, loja) */ * FROM vendas;\nSELECT /*+ COALESCE(4) */ * FROM vendas;"),
  "Prioridade: BROADCAST > MERGE > SHUFFLE_HASH > SHUFFLE_REPLICATE_NL.", domains=("sql", "tune"), ref="m07/join-hints")
S("union", "UNION / UNION ALL / INTERSECT / EXCEPT", "SELECT", "Operações de conjunto.", sql("SELECT * FROM a UNION ALL SELECT * FROM b;   -- mantém duplicatas\nSELECT * FROM a UNION SELECT * FROM b;       -- remove duplicatas\nSELECT * FROM a EXCEPT SELECT * FROM b;"),
  "Por posição de coluna.", py("a.union(b)            # UNION ALL\na.union(b).distinct() # UNION"), domains=("sql", "df"), ref="m05/union-actions")
S("cte", "WITH (CTE)", "CTEs", "Subconsultas nomeadas.", sql("WITH ok AS (SELECT * FROM vendas WHERE valor > 0)\nSELECT loja, COUNT(*) FROM ok GROUP BY loja;"),
  ref="m06/sql-queries")
S("window", "Funções de janela (OVER)", "Window Functions", "Ranking, running totals, lag/lead.", sql("SELECT nome, RANK() OVER (PARTITION BY depto ORDER BY sal DESC) AS rk,\n       SUM(v) OVER (PARTITION BY conta ORDER BY data ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS saldo,\n       LAG(v, 1) OVER (PARTITION BY conta ORDER BY data) AS anterior\nFROM t;"),
  "Com ORDER BY e sem frame: RANGE até CURRENT ROW.", py('F.rank().over(Window.partitionBy("depto").orderBy(F.desc("sal")))'), domains=("sql", "df"), ref="m05/window-functions")
S("case", "CASE WHEN / COALESCE / NULLIF / <=>", "Functions", "Condicionais e nulos.", sql("SELECT CASE WHEN v >= 10 THEN 'alto' ELSE 'baixo' END, COALESCE(apelido, nome), a <=> b FROM t;"),
  "`<=>` é igualdade null-safe.", py('F.when(col("v") >= 10, "alto").otherwise("baixo")'), ref="m05/conditional")
S("tempview", "CREATE TEMP VIEW / GLOBAL TEMP VIEW", "DDL", "Views temporárias em SQL.", sql("CREATE OR REPLACE TEMP VIEW v AS SELECT * FROM vendas WHERE ano = 2026;\nCREATE OR REPLACE GLOBAL TEMP VIEW gv AS SELECT 1 AS x;\nSELECT * FROM global_temp.gv;"),
  "Global temp view exige `global_temp.`.", py('df.createOrReplaceTempView("v")'), ref="m06/views")
S("create-table", "CREATE TABLE ... USING / PARTITIONED BY / CLUSTERED BY", "DDL", "Cria tabelas persistentes.", sql("CREATE TABLE vendas (id BIGINT, loja STRING, ano INT) USING parquet PARTITIONED BY (ano);\nCREATE TABLE vb (id BIGINT, c BIGINT) USING parquet CLUSTERED BY (c) SORTED BY (id) INTO 8 BUCKETS;\nCREATE TABLE ext (id INT) USING csv LOCATION '/ext/dados';   -- externa"),
  "Spark 4: sem USING usa o formato padrão (Parquet); Spark 3: Hive.", py('df.write.partitionBy("ano").saveAsTable("vendas")'), ref="m06/tables")
S("ctas", "CREATE TABLE AS SELECT (CTAS)", "DDL", "Cria e popula a tabela a partir de uma query.", sql("CREATE TABLE top USING delta AS SELECT * FROM vendas WHERE valor > 1000;"), ref="m06/tables")
S("insert", "INSERT INTO / INSERT OVERWRITE", "DML", "Insere dados.", sql("INSERT INTO vendas SELECT * FROM staging;\nINSERT OVERWRITE vendas SELECT * FROM staging;\nINSERT INTO vendas PARTITION (ano = 2026) SELECT id, loja FROM s;"),
  "INSERT casa colunas por posição.", py('df.write.insertInto("vendas")              # por posição\ndf.write.mode("overwrite").saveAsTable("vendas")'), ref="m06/tables")
S("merge", "MERGE INTO / UPDATE / DELETE", "DML", "Upsert e DML (formatos que suportam, ex.: Delta).", sql("MERGE INTO t USING s ON t.id = s.id\nWHEN MATCHED THEN UPDATE SET *\nWHEN NOT MATCHED THEN INSERT *;\nUPDATE t SET ativo = false WHERE id = 1;\nDELETE FROM t WHERE id = 2;"),
  "Não funciona em tabelas Parquet simples.", domains=("sql", "df"), ref="m05/delta")
S("drop-alter", "DROP / ALTER / DESCRIBE / SHOW", "DDL", "Gerenciamento de objetos.", sql("DROP TABLE IF EXISTS t;   -- gerenciada: apaga dados; externa: só metadados\nALTER TABLE t ADD COLUMNS (c STRING);\nDESCRIBE TABLE EXTENDED t;\nSHOW TABLES; SHOW PARTITIONS t;"),
  ref="m06/tables")
S("files", "SELECT * FROM formato.`caminho`", "Files", "Consulta direta a arquivos.", sql("SELECT * FROM parquet.`/data/vendas`;\nSELECT * FROM json.`/data/eventos`;\nSELECT * FROM orc.`/d`; SELECT * FROM text.`/log.txt`; SELECT * FROM delta.`/delta/t`;"),
  "Caminho entre crases. CSV direto não lê header.", ref="m06/files-direct")
S("using-options", "CREATE TEMP VIEW ... USING ... OPTIONS", "Files", "Fonte com opções (CSV com header, JDBC).", sql("CREATE TEMP VIEW c USING csv OPTIONS (path '/d.csv', header 'true', inferSchema 'true');\nCREATE TEMP VIEW pg USING jdbc OPTIONS (url 'jdbc:postgresql://h/db', dbtable 'public.t', user 'u', password '***');"),
  ref="m06/files-direct")
S("explain", "EXPLAIN [EXTENDED | FORMATTED | COST | CODEGEN]", "Plans", "Mostra o plano.", sql("EXPLAIN FORMATTED SELECT loja, SUM(v) FROM vendas GROUP BY loja;"), "`Exchange` = shuffle.",
  py('df.explain(mode="formatted")'), domains=("sql", "arch"), ref="m06/sql-explain-cache")
S("cache", "CACHE TABLE / UNCACHE / CLEAR CACHE", "Cache", "Cache via SQL.", sql("CACHE TABLE vendas;          -- eager\nCACHE LAZY TABLE vendas;     -- lazy\nUNCACHE TABLE vendas; CLEAR CACHE;"),
  "`CACHE TABLE` é eager; `df.cache()` é lazy.", py('spark.catalog.cacheTable("vendas")'), domains=("sql", "arch"), ref="m06/sql-explain-cache")
S("arrays", "Arrays: explode, size, element_at, array_contains", "Arrays", "Funções de array.", sql("SELECT id, explode(tags) AS tag FROM p;\nSELECT id, tag FROM p LATERAL VIEW OUTER explode(tags) t AS tag;\nSELECT size(tags), element_at(tags, 1), tags[0], array_contains(tags, 'x') FROM p;"),
  "`tags[0]` 0-based; `element_at` 1-based.", py('df.select(F.explode("tags"))'), domains=("sql", "df"), ref="m06/sql-functions")
S("structs-maps", "Structs e Maps", "Structs / Maps", "Acesso a campos e chaves.", sql("SELECT local.uf, attrs['cor'], map_keys(attrs), named_struct('a', 1, 'b', 2) FROM p;"),
  py('df.select("local.uf", F.col("attrs")["cor"])'), domains=("sql", "df"), ref="m06/sql-functions")
S("dates", "Funções de data", "Date and String Functions", "Datas e timestamps.", sql("SELECT to_date('25/12/2026', 'dd/MM/yyyy'), date_format(dt, 'yyyy-MM'), year(dt), datediff(fim, inicio),\n       date_add(dt, 7), unix_timestamp(ts), from_unixtime(epoch), timestamp_seconds(epoch) FROM t;"),
  "`from_unixtime` retorna string.", domains=("sql", "df"), ref="m05/date-functions")
S("strings", "Funções de string", "Date and String Functions", "Texto.", sql("SELECT concat(a, b), concat_ws('-', a, b), split(s, ','), substring(s, 1, 3), trim(s), upper(s), length(s),\n       regexp_replace(tel, '[^0-9]', ''), regexp_extract(email, '@(.+)$', 1) FROM t;"),
  "`concat` com null → null.", domains=("sql", "df"), ref="m05/string-functions")
S("try", "try_cast / try_divide / try_to_timestamp", "Functions", "Versões tolerantes a erro (úteis com ANSI).", sql("SELECT try_cast('abc' AS INT), try_divide(1, 0), try_to_timestamp('x');   -- todos NULL"),
  "Spark 4: ANSI ligado por padrão; cast inválido sem `try_` gera erro.", domains=("sql", "df"), ref="m05/columns")
S("udf-sql", "UDF em SQL", "Functions", "Usar Python UDF registrada.", sql("SELECT dobro(idade) FROM pessoas;"), "Registre antes com `spark.udf.register`.",
  py('spark.udf.register("dobro", lambda x: x * 2, "int")'), domains=("sql", "df"), ref="m05/udf")
S("delta-time", "Time travel e manutenção Delta", "Delta", "Versões e otimização.", sql("SELECT * FROM t VERSION AS OF 3;\nSELECT * FROM t TIMESTAMP AS OF '2026-12-01';\nDESCRIBE HISTORY t;\nOPTIMIZE t ZORDER BY (c);\nVACUUM t;"),
  "Recursos do Delta Lake, não do Spark puro.", domains=("sql",), ref="m18/optimize-skipping")
