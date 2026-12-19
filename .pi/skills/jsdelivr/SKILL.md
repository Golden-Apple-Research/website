---
name: jsdelivr
description: Fetch file contents from GitHub repos and npm packages via the jsDelivr CDN and the anvme-jsdelivr-mcp MCP server — no GitHub API rate limits, no auth. Use when you need raw file contents, repo file listings, tag/version resolution, or npm package internals. For rendered GitHub pages, PRs, or issues use exa instead.
---

# jsDelivr — GitHub/npm file fetching

Two layers, always in this order:

1. **MCP server `anvme-jsdelivr-mcp`** (tool prefix `anvme-jsdelivr-mcp_jsdelivr_…`) → metadata: versions, tags, file listings, entry points. Prefer over hand-built API calls.
2. **CDN URLs `https://cdn.jsdelivr.net/…`** → actual file content. The MCP has no content tool; content always comes from the CDN.

## When to use what

| Need | Use |
|---|---|
| Exact file content at a git tag | CDN: `cdn.jsdelivr.net/gh/{user}/{repo}@{tag}/{path}` |
| File content from a branch (main/master) | CDN: `cdn.jsdelivr.net/gh/{user}/{repo}@{branch}/{path}` |
| File content from npm package | CDN: `cdn.jsdelivr.net/npm/{pkg}@{version}/{path}` |
| Latest tag / resolve `latest` or semver range | MCP `jsdelivr_gh_resolve` / `jsdelivr_npm_resolve` |
| All available versions/tags of a repo | MCP `jsdelivr_gh_repo` / `jsdelivr_npm_package` |
| What files exist in a repo/package | MCP `jsdelivr_gh_files` / `jsdelivr_npm_files` (see size warning!) |
| JS/CSS entry points of an npm package | MCP `jsdelivr_npm_entrypoints` |
| Rendered GitHub page, README on the web, PRs, issues, search | **exa** (jsDelivr can't do this) |
| Whole-site docs reading | `ctx_fetch_and_index` on CDN/docs URLs |

## Workflow (canonical)

```
1. Resolve version:  anvme-jsdelivr-mcp_jsdelivr_gh_resolve { user, repo, version: "latest" }
2. Find path:        anvme-jsdelivr-mcp_jsdelivr_gh_files { user, repo, version, structure: "flat" }
3. Fetch content:    ctx_execute: fetch('https://cdn.jsdelivr.net/gh/{user}/{repo}@{version}/{path}')
```

If the path is already known, skip straight to step 3. Without `@version` the CDN serves
the default branch; `@main`/`@master` work too.

## ⚠️ Big-output trap (MCP tools)

`jsdelivr_gh_files` and `jsdelivr_gh_repo` on large repos return **megabytes**. The MCP
host truncates them out of context and writes the full result to a temp file, e.g.
`/tmp/pi-mcp-output-*/mcp-result-*.txt` (path is in the tool response).

- **Never** read that file directly — grep/filter it instead:
  `grep -oE '"name":"[^"]+\.mdx?"' /tmp/pi-mcp-output-*/mcp-result-*.txt | head -40`
  or run a ctx_execute script over it that prints only matches.
- Ask for `structure: "flat"` when you just need paths; `"tree"` is only useful for small repos.
- `jsdelivr_gh_resolve` is compact — safe to call directly. Prefer it to enumerate nothing.

## Fetching content (CDN)

Use `ctx_execute` with `fetch()` — **not** `curl` in bash (the context-mode hook blocks
inline curl; escape hatch: `curl -s -o /tmp/f.ext URL` + read file).

```js
// ctx_execute — small file, need it verbatim in limited quantity:
const r = await fetch('https://cdn.jsdelivr.net/gh/hashicorp/terraform@v1.13.0/CHANGELOG.md');
const t = await r.text();
console.log(t.slice(0, 2000)); // print only what's needed
```

Large files / many files → save to disk first, or use `ctx_fetch_and_index` to make the
content searchable without loading it into context:

```
ctx_fetch_and_index({ url: "https://cdn.jsdelivr.net/gh/{user}/{repo}@{tag}/{path}", source: "<label>" })
```

## Limits

- GitHub repos ≤ 50 MB, individual files ≤ 20 MB (else 404). Binaries partially unsupported.
- Version resolution needs **git tags**. Branches only usable directly in CDN URLs.
- No private repos (CDN is public).
- jsDelivr caches aggressively (~12h for branch refs); tag URLs are immutable — prefer tags.
- npm: scoped packages as `@scope/name@version`.

## Terraform examples

```js
// Latest terraform tag + CHANGELOG head, one ctx_execute call:
const resolve = await tools.call('anvme-jsdelivr-mcp_jsdelivr_gh_resolve', { user: 'hashicorp', repo: 'terraform', version: 'latest' });
// → version: "1.16.0"  (note: resolve returns bare version, CDN accepts tag with or without v)
const r = await fetch(`https://cdn.jsdelivr.net/gh/hashicorp/terraform@v${v}/CHANGELOG.md`);
```

- Provider docs: `gh/hashicorp/terraform-provider-azurerm@v4.x/website/docs/…`
- Style/module guides: also via the `terraform` MCP server (`terraform_read_terraform_style_guide`) — prefer that when it suffices.

## Fallback chain

1. jsDelivr CDN (this skill) — exact files, tags, no rate limits
2. `terraform` MCP — curated Terraform docs/style guide
3. exa — rendered pages, discovery, "what exists", current main-branch READMEs
4. `ctx_fetch_and_index` on any URL — indexing + BM25 search when content is large
