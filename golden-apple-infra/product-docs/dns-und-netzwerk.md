# DNS & Netzwerk

## Die Zone `0x84.ch` — intern by design

`0x84.ch` ist primär für interne Nutzung registriert und liegt bei
**Infomaniak**. Sie wird aus `terraform-local/dns/` verwaltet — Trennung
nach Zweck (internes Netz), nicht nach Provider-Technologie. Die später
bewusst hinzugekommenen öffentlichen Dienste `cloud.` und `auth.` sind die
einzigen Ausnahmen.

**Split-by-Design:** Extern antwortet Infomaniak für praktisch alle Namen
**NXDOMAIN**. In der öffentlichen Zone stehen nur die bewusst freigegebenen
Records (s. u.) plus die temporären `_acme-challenge`-Namen des
cert-manager-Webhooks. Das kurze Namensschema `host.0x84.ch` und eine
allgemeine LAN-Auflösung durch MikroTik waren das ursprüngliche Zielbild,
sind im aktuellen Code aber **nicht** als Ist belegt: NixOS verwendet an
einigen Stellen `home.arpa`, der Routerexport verteilt per DHCP
`home.discordian.rodeo`. Diese Inkonsistenz ist vor einer Vereinheitlichung
zu klären.

### Subdomain-Struktur (Ist und Zielbild)

| Präfix | Zweck | Öffentlich sichtbar? |
|---|---|---|
| `lan.0x84.ch` | **Zielbild:** Infrastruktur/Router (`mikro1`/`mikro2`); eigene Infomaniak-Sub-Zone und Router-Certs via acme.sh sind geplant | Nein; aktuelle Nutzung im Code nicht belegt |
| `intra.0x84.ch` | NetBird-Overlay + Cluster-Services (`*.intra.0x84.ch`, Coder-Workspaces `*.coder.intra.0x84.ch`) | Nein — Auflösung über NetBird-DNS bzw. CoreDNS-custom |
| `k3s.0x84.ch` | Ursprünglich für Cluster-Services geplant | **Ersetzt** durch `intra.` (keine eigene delegierte Zone, keine öffentlichen Records) |
| `cloud.0x84.ch`, `auth.0x84.ch` | Nextcloud bzw. Keycloak-SSO für die öffentliche Audienz | **Ja** — die einzigen zwei AAAA-Records in der Zone (`terraform-local/dns/main.tf`, Stand 2026-12-06) |

Die ursprünglich geplante `k3s.0x84.ch`-Struktur mit festen
MikroTik-Static-Einträgen ist überholt: Services heißen heute
`*.intra.0x84.ch` und werden am zentralen Cilium-Gateway terminiert.

### Die zwei öffentlichen Ausnahmen: `cloud.` und `auth.`

Nur zwei Records sind öffentlich:

- `cloud.0x84.ch` → AAAA auf die feste Cilium-Gateway-Adresse
  `2a02:21b4:8c69:6309::1`, TTL 300 (Nextcloud, öffentliche Audienz).
- `auth.0x84.ch` → gleiche Adresse, TTL 300 (Keycloak-SSO; dieselbe
  Audienz braucht die öffentliche Tür, damit externe Clients überhaupt
  einloggen können).

Das sind **bewusst dokumentierte Ausnahmen** vom NXDOMAIN-Prinzip — keine
versehentlichen Leaks. Die Isolation der internen Namen kommt aus dem DNS
(extern NXDOMAIN), nicht aus dem Listener: Das Gateway selbst filtert
keine Hostnamen mehr, es nimmt alle Routen an.

**Präfix-Rotation ist ein Cluster-Runbook, kein DNS-only-Eingriff:** Die
Adressen stammen aus der ISP-Präfix-Delegation (`2a02:21b4:8c69::/…`).
`ttl=300` erleichtert nur den DNS-Schnitt. Bei einem Präfixwechsel müssen
mindestens diese Stellen gemeinsam angepasst und danach geprüft werden:

1. **k3s/NixOS:** `nodeIP` **aller GUA-Nodes** (nixda und mindestens
   rpi4-4g), nixda-TLS-SANs, Agent-`serverAddr`, Pod-/Service-CIDRs und
   statische ClusterIPs (`Nixxen/modules/k3s/`, `Nixxen/hosts/`,
   `k3s/keycloak/auth-nixda-service.yaml`).
2. **Cilium:** `ipv6NativeRoutingCIDR` und `k8sServiceHost`
   (`k3s/cilium/helmrelease.yaml`).
3. **NAT64/DNS64:** Jool-Präfix, Upstream und abhängige Adressen
   (`Nixxen/modules/networking/nat64-dns64.nix`), danach CoreDNS-Forwards
   (`k3s/coredns-custom/configmap.yaml`).
4. **Gateway, externe Nodes und Apps:** Gateway-Adresse/IPPool
   (`k3s/gateway/`), racknerd Policy-Routing/Adressen sowie hartcodierte
   HostAliases und App-CIDRs — insbesondere Nextcloud `TRUSTED_PROXIES`
   mit Gateway-IP und den Pod-Netzen der drei Nodes
   (`k3s/nextcloud/values.yaml`). NetBird-/Overlay-Routen mitprüfen.
5. **Router und DNS:** Rückrouten für Pod-, Service- und LB-Präfixe
   (`…6304::/62`, `…6308::/112`, `…6309::/112`) sowie die gezielte
   IPv6-Forward-Freigabe TCP 443 auf dem MikroTik (Live-Handarbeit; im
   kuratierten Export derzeit nicht enthalten), anschließend die beiden
   AAAA-Records in `terraform-local/dns/`.

Erst danach Nodes, API-Server, Cilium-Routen, CoreDNS/NAT64, Zertifikate
und öffentliche HTTPS-Zugriffe testen. Es gibt nur IPv6, keinen A-Record
und kein Port-Forwarding.

### Schreibhoheit und DHCP-Reservierung

Pro Zone/Record-Menge gibt es **einen Writer**: öffentliche `0x84.ch`-Records
aus `terraform-local/dns/`, NetBird-Records aus ExternalDNS, ACME-TXT nur
zeitweise durch cert-manager. Manuelle Parallelpflege vermeiden; sonst
löscht der nächste Reconcile fremde Einträge. Die ACME-Ausnahme ist bewusst
eng befristet.

Für nixda wird die LAN-Adresse per DHCP-Reservierung (und MAC-Pinning auf
der Bridge `br0`, s. [Hosts](nixxen-hosts.md)) stabil gehalten, statt eine
feste IP im Host zu hinterlegen — die Identität des Hosts hängt an der
MAC (DHCP-Lease, SLAAC/EUI-64-IPv6, daraus hängen u. a. `nodeIP`,
TLS-SANs und der NAT64-Pool). Failover/Lease-Sync der zwei MikroTiks ist
noch offen: Fällt DHCP/Router während eines nixda-Reboots aus, ist die
Adressstabilität nicht garantiert.

IPv6 ersetzt NAT nicht durch Regellosigkeit: Default-Drop inbound,
established/related erlauben und **ICMPv6 nicht blockieren** (NDP/PMTUD).
Die öffentliche Ausnahme braucht nur die gezielte TCP-443-Freigabe.

## Interne Auflösung

### MikroTik (LAN): Zielbild und dokumentierte Lücke

Historisch war vorgesehen, Cluster-Namen per Static-Entry (`type=A`,
`match-subdomain=yes`) auf die LAN-erreichbare IP von nixda zu legen.
Das ist **nicht** der belegte Ist-Stand:

- MikroTik-ExternalDNS ist vorhanden, aber deaktiviert
  (`external-dns/mikrotik/` in `external-dns/kustomization.yaml`
  auskommentiert; dort zusätzlich unpinned `latest`).
