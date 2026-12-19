# k3s-Workflow — Flux GitOps

Der Cluster wird per **Flux GitOps** betrieben: Das Git-Repo
`Golden-Apple-Research/k3s` ist die Quelle, alles im Repo ist deklariert,
manuelle `kubectl apply`-Eingriffe sind Ausnahme. Das frühere Helmfile
(`.helmfile.yaml.legacy` im Repo-Root) ist ein Altstand und nicht aktiv.

## Bootstrap & Sync

- `k3s/flux-system/gotk-sync.yaml`: `GitRepository flux-system`
  (`ssh://git@github.com/Golden-Apple-Research/k3s`, Branch `main`,
  `secretRef: flux-system`, Intervall 1 m) + `Kustomization flux-system`
  (`path: ./`, `prune: true`, 10 m). Deployt wird also die **Wurzel** des
  k3s-Repos.
- `k3s/flux-system/flux-instance.yaml`: `FluxInstance` (Flux Operator),
  Distribution `2.8.x` von `ghcr.io/fluxcd`, alle 6 Controller inkl.
  image-automation. Dazu `flux-operator.yaml`, `gotk-components.yaml`,
  `rbac.yaml`, `flux-operator-values.yaml`.
- **Wurzel-Kustomization** (`k3s/kustomization.yaml`): listet alle
  App-Verzeichnisse als `resources:` (flux-system, sources, cilium,
  gateway-api, gateway, agentgateway, istio, cert-manager, external-dns,
  infisical, keycloak, …, keda am Ende). Auskommentiert: `rocketchat`.
  `istio/demo/` bleibt bewusst draußen. Am Ende stehen
  Istio-Sidecar-`patches:` (inject.yaml je App) — Flux-Load-Restrictor:
  alle Pfade bleiben innerhalb der Wurzel.

⚠️ **Die `resources:`-Reihenfolge ist organisatorisch, keine technische
Abhängigkeits- oder Readiness-Reihenfolge.** Die Root-Kustomization wendet
den Baum an; HelmReleases und verschachtelte Flux-Kustomizations
reconciled danach asynchron. `agentgateway` steht beispielsweise vor
`agentgateway-crds`, deklariert die echte Abhängigkeit aber über
`HelmRelease.spec.dependsOn`. Für verbindliche Ordnung `dependsOn` auf
HelmReleases oder getrennten Flux-Kustomizations verwenden.

CRDs haben im Bestand bewusst unterschiedliche Mechanismen: Keycloak
vendored sie (`keycloak/operator/crds/`), agentgateway/Istio nutzen
separate CRD-Releases/Helm-Handling, cert-manager `crds.enabled: true`,
Gateway API eine eigene Flux-Kustomization
(`gateway-api/kustomization-crds.yaml`). Beim Chart-Upgrade CRD-Änderungen
mitprüfen und Install-/Upgrade-Flags nicht blind umstellen. Auch das
Namespace-Flattening durch Kustomize beachten: Objekte landen im Namespace
der App-Kustomization, nicht automatisch dort, wo die Manifeste stehen.

## Chart-Quellen (`k3s/sources/`, Namespace `flux-system`)

Gemischt, nicht nur HelmRepositories:

- **OCIRepository** (per Tag gepinnt): cilium `1.20.5`, cert-manager
  `v1.21.3`, cert-manager-webhook-infomaniak `1.3.1`, librechat `3.2.3`,
  netbird-operator `0.9.0`, agentgateway(-crds) `v1.8.1`,
  keycloak-operator `0.15.0`, openshell `0.1.9`.
- **HelmRepository**: coder, external-dns, grafana, headlamp, infisical
  (`infisical-helm-charts`), jenkins-operator, juicedata, keda, keycloak
  (codecentric), nextcloud, open-telemetry, prometheus-community,
  rocketchat, trivy, windmill.
- **GitRepository**: `helmcharts` (eigenes Repo
  `Golden-Apple-Research/helmcharts`, folgt derzeit `main`) und
  Gateway-API-CRDs (`k3s/gateway-api/gitrepository.yaml`, Tag `v1.6.3`,
  sparseCheckout `config/crd/standard`).

`sources/kustomization.yaml` sammelt alle Quellen. **Pinning ist nicht
vollständig:** Neben `helmcharts: main` verwenden aktive codeapi-Images
`main`, SearXNG `latest`; das deaktivierte MikroTik-ExternalDNS-Beispiel
nutzt ebenfalls `latest`. Diese beweglichen Referenzen sind Drift- und
Supply-Chain-Risiken, keine Empfehlung.

