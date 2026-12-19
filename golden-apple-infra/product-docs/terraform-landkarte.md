# Terraform-Landkarte

Terraform wird als **plain Binary** genutzt — kein Service, kein Wrapper.
Es gibt zwei getrennte Wurzeln, getrennt **nach Zweck**:

- `terraform/` — Cloud-Dienste (ein Root-Modul),
- `terraform-local/` — internes Netz (Infomaniak-DNS `0x84.ch` + MikroTik-Skelett).

Es werden hier **keine** State- oder tfvars-Inhalte dokumentiert — nur
Struktur, Namen und der Prozess.

## Prozess: State & Secrets

- **Root-Verdrahtung** (`terraform/`): `main.tf` (Module), `providers.tf`,
  `versions.tf` (Pinning + Backend), `secrets.tf` (ein
  `data.infisical_secrets "all"`), `variables.tf` (Root-Inputs),
  `outputs.tf`. Konkrete Werte können in `terraform.tfvars` und
  `terraform.auto.tfvars` liegen. Beide werden nicht inhaltlich ausgewertet;
  `*.tfvars` ist zwar allgemein gitignored, `terraform.auto.tfvars` ist aber
  ausdrücklich per Negation wieder ausgenommen und kann daher versioniert
  sein — vor Commits besonders prüfen.
  **Achtung: `terraform.tfvars.example` ist derzeit veraltet und kein
  reproduzierbarer Einstieg.** Es enthält nicht deklarierte Einträge
  (`cloudflare_api_token`, `keycloak_oidc_client_secret`,
  `omnigent_do_class_name`), während unter anderem `infisical_host`,
  `atlas_public_key`, `mongodbatlas_org_id`, `home_cidr` und
  `supabase_project_ref` fehlen. Maßgeblich ist `variables.tf`; die
  Vorlage muss daraus ohne echte Werte neu erzeugt werden. Keycloak-ID und
  -Secret werden inzwischen aus Infisical gelesen.
- **Remote-State** im S3-Backend auf **Cloudflare R2** (Bucket
  `golden-apple-tfstate`, `use_lockfile`, Credentials per Env
  `AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY`, `versions.tf`). Der Bucket
  existiert außerhalb von Terraform, damit `destroy` ihn nie löscht.
- **Secrets:** Fast alle Provider-Tokens kommen **nicht** aus tfvars,
  sondern aus Infisical (`data.infisical_secrets.all.secrets["…"].value`,
  Workspace/Folder dev/Terraform): Cloudflare, GitHub-App, Supabase,
  Atlas, NetBird, RunPod, Infomaniak, OpenRouter, Stripe. Ausnahmen:
  `atlas_public_key`/`mongodbatlas_org_id` und die Infisical-Universal-Auth sind
  tfvars-Variablen. Auth-Methode umschaltbar: Universal-Auth (lokal) oder
  OIDC-Machine-Identity (CI) per `var.infisical_auth_method`.
- **Provider-Pinning** (`versions.tf`): Terraform `1.15.9`; cloudflare
  `~> 5.0`, github `~> 6.0`, supabase `~> 1.0`, mongodbatlas `~> 2.0`;
  exakt gepinnt: openrouter `0.2.104`, runpod `1.0.8`, stripe `0.1.3`;
  unversioniert: infisical, netbird, infomaniak. Auskommentiert: grafana
  `~> 3.0`, hcloud, aws, verda.

## Modulkarte `terraform/`

