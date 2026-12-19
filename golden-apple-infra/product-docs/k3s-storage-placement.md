# Storage, Placement & Plattform-Bausteine

## JuiceFS CSI — der Storage-Standard

`k3s/juicefs/` (Namespace `juicefs`) enthält: `postgres` (lokale PG als
Meta-Store — ersetzt Valkey/SQLite), `s3-gateway`, `operator`,
`csi-driver`, `storageclass.yaml`, `priorityclass.yaml` und
`infisical-staticsecret.yaml`.

- **StorageClass `juicefs-sc`:** Provisioner `csi.juicefs.com`,
  `reclaimPolicy: Retain`, Provisioner-/Node-Publish-Secret
  `juicefs-secret` im Namespace `juicefs`. Das Secret wird aus Infisical
  erzeugt (Target `juicefs-secret`); Backend-Parameter wie `metaurl`/
  Bucket stehen **im Secret**, nicht in den Werte-YAMLs (die
  `backend:`-Felder in `juicefs/csi-driver/values.yaml` sind leer und
  verweisen auf die manuell verwaltete StorageClass).
- **CSI-Treiber aktiv:** `juicefs/csi-driver/helmrelease.yaml` (Chart
  `juicefs-csi-driver 0.34.0` von `juicedata`, Werte per ConfigMap
  `juicefs-csi-driver-values`). Daneben liegt mit `juicefs-csi-driver/`
  im Repo-Root ein **vendored** Chart (v0.8.1), das **nicht** in der
  Wurzel-Kustomization referenziert ist — Drift-Risiko, aktiver Weg ist
  `juicefs/csi-driver/`. Ebenso liegt `juicefs/valkey/` ungenutzt daneben
  (die Kustomization sagt „Valkey ersetzt“).
- **S3-Gateway/Operator:** `juicefs/s3-gateway/` (HelmRelease +
  SQLite-PVC), `juicefs/operator/` (HelmRelease + HTTPRoute),
  `juicefs/postgres/` (StatefulSet + Backup-CronJob).
- **Konsumenten von `juicefs-sc`:** u. a. LibreChat, Omnigent-PVCs,
  Prometheus und Alertmanager. Grafana nutzt bewusst `local-path` +
  Litestream. Loki wäre ein weiterer Konsument, ist aber zusammen mit
  Alloy in `monitoring/kustomization.yaml` auskommentiert und daher nicht
  aktiv deployed.
- **Backup ≠ getesteter Restore:** Der JuiceFS-Postgres besitzt einen
  Backup-CronJob (täglich 03:17, Dump + S3-Upload + HEAD-Prüfung). Ein
  vollständiger Restore-Test ist in den Quellen nicht belegt und bleibt
  ein offener Betriebspunkt (s. [Betrieb](observability-betrieb.md)).

## Nextcloud-Storage: drei verschiedene Lebenszyklen

Nextcloud darf nicht pauschal als „auf JuiceFS“ beschrieben werden:

| Daten | Aktueller Speicher | Folge für Betrieb/Recovery |
|---|---|---|
| Code, `config`, `custom_apps`, Themes/tmp | `local-path` auf nixda | schnell, aber node-lokal; Node-Verlust verlangt Wiederherstellung/Neuinstallation |
| kleines Data-Volume inkl. `config.php`-Backup | `juicefs-sc`, 2 Gi | überlebt einen Wechsel des Code-Volumes eher, ist aber kein vollständiges App-Backup |
| Nutzerdateien und `appdata` | Cloudflare R2 als Primary Object Store | extern; R2 ist keine deklarative App-/Config-Sicherung |

Der Hook installiert deklarativ nur `user_oidc` und
`oidc_groups_mapping`. Weitere manuell installierte Apps sind nicht
vollständig gepinnt/node-unabhängig gesichert; die alte OpenRegister-Episode
ist dafür das Warnbeispiel. Restore-Status und Cron-Fallen:
[Betrieb](observability-betrieb.md).