## Das Muster einer App

Pro App ein Verzeichnis mit (Belege: `keycloak/`, `nextcloud/`,
`librechat/`):

```text
<app>/
├── kustomization.yaml          # resources: namespace, helmrelease, ...
├── namespace.yaml              # eigener Namespace
├── helmrelease.yaml            # HelmRelease (chartRef OCI ODER chart+sourceRef)
├── values.yaml                 # oder valuesFrom: (ConfigMap)
├── httproute.yaml              # Gateway-API-Route auf cluster-gateway
└── infisical-staticsecret.yaml # Secret aus Infisical (s. Secrets-Muster)
```

Zwei HelmRelease-Schreibweisen laufen parallel im Bestand: neu
`chartRef: {kind: OCIRepository, name, namespace: flux-system}` und
klassisch `chart.spec: {chart, version, sourceRef: HelmRepository}`.
Lokale Charts per Pfad gibt es auch: `cert-manager-custom/` (nur für den
ClusterIssuer) und `searxng/`. Der **aktive** JuiceFS-CSI-Treiber gehört
nicht dazu: `juicefs/csi-driver/helmrelease.yaml` nutzt Chart 0.34.0 aus
dem `HelmRepository juicedata`; das separate vendored Root-Chart
`juicefs-csi-driver/` 0.8.1 ist nicht referenziert (s.
[Storage](k3s-storage-placement.md)).

### HTTPRoute-Muster

Die Route liegt im eigenen App-Namespace und zeigt auf das zentrale
Gateway: `parentRefs: [{name: cluster-gateway, namespace: kube-system,
sectionName: https}]`, `hostnames: [<host>.intra.0x84.ch]`,
`backendRefs` auf den **tatsächlichen Service-Namen und Service-Port des
Charts**. Vorher das gerenderte Service-Manifest prüfen: Keycloak nutzt
80, Nextcloud und SearXNG 8080. LibreChat zeigt auf
`keda-add-ons-http-interceptor-proxy` im Namespace `keda`, Port 8080;
solche Cross-Namespace-Backends benötigen zusätzlich einen
`ReferenceGrant` (`k3s/keda/referencegrant.yaml`). Es gibt **kein**
`Ingress`-Objekt und keine Traefik-Ressource für den Cluster-Einstieg;
Cilium setzt `ingressController.enabled: false` und
`gatewayAPI.enabled: true`.

## Voraussetzungen, Zugang und Fresh Bootstrap

Für den Bestandscluster wird eine funktionierende Kubeconfig auf nixda
benötigt; die ältere LibreChat-Notiz beschreibt zusätzlich den
SSH-Tunnel als unabhängigen Diagnosepfad. Alternativ ist der
NetBird-ClusterProxy in `k3s/netbird/clusterproxy.yaml` dokumentiert
(`netbird kubernetes …`). Vor Änderungen `kubectl get nodes` und
`flux get kustomizations -A` prüfen.

Die Root-Sync-Konfiguration ist **kein vollständiges Fresh-Bootstrap-Rezept**.
Beim Erstaufbau muss der CNI-/Flux-Zirkel gelöst werden: Cilium wurde
einmalig vor Flux installiert und danach adoptiert; CoreDNS wird
zweiphasig übernommen. Diese Schritte sind vom normalen Reboot zu
unterscheiden (s. [Betrieb](observability-betrieb.md)).

## Checkliste: neue App

1. **Verzeichnis** `k3s/<app>/` anlegen: `kustomization.yaml`,
   `namespace.yaml`, Werte-Datei.
2. **Quelle und Images pinnen:** existiert das Chart schon in
   `k3s/sources/`? Sonst dort eintragen — OCI mit festem Tag bevorzugen.
   Auch Workload-Images auf unveränderliche Tags/Digests prüfen; die
   bestehenden `main`/`latest`-Ausnahmen nicht kopieren.
3. **HelmRelease und Abhängigkeiten:** `chartRef` auf OCIRepository oder
   klassisch `chart` + `sourceRef`; echte Voraussetzungen über
   `dependsOn` ausdrücken. CRD-Strategie und Upgrade-Pfad festlegen.
4. **Ressourcen und Placement:** Requests/Limits setzen (RackNerd-RAM!).
   `nodeSelector`/Affinity allein reicht für racknerd nicht: Apps
   brauchen zusätzlich die Toleration
   `dedicated=racknerd-apps:NoSchedule`. Der Taint ist nicht in NixOS
   deklariert und live zu prüfen.