| Modul | Status | Inhalt |
|---|---|---|
| `cloudflare/` | **aktiv, Kernmodul** | 2 Zonen `golden-apple-research.org` + `dionsysos.ch` (nur Zone, keine Records); DNS für golden-apple: Apex-AAAA-`100::`-Redirect-Dummy, `monitor1-admin`, `omnigent` (grey-cloud → RackNerd-IP), `_dmarc`-TXT; `auth.`/`keycloak-admin.`/`assetq` nur auskommentiert mit Begründung; Tunnel-DNS `srx.…` → cfargotunnel (aktiver Tunnel wird extern betreut); apex→www-Dynamic-Redirect; 2 Worker-Custom-Domains (`www`, `cfos`); Omnigent ist migriert und als grey-cloud A-Record auf RackNerd definiert; 5 R2-Buckets (audioquotes, cfos-blueprint-content, golden-apple-blog, omnigent-artifacts, librechat-artifacts); 3 KV-Namespaces; 3 D1 (`ignore_changes=all`); 1 AI-Gateway `cfos-ai` (Auth an, Cache TTL 300, Rate-Limit 50/60 s, $10/30-Tage-Spend-Limit, ZDR); Access-SSO: Keycloak-OIDC-IdP + Allow-Policy + 2 Apps (Blog-Admin-Gate, Omnigent-OIDC); OpenRouter-Key im Secrets-Store. **`.disabled`:** `tunnels.tf`, `tunnel-configs.tf` (Token kann Tunnel-Objekte nicht verwalten), `warp.tf`, `access-keycloak-admin.tf` (WARP/Posture entfernt), `cf-api-token.tf` (TF soll nie den eigenen Auth-Token besitzen) |
| `github/` | **aktiv** | Org „Golden-Apple-Research“ plus 13 Repository-Ressourcen. `Nixxen` wird deklarativ verwaltet (`ignore_changes=all` ist dort auskommentiert); die übrigen Repos besitzen überwiegend `ignore_changes=all` und `prevent_destroy`. Provider per GitHub-App-Auth aus Infisical — nicht nur ein Smoke-Test |
| `supabase/` | aktiv | Projekt `golden-apple-auth` (eu-central-2) via Root-`import`-Block übernommen; `ignore_changes` auf dem DB-Passwort; API-Settings `db_schema=public` |
| `mongodbatlas/` | aktiv | Projekt `meta-project`, ein M0-Free-Tier-Cluster `librechat` (EU_CENTRAL_1), DB-User mit `random_password`, IP-Allowlist = `var.home_cidr`; Output `mongo_uri` (sensitive). Betriebsfallen: CIDR als Netzblock mit Hostbits 0 (möglichst `/32` der aktuellen Adresse), genau ein M0 pro Projekt, Clustername unveränderbar (Rename = Replace) |
| `netbird/` | aktiv, schlank | DNS-Zone `intra.0x84.ch` (Records legt ExternalDNS an), Gruppen `kubernetes-clients`/`kubernetes-services`, `policies.tf` leer. Das bedeutet **nicht** Deny-by-default: Die damals dokumentierte Default-All-to-All-Policy ist live zu prüfen und explizit zu deaktivieren/zu ersetzen. Die Gateway-Netzwerkressource wird zusätzlich einmalig manuell angelegt (`k3s/netbird/gateway-networkresource.md`) |
| `keycloak/` | **Scaffold, nicht im Root verdrahtet** | Offizieller Provider `keycloak/keycloak ~> 5.0` (KC 26.4.7, hinter Caddy `auth.golden-apple-research.org`, grey-cloud). Realm `staging` (Token-Lifespans 300 s/1800 s, Registrierung aus, Events an); Client `cloudflare-access` (confidential, Code-Flow) mit `groups`-Group-Membership-Mapper; Rollen `admin`/`user`/`moderator`; Upstream-IdPs GitHub (dedicated), Google (dedicated), HuggingFace (generic OIDC). **Out of scope:** User, Built-in-Clients/Scopes. Vor Aktivierung: `terraform import` nötig (Realm existiert live) |
| `grafana-cloud/` | **Skelett, im Root auskommentiert** | Folder + 3 Dashboards (overview/keycloak/postgres), Rule-Group, Contact-Point, Notification-Policy, Keycloak-SSO-Settings; dazu `OBSERVABILITY-PLAN.md`, `alloy/`, `dashboards/` |
| `racknerd/` | ausformuliert, **nicht verdrahtet** | Docker-Provider über SSH auf den RackNerd-Docker-Daemon (kein TCP-2375/2376); Übersetzung des Compose-Stacks in `racknerd-omnigent/` (Postgres 16-alpine gepinnt + Omnigent-Server) |
| `infisical/` | leerer Stub | Nur `required_providers` (unversioniert) — die Versorgung läuft über Root-`secrets.tf`/`providers.tf` |
| `workers/` | wrangler-verwaltet, nicht TF | 6 Worker-Verzeichnisse (`cfos`, `cfos-backend`, `golden-apple-blog`, `golden-apple-research-homepage`, `golden-apple-research-worker`, `omnigent`) mit wrangler-Bindings (IDs zeigen auf TF-KV/R2/D1); Deploy & Secrets per wrangler, Manifest der Secret-Namen in `workers/SECRETS.md`. TF besitzt nur die Infrastruktur-Ressourcen |