- Die kuratierten RouterOS-Exporte in `terraform-local/mikrotik/src/`
  enthalten weder `0x84.ch`-/`intra.0x84.ch`-DNS-Einträge noch die
  benötigten Pod-/Service-/LB-Routen (`…6304::/62`, `…6308::/112`,
  `…6309::/112`) oder eine TCP-443-Forward-Freigabe. Sie sind
  Basis-/Snapshots, kein vollständiger Live-Export.
- Für reine LAN-Clients ohne NetBird ist die Auflösung von
  `*.intra.0x84.ch` damit aus dem Repo nicht reproduzierbar. Dafür ist
  NetBird, das Aktivieren von MikroTik-ExternalDNS oder statische
  Router-Records nötig. Die öffentlichen `cloud.`/`auth.`-AAAA sind ein
  separater Pfad und setzen die genannte Router-Handarbeit voraus.

Das `main.tf` daneben ist ein nicht lauffähiges Skelett (s.
[Terraform](terraform-landkarte.md)). Vor einem Router-Reset müssen die
Live-Handgriffe exportiert oder als separates Runbook ergänzt werden.

### NetBird (Overlay)

`intra.0x84.ch` ist die NetBird-DNS-Zone (`terraform/netbird/dns.tf`).
ExternalDNS (Instanz `netbird`) liest die Hostnamen aus den
Gateway-HTTPRoutes (`sources: [gateway-httproute]`, Ziel aus
`Gateway.status.addresses` = die feste `…6309::1`) und schreibt die
Records per Webhook-Provider in die NetBird-Zone (`policy: upsert-only`,
`registry: noop`, Intervall 1 m). Damit lösen Overlay-Geräte die
Cluster-Namen direkt auf das Gateway auf — ohne MikroTik-Static-Einträge.

### CoreDNS-custom (im Cluster)

CoreDNS bleibt das k3s-Packaged-Addon (kein `--disable=coredns`), wird
aber per ConfigMap in `kube-system` angepasst
(`k3s/coredns-custom/configmap.yaml`, k3s importiert
`/etc/coredns/custom/*.server|*.override`):

- `intra.server`: `*.intra.0x84.ch` (A/AAAA) → CNAME auf den
  Gateway-Service (`cilium-gateway-cluster-gateway.kube-system.svc.cluster.local`);
  andere Typen und `_acme-challenge.intra.0x84.ch` gehen an den
  öffentlichen Upstream (wichtig für den SOA-Lookup von cert-manager).
- `public.server`: `auth.0x84.ch`-AAAA-Template auf den Gateway-Service;
  `cloud.0x84.ch` ist **bewusst ohne Eintrag** (fällt auf den normalen
  Forward-Pfad).
- `upstream.override`: Forward an Unbound auf nixda (DNS64, s. u.).

Der alte Satz „CoreDNS weiß nichts von `0x84.ch` und schaut nie nach
außen“ gilt so nicht mehr. Das tragende Prinzip bleibt: CoreDNS ist
reiner Cluster-/Service-DNS, **kein** autoritatives DNS nach außen.

## NAT64/DNS64 — IPv4 in den IPv6-only-Cluster holen

Der Cluster ist IPv6-only (Cilium: `ipv4.enabled: false`,
`ipv6NativeRoutingCIDR: 2a02:21b4:8c69:6304::/62`, `routingMode: native`).
Pods können daher IPv4-Ziele (z. B. `ghcr.io`, `github.com`,
Supabase-Pooler) nur über NAT64 erreichen. Umgesetzt in
`Nixxen/modules/networking/nat64-dns64.nix` (nur nixda):

1. **Jool (NAT64-Gateway):** Pool `…63ff::/96`, maskiert auf die
   br0-IPv4 von nixda. Voraussetzung ist das MAC-Pinning (die
   IPv4-Identität hängt an der Bridge-MAC).
2. **Unbound als DNS64-Instanz** auf nixda: synthetisiert AAAA-Antworten
   aus A-Records, damit IPv6-only-Pods die IPv4-Ziele über das
   NAT64-Präfix erreichen.