5. **Verdrahten:** Quelle/App-Kustomization und Wurzel-`kustomization.yaml`
   ergänzen. Die Listenposition dient der Lesbarkeit, ersetzt aber kein
   `dependsOn`.
6. **HTTPRoute:** auf `cluster-gateway` (`kube-system`, `https`) mit
   `<app>.intra.0x84.ch`; tatsächlichen Service-Namen/-Port verwenden.
   Bei Cross-Namespace-Backend einen `ReferenceGrant` ergänzen.
   ExternalDNS schreibt den Namen in die NetBird-Zone; öffentlich nur mit
   ausdrücklicher Ausnahme in `terraform-local/dns/`.
7. **Secrets:** ein oder mehrere `InfisicalStaticSecret`s — getrennt nach
   Zielnamespace, Zielsecret, Quelle und Secret-Typ. Nie Werte ins Git.
8. **Auth:** Keycloak-Client, Mapper und Rollen/Gruppen nach
   [Auth](auth-secrets-rbac.md); ggf. `oauth2-proxy`. Nicht pauschal
   Gruppen-Claims annehmen.
9. **NetworkPolicies:** Namespace in `network-policies/baseline.yaml`
   aufnehmen und benötigte Zugriffe in `cross-namespace.yaml`
   freigeben. Ohne Baseline ist der neue Namespace nicht Default-Deny;
   mit Baseline müssen Cross-Namespace-Zugriffe explizit erlaubt werden.
10. **Istio-Sidecar** (falls gewünscht) als `patches:`-Eintrag bzw.
    Helm-postRenderer nach [Storage & Placement](k3s-storage-placement.md).
11. **Probes** für racknerd/MTU und Cold Starts dimensionieren; den
    dokumentierten 1-s-Timeout-Fehler nicht übernehmen.
12. **Vor dem Commit rendern:** im k3s-Root `kubectl kustomize .` und für
    geänderte HelmReleases `helm template` mit den konkreten Values
    ausführen. `kubectl kustomize` validiert **keine** Helm-Values.
13. **Commit/Push und Reconcile prüfen:** Flux reconciled den Root nach
    Intervall; anschließend Kustomization, HelmRelease, Pods, HTTPRoute,
    Certificate/DNS und NetworkPolicies prüfen — nicht nur auf den Push
    verlassen.

## Secrets-Muster (Infisical)

Der Infisical-Operator (`k3s/infisical/`, `secrets-operator 0.11.20`)
synct EU-Cloud-Secrets nach k8s-Secrets. Pro App gibt es **eine oder
mehrere** `InfisicalStaticSecret`-Ressourcen
(`secrets.infisical.com/v1beta1`) — etwa getrennt nach Zielsecret oder
Secret-Typ; Monitoring und Nextcloud zeigen Mehrfachverwendungen:

```yaml
spec:
  infisicalAuthRef: {name: default, namespace: infisical-operator-system}
  sources:
    - projectId: <golden-apple-research>
      environmentSlug: dev
      secretPath: /k3s/<app>
  targets:
    - name: <app>-credentials
      namespace: <app>
      kind: Secret
      creationPolicy: Owner
      template:
        engineVersion: v1
        data:
          <key>: "{{ .<ENV>.Value }}"
```

`syncOptions.refreshInterval` ist pro Ressource zu prüfen: typischerweise
`1h`, NetBird beispielsweise `60s`. Beleg:
`keycloak/infisical-staticsecret.yaml` (DB-Passwort, Pfad
`/k3s/keycloak`); vorhanden in u. a. agentgateway, cache,
cert-manager-custom, external-dns, juicefs, librechat, monitoring,
netbird, nextcloud, searxng, studio, windmill. Der Auth-Bootstrap ist nur
als Vorlage im Repo (`infisical/secrets.example.yaml`) — keine echten
Credentials committen. Details: [Auth & Secrets](auth-secrets-rbac.md).

## App-Übersicht (Verzeichnisse unter `k3s/`)