## Cilium-CNI (Kurzfassung)

Chart 1.20.5 (`k3s/cilium/helmrelease.yaml`): IPv6-only
(`ipv4.enabled: false`, `ipv6.enabled: true`, natives Routing-CIDR
`2a02:21b4:8c69:6304::/62`), `routingMode: native` (kein VXLAN/BGP,
`autoDirectNodeRoutes: true` setzt Node-Routen selbst),
`kubeProxyReplacement: true`, `gatewayAPI.enabled: true`,
`ingressController.enabled: false`, `bpf.masquerade: false`,
`ipam.mode: kubernetes`, Hubble aktiv (Relay + UI), Envoy/Operator mit
kleinen Requests (RackNerd-RAM). `cni.exclusive: false` ist Pflicht,
damit Cilium das von istio-cni eingekettete Chained-Plugin
(`05-cilium.conflist`) nicht wegräumt. `cilium/nodeconfig-racknerd.yaml`
pinnt die MTU für racknerd.

## Istio — ehrlich: aktiv (Sidecar), kein reines Experiment im Kern

Istio 1.32.1 läuft im **Sidecar-Profil**, ambient ist **AUS** (kein
ztunnel) — das ist der Ist, kein Labor:

- Flux-verwaltet (`k3s/istio/base.yaml`, `istio/cni.yaml`,
  `istio/istiod.yaml`); `istio-cni` (Node-Agent + Chained-CNI) ersetzt
  das privilegierte `istio-init` und hält PSS `baseline` ein (Pfade
  `/etc/cni/net.d`, `/opt/cni/bin`). Cilium `cni.exclusive: false`,
  istiod `cni.enabled: true`, ein einziger unprivilegierter
  `istio-validation`-Container.
- Sidecar-Injection je App über `istio/<app>-sidecar/inject.yaml` als
  `patches:` in der Wurzel-Kustomization (studio = Deployment-Patch;
  keycloak/librechat/searxng/nextcloud/coder = postRenderer im
  HelmRelease).
- **Ehrliche Einschränkung:** Die Sidecars werden injiziert, aber es
  gibt **kein** `PeerAuthentication: STRICT` — mTLS ist PERMISSIVE.
  Die `istio/README.md` widerspricht sich selbst zur
  Agentgateway-Integration (`PILOT_ENABLE_AGENTGATEWAY` +
  GatewayClass `istio-agentgateway`): Die Tabelle sagt „deaktiviert",
  der Fließtext beschreibt das Flag als gesetzt. Maßgeblich ist
  `istio/istiod.yaml` — dort ist das Flag **nicht aktiv** (nur Kommentare
  + ein Overlay). Die Demo unter `istio/demo/` liegt bereit, ist aber
  bewusst nicht in Flux verdrahtet.

**Bring-up-Fallen:** `cni` ist im istiod-Chart ein Root-Value, nicht
`pilot.cni`. Auf diesen NixOS-Nodes darf `platform: k3s` nicht die
Rancher-CNI-Pfade setzen; die Pfade `/etc/cni/net.d` und `/opt/cni/bin`
sind ausdrücklich konfiguriert. Die Race zwischen „Node schedulable“ und
„CNI ready“ wird durch CNI-Repair nur abgefedert und bleibt ein offener
Betriebspunkt.

## Node-Platzierung & RAM-Budgets

Zielzustand (`k3s/PLAN.md`):

- **racknerd:** nur `omnigent`, `librechat`, `searxng` + CSI/CNI
  (Cilium, istio-cni-Sidecar), Log/Trace/Meter — **total < 2,5 GB RAM**
  (Prio: Observability). Ziel ist ein reiner App-Node per
  `dedicated=racknerd-apps:NoSchedule`-Taint; dieser Taint ist nicht im
  Nix-Host deklariert und muss live geprüft/nachgezogen werden.
- **nixda:** sicher `valkey (cache)`, `nextcloud`, `keycloak`
  (Prio: Nextcloud-Performance + Consumer-Integration mit agentgateway).
