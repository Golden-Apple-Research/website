# Golden Apple Infra — Systemkarte

Diese Dokumentation beschreibt die eigene Infrastruktur des Projekts
**Golden Apple Infra** (GitBook-Space `golden-apple-infra`, Sprache Deutsch).
Sie ist aus den Themen-Notizen in `notes/summaries/` und aus dem aktuellen
Code im Meta-Repo abgeleitet. Wo Notizen und Code widersprechen, gilt der
Code — die betroffenen Stellen sind als „historisch" oder „ersetzt"
markiert. **„Aktiv“ bedeutet hier: deklarativ im Repo verdrahtet.** Ein
Live-Cluster, DNS-Server oder Router wurde für diese Doku nicht abgefragt;
solche Zustände sind als „live zu prüfen“ gekennzeichnet.

> **Wichtigster Ist-Stand vorweg:** Der Cluster-Einstieg ist **nicht mehr
> Traefik**, sondern die **Cilium Gateway API** (`cluster-gateway` in
> `kube-system`), deployt per **Flux GitOps**. Traefik taucht nur noch als
> historisch ersetzt auf (Kommentare, Demo, Altpläne). k3s startet mit
> `--disable=traefik` und `--disable=servicelb`
> (`Nixxen/modules/k3s/server.nix`).

## Repo-Landkarte: Wo steht was?

Das Meta-Repo `/home/mal-2/Git/meta-project/` ist nach Zweck gegliedert:

| Pfad | Inhalt |
|---|---|
| `Nixxen/` | NixOS-Flake für alle Hosts: `hosts/` (Konfiguration je Host) + `modules/` (wiederverwendbare Bausteine, u. a. `modules/k3s/`) |
| `k3s/` | Kubernetes-Cluster als Flux-GitOps-Repo: ein Verzeichnis je App/Plattform-Baustein, Wurzel-`kustomization.yaml`, `flux-system/` |
| `terraform/` | Cloud-Dienste (Terraform als plain Binary, kein Service): Cloudflare, GitHub, Supabase, MongoDB Atlas, NetBird, Keycloak-Scaffold u. a. |
| `terraform-local/` | Lokale Dienste nach Zweck getrennt: `dns/` (Infomaniak-Zone `0x84.ch`) und `mikrotik/` (TF-Skelett plus kuratierte RouterOS-Basis-/Snapshots, nicht vollständiger Live-Stand) |
| `notes/summaries/` | 24 datierte Themen-Notizen (Entscheidungen, Vorfall-Berichte, Inventare) — die Quellen dieser Doku |
| `website/golden-apple-infra/product-docs/` | Diese GitBook-Dokumentation |

Details je Bereich:

- [DNS & Netzwerk](dns-und-netzwerk.md)
- [Hosts & NixOS](nixxen-hosts.md)
- [k3s-Workflow: Flux GitOps](k3s-workflow.md)
- [Gateway & Zertifikate](k3s-gateway-zertifikate.md)
- [Storage, Placement & Plattform](k3s-storage-placement.md)
- [Auth, Secrets & RBAC](auth-secrets-rbac.md)
- [Terraform-Landkarte](terraform-landkarte.md)
- [Observability & Betrieb](observability-betrieb.md)
- [Entscheidungen](entscheidungen.md)

## Hosts & Rollen

| Host | Rolle | Standort / Netz |
|---|---|---|
| `nixda` | Build-Server + k3s-Control-Plane (embedded etcd via `--cluster-init`) + Haupt-Worker; NAT64/DNS64 (Jool/Unbound) | Heim-LAN (MikroTik, `eno1`/Bridge `br0`), mit fester Gateway-IPv6 `…6309::1` im Cluster-Datenpfad |
| `rpi4-4g` | k3s-Worker (Agent), „Buffer"-Rolle: CPU-gebundene Last vor speicherhungriger | Heim-LAN, Raspberry Pi 4 (4 GB), Boot von USB-Stick |
| `rpi4-8g` | **geplanter** k3s-Worker; Agent ist im Nix-Modul aktiviert, Deployment/Live-Status aber offen | Heim-LAN, Raspberry Pi 4 (8 GB); SD-Image-Import, WG und `nodeIP` noch nicht fertig |
| `xiaomi-begonia` | **Zielbild:** k3s-Worker auf Redmi Note 8 Pro via USB-Ethernet an nixda; aktuell Arbeitsstand, kein fertig gebracht aufgesetzter Node | am nixda-Hub; Kernel-/Boot-/Installationsworkflow noch offen (s. [Hosts](nixxen-hosts.md)) |
| `racknerd` | Externer k3s-Worker (Ziel: reiner App-Node per Taint), nur kleine Apps + CSI/CNI + Log/Trace/Meter, Ziel < 2,5 GB RAM | VPS bei RackNerd, IPv6-fokussiert, k3s-over-WireGuard; Taint manuell/live zu prüfen |
| `tsathoggua` | Main Desktop (Lenovo ThinkPad, Hyprland/Home-Manager) — **kein** k3s-Node | Heim-Arbeitsplatz, Cross-Build-Ausgangs-Host für ARM-Images |