- `agent-sandbox/` — Agent-Sandbox-Controller (CRDs `agents.x-k8s.io`)
- `agentgateway/` / `agentgateway-crds/` — LLM-/MCP-Gateway (Provider-Keys per Infisical; MCP-Routen/Policies; Admin-UI mit oauth2-proxy)
- `cache/` — globale Valkey-Instanz (StatefulSet + Exporter), genutzt von searxng/codeapi/nextcloud/librechat
- `cert-manager-custom/` + `cert-manager-webhook-infomaniak/` — cert-manager + nur-Issuer-Chart + Infomaniak-DNS-01-Solver
- `cilium/` — CNI + Gateway-API-Datenebene + Hubble (inkl. UI mit oauth2-proxy)
- `codeapi/` — LibreChat Code Interpreter (ClickHouse/code-interpreter, vendored Chart)
- `coder/` — Cloud-Dev-Environments (OIDC via Keycloak, Workspace-Apps unter `*.coder.intra.0x84.ch`)
- `coredns-custom/` — CoreDNS-Overrides für `*.intra.0x84.ch`/`auth.0x84.ch`
- `external-dns/` — DNS-Sync aus Gateway-HTTPRoutes (NetBird aktiv, MikroTik vorbereitet/aus)
- `gateway/` / `gateway-api/` — zentrales Cilium-Gateway + Gateway-API-CRDs
- `headlamp/` — Kubernetes-Dashboard-UI (genix, auf nixda gepinnt, hinter Keycloak/oauth2-Proxy)
- `infisical/` — Infisical Secrets Operator
- `istio/` — Istio 1.32.1 Sidecar-Steuerungsebene + istio-cni + Sidecar-Patches
- `jenkins/` — Jenkins + Kubernetes-Operator (agentbasierte Builds auf nixda)
- `juicefs/` / `juicefs-csi-driver/` — JuiceFS-Storage (aktiver Weg: `juicefs/`; vendored Root-Chart nicht referenziert)
- `keda/` — KEDA + HTTP-Add-on für Scale-to-Zero
- `keycloak/` — Keycloak-IdP (OIDC für alle Apps) inkl. Operator + Intra-Realm
- `kvm-device-plugin/` — gibt der codeapi-Sandbox echten `/dev/kvm`-Zugriff auf nixda
- `librechat/` — LibreChat (LLM-Chat) mit Code-Interpreter, Admin-Panel, KEDA-Interceptor
- `monitoring/` — Observability-Stack (kube-prometheus-stack 94.5.0, Grafana-Operator, Blackbox); Loki/Alloy vorbereitet, aber in der Kustomization auskommentiert
- `netbird/` — NetBird-Operator (Overlay, Cluster-Proxy), DNS via ExternalDNS
- `network-policies/` — Cilium-NetworkPolicies, Default-Deny-Ingress für App-Namespaces
- `nextcloud/` — Nextcloud (OIDC/Keycloak, Postgres+Valkey aus `cache`), auf nixda gepinnt
- `omnigent/` — Omnigent-Agent-Plattform (Sandbox-Credentials, ghcr-Pull-Secret, JuiceFS-PVC), Zielnode racknerd
- `rocketchat/` — Rocket.Chat — in der Wurzel-Kustomization **auskommentiert**, nicht aktiv deployed
- `searxng/` — SearXNG-Metasearch (privat, lokales Chart), Zielnode racknerd
- `sources/` — alle Flux-Quellen (Helm-/OCI-/Git-Repositories)
- `studio/` — micro-lc-Shell `studio.intra.0x84.ch` (oauth2-proxy davor)
- `trivy-operator/` — Aqua Trivy-Operator: Vulnerability-/Config-Audits als CRDs
- `windmill/` — Windmill OSS (Low-Code-Automation/Flows) mit zwei aktiven PostgreSQL-KEDA-Workern auf Scale-to-Zero

Nicht-App-Dateien im Root: `PLAN.md` (Node-Platzierung), `PLAN-cilium-ipv6.md`
(historischer Traefik→Cilium-Umbauplan), `AUTH_CONCEPT_IDEAS.md`,
`BACKSTAGE.md`, `.helmfile.yaml.legacy` (Altstand vor Flux). Secrets-nahe
Dateien (`.env`, private Keys) werden in dieser Doku nicht ausgewertet.

## Quellen

- `/home/mal-2/Git/meta-project/k3s/flux-system/gotk-sync.yaml`, `/home/mal-2/Git/meta-project/k3s/flux-system/flux-instance.yaml`
- `/home/mal-2/Git/meta-project/k3s/kustomization.yaml`, `/home/mal-2/Git/meta-project/k3s/sources/kustomization.yaml`
- `/home/mal-2/Git/meta-project/k3s/keycloak/httproute.yaml`, `/home/mal-2/Git/meta-project/k3s/keycloak/infisical-staticsecret.yaml`
- `/home/mal-2/Git/meta-project/k3s/infisical/helmrelease.yaml`, `/home/mal-2/Git/meta-project/k3s/infisical/secrets.example.yaml`
- `/home/mal-2/Git/meta-project/notes/summaries/keycloak-operator-flux-bringup.md`
- `/home/mal-2/Git/meta-project/notes/summaries/racknerd-app-node-isolation.md`
