# PROJECT_STATE — Apache Spark Associate Study Hub

**Atualizado em:** 06/12/2026 · **Versão:** v1.0 · **Prova:** 14/12/2026

## Objetivo
Aplicação OnePage offline (`apache_spark_associate_study.html`) para estudar para a certificação Databricks Certified Associate Developer for Apache Spark, conforme `PROJECT_SPEC.md`, com o ajuste de escopo TD-001 (sem simulados nem banco de 45 questões; 1–2 questões de fixação por tema).

## Estrutura de arquivos
| Arquivo | Papel |
|---|---|
| `apache_spark_associate_study.html` | **Entregável**: app completo e autocontido (abrir com duplo clique) |
| `PROJECT_SPEC.md` | Especificação aprovada (contrato) |
| `PROJECT_STATE.md` | Este documento |
| `TECHNICAL_DECISIONS.md` | Análise crítica e decisões |
| `CHANGELOG.md` | Histórico de versões |
| `fonte/` | Fontes de autoria: `src/modules/m01..m18.md`, `questions.py`, `flashcards.py`, `api_ref.py`, `sql_ref.py`, `meta.py`, `shell.html`, `app.js`, `build.py`. Para editar: altere as fontes e rode `python build.py` (requer `pip install markdown pygments`); o HTML é gerado em `fonte/dist/` |

## Inventário (v1.0)
| Item | Quantidade |
|---|---:|
| Módulos | 18 |
| Assuntos | 81 |
| Diagramas SVG | 15 |
| Quadros comparativos | 34 (inclui as 22 obrigatórias) |
| Dicas de prova + pegadinhas (Revisão rápida) | 69 |
| Questões de fixação | 79 |
| Flashcards | 64 |
| PySpark API Reference | 85 |
| Spark SQL Reference | 26 |

## Status por fase
| Fase | Status |
|---|---|
| 1 — Estrutura, navegação, tema, dashboard, responsividade | ✅ Implementada e testada |
| 2 — Conteúdo dos 18 módulos | ✅ Implementado; revisão técnica feita pelo autor contra a documentação do Spark 4.x (ver limitações) |
| 3 — Catálogos, busca, filtros, favoritos | ✅ Implementado e testado |
| 4 — Flashcards e questões de fixação | ✅ Implementado e testado. Simulados fora do escopo (TD-001) |
| 5 — Persistência, export/import, tracker | ✅ Implementado e testado |
| 6 — Validação | ✅ Chrome (headless) · ⚠️ Firefox/Safari/Edge reais não testados |

## Testes realizados (Chrome headless, abertura via `file://`)
- Todas as 113 rotas (páginas, módulos e assuntos) renderizam sem erro de JavaScript.
- Fluxos: marcar estudado (tecla `m`), navegação `[`/`]`, questão errada → correta revelada → tentar novamente, assuntos com dificuldade no Dashboard, classificação de flashcard, favoritos, persistência do tema após recarregar, exportação JSON, reinício com confirmação, importação válida, rejeição de JSON inválido, filtros do catálogo e da revisão, busca com teclado.
- Mobile (390 px): menu abre/fecha, sem rolagem horizontal da página.
- Armazenamento bloqueado (simulado): aviso exibido e app continua funcionando na sessão.

## Não testado / limitações
- Firefox, Safari e Edge reais (ver TD-009).
- Nenhum código PySpark é executado; as saídas são simulações didáticas sinalizadas.
- Comportamentos dependentes de versão foram descritos para Spark 4.x; o Exam Guide não fixa versão.

## Próxima etapa sugerida
Uso nos estudos e ajustes conforme feedback (ex.: aprofundar algum tema, mais questões de fixação em temas de erro recorrente).