Übrige Verzeichnisse: `infomaniak/`, `openrouter/`, `runpod/`,
`huggingface/` (nur hf-CLI, kein Provider), `circle-ci/`, `docker/`,
`storagecenter/`, `racknerd-omnigent/` (Compose-Vorlage),
`scripts/import.sh` (Bootstrap live → State). Provider runpod/openrouter/
stripe/infomaniak sind in `providers.tf` verdrahtet, aber ohne
Root-Modul-Aufruf.

## `terraform-local/` — lokal

Getrenntes Repo/Root nach Zweck (internes Netz, nicht Provider):
`dns/` und `mikrotik/` sind eigenständige TF-Roots (Provider-Binary nur
unter `dns/.terraform` vorhanden; `.gitignore` schließt `.terraform/`,
`*.tfstate*`, `*.auto.tfvars` aus).

### Infomaniak-DNS `0x84.ch` (`terraform-local/dns/`)

- Nur **zwei aktive Records** (Stand 2026-12-06 im Kommentar):
  `cloud.0x84.ch` und `auth.0x84.ch`, beide **AAAA → feste
  Gateway-Adresse `…6309::1`, TTL 300**. Provider-Token aus ENV
  (`INFOMANIAK_TOKEN`), `zone_fqdn="0x84.ch"` als Literal (kein
  Data-Source mehr).
- **Ausnahmen vom Split-by-Design:** „0x84.ch antwortet extern NXDOMAIN"
  gilt für alle anderen Namen weiter — nur diese beiden AAAA sind
  öffentlich sichtbar. `k3s.`/`lan.`/`intra.0x84.ch` haben **keine**
  öffentlichen Records.
- **Präfix-Rotation:** `ttl=300` erleichtert nur den DNS-Schnitt. Neben
  Router und Records müssen auch k3s/NixOS (`nodeIP`, TLS-SANs,
  `serverAddr`, CIDRs/statische ClusterIPs), Cilium, NAT64/DNS64, CoreDNS,
  racknerd-Routing und Gateway/IPPool angepasst werden. Vollständige
  Abhängigkeitsliste inklusive aller GUA-NodeIPs, App-CIDRs und
  Pod-/Service-/LB-Routerrouten: [DNS & Netzwerk](dns-und-netzwerk.md).
  Voraussetzung Routerseite (Live-Handarbeit): IPv6-Forward-Freigabe TCP
  443 → Gateway-VIP.

### MikroTik-Skelett — Ist-Zustand

