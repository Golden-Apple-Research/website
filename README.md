# Golden Apple Research — Documentation (GitBook)

Dieses Repository ist die Git-Sync-Quelle der GitBook-Site
**„Golden Apple Research Documentation“** (`gitbook-docs.yaml` im Root
definiert die Site-Struktur: Sections/Section-Groups → Spaces).

Es wird **nicht** per GitHub Pages veröffentlicht (kein Pages-Workflow,
keine `index.html` im Root) — publiziert wird ausschließlich über GitBook.

## Spaces

Jeder Space ist ein Verzeichnis mit `README.md` + `SUMMARY.md` als Wurzel:

| Space | Verzeichnis |
|---|---|
| Home (Landingpage) | `home/landing-page/` |
| Golden Apple Docs (Coder) | `golden-apple-docs/documentation/` |
| Golden Apple Infra | `golden-apple-infra/product-docs/` |
| Agent Gateway | `agent-gateway/documentation/` |
| Kagent | `kagent/documentation/` |
| Pi | `pi/documentation/` |
| Operator / CNI / CSI | `operator/`, `cni/`, `csi/` (Stubs) |
| Modal | `modal/documentation/` (Import ausstehend, s. GitBook) |
| Runpod | `runpod/documentation/` |
| Unsloth Basics | `unsloth-basics/documentation/` |
| Demos | `demos/` (Stub) |

Strukturänderungen an der Navigation gehören in `gitbook-docs.yaml`
(`site.structure`), nicht ins Dateisystem — Verzeichnisse nicht ohne
gleichzeitige Anpassung des `directory:`-Felds umbenennen.
