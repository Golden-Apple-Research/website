# Gateway & Zertifikate — Cilium Gateway API

> **Traefik ist ersetzt.** Der Cluster-Einstieg (Nord-Süd) ist die Cilium
> Gateway API. Traefik kommt im Code nur noch in Kommentaren, einer
> Demo-Workload (`istio/demo/`), der historischen Helmfile-Datei und im
> Altplan `PLAN-cilium-ipv6.md` vor — es gibt keine aktive
> Traefik-Installation, kein `Ingress`-Objekt für den Einstieg und keinen
> Traefik-TLSStore mehr. k3s startet mit `--disable=traefik` und
> `--disable=servicelb` (`Nixxen/modules/k3s/server.nix`).

## GatewayClass & zentrales Gateway

- **`GatewayClass cilium`** (`k3s/gateway/gatewayclass.yaml`,
  `controllerName: io.cilium/gateway-controller`) — aktuell als Manifest in
  der Flux-Kustomization deklariert. Ursprünglich wurde sie manuell angelegt,
  weil Cilium 1.20.5 die Klasse bei `gatewayAPI.gatewayClass.create=auto`
  nicht mitlieferte (die CRDs kommen später); der Operator reconciled nur.
- **`Gateway cluster-gateway`** (`k3s/gateway/gateway.yaml`, Namespace
  `kube-system`, `gatewayClassName: cilium`):
  - feste IPv6-Adresse `2a02:21b4:8c69:6309::1` (gleichzeitig
    DNS-Ziel für ExternalDNS, NetBird-Routing und MikroTik),
  - Listener `http:80` und `https:443` (TLS Terminate, Zertifikat
    `wildcard-intra-tls`),
  - `allowedRoutes.namespaces.from: All` (HTTPRoutes liegen in den
    App-Namespaces),
  - **kein Hostname-Filter** am HTTPS-Listener (seit 2026-12-06 auch
    `cloud.0x84.ch`/`auth.0x84.ch`; Intra-Namen bleiben extern NXDOMAIN —
    Isolation kommt aus dem DNS, nicht aus dem Listener).
- **`k3s/gateway/ippool.yaml`** — LB-IPPool `2a02:21b4:8c69:6309::/112`
  (der MikroTik routet das /112 auf nixda; nur Pool-/Kommentar-Datei,
  kein klassischer LB-Controller).
- **`k3s/gateway/redirect.yaml`** — HTTP→HTTPS-Redirect für
  `*.intra.0x84.ch` (301, `parentRefs sectionName: http`, ohne BackendRef).
  Der Keycloak-Redirect `keycloak.intra.0x84.ch` → `auth.intra.0x84.ch`
  (301, Pfad/Query bleiben) steht als zweites Dokument in
  `k3s/keycloak/httproute.yaml`.
- Reihenfolge in `gateway/kustomization.yaml`: ippool, certificate,
  gatewayclass, gateway, redirect.

Die Gateway-API-CRDs selbst kommen per Flux-GitRepository
(`k3s/gateway-api/gitrepository.yaml`, Tag `v1.6.3`, sparseCheckout
`config/crd/standard`). In Cilium ist `ingressController.enabled: false`
und `gatewayAPI.enabled: true` gesetzt.

### HTTPRoute-Muster pro App

HTTPRoute im eigenen App-Namespace, `parentRefs` auf
`cluster-gateway`/`kube-system`/`https`, Hostname `<app>.intra.0x84.ch`,
`backendRefs` auf den tatsächlichen Service-Namen/-Port des Charts.
Keycloak nutzt 80, Nextcloud/SearXNG 8080. Apps hinter dem
KEDA-HTTP-Interceptor zeigen auf dessen Service; liegt er in einem
anderen Namespace, ist zusätzlich ein `ReferenceGrant` nötig
(`k3s/keda/referencegrant.yaml`). Details und Scale-to-Zero-Ausnahmen:
[Storage & Placement](k3s-storage-placement.md).

Historische Ergänzung: Die agentgateway-Notiz („Alles ClusterIP, sonst
kämpft ServiceLB mit Traefik um 80/443“) beschreibt die alte Lage —
ServiceLB und Traefik sind deaktiviert, Cilium-LB-IPAM/Gateway ist der
Einstieg. Ebenso sind die Traefik-Ingress-Details in den Notizen zu
`studio-micro-lc` und `windmill` durch HTTPRoute/Gateway zu ersetzen; die
Auth-Entscheidungen dort bleiben gültig.

## cert-manager — ein Issuer, ein Solver, DNS-01