3. **Kette:** Pod → CoreDNS (Forward auf Unbound) → Unbound (DNS64) →
   MikroTik-Upstream → Internet.

## Cilium-IPv6-Status & Dual-Stack

- **Ist:** Single-Stack IPv6 im Cluster (Pod-CIDR `…6304::/62`,
  Service-CIDR `…6308::/112`, LB-IP-Pool `…6309::/112` für das Gateway).
  Cilium ersetzt Flannel (`--flannel-backend=none`), kube-proxy
  (`kubeProxyReplacement: true`) und ServiceLB (Cilium-LB-IPAM).
- **Dual-Stack** ist ausdrücklich eine **Gedankenskizze ohne Entscheidung**
  (`dual-stack-gedanke.md`): ULA vs. GUA ändert an der Subnetz-Anzahl
  nichts; NAT-Vermeidung ginge nur mit eigenem public Block
  (Route64-`/56` GUA); `wg0` bleibt IPv4-only als Subnetz-Minimierer. Der
  Entstehungskontext „Istio-Migration“ ist überholt (Istio ist
  Sidecar-Profil, s. [Storage & Placement](k3s-storage-placement.md)).
  Gegenprobe: `k3s/PLAN-cilium-ipv6.md` (historischer Umbauplan
  Traefik→Cilium) — vor jeder Dual-Stack-Entscheidung dort den Stand
  verifizieren.
- **LAN-seitig** ist Dual-Stack Realität: Der MikroTik verteilt per
  DHCPv6-PD ein GUA-Präfix und betreibt das LAN (`192.168.88.0/24`,
  Pi-hole als DNS-Upstream); der IPv6-Default läuft teils über den
  Route64-Tunnel auf racknerd (DMZ).

## Zusammenfassung der Prinzipien

1. `0x84.ch` ist intern; extern NXDOMAIN — bis auf `cloud.`/`auth.`
   (AAAA, TTL 300).
2. `golden-apple-research.org` ist die externe Zone (Cloudflare).
3. **Belegte** interne Auflösung: NetBird-DNS im Overlay und
   CoreDNS-custom im Cluster auf das Gateway. Eine allgemeine
   `*.intra.0x84.ch`-Auflösung für reine LAN-Clients und kurze
   `host.0x84.ch`-Namen ist Zielbild/offen, nicht Ist.
4. IPv4-Erreichbarkeit aus dem IPv6-only-Cluster über NAT64/DNS64
   (Jool + Unbound auf nixda).

## Quellen

- `/home/mal-2/Git/meta-project/notes/summaries/dns-architektur-0x84.ch.md`
- `/home/mal-2/Git/meta-project/notes/summaries/dual-stack-gedanke.md`
- `/home/mal-2/Git/meta-project/terraform-local/dns/main.tf`
- `/home/mal-2/Git/meta-project/terraform-local/mikrotik/src/micro1-config.rsc`
- `/home/mal-2/Git/meta-project/k3s/coredns-custom/configmap.yaml`
- `/home/mal-2/Git/meta-project/k3s/external-dns/netbird/values.yaml`
- `/home/mal-2/Git/meta-project/k3s/cilium/helmrelease.yaml`
- `/home/mal-2/Git/meta-project/Nixxen/modules/networking/nat64-dns64.nix`
- `/home/mal-2/Git/meta-project/k3s/PLAN-cilium-ipv6.md`
- `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/server.nix`, `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/agent.nix`, `/home/mal-2/Git/meta-project/Nixxen/hosts/common/default.nix`, `/home/mal-2/Git/meta-project/Nixxen/hosts/racknerd/default.nix`
- `/home/mal-2/Git/meta-project/k3s/keycloak/auth-nixda-service.yaml`, `/home/mal-2/Git/meta-project/k3s/gateway/gateway.yaml`, `/home/mal-2/Git/meta-project/k3s/gateway/ippool.yaml`
