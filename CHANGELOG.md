# CHANGELOG — Apache Spark Associate Study Hub

## v1.0 — 06/12/2026
- Conteúdo completo dos 18 módulos (81 assuntos), com profundidade proporcional ao peso do exame.
- 15 diagramas SVG (arquitetura, lazy evaluation, narrow/wide, hierarquia de execução, Catalyst, broadcast join, sort merge join, memória, deploy modes, AQE, skew, streaming, janelas/watermark, Spark Connect, conversões pandas).
- 34 quadros comparativos (incluindo as 22 comparações obrigatórias), 69 dicas de prova/pegadinhas reunidas na Revisão rápida.
- 79 questões de fixação (1–2 por tema) com explicação de todas as alternativas.
- PySpark API Reference (85 entradas) e Spark SQL Reference (26 entradas), com filtros por nome, categoria, tipo de operação e domínio.
- 64 flashcards com classificação Não sei / Preciso revisar / Dominei.
- Notas de compatibilidade Spark 4 (ANSI por padrão, Mesos removido, `_SER` inexistente no PySpark, `availableNow`, `pyspark-client`, `transformWithState`, CREATE TABLE sem USING).
- Ajustes: rótulo de linguagem não sobrepõe código no celular; botão "Marcar como estudado" deixa de ser fixo em telas pequenas; contraste de botões no tema escuro.
- Fontes de autoria na subpasta `fonte/` (Markdown + `build.py`).

## v0.1 — 06/12/2026
- Estrutura do app em arquivo único `apache_spark_associate_study.html` (offline, `file://`, sem dependências).
- Navegação por hash, menu lateral responsivo, tema claro/escuro, busca global, atalhos (`/`, `t`, `m`, `[`, `]`).
- Dashboard, Exam Blueprint, hubs por domínio, Revisão rápida, Quadros comparativos, Favoritos, Progress Tracker.
- Persistência em localStorage com detecção/aviso, exportação e importação JSON validada, reinício com confirmação.
- Módulos 01–06 e 45 questões de fixação.
- Escopo: banco de 45 questões e simulados removidos a pedido do usuário (TD-001).