cert-manager bleibt der Issuer-Weg (Traefik-natives ACME ist ersatzlos
verworfen — es gibt kein Traefik mehr). Ist-Stand im Code:

- **Installation:** `cert-manager-custom/cert-manager-helmrelease.yaml`
  (HelmRelease `cert-manager`, OCI `v1.21.3`, `crds.enabled: true`,
  `dns01RecursiveNameserversOnly: true` auf öffentlichen IPv6-Resolvern
  von Google und Cloudflare) +
  `cert-manager-custom/helmrelease.yaml` (lokales Chart **nur** für den
  ClusterIssuer; Templates unter `cert-manager-custom/templates/`).
- **ClusterIssuer `letsencrypt`** (`clusterIssuer-letsencrypt.yaml`):
  **genau ein** DNS-01-Solver (`selector: {}`), Webhook
  `groupName: acme.infomaniak.com`, `solverName: infomaniak`, Secret
  `infomaniak-api-credentials`. Die TXT-Records werden **direkt in der
  Infomaniak-Hauptzone `0x84.ch`** angelegt und nach der Validierung vom
  Webhook wieder entfernt — **keine CNAME-Delegation, `cnameStrategy`
  bleibt Default (None)**. Für das aktuelle Zertifikat sind das
  `_acme-challenge.intra.0x84.ch`,
  `_acme-challenge.coder.intra.0x84.ch`,
  `_acme-challenge.cloud.0x84.ch` und
  `_acme-challenge.auth.0x84.ch`; allgemein
  `_acme-challenge.<SAN ohne "*.">`. Das ändert die ursprüngliche Planung des
  `_acme-challenge`-CNAME-Tricks mit `cnameStrategy: Follow`: Das
  CNAME-Prinzip ist historisch, der aktuelle Code nutzt es nicht.
- **Webhook:** `cert-manager-webhook-infomaniak/helmrelease.yaml`
  (OCI `1.3.1`, angepasste Probes/Resources). Der Solver nutzt die
  Infomaniak-API **v2** (der offizielle Webhook nutzt noch v1 — meiden).
- **Kein Cloudflare-Zweit-Solver im Ist-Code:** Der Plan vom 2026-09-06
  (ein Issuer, zwei zonenselektierte Solver für
  `golden-apple-research.org` per Cloudflare nativ und `0x84.ch` per
  Infomaniak) ist im aktuellen ClusterIssuer **nicht** umgesetzt — nur
  der Infomaniak-Solver ist aktiv. Ob für die externe Zone weiterhin
  eigene Certs gebraucht werden, ist offen (s.
  [Entscheidungen](entscheidungen.md)).

### Das Gateway-Zertifikat

`Certificate wildcard-intra` (`k3s/gateway/certificate.yaml`, Namespace
`kube-system`, Secret `wildcard-intra-tls`, Issuer `letsencrypt`) mit
DNS-Namen:

- `*.intra.0x84.ch` — alle internen Cluster-Services,
- `*.coder.intra.0x84.ch` — Coder-Workspace-Apps eine Ebene tiefer
  (`<port>--<agent>--<ws>--<user>.coder.intra.0x84.ch`, vom
  `*.intra`-Wildcard nicht abgedeckt),
- `cloud.0x84.ch` und `auth.0x84.ch` — bewusste öffentliche Einzelnamen
  statt `*.0x84.ch`-Wildcard.

**DNS-Auflösung und Zertifikatssichtbarkeit trennen:** Nur `cloud.` und
`auth.` sind öffentlich auflösbar; die Wildcard-SANs stehen trotzdem im
öffentlich ausgestellten Zertifikat und sind über Certificate Transparency
nicht geheim. NXDOMAIN ist keine Geheimhaltung der SANs (s.
[DNS](dns-und-netzwerk.md)).

Das Secret liegt neben dem Gateway in `kube-system` und wird vom
Cilium-Gateway terminiert — kein Traefik-TLSStore, kein
`kube-system`-Wildcard-Secret für Traefik mehr.

### Betrieb und Störungsdiagnose

- **Voraussetzung:** Infomaniak-API-v2-Token mit `domain:read`,
  `dns:read`, `dns:write`; alter `Domain`-Scope reicht nicht. Den Token
  nur über das Infisical-gespeiste Secret bereitstellen.
- **Testweg:** zuerst Staging-Issuer/Test-Certificate, erst danach LE
  Production. `kubectl get challenge,order,certificate -A` und bei einer
  hängenden Order `kubectl describe challenge/order/certificate …`
  verwenden.
