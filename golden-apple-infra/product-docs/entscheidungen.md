# Entscheidungen — alle Themen-Notizen im Überblick

Status-Legende: **aktuell** = gilt wie beschrieben (Code gegengeprüft) ·
**ersetzt** = durch neueren Ist-Stand abgelöst (v. a. Traefik→Cilium
Gateway API, Helmfile→Flux) · **offen** = Entscheidung/Ausführung steht
aus · **Momentaufnahme** = Live-Stand vor Zitierung re-verifizieren.
Bei Widerspruch gilt der Code; die „Veraltet"-Spalte nennt die
maßgebliche Ablösung.

## Gruppe 1: DNS / Netzwerk

| Notiz (Datum) | Entscheidung / Kern | Status | Veraltet / Anmerkung |
|---|---|---|---|
| `dns-architektur-0x84.ch.md` (2026-09-03, Update 2026-09-06) | Zonen-Schnitt: `0x84.ch` (Infomaniak, intern) vs. `golden-apple-research.org` (extern/Cloudflare); `k3s.0x84.ch` nicht delegiert, extern NXDOMAIN = Split-by-Design; intern MikroTik-Static-A (`match-subdomain=yes`) auf nixda-eno1-IP; Zone aus `terraform-local/` (Trennung nach Zweck); DHCP-Reservierung statt statischer IP; ULA/Firewall statt NAT bei IPv6. Update 09-06: `lan.0x84.ch` (Router), `intra.0x84.ch` (NetBird-Overlay), öffentlich nur `_acme-challenge`-CNAMEs | **Teilweise ersetzt** | Split-by-Design und DHCP-Prinzip bleiben; MikroTik-LAN-DNS ist Zielbild/nicht belegt. Zusätzlich sind `cloud.`/`auth.` als öffentliche AAAA-Ausnahmen aktiv. Ersetzt: Traefik-Ingress (→ Cilium Gateway), Cert-Plan „Infisical External-CA" (→ cert-manager), alte CoreDNS-Aussage (→ `coredns-custom`), `k3s.`-Struktur (→ `intra.`). Vollständige Präfix-Rotation: [DNS & Netzwerk](dns-und-netzwerk.md) |
| `dual-stack-gedanke.md` (2026-09-13) | Kein Vorhaben, keine Entscheidung: Status bleibt IPv4-only im Cluster; ULA vs. GUA ändert Subnetz-Anzahl nicht; NAT-Vermeidung nur mit eigenem public Block (Route64-`/56` GUA); wg0 bleibt IPv4-only | **Offen / Gedankenskizze** | Prämissen überholt (Entstehungskontext „Istio-Migration" — Istio ist Sidecar-Profil). Vor Verwendung gegen `k3s/PLAN-cilium-ipv6.md` (Ist: IPv6-only, NAT64/DNS64) verifizieren |
| `cert-manager-traefik-letsencrypt.md` (2026-09-06) | LE-Certs per cert-manager: ein ClusterIssuer, zwei zonenselektierte DNS-01-Solver (Cloudflare nativ / Infomaniak API v2); internes Wildcard `*.k3s.0x84.ch` via `_acme-challenge`-CNAME (`cnameStrategy: Follow`); Wildcard-Secret in `kube-system`, Traefik-TLSStore konsumiert; Traefik selbst kein ACME (Traefik-natives ACME verworfen) | **Stark veraltet (Planung)** | Traefik-Konsum existiert nicht mehr (→ Cilium Gateway); Wildcard ist `*.intra.0x84.ch` (+ `*.coder.intra.…`, `cloud.`/`auth.`-SANs); **ein** Solver (Infomaniak-Webhook, `selector: {}`, TXT direkt in Hauptzone, kein CNAME-Follow) — Cloudflare-Zweit-Solver im Code **nicht** umgesetzt (offen: werden `golden-apple-research.org`-Certs noch gebraucht?). Gültig: cert-manager-Weg, DNS-01, Infomaniak-API-v2-Einsicht, CNAME-Prinzip als Historie |
| `keycloak-netbird-architektur.md` (2026-08-31) | Zielarchitektur: WireGuard→NetBird-Ersatz, Keycloak-IdP ins LAN, verteiltes Cluster (Home+VPS+Freunde); Kontrollebene ins LAN statt auf VPS; NetBird-Outputs öffentlich nur Mgmt/Relay, DNS-Resolver nie öffentlich; CF Access wird abgebaut; Keycloak braucht trotzdem öffentliche Tür | **Teilweise veraltet (Ausgangslage Aug.)** | Vergangene Ausgangslage: Keycloak via Docker+Caddy auf RackNerd, WG-Hub/flannel auf wg0 `10.42.7.0/24` — heute Keycloak in-cluster (Operator), NetBird-Overlay, Cilium. Archivwert als Entscheidungsbegründung, nicht als Ist-Stand. NetBird ersetzt den racknerd-WG-Node-Tunnel **nicht**; beide Ebenen koexistieren. Default-All-to-All-Policy live prüfen |

## Gruppe 2: k3s-Plattform (CNI, Gateway, Apps, Flux)

| Notiz (Datum) | Entscheidung / Kern | Status | Veraltet / Anmerkung |
|---|---|---|---|
| `istio-sidecar-cni.md` (2026-12-06) | Istio-Sidecar via istio-cni statt istio-init; Sidecar-Profil, ambient AUS (kein ztunnel); `istio` via Flux (`istio/base.yaml`, `cni.yaml`); Cilium `cni.exclusive: false`; istiod `cni.enabled: true`; einziger unprivilegierter `istio-validation`-Container | **Aktuell** | Ehrlich ergänzt: Sidecars injiziert, aber kein `PeerAuthentication: STRICT` (PERMISSIVE); `PILOT_ENABLE_AGENTGATEWAY` im Code (`istiod.yaml`) nicht aktiv — maßgeblich ist die YAML, nicht die README-Prosa |
| `k3s-reboot-routing-bootreihenfolge.md` (2026-12-05, Vorfall 2026-12-04) | Reboot nixda → clusterweiter DNS-Ausfall; Ursachenkette + Dauerfixes + Boot-Reihenfolge CNI→DNS→…; packaged Addons nur per `--disable` entfernbar | **Aktuell, eine Baustelle offen** | Dauerfix `autoDirectNodeRoutes: true` ist aktiv; CoreDNS-Ownership an Flux (zweiphasig) **noch offen**. Reboot-Retry-Verhalten und Fresh-Bootstrap-Sequenz unterscheiden; siehe [Betrieb](observability-betrieb.md) |
| `agentgateway-integration.md` (2026-11-15) | agentgateway (LLM/MCP, NetBird, OpenShell, Langfuse, LibreChat) in `k3s/agentgateway/`; Chart 1.7.0, model-centric (`AgentgatewayModel` ab 1.6); OpenShell als GRPCRoute an eigenem Gateway; Langfuse via OTel-Collector; CoreDNS mountet `coredns-custom` nur aus `kube-system` | **Einzelaussagen veraltet** | „Alles ClusterIP: ServiceLB kämpft mit Traefik um 80/443" — Traefik/ServiceLB deaktiviert (Cilium LB-IPAM/Gateway). Chart-/Model-/Route-Entscheidungen bleiben verwertbar |
| `k3s-librechat-atlas.md` (2026-08-29) | LibreChat via Helm ins Cluster, MongoDB extern Atlas Free Tier via Terraform (IaC-Lernweg statt Bitnami-Mongo); kubectl-Anbindung Laptop→nixda; LibreChat-Chart 2.x; Atlas-Provider `mongodb/mongodbatlas` | **Veralteter Kontext** | Netz-Kontext Aug. (WG-Hub `10.42.7.1`, `--cluster-init`/flannel, Traefik-Ära, Laptop Arch/tsathoggua). App-/Terraform-Fakten nur bedingt übertragbar — gegen `k3s/librechat/` + `terraform/mongodbatlas/` prüfen |
| `studio-micro-lc.md` (2026-11-15) | micro-lc als UI-Aggregator, oauth2-proxy/Keycloak davor; damals zwei Traefik-Ingresses und `--skip-oidc-discovery` | **Teilweise ersetzt** | Aktuell: HTTPRoute → oauth2-proxy → micro-lc, normale OIDC-Discovery über CoreDNS/Cilium-Gateway. Traefik-/Forward-Auth-/Skip-Discovery-Teile historisch; iframe vs. `target:_blank` nach `X-Frame-Options` bleibt relevant |
| `windmill-selfhost.md` (2026-11-15) | Windmill self-host, Keycloak-SSO, Supabase-System-DB, AI via agentgateway; damals EE ohne Lizenz und Session-Pooler | **Zentrale Teile ersetzt** | Aktuell: **OSS-Image**, Enterprise aus, SSO im OSS-Umfang, kein Group-Sync/Indexer/EE-Metriken, direkte Supabase-Verbindung mit neuem Verbindungsbudget; zwei aktive PostgreSQL-KEDA-Worker. Erstlogin-/Superadmin-Runbook beachten: [Auth](auth-secrets-rbac.md) |
| `jenkins-operator-k3s.md` (2026-12-06) | Jenkins + Operator, OIDC/Rollen/MCP; IPv6-/CSRF-/Backup-Fallen | **Aktuell mit offenen Härtungspunkten** | Globaler CSRF-Schutz aus (Operator-Trade-off), `latestPlugins: true`, unvollständiger Backup-Umfang; Baseline-NetworkPolicy, Plugin-Pinning, IPv6-Agenten und Operator-Secret nach Infisical offen. Details: [Auth](auth-secrets-rbac.md) |
| `nextcloud-k3s.md` (2026-12-06) | Nextcloud auf nixda; vier Install-Ursachen; R2-Nutzerdaten; kaputte App blockiert Cron | **Aktuell mit Recovery-Lücken** | Vier Ursachen und Cron-Diagnose: [Betrieb](observability-betrieb.md). Code/custom_apps `local-path`, kleines Data-Volume JuiceFS, Nutzerdaten R2; nicht alle Apps deklarativ gepinnt/gesichert, Restore ungetestet |
| `racknerd-app-node-isolation.md` (2026-12-07) | racknerd-Isolation, Überlast/Probes, Ausroll-Reihenfolge | **Aktuell mit Präzisierungen** | Taint manuell/live, nicht in NixOS deklariert; erst Tolerations, dann `NoSchedule`, keine Mount-Pods löschen. LibreChat heute **1–2**, Windmill-Worker aktiv 0–2/0–1; Loki/Alloy derzeit aus |

## Gruppe 3: Auth / RBAC / Identity

| Notiz (Datum) | Entscheidung / Kern | Status | Veraltet / Anmerkung |
|---|---|---|---|
| `k3s-oidc-headlamp.md` (2026-12-03) | Headlamp-/kube-apiserver-OIDC; zwei RBAC-Gruppen; Claim-/RBAC-Diagnose | **Aktuell** | Verbindlich: `useAccessToken: true`, Audience/Groups ins Access-Token, `full.path: false`, nach Mapper-Änderungen neu einloggen; Gateway/JWKS-Abhängigkeit beachten. Runbook: [Auth](auth-secrets-rbac.md) |
| `keycloak-operator-flux-bringup.md` (2026-09-16) | hostzero-keycloak-operator Bring-up, Migration EDP→hostzero, Flux-Single-Tree; CRDs vendoren gegen CRD-vor-CR-Deadlock; Namespace-Flattening; Realm `0x84-ch` reconciled. Aktuell Operator 0.15.0, keycloakx 7.4.0, Keycloak 26.8.2; Root-`resources:` sind keine Abhängigkeitsreihenfolge, echte `dependsOn` je Release | **Teilweise veraltet** | Alte Chart-/Traefik-/App-Migrationsdetails historisch. CRD-Mechanik bleibt relevant; CRDs bei Upgrades nachziehen. Aktuelle Zugriffs-/Render-/Bootstrap-Schritte: [k3s-Workflow](k3s-workflow.md) |
| `rolleninventar-keycloak-sso.md` (2026-11-29) | Inventar aller Rollen/Rechte-Systeme der Cluster-Apps + Konzept „ein System in Keycloak" (Realm `0x84-ch`); Realms `master`, `0x84-ch`, `Golden Apple Research` (leer); Gruppen u. a. `mcp-users`, `openshell-user`; OIDC-Clients je App; Live-Abfragen vom 2026-11-29 als Quelle | **Momentaufnahme** | Live-Mitgliedschaften/App-Rollen re-verifizieren. Deklarativ sind inzwischen auch Headlamp-, Grafana-, Jenkins-, Nextcloud-Gruppen sowie LibreChat-/OpenShell-Rollen vorhanden; `openshell-user` ist eine Rolle, keine Gruppe. Aktuelles Inventar: [Auth](auth-secrets-rbac.md) |
| `rollen-verwaltungsmatrix.md` (2026-11-29) | Wer managed was — 4 Verwaltungs-Ebenen (A Keycloak-Operator, B Terraform, C App-DB, D manuell) als Matrix; `0x84-ch`-Realm gehört zu A (Operator), NetBird zu B+D (bewusst manuell); 🟢 (Keycloak-geführt) heute nur OpenShell + agentgateway-MCP, alles andere eigenes Rollenmodell daneben; „wo schreibe ich es hin?"-Zuordnung je App; mit dem Rollen-Inventar synchron zu pflegen | **Momentaufnahme** | Live re-verifizieren; deklaratives Inventar hat sich erweitert. Vier Verwaltungsebenen bleiben, aber nicht alle Apps nutzen Gruppen-Claims. Default-All-to-All-NetBird-Policy und manuelle Gateway-Ressource als offene Punkte mitführen |

## Gruppe 4: NixOS-Hosts

| Notiz (Datum) | Entscheidung / Kern | Status | Veraltet / Anmerkung |
|---|---|---|---|
| `nixxen-nixpkgs-versioning-tpm-ssh-hostkeys.md` (2026-08-29) | Nixxen-Flake (privat), nixpkgs-Versionierung (Channels/Branch-Refs/Locks), nixda=Build-Server read-only-Loop, TPM-SSH-Hostkeys; Branch-Ref-/Lock-Strategie; Hostkey ≠ Clientkey/GitHub-Deploy-Key (drei Key-Typen); diskreter TPM 2.0 auf nixda (`ssh-tpm-agent`); RPi4-TPM „kaufen vs. DIY" offen; Xiaomi als Node per USB-Tethering an nixda | **Älter, Versionierung weiterentwickelt** | nixpkgs-Stand hat sich bewegt (u. a. Bump auf 26.11 am 2026-12-04) — Versionierungs-Aussagen gegen aktuellen Flake-Lock abgleichen. Lanzaboot/TPM/YubiKey-Module sind Vorlage, von keinem Host importiert |
| `nixda-update-identitaetswechsel.md` (2026-12-05) | „nixda stürzt bei jedem Update ab" war Adress-Identitätswechsel, kein Crash; br0-Bridge (eno1+USB-Ethernet, Commit 5a819bc) änderte MAC/EUI-64-IPv6 und DHCP-Lease (.123→.115); k3s restartete im Loop; Fix: Lease auf Router fixieren + Repo-Regel; Ausroll-Ablauf dokumentiert | **Aktuell** | — |
| `nixos-rpi4-4g-usb-install.md` (2026-12-04) | rpi4-4g (RPi4 4 GB, .121): NixOS auf USB-Stick (Boot via RPi-Firmware+u-boot), Config `Nixxen/hosts/rpi4-4g/`; Ubuntu Core 24 ohne GRUB als Ausgangslage; Bootdateien verschoben. **Kein bootfähiger Ubuntu-Fallback**, nur Datei-Backup; Firmware/u-boot aktualisiert `nixos-rebuild` nicht automatisch. Build-Fallen beim Cross-Build vom x86_64-Host tsathoggua | **Aktuell** | — |
| `racknerd-nixos-k3s.md` (2026-12-03) | RackNerd-VPS/NixOS + Remote-k3s-Node; WG-Uplinks; damaliger Ready-/Installationsstand | **Aktuell mit Live-Vorbehalt** | Deklarativ aktiv: WG-Client und `nodeIP=fd42:7::4`. App-Taint nicht in NixOS deklariert; Ready-/Pod-Zustand und Taint live prüfen, alte Bring-up-TODOs nicht als Ist übernehmen |

## Gruppe 5: Observability

| Notiz (Datum) | Entscheidung / Kern | Status | Veraltet / Anmerkung |
|---|---|---|---|
| `grafana-sqlite-litestream.md` (2026-12-03) | Grafana-Persistenz SQLite auf local-path + Litestream-Backup (aktiv kube-prometheus-stack 94.5.0, nixda); 2-Gi-local-path-PVC; Litestream 0.3.13 → JuiceFS-S3-Gateway; Restore per Init-Container; Pflicht: `[database] wal=true` **und** DSN mit `_pragma=busy_timeout(10000)` — beides im Chart setzen | **Aktuell** | — |
| `monitoring-stack-k3s.md` (2026-12-06) | Fehlerkette (3 unabhängige, einander verdeckende Probleme, alle behoben/isoliert); `GF_PATHS_PLUGINS` nie zusätzlich zu `grafana.ini.paths.plugins` (Chart leitet Env selbst ab, Duplikat = SSA-Apply-Fehler); Grafana-Operator CR+CRD im selben Release; Plugin-emptyDir-Mount im Grafana-Container | **Aktuell, ein Punkt offen** | Zusätzlich: Loki/Alloy auskommentiert, keine aktive Log-Pipeline; Alertmanager ohne deklarierte externe Receiver-Route; Grafana `Recreate` und manuelle CRD-Upgrades. node-exporter-CrashLoop vom 2026-12-04 nur datiert, Live-Stand prüfen |

## Gruppe 6: Phone-Node

| Notiz (Datum) | Entscheidung / Kern | Status | Veraltet / Anmerkung |
|---|---|---|---|
| `phone-node-k3s-bringup.md` (2026-09-11) | Redmi Note 8 Pro (`worker-01`), postmarketOS/apk, hing `NotReady` (PATH-Fehler + containerd-Packging-Bug); Fehler 1 fehlender `iptables`-PATH im k3s-Service; Fehler 2 `containerd-2.3.2-r0`-Paketbug (Fix-Pakete 2.3.5-r5/k3s-1.36.1.1-r1); Diagnose-Rezept per `crictl` (apk-k3s hat kein `k3s ctr`) | **Historisch** | Mechanik/Befunde lehrreich, Plattform gewechselt (heute NixOS-Workflow, noch unfertig: Kernel-`fakeHash`, `recoveryDtbo`/`flashBoot` offen). `svclb`-Pod-Pending von damals: ServiceLB ist heute deaktiviert (Cilium-LB-IPAM) — nicht als Ist-Zustand zitieren |

## Offene Punkte (gesammelt)

Diese Liste ist eine Navigationshilfe, kein zweites sich selbst aktualisierendes
Inventar; maßgeblich sind die verlinkten Fachseiten und der Code.

- **DNS/Netz:** LAN-Auflösung für Nicht-NetBird-Clients und einheitliche
  Hostnamen klären; vollständige Präfix-Rotation und fehlende Router-
  Handarbeit im Export nachziehen; MikroTik-Failover/Lease-Sync offen
  ([DNS](dns-und-netzwerk.md)).
- **Zertifikate:** Cloudflare-Zweitsolver nur klären, falls externe Certs
  benötigt werden; Staging-/Troubleshooting-Weg und Rate-Limits beachten
  ([Gateway](k3s-gateway-zertifikate.md)).
- **k3s:** CoreDNS-Ownership zweiphasig an Flux; bewegliche
  `main`/`latest`-Quellen pinnen; CRD-Upgrades mitführen
  ([Workflow](k3s-workflow.md)).
- **Monitoring:** Loki/Alloy derzeit aus; externe Alertmanager-Receiver und
  getestete Zustellung fehlen; Grafana-CRDs manuell aktualisieren;
  node-exporter-Vorfall vom 2026-12-04 live prüfen
  ([Betrieb](observability-betrieb.md)).
- **Recovery:** Für etcd, JuiceFS-Postgres, Grafana, Nextcloud und Jenkins
  ist kein vollständiger Restore-Test belegt; keine erfundenen Runbooks als
  verbindlich behandeln.
- **Hosts:** Xiaomi-Hash/DTBO/Root-FS vor `nixos-anywhere`, danach Boot und
  `flashBoot`; rpi4-8g Deployment/Live-Status; racknerd-Taint deklarativ
  machen oder im Wiederaufbau-Runbook führen ([Hosts](nixxen-hosts.md)).
- **Auth/Netz:** Live-Mitgliedschaften/App-Rollen erneut inventarisieren;
  NetBird-Default-All-to-All-Policy ersetzen; manuelle Gateway-Ressource
  dokumentiert nachziehen; Windmill-Bootstrap abschließen
  ([Auth](auth-secrets-rbac.md)).
- **Härtung:** Jenkins CSRF/Plugins/Backup/Baseline, Istio-CNI-Race und
  PERMISSIVE-mTLS, Nextcloud-App-Persistenz und NetworkPolicies für neue
  Namespaces nicht vergessen.
- **Dual-Stack:** Weiterhin Gedankenskizze ohne Entscheidung; gegen
  `k3s/PLAN-cilium-ipv6.md` verifizieren.
- **Traefik:** Altlasten in Kommentaren/Demos sind historisch; keine
  Traefik-Aussage in dieser Doku beschreibt den aktuellen Ingress.

## Quellen

- `/home/mal-2/Git/meta-project/notes/summaries/` (alle 24 Dateien, s. Tabellen oben)
- `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/server.nix`
- `/home/mal-2/Git/meta-project/k3s/cert-manager-custom/templates/clusterIssuer-letsencrypt.yaml`
- `/home/mal-2/Git/meta-project/k3s/gateway/certificate.yaml`, `/home/mal-2/Git/meta-project/k3s/gateway/gateway.yaml`
- `/home/mal-2/Git/meta-project/k3s/coredns-custom/configmap.yaml`
- `/home/mal-2/Git/meta-project/k3s/istio/`
- `/home/mal-2/Git/meta-project/k3s/PLAN-cilium-ipv6.md`