- **rpi4-4g:** CPU-gebundene Last vor speicherhungriger; Rolle = Buffer.

Code-Pinning (Auswahl, `nodeSelector.kubernetes.io/hostname`): nextcloud,
monitoring, headlamp, codeapi, jenkins → nixda; keda → rpi4-4g;
rocketchat → racknerd (aber aus der Wurzel-Kustomization auskommentiert);
external-dns (beide Instanzen) nur `arch=amd64`; cilium-NodeConfig →
racknerd. Ein `rpi4-8g`-Node taucht in `k3s/` nicht (scharf) auf — die
Hardware-Liste in der alten Projekt-Doku passt nicht zum Code.

**Vorfall racknerd (2026-12-07):** Hängende HelmReleases durch Überlast
(2 vCPU / 2,25 GiB, 27 Pods) + zwei echte Bugs (u. a. Loki/memberlist im
IPv6-only-Cluster). kubelet-Probes liefen durch die NetBird-MTU 1280 in
`context deadline exceeded` (1 s). Probes wurden allgemein entschärft;
LibreChat lief damals mit 0 Replicas gegen den Helm-Wait — heute ist
`minReplicaCount: 1`.

**Taint-Runbook:** Erst Tolerations/Affinity der gewünschten Apps
committen und reconcilen, dann `NoSchedule` setzen, danach nur gezielt
verbliebene Deployment-Pods ersetzen. Kein pauschales `NoExecute`; alte
JuiceFS-Mount-Pods nicht löschen — Mount-Pods erben Tolerations vom
CSI-Node-Pod. Taints wirken nur bei neuem Scheduling, nicht auf bereits
laufende Pods.

## KEDA — zwei unterschiedliche Skalierungswege

KEDA-Core 2.21.1 + HTTP-Add-on 0.16 (`k3s/keda/`) ist aktiv. Nicht jede
App skaliert gleich und nicht jede auf null:

| Ziel | Mechanismus | Deklarierte Replicas | Hinweis |
|---|---|---|---|
| LibreChat | HTTP-Interceptor + `ScaledObject` | **1–2** | kein Scale-to-Zero: Helm/Flux-kstatus bewertet 0 beim Rollout als InProgress/Timeout |
| codeapi-api | HTTP-Interceptor + `ScaledObject` | **0–2** | Cold Start beim clusterinternen LibreChat→Interceptor-Aufruf, nicht über das öffentliche Cilium-Gateway; 1 h Cooldown |
| Windmill default workers | PostgreSQL-Queue-KEDA | **0–2** | aktives `ScaledObject`, 1 h Scale-down-Stabilization |
| Windmill native workers | PostgreSQL-Queue-KEDA | **0–1** | ebenfalls aktiv; kein HTTP-Interceptor |
| Jenkins | kein KEDA | — | — |

`keda/referencegrant.yaml` erlaubt HTTPRoutes auf den Interceptor im
`keda`-Namespace. OpenShell ist vom HTTP-Interceptor ausgenommen
(gRPC/mTLS). Die einstündige Idle-/Cooldown-Logik ist je Mechanismus zu
lesen und nicht mit einem universellen HTTP-Cold-Start-Pfad zu
verwechseln.

## Network Policies

Cilium-NetworkPolicies in `k3s/network-policies/` mit Default-Deny-Ingress
für ausdrücklich aufgeführte App-Namespaces. Neue Namespaces müssen in
`baseline.yaml` ergänzt und ihre Zugriffe in `cross-namespace.yaml`
freigegeben werden; ohne Eintrag besteht kein Baseline-Schutz. Für
Jenkins fehlt der Baseline-Eintrag derzeit (offener Härtungspunkt aus der
Notiz, kein allgemeines Freigabekonzept). `--disable-network-policy` in
k3s verhindert, dass die packaged NetworkPolicy-Controller die CRDs
blockieren — die Policies kommen aus Cilium.