- **DNS prüfen:** TXT direkt am jeweiligen oben genannten
  `_acme-challenge`-Namen und am öffentlichen SOA-/TXT-Pfad kontrollieren
  — nicht am historischen CNAME-Ziel. Bei 401/403 zuerst Token-Scopes,
  bei dauerhaftem Propagation-Timeout API-Version und den historischen
  Fast-Anycast-Fehler prüfen (v1 konnte TXT speichern, ohne es autoritativ
  zu publizieren).
- **Rate-Limits:** Nicht wiederholt neue produktive Certificates erzeugen;
  das Let's-Encrypt-Duplicate-Certificate-Limit (historisch notiert:
  5/Woche) beachten. cert-manager erneuert automatisch.

## ExternalDNS — zwei Instanzen, eine aktiv

ExternalDNS liest die Hostnamen aus den Gateway-HTTPRoutes
(`sources: [gateway-httproute]`, Ziel aus `Gateway.status.addresses`).

- **NetBird (aktiv):** `external-dns/netbird/values.yaml` —
  Webhook-Provider (Image-Tag `sha-5314f98e`: Commit-bezogener Tag,
  **kein** `@sha256`-Digest-Pin), schreibt `intra.0x84.ch` in
  die NetBird-DNS-Zone, `registry: noop`, `policy: upsert-only`,
  Intervall 1 m, `nodeSelector: arch=amd64`; Token per
  `secretKeyRef` aus einem Infisical-Secret.
- **MikroTik (vorhanden, aber AUS):**
  `external-dns/mikrotik/values.yaml` — Dual-Write in den MikroTik-DNS
  (gleiche Namen), aber in `external-dns/kustomization.yaml`
  auskommentiert („aktuell nicht benoetigt“). Das Image nutzt dort den
  unpinned Tag `latest` (der Kommentar warnt selbst: SHA pinnen) — vor
  einer Aktivierung unbedingt pinnen.

## Was vom Traefik-Plan übrig ist

Gültig geblieben: cert-manager als Issuer, DNS-01 statt HTTP-01,
Infomaniak-API v2, Wildcard-Gedanke für interne Namen. Ersetzt:
Traefik als TLS-Konsument und Ingress, TLSStore `default`,
Wildcard-Secret in `kube-system` für Traefik, die Domain
`*.k3s.0x84.ch` (heute `*.intra.0x84.ch`), der CNAME-Follow-Trick und
der geplante Cloudflare-Zweit-Solver (im Code nicht vorhanden).
Historische Reste im Repo (Kommentare in `agentgateway/README.md`,
`keycloak/values.yaml`, `windmill/README.md`, `studio/README.md`,
`istio/demo/whoami.yaml` mit Traefik-Testimage) sind Doku-Altlasten,
keine Ist-Komponenten.

## Quellen

- `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/server.nix`
- `/home/mal-2/Git/meta-project/k3s/gateway/gatewayclass.yaml`, `/home/mal-2/Git/meta-project/k3s/gateway/gateway.yaml`, `/home/mal-2/Git/meta-project/k3s/gateway/certificate.yaml`, `/home/mal-2/Git/meta-project/k3s/gateway/ippool.yaml`, `/home/mal-2/Git/meta-project/k3s/gateway/redirect.yaml`, `/home/mal-2/Git/meta-project/k3s/keycloak/httproute.yaml`
- `/home/mal-2/Git/meta-project/k3s/gateway-api/gitrepository.yaml`
- `/home/mal-2/Git/meta-project/k3s/cert-manager-custom/templates/clusterIssuer-letsencrypt.yaml`, `/home/mal-2/Git/meta-project/k3s/cert-manager-custom/cert-manager-helmrelease.yaml`
- `/home/mal-2/Git/meta-project/k3s/cert-manager-webhook-infomaniak/helmrelease.yaml`
- `/home/mal-2/Git/meta-project/k3s/external-dns/netbird/values.yaml`, `/home/mal-2/Git/meta-project/k3s/external-dns/kustomization.yaml`
- `/home/mal-2/Git/meta-project/k3s/cilium/helmrelease.yaml`
- `/home/mal-2/Git/meta-project/notes/summaries/cert-manager-traefik-letsencrypt.md`
- `/home/mal-2/Git/meta-project/notes/summaries/agentgateway-integration.md`
- `/home/mal-2/Git/meta-project/notes/summaries/studio-micro-lc.md`
- `/home/mal-2/Git/meta-project/notes/summaries/windmill-selfhost.md`