**WireGuard und NetBird koexistieren, sie sind nicht dieselbe Ebene:**
Deklarativ aktiv sind der WG-Hub auf nixda (`10.142.7.1/24` + ULA
`fd42:7::/64`) und der racknerd-Client; racknerds k3s-Node-IP und
Control-Plane-Zugriff laufen über dieses WG-Overlay. Der zweite aktive
nixda-Peer ist im Code keinem Host zugeordnet und muss live zugeordnet
werden. `rpi4-4g` nutzt dagegen einen direkten LAN/GUA-Pfad; bei
`rpi4-8g` und `xiaomi-begonia` ist WG auskommentiert. **NetBird** dient
für Gerätezugang, `intra.0x84.ch`-DNS und Cluster-Proxy und ersetzt den
RackNerd-Node-Tunnel nicht.

## Domains & Split-DNS

Zwei Zonen, strikt getrennt nach Zweck:

- **`0x84.ch`** (Zone bei Infomaniak, verwaltet aus `terraform-local/dns/`):
  rein intern. Extern antwortet Infomaniak für fast alle Namen **NXDOMAIN**
  (Split-by-Design). Einzige öffentliche Ausnahmen: `cloud.0x84.ch` und
  `auth.0x84.ch` als AAAA-Records auf die Gateway-Adresse (TTL 300).
  Substruktur: `lan.0x84.ch` = Infrastruktur/Router, `intra.0x84.ch` =
  NetBird-Overlay/Cluster-Services (`*.intra.0x84.ch`), ursprünglich geplante
  `k3s.0x84.ch`-Struktur ist durch `intra.` ersetzt.
- **`golden-apple-research.org`** (Zone bei Cloudflare, verwaltet aus
  `terraform/cloudflare/`): die externe Domain (Blog, Worker, Access-SSO).
  Dazu kommt die Zone `dionsysos.ch` (nur Zone in Terraform, Records noch
  nicht übernommen).

Interne Auflösung ist **pfadabhängig**: NetBird-ExternalDNS schreibt
`intra.0x84.ch` in die Overlay-Zone; CoreDNS-custom löst die Namen im
Cluster auf das Cilium-Gateway auf. Die öffentlichen `cloud.`/`auth.`-AAAA
funktionieren auch aus dem LAN, sofern die Router-Handarbeit vorhanden ist.
Eine allgemeine LAN-Auflösung für reine Nicht-NetBird-Clients ist im Code
**nicht belegt**: MikroTik-ExternalDNS ist deaktiviert und die kuratierten
Routerexporte enthalten keine `0x84.ch`- oder `…6309`-DNS-Records. Das alte
MikroTik-Static-DNS-Konzept ist daher Zielbild, nicht Ist. Details:
[DNS & Netzwerk](dns-und-netzwerk.md).

## Traffic-Flüsse (vereinfacht)

```text
                    Internet
                        │
        ┌───────────────┴────────────────┐
        │ golden-apple-research.org      │ 0x84.ch (fast alles NXDOMAIN extern)
        │ Cloudflare-Zone                │ nur cloud./auth. AAAA öffentlich
        │ (Worker, Access-SSO)           │
        └───────────────┬────────────────┘
                        │ AAAA :443 (TTL 300)
                   MikroTik-Router (LAN, Firewall-Freigabe :443 → Gateway-VIP)
                        │
                 nixda (br0, Gateway-VIP …6309::1)
                        │
        Cilium Gateway „cluster-gateway" (Gateway API, kein Traefik)
                        │  HTTPRoute je App (Host-Name → Service)
        ┌───────────────┼───────────────────┐
   Studio-UI      Keycloak (auth.)      jede App unter *.intra.0x84.ch
   (oauth2-proxy) (OIDC für alle)       (NetBird-Overlay, CoreDNS-custom)

   Externer Node: racknerd ── WireGuard/NixOS ──► Cluster (Cilium-native Routen)
   Pods (IPv6-only) ── CoreDNS ──► Unbound/DNS64 auf nixda ──► NAT64 (Jool) ──► IPv4-Internet
```

Zertifikate für den gesamten Cluster-Einstieg liefert **ein** Wildcard-/
SAN-Zertifikat (`*.intra.0x84.ch`, `*.coder.intra.0x84.ch`, `cloud.0x84.ch`,
`auth.0x84.ch`) per cert-manager + Infomaniak-DNS-01-Webhook — kein
Traefik-TLSStore mehr. Details: [Gateway & Zertifikate](k3s-gateway-zertifikate.md).

## Wie diese Doku gelesen wird

- **Ist-Zustand** steht immer zuerst; historische/genau begründete
  Altstände (v. a. Traefik-Ära, Helmfile-Ära, WG-Hub/flannel-Ära) sind als
  solche markiert und kommen in [Entscheidungen](entscheidungen.md) mit
  Status `aktuell` / `ersetzt` / `offen` vor.
- Jede Seite endet mit `## Quellen` (Pfade im Meta-Repo), damit jede
  Aussage auf Notiz oder Code zurückgeführt werden kann.
- Es werden **keine** Secret-Werte, State-/tfvars-Inhalte oder privaten
  Keys dokumentiert — nur Muster, Pfade und Verantwortlichkeiten.

## Quellen

- `/home/mal-2/Git/meta-project/AGENTS.md` (Projekt-Konventionen; Teile zur Hardware/Traefik sind durch den Code überholt, s. entscheidungen.md)
- `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/server.nix`
- `/home/mal-2/Git/meta-project/k3s/gateway/gateway.yaml`, `/home/mal-2/Git/meta-project/k3s/gateway/certificate.yaml`
- `/home/mal-2/Git/meta-project/k3s/PLAN.md`
- `/home/mal-2/Git/meta-project/notes/summaries/dns-architektur-0x84.ch.md`
- `/home/mal-2/Git/meta-project/notes/summaries/cert-manager-traefik-letsencrypt.md`