`terraform-local/mikrotik/main.tf` ist ein **reiner Stub** (7 Zeilen):
Provider-Alias `mikro1` mit Platzhalter-Host (`https://<mikro1-IP>`,
`insecure=true`), referenzierte Variablen sind nirgends deklariert, kein
`required_providers`-Block, **keine Ressourcen**, kein `versions.tf`,
kein Alias für mikro2. So ist das Modul nicht lauffähig — es markiert nur
die geplante TF-Anbindung. Daneben liegen **kuratierte Basis-/Snapshots**,
kein vollständiger Live-Ist-Stand: `src/micro1-config.rsc` (RB760iGS/hEX S,
RouterOS 7.24: Wingo-Glasfaser VLAN 10 + DHCP/DHCPv6-PD, LAN
`192.168.88.0/24` mit HW-Offload, DHCP-Pool `.10–.119`, statisch ab
`.120`, Pi-hole `.124` als DNS-Upstream, WireGuard `racknerd-route64`
(verteilt Route64-`/56` per SLAAC, IPv6-Default durch Tunnel),
CAPsMAN-Manager für mikro2) und `src/mikro2-config.rsc` (cAP ac als
reiner L2-WLAN-AP, Management-IP `.192`, Radios per CAPsMAN). Beide
dokumentieren Bereinigungen/Reparaturen und das Einspielen per
`/system reset-configuration … run-after-reset=…` (Komplett-Neukonfig,
kein Import). Die DHCP-Reservierung für nixda ist enthalten. **Nicht**
enthalten sind dagegen `0x84.ch`-DNS-Records, die Pod-/Service-/LB-Routen
(`…6304::/62`, `…6308::/112`, `…6309::/112`) und eine Gateway-Freigabe
TCP 443. Diese Live-Handarbeit muss vor einem Reset
exportiert oder in einem separaten Runbook ergänzt werden; der Export
allein reproduziert den dokumentierten öffentlichen Gateway-Zustand nicht.
Über den tatsächlichen Live-Router sagt der kuratierte Export nichts aus.

## Zonen-Ownership (wer besitzt welche Zone?)

| Zone | Provider | Verwaltet aus | Zweck |
|---|---|---|---|
| `golden-apple-research.org` | Cloudflare | `terraform/cloudflare/` | externe Domain (Blog, Worker, Access-SSO) |
| `dionsysos.ch` | Cloudflare | `terraform/cloudflare/zones.tf` (nur Zone) | Records noch nicht übernommen (Token-Rechte) |
| `0x84.ch` | Infomaniak | `terraform-local/dns/` | intern; öffentlich nur `cloud.`/`auth.`-AAAA |
| `intra.0x84.ch` | NetBird | `terraform/netbird/dns.tf` (+ Operator/ExternalDNS) | Overlay-/Cluster-Namen |
| `staging` (Keycloak-Realm, `auth.golden-apple-research.org`) | RackNerd-Keycloak (live) | `terraform/keycloak/` = deklarativer Spiegel, **nicht verdrahtet** | öffentliche SSO-Welt |

Prinzip: Trennung nach Zweck — internes Netz (`terraform-local/`) vs.
Cloud (`terraform/`) — nicht nach Provider-Technologie.

## Quellen

- `/home/mal-2/Git/meta-project/terraform/main.tf`, `/home/mal-2/Git/meta-project/terraform/providers.tf`, `/home/mal-2/Git/meta-project/terraform/versions.tf`, `/home/mal-2/Git/meta-project/terraform/secrets.tf`, `/home/mal-2/Git/meta-project/terraform/terraform.tfvars.example`, `/home/mal-2/Git/meta-project/terraform/README.md`
- `/home/mal-2/Git/meta-project/terraform/cloudflare/zones.tf`, `/home/mal-2/Git/meta-project/terraform/cloudflare/access-sso.tf`, `/home/mal-2/Git/meta-project/terraform/cloudflare/r2.tf`
- `/home/mal-2/Git/meta-project/terraform/keycloak/clients.tf`, `/home/mal-2/Git/meta-project/terraform/keycloak/realm.tf`
- `/home/mal-2/Git/meta-project/terraform/netbird/dns.tf`, `/home/mal-2/Git/meta-project/terraform/supabase/`, `/home/mal-2/Git/meta-project/terraform/mongodbatlas/`, `/home/mal-2/Git/meta-project/terraform/workers/SECRETS.md`
- `/home/mal-2/Git/meta-project/terraform-local/dns/main.tf`
- `/home/mal-2/Git/meta-project/terraform-local/mikrotik/main.tf`, `/home/mal-2/Git/meta-project/terraform-local/mikrotik/src/micro1-config.rsc`
- `/home/mal-2/Git/meta-project/notes/summaries/k3s-librechat-atlas.md`
