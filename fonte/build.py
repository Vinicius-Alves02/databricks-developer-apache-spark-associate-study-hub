#!/usr/bin/env python3
"""Build do Apache Spark Associate Study Hub.

Lê as fontes em src/ e gera dist/apache_spark_associate_study.html (arquivo único, autocontido).
Ferramenta de autoria apenas: o HTML final não depende de Python, servidor nem CDN.

Uso: python3 build.py
"""
import html
import json
import re
import sys
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name, TextLexer

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

import meta  # noqa: E402
import questions  # noqa: E402
import flashcards  # noqa: E402
import api_ref  # noqa: E402
import sql_ref  # noqa: E402

FORMATTER = HtmlFormatter(nowrap=True)
BADGES = {
    "spark": '<span class="badge spark">Apache Spark</span>',
    "pyspark": '<span class="badge spark">PySpark</span>',
    "sparksql": '<span class="badge spark">Spark SQL</span>',
    "dbx": '<span class="badge dbx">Databricks</span>',
    "delta": '<span class="badge delta">Delta Lake</span>',
}
CALLOUT_TITLES = {
    "note": "Nota",
    "exam": "Dica de prova",
    "trap": "Pegadinha de certificação",
    "warn": "Erro comum",
    "version": "Compatibilidade de versão",
    "dbx": "Específico do Databricks",
    "demo": "Simulação didática",
    "compare": "Comparação",
}
CALLOUT_ICONS = {"note": "ℹ️", "exam": "🎯", "trap": "⚠️", "warn": "🐞", "version": "🏷️", "dbx": "🧱", "demo": "▶️", "compare": "⚖️"}
LANG_LABEL = {"python": "python", "py": "python", "sql": "sql", "text": "saída", "bash": "shell", "console": "saída"}

WARNINGS = []


class Stash:
    def __init__(self):
        self.items = []

    def put(self, html_str):
        tok = f"SHSTASH{len(self.items):05d}X"
        self.items.append(html_str)
        return tok

    def restore(self, s):
        # repete para restaurar stashes aninhados
        for _ in range(4):
            s = re.sub(r"<p>\s*(SHSTASH\d{5}X)\s*</p>", lambda m: self.items[int(m.group(1)[7:12])], s)
            s = re.sub(r"SHSTASH\d{5}X", lambda m: self.items[int(m.group(0)[7:12])], s)
        return s


def code_block(lang, code):
    lang = (lang or "text").strip().lower()
    try:
        lexer = get_lexer_by_name({"py": "python", "console": "text"}.get(lang, lang))
    except Exception:
        lexer = TextLexer()
    inner = highlight(code.rstrip("\n"), lexer, FORMATTER)
    label = LANG_LABEL.get(lang, lang)
    return f'<div class="codehilite" data-lang="{label}"><pre><code>{inner}</code></pre></div>'


def badges(s):
    def rep(m):
        key = m.group(1)
        if key in BADGES:
            return BADGES[key]
        if key.startswith("v:"):
            return f'<span class="badge ver">{html.escape(key[2:])}</span>'
        WARNINGS.append(f"badge desconhecido: {key}")
        return m.group(0)

    return re.sub(r"\[\[([a-z:0-9.+\- ]+?)\]\]", rep, s)


MD_EXT = ["tables", "sane_lists", "attr_list"]


def md(text, stash):
    out = markdown.markdown(text, extensions=MD_EXT)
    return stash.restore(out)


