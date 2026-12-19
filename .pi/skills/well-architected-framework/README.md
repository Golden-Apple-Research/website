# Well-Architected Framework Skills

Documentation skills for the HashiCorp WAF / Terraform docs corpus, imported from
`~/Git/meta-project/notes/well-architected-framework/content/well-architected-framework/docs/.claude/skills/`
and adapted for pi. Skills are grouped by workflow phase; pi discovers them recursively,
invocation is unchanged (`/skill:<name>`), e.g. `/skill:review-doc`, `/skill:styleguide --quick`.

**Docs repo root** (for repo-relative paths like `templates/styleguide.md`):
`~/Git/meta-project/notes/well-architected-framework/content/well-architected-framework/docs`

## style/ — Sprach- & Stil-Checks
| Skill | Zweck |
|---|---|
| `styleguide` | HashiCorp-Styleguide (18 Sektionen, 200+ Regeln); `--quick` = Top-12 Tagescheck |
| `readability` | Lesbarkeits-Score, Jargon-Dichte, komplexeste Abschnitte |
| `scrub` | KI-typische Schreibmuster entfernen |

## structure/ — Struktur- & Format-Checks
| Skill | Zweck |
|---|---|
| `check-structure` | Why-Sektionen, Listen-Einleitungen, Workflow-Verbindungen |
| `check-consistency` | Terminologie & Namenskonventionen über Dokumente hinweg |
| `check-resources` | HashiCorp/External-Resources-Sektionen formatieren |
| `check-code-examples` | Code-Beispiele: Summary, Vollständigkeit, realistische Werte |
| `code-review` | Code-Beispiele validieren (terraform fmt, packer validate) |

## authoring/ — Erstellen & Anreichern
| Skill | Zweck |
|---|---|
| `create-doc` | Neues Dokument mit Template & Frontmatter |
| `add-resources` | Resources-Sektionen mit Doc-Links anreichern |
| `seo-optimize` | Meta-Descriptions, Titel, Headings, Links |
| `gap-analysis` | Inhalts-/Konzeptlücken identifizieren |
| `content-dedup` | Duplizierte Inhalte finden & konsolidieren |
| `smart-cross-reference` | Bidirektionale Links, Workflows, Orphan-Seiten |

## review/ — Review & Qualitätsanalyse
| Skill | Zweck |
|---|---|
| `review-doc` | 7-Phasen-Vollreview (REVIEW_PHASES.md) — siehe EXAMPLES.md |
| `pillar-report` | Aggregierter Pillar-Report nach Schweregrad |
| `publish-gate` | Go/No-Go Pre-Publish-Check (PASS/FAIL) |
| `link-check` | Interne/externe Links validieren |
| `doc-health-dashboard` | Health-Dashboard mit visuellen Indikatoren |
| `persona-coverage` | Abdeckung Decision-Maker vs. Implementer |

## maintenance/ — Bestandspflege
| Skill | Zweck |
|---|---|
| `update-paths` | CONTENT_PATHS.md aktualisieren |
| `update-redirects` | redirects.jsonc bei Umbenennungen pflegen |
| `content-freshness` | Versionen, Technologie-Aktualität, Links prüfen |

## Router
- `skill-advisor` — analysiert Dokument, erkennt Probleme, empfiehlt den passenden Skill

## Nicht importiert / entfernt

| Skill | Grund |
|---|---|
| `check-hashicorp-style`, `docs-fullstyle`, `docs-quickstyle`, `qmd-styleguide`, `quick-styleguide` | In `styleguide` zusammengeführt (5→1) |
| `qmd` | Benötigt `qmd`-CLI + SQLite-DB (nicht installiert) — Original im Notes-Repo |
| `create-jira` | `jira_tickets/`-Infrastruktur existiert hier nicht — Original im Notes-Repo |
| `doc-manage`, `docs-search`, `docs-fetch-url` (grounded.tools) | Benötigen `@arabold/docs-mcp-server` (nicht eingerichtet) → `_disabled/` |

Alle entfernten Originalien liegen im Notes-Repo unter
`content/well-architected-framework/docs/.claude/skills/` (Ausnahme: grounded.tools-Skills → `_disabled/`).
