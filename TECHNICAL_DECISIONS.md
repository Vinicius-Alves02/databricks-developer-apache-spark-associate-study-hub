# TECHNICAL_DECISIONS — Apache Spark Associate Study Hub

Registro das decisões arquiteturais e de escopo, com justificativa. Ordem cronológica.

---

## TD-000 — Análise crítica da especificação (06/12/2026)

**Contexto:** prova em 14/12/2026 (8 dias). O usuário autorizou implementação direta, sem rodada de aprovação de arquitetura.

**Verificação do Exam Guide:** consultado o guia oficial mais recente publicado pela Databricks (edição "August 2026", atualizada em 08/10/2026). Confirma: 45 questões pontuadas (podem aparecer até 10 não pontuadas), 90 minutos, 7 domínios com os pesos 30/20/20/10/10/5/5 da spec. O guia **não** fixa a versão do Spark e **não** publica nota de corte — a aplicação não inventa nenhuma das duas.

**Pontos levantados:**

1. **Escopo x prazo.** A spec completa (18 módulos com estrutura de 14 itens por assunto, dois catálogos de referência, flashcards, banco de questões, simulados, tracker) é grande demais para entregar com qualidade em 8 dias se tudo tiver a mesma profundidade. Decisão: profundidade proporcional ao peso (spec §3.1), entregando primeiro Arquitetura, DataFrame API e Spark SQL.
2. **Spark 4.x muda comportamentos cobrados.** O principal: **ANSI mode ligado por padrão** (`spark.sql.ansi.enabled=true` desde 4.0) — `cast` inválido, overflow e divisão por zero passam a lançar erro em vez de retornar `null`. Material antigo (3.x) ensina o contrário. Toda nota dependente de versão é marcada com selo de versão.
3. **Storage Levels.** A spec lista `MEMORY_ONLY_SER` e `MEMORY_AND_DISK_SER`. Em **PySpark esses níveis não existem** (dados Python são sempre serializados); eles existem só na API Scala/Java. O conteúdo explica isso em vez de apresentá-los como opções do PySpark.
4. **Mesos.** Removido como cluster manager no Spark 4.0. Cluster managers válidos: Standalone, YARN, Kubernetes (+ local).
5. **Trigger.Once.** Depreciado em favor de `availableNow` (3.4+). Documentado como tal.
6. **Separação Spark x Databricks x Delta Lake.** Implementada com selos visuais (`Apache Spark`, `Databricks`, `Delta Lake`, `Versão`), conforme spec §10.
7. **"Execução" de código.** Nenhum PySpark roda no navegador. Toda saída é marcada como "Simulação didática — saída pré-definida, não é execução real" (spec §13).
8. **localStorage em file://.** Comportamento varia (Firefox e Safari podem isolar ou bloquear). Implementado com detecção, try/catch, aviso visível e exportação/importação JSON.

## TD-001 — Mudança de escopo: sem banco de 45 questões e sem simulados (06/12/2026)

**Solicitação do usuário:** "desconsidere a parte de criar 45 questões ou simulados, pois os mesmos eu já tenho na Udemy, foque apenas no conteúdo e uma/duas questões para assimilar temas."

**Impacto na spec:** ficam **fora do escopo atual** §8.8 (Mock Exams: 45 questões, cronômetro, finalização automática, desempenho por domínio) e o banco amplo de §8.7/§9. Ficam **dentro**: 1 a 2 questões rápidas de fixação por tema, com explicação da correta e das incorretas, não reveladas antes da resposta.

**Consequência:** a estrutura de dados das questões (`QUESTION_BANK`, com domínio, módulo, dificuldade e referência) foi mantida no formato da spec, para permitir expansão futura sem refatoração. A área "Mock Exams" não aparece no menu.

## TD-002 — Arquitetura de construção: fontes separadas + build para um único HTML

**Problema:** um único arquivo HTML com centenas de KB é difícil de manter e revisar por etapas.

**Decisão:** o conteúdo é escrito em fontes separadas (Markdown por módulo, catálogos e questões em Python), e um script `build.py` gera `apache_spark_associate_study.html` **único e autocontido**. O script é ferramenta de autoria apenas; o usuário final só precisa do HTML (nenhuma dependência em tempo de execução, nenhum CDN, nenhuma fonte remota, nenhum `fetch`).

**Organização interna do HTML** (spec §7.3): `CONTENT_DATA`, `QUESTION_BANK`, `FLASHCARD_DATA`, `API_REF`, `SQL_REF` como constantes de dados; módulos JS `STORAGE_MANAGER`, `APP_STATE`, `THEME_MANAGER`, `NAVIGATION`, `RENDERERS`, `PROGRESS_MANAGER`, `QUIZ_ENGINE`, `SEARCH`.

## TD-003 — Roteamento por hash

Navegação por `location.hash` (`#/module/m05/joins`). Funciona em `file://`, permite voltar/avançar do navegador e links diretos sem servidor.

## TD-004 — Diagramas em SVG inline

SVG escrito à mão dentro do conteúdo, com cores via variáveis CSS (`currentColor`/classes), para funcionar no tema claro e escuro.

## TD-005 — Realce de sintaxe em build

O realce de código Python/SQL é feito no build (Pygments → HTML estático com classes CSS), evitando biblioteca JS em tempo de execução.

## TD-006 — Áreas de domínio como "hubs" (spec §8, itens 6–10)

As áreas Architecture & Execution, Performance & Troubleshooting, Structured Streaming, Spark Connect e Pandas API on Spark são páginas-hub geradas a partir dos módulos marcados com o domínio correspondente (objetivos oficiais, progresso, lista de assuntos e questões). Evita duplicar conteúdo entre módulo e área, e mantém uma única fonte de verdade.

## TD-007 — Revisão rápida e Quadros comparativos gerados no build

Os blocos "Dica de prova" e "Pegadinha" de todos os módulos são reunidos automaticamente na página **Revisão rápida** (spec §12, modo de revisão rápida). Os blocos "Comparação" são indexados na página **Quadros comparativos**, garantindo que as 22 comparações obrigatórias (spec §6.3) sejam encontráveis em um só lugar.

## TD-008 — Questões de fixação também no módulo e no domínio

Cada questão pertence a um assunto (aparece no fim dele), ao módulo (lista do módulo) e ao domínio (filtro na página de questões). Erros na 1ª tentativa e flashcards "Não sei" alimentam "Assuntos com maior dificuldade" no Dashboard.

## TD-009 — Limitações conhecidas e assumidas

- Testes automatizados feitos no Chrome (headless). Firefox, Safari e Edge reais não foram testados neste ambiente; o código usa apenas APIs padrão (ES2018+, CSS `color-mix`). Em navegadores sem `color-mix`, apenas as bordas dos selos perdem a cor (degradação estética).
- Em alguns navegadores, `localStorage` sob `file://` pode ser isolado por arquivo ou bloqueado: a aplicação detecta, avisa e oferece exportação/importação JSON.