def render_markdown(text, collect=None, ctx=None):
    """Converte o markdown estendido em HTML.
    Extensões: ```lang fences, :::tipo Título ... ::: (callouts), <figure>...</figure> crus, [[badges]]."""
    stash = Stash()
    # 1) fenced code
    text = re.sub(r"^```([\w+-]*)[^\n]*\n(.*?)^```\s*$", lambda m: "\n" + stash.put(code_block(m.group(1), m.group(2))) + "\n", text, flags=re.S | re.M)
    # 2) figuras/SVG cruas
    text = re.sub(r"^<figure.*?</figure>\s*$", lambda m: "\n" + stash.put(m.group(0)) + "\n", text, flags=re.S | re.M)
    text = badges(text)

    # 3) callouts (não aninhados)
    def callout(m):
        kind, title, body = m.group(1), (m.group(2) or "").strip(), m.group(3)
        if kind not in CALLOUT_TITLES:
            WARNINGS.append(f"callout desconhecido: {kind}")
        inner = md(body, stash)
        head = title or CALLOUT_TITLES.get(kind, kind)
        extra = '<span class="demo-flag">saída pré-definida — não é execução real do Spark</span>' if kind == "demo" else ""
        block = f'<div class="callout {kind}"><div class="c-title"><span aria-hidden="true">{CALLOUT_ICONS.get(kind, "")}</span>{html.escape(head) if not title else badges(html.escape(title))}{extra}</div>{inner}</div>'
        if collect is not None:
            if kind == "compare":
                collect["compare"].append({"title": title or "Comparação", **ctx})
            if kind in ("exam", "trap"):
                collect["review"].append({"html": block, **ctx})
        return "\n" + stash.put(block) + "\n"

    text = re.sub(r"^:::(\w+)[ \t]*([^\n]*)\n(.*?)^:::\s*$", callout, text, flags=re.S | re.M)
    if ":::" in re.sub(r"SHSTASH\d{5}X", "", text):
        WARNINGS.append(f"':::' não fechado em {ctx}")
    return md(text, stash)


def inline_md(text):
    out = render_markdown(text.strip())
    m = re.fullmatch(r"<p>(.*)</p>", out.strip(), flags=re.S)
    if m and "<p>" not in m.group(1):
        return m.group(1)
    return out


def plain(html_str):
    t = re.sub(r"<[^>]+>", " ", html_str)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def parse_module(path, collect):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, flags=re.S)
    if not m:
        raise SystemExit(f"{path.name}: front matter ausente")
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    body = m.group(2)
    mod = {
        "id": fm["id"], "num": fm["num"], "title": fm["title"], "priority": fm["priority"],
        "origin": fm.get("origin", "spark"), "domains": [d.strip() for d in fm["domains"].split(",")],
        "summary": fm["summary"], "topics": [],
    }
    parts = re.split(r"^## (.+?)\s*\{#([\w-]+)\}\s*$", body, flags=re.M)
    if parts[0].strip():
        WARNINGS.append(f"{path.name}: texto antes do primeiro tópico ignorado")
    for i in range(1, len(parts), 3):
        title, tid, content = parts[i].strip(), parts[i + 1], parts[i + 2]
        prio = None
        pm = re.match(r"\s*prio:\s*(.+)\n", content)
        if pm:
            prio = pm.group(1).strip()
            content = content[pm.end():]
        ctx = {"module": mod["id"], "topic": tid}
        h = render_markdown(content, collect, ctx)
        topic = {"id": tid, "title": title, "html": h, "text": plain(h)[:6000]}
        if prio:
            topic["prio"] = prio
        mod["topics"].append(topic)
    return mod


