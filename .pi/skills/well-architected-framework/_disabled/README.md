# Disabled skills

Third-party skills (author: grounded.tools), deaktiviert weil der
`@arabold/docs-mcp-server` mit lokalem Dokument-Index hier nicht eingerichtet ist
und pi sie ohnehin nicht entdeckt (Dateiname `skill.md` statt `SKILL.md`).

- doc-manage — Index verwalten/refreshen
- docs-search — Index durchsuchen
- docs-fetch-url — URL → Markdown (Einmal-Abruf)

Zum Reaktivieren: `docs-mcp-server` einrichten (npx @arabold/docs-mcp-server), Dateien in
`SKILL.md` umbenennen und in eine Kategorie verschieben. Für URL-Fetch/Indexing ohne MCP
bietet context-mode bereits `ctx_fetch_and_index`.