## CoreDNS-custom

In-Cluster-DNS-Overrides für `*.intra.0x84.ch` und `auth.0x84.ch` per
ConfigMap in `kube-system` (`k3s/coredns-custom/configmap.yaml`). Details
in [DNS & Netzwerk](dns-und-netzwerk.md). Offene Baustelle aus dem
Reboot-Vorfall: CoreDNS-Ownership an Flux übergeben (zweiphasig,
`replicas: 2`) ist **noch offen** — `--disable=coredns` ist in
`server.nix` nur auskommentiert; das Init-Container-Muster
(`postStart`-Lifecycle) ersetzt die packaged Addons nicht (s.
[Betrieb](observability-betrieb.md)).

## Weitere Plattform-Bausteine

- **agentgateway** (`k3s/agentgateway/`): LLM-/MCP-Gateway (Chart 1.7.0
  laut Notiz, Quellen 1.8.1), model-centric (`AgentgatewayModel` ab 1.6),
  OpenShell als GRPCRoute an eigenem Gateway, Langfuse via
  OTel-Collector; Provider-Keys per Infisical.
- **agent-sandbox**: Sandbox-Controller (`agents.x-k8s.io`).
- **kvm-device-plugin**: gibt der codeapi-Sandbox echten `/dev/kvm`-
  Zugriff auf nixda.
- **cache**: globale Valkey-Instanz (StatefulSet + Exporter).
- **trivy-operator**: Vulnerability-/Config-Audits als CRDs
  (Details: [Betrieb](observability-betrieb.md)).

## Quellen

- `/home/mal-2/Git/meta-project/k3s/PLAN.md`
- `/home/mal-2/Git/meta-project/k3s/juicefs/kustomization.yaml`, `/home/mal-2/Git/meta-project/k3s/juicefs/storageclass.yaml`, `/home/mal-2/Git/meta-project/k3s/juicefs/csi-driver/helmrelease.yaml`, `/home/mal-2/Git/meta-project/k3s/juicefs/csi-driver/values.yaml`
- `/home/mal-2/Git/meta-project/k3s/cilium/helmrelease.yaml`, `/home/mal-2/Git/meta-project/k3s/cilium/nodeconfig-racknerd.yaml`
- `/home/mal-2/Git/meta-project/k3s/istio/base.yaml`, `/home/mal-2/Git/meta-project/k3s/istio/cni.yaml`, `/home/mal-2/Git/meta-project/k3s/istio/istiod.yaml`, `/home/mal-2/Git/meta-project/k3s/istio/README.md`
- `/home/mal-2/Git/meta-project/k3s/keda/README.md`, `/home/mal-2/Git/meta-project/k3s/keda/helmrelease.yaml`, `/home/mal-2/Git/meta-project/k3s/keda/referencegrant.yaml`, `/home/mal-2/Git/meta-project/k3s/librechat/interceptorroute.yaml`, `/home/mal-2/Git/meta-project/k3s/codeapi/interceptorroute.yaml`, `/home/mal-2/Git/meta-project/k3s/windmill/keda-workers.yaml`
- `/home/mal-2/Git/meta-project/k3s/nextcloud/values.yaml`, `/home/mal-2/Git/meta-project/k3s/nextcloud/hooks-configmap.yaml`, `/home/mal-2/Git/meta-project/k3s/juicefs/postgres/backup-cronjob.yaml`
- `/home/mal-2/Git/meta-project/k3s/network-policies/`, `/home/mal-2/Git/meta-project/k3s/coredns-custom/configmap.yaml`
- `/home/mal-2/Git/meta-project/notes/summaries/istio-sidecar-cni.md`
- `/home/mal-2/Git/meta-project/notes/summaries/racknerd-app-node-isolation.md`
- `/home/mal-2/Git/meta-project/notes/summaries/agentgateway-integration.md`
- `/home/mal-2/Git/meta-project/notes/summaries/k3s-reboot-routing-bootreihenfolge.md`