def main():
    collect = {"compare": [], "review": []}
    modules = [parse_module(p, collect) for p in sorted((SRC / "modules").glob("m*.md"))]
    topic_keys = {f"{m['id']}/{t['id']}" for m in modules for t in m["topics"]}
    domain_ids = {d["id"] for d in meta.DOMAINS}
    for m in modules:
        for d in m["domains"]:
            if d not in domain_ids:
                WARNINGS.append(f"{m['id']}: domínio inválido {d}")

    # Questões
    qb = []
    seen = set()
    for q in questions.QUESTIONS:
        if q["id"] in seen:
            WARNINGS.append(f"questão duplicada {q['id']}")
        seen.add(q["id"])
        if f"{q['module']}/{q['topic']}" not in topic_keys:
            WARNINGS.append(f"questão {q['id']}: tópico inexistente {q['module']}/{q['topic']}")
        if not (0 <= q["ans"] < len(q["opts"])):
            WARNINGS.append(f"questão {q['id']}: ans fora do intervalo")
        why = q.get("why", [""] * len(q["opts"]))
        if len(why) != len(q["opts"]):
            WARNINGS.append(f"questão {q['id']}: why com tamanho errado")
        qb.append({
            "id": q["id"], "module": q["module"], "topic": q["topic"], "domain": q["domain"], "level": q["level"],
            "stem": render_markdown(q["stem"]), "opts": [inline_md(o) for o in q["opts"]], "ans": q["ans"],
            "exp": inline_md(q["exp"]), "why": [inline_md(w) if w else "" for w in why],
        })

    fc = []
    for f in flashcards.FLASHCARDS:
        if f.get("ref") and f["ref"] not in topic_keys:
            WARNINGS.append(f"flashcard {f['id']}: ref inexistente {f['ref']}")
        fc.append({**f, "q": inline_md(f["q"]), "a": inline_md(f["a"]), "x": inline_md(f.get("x", "")) if f.get("x") else ""})

    api = []
    for a in api_ref.API:
        if a.get("ref") and a["ref"] not in topic_keys:
            WARNINGS.append(f"api {a['id']}: ref inexistente {a['ref']}")
        api.append({**a, "params": inline_md(a["params"]), "ret": inline_md(a["ret"]), "notes": inline_md(a.get("notes", "")) if a.get("notes") else "",
                    "compat": inline_md(a.get("compat", "Spark 4.x")), "ex": render_markdown(a["ex"]) if a.get("ex") else ""})
    sq = []
    for a in sql_ref.SQL:
        if a.get("ref") and a["ref"] not in topic_keys:
            WARNINGS.append(f"sql {a['id']}: ref inexistente {a['ref']}")
        sq.append({**a, "syntax": render_markdown(a["syntax"]), "syntaxText": plain(a["syntax"]), "notes": inline_md(a.get("notes", "")) if a.get("notes") else "",
                   "df": render_markdown(a["df"]) if a.get("df") else ""})

    content = {"domains": meta.DOMAINS, "modules": modules, "compare": collect["compare"], "review": collect["review"],
               "referencesHtml": render_markdown(meta.REFERENCES_MD)}

    def js_const(name, obj):
        s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        s = s.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
        return f"const {name} = {s};\n"

    data = "".join([
        js_const("CONTENT_DATA", content), js_const("QUESTION_BANK", qb), js_const("FLASHCARD_DATA", fc),
        js_const("API_REF", api), js_const("SQL_REF", sq),
    ])
    shell = (SRC / "shell.html").read_text(encoding="utf-8")
    app = (SRC / "app.js").read_text(encoding="utf-8").replace("</script", "<\\/script")
    pyg_light = HtmlFormatter(style="default").get_style_defs(".codehilite")
    pyg_dark = HtmlFormatter(style="monokai").get_style_defs('[data-theme="dark"] .codehilite')
    pyg = re.sub(r"[^\n]*\{ background:[^}]*\}\n", "", pyg_light + "\n" + pyg_dark)  # fundo vem do tema
    out = shell.replace("/*__PYGMENTS_CSS__*/", pyg).replace("/*__DATA__*/", data).replace("/*__APP__*/", app)
    dist = ROOT / "dist" / "apache_spark_associate_study.html"
    dist.parent.mkdir(exist_ok=True)
    dist.write_text(out, encoding="utf-8")

    nt = sum(len(m["topics"]) for m in modules)
    print(f"OK: {dist} ({dist.stat().st_size/1024:.0f} KB) · módulos={len(modules)} tópicos={nt} questões={len(qb)} "
          f"flashcards={len(fc)} api={len(api)} sql={len(sq)} comparações={len(collect['compare'])} revisão={len(collect['review'])}")
    for w in WARNINGS:
        print("AVISO:", w)


if __name__ == "__main__":
    main()
