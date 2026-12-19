# Auth, Secrets & RBAC

> Diese Seite beschreibt den **deklarativen Stand**. Benutzer,
> Gruppenmitgliedschaften und app-interne Zuweisungen sind nicht vollständig
> aus Git ableitbar; die Inventare vom 2026-11-29 sind Momentaufnahmen und
> live erneut zu prüfen.

## Zwei SSO-Welten (nicht verwechseln)

1. **Öffentliche Welt** (`golden-apple-research.org`, RackNerd):
   Keycloak mit Realm `staging` hinter Caddy/grey-cloud → **Cloudflare
   Access** als OIDC-Client → Access-Apps. Upstream-Föderation:
   GitHub/Google/HuggingFace. `terraform/keycloak/` ist der deklarative
   Spiegel dieser Live-Instanz, aber **nicht im Root verdrahtet**; vor einer
   Übernahme ist ein Import nötig.
2. **Interne k3s-Welt** (`0x84.ch`): kube-apiserver-OIDC direkt gegen den
   Cluster-Keycloak (`https://auth.intra.0x84.ch/realms/0x84-ch`, Client
   `headlamp`, Claims `email`/`groups`). Das ist ein anderer Realm und eine
   andere Konfiguration als Welt 1. `intra.0x84.ch` wird über NetBird-DNS
   bzw. CoreDNS-custom aufgelöst; auf nixda ist `auth.intra.0x84.ch` per
   `extraHosts` auf die Gateway-VIP gepinnt.

**Infisical ist die primäre Secret-Quelle**, nicht die einzige: Für den
Infisical-Bootstrap und bestimmte Root-Inputs gibt es dokumentierte
tfvars-/Environment-Ausnahmen. Nixxen ist noch nicht an Infisical
angeschlossen; dort ist `sops-nix` der vorgesehene Kanal.

## Keycloak im Cluster

- Server: codecentric `keycloakx` **7.4.0**, Keycloak **26.8.2**.
- Realm-/Client-Verwaltung: hostzero-keycloak-operator **0.15.0**.
- Deklarativ reconciled wird Realm **`0x84-ch`** über
  `keycloak/operator/intra-realm/`; `master` ist der implizite
  Standard-Realm. `operator/golden-apple-realm/` enthält keine Ressourcen —
  ein leerer Realm `Golden Apple Research` ist daher kein deklarierter
  Ist-Bestand, sondern höchstens eine live/notizbasierte Beobachtung.
- Flux- und CRD-Bring-up: siehe [k3s-Workflow](k3s-workflow.md). Nicht alle
  Abhängigkeiten stehen in der Root-`resources:`-Reihenfolge; echte
  `dependsOn` und CRD-Mechanismen sind je Komponente zu prüfen.

### Dual-Host-Betrieb: eine App, ein Issuer-Host

Keycloak ist unter **`auth.intra.0x84.ch`** (intern) und
**`auth.0x84.ch`** (öffentlich) erreichbar. `KC_HOSTNAME_STRICT=false`
lässt Front-End-URL und OIDC-Issuer dem Request-Host folgen. Die alte
Adresse `keycloak.intra.0x84.ch` leitet 301 auf `auth.intra.0x84.ch` um.

**Verbindliche Regel:** Jede App bleibt auf genau einem Issuer-Host.
Nextcloud verwendet für beide Zugangswege den **öffentlichen** Host; die
übrigen internen Apps verwenden den **Intra-Host**. Browser-Login,
Discovery, Token-Endpunkte und konfigurierter Issuer nicht mischen. Der
alte Redirect `keycloak.intra → auth.intra` steht in
`k3s/keycloak/httproute.yaml`, nicht in `gateway/redirect.yaml`.

Der kube-apiserver muss Issuer-Discovery und JWKS über den
Cilium-Gateway-Pfad erreichen können. Ein Gateway-/DNS-Ausfall ist deshalb
auch ein Login-/Token-Validierungsproblem, nicht nur ein UI-Problem.

## Infisical-Operator (Secrets-Muster)

- Operator `secrets-operator 0.11.20`; Auth-Bootstrap nur als Vorlage
  `infisical/secrets.example.yaml`, keine echten Credentials ins Git.
- Pro App gibt es **eine oder mehrere** `InfisicalStaticSecret`s —
  getrennt nach Zielnamespace, Zielsecret, Quelle und Secret-Typ. Monitoring
  und Nextcloud zeigen Mehrfachverwendungen; Omnigent nutzt zusätzlich
  andere Secret-Typen wie Docker-Pull-Secrets.
- Typische Ressource: `infisicalAuthRef` auf den Operator,
  `projectId`/`environmentSlug`/`secretPath`, Ziel mit `name`, `namespace`,
  `creationPolicy: Owner` und `template.data`-Mapping. Vollständiges Muster:
  [k3s-Workflow](k3s-workflow.md).
- `syncOptions.refreshInterval` ist je Ressource zu prüfen: typischerweise
  `1h`, NetBird beispielsweise `60s`.
- Terraform liest fast alle Provider-Secrets über
  `data.infisical_secrets "all"`; Ausnahmen und die veraltete
  tfvars-Beispieldatei sind unter [Terraform](terraform-landkarte.md)
  dokumentiert.

## RBAC: deklaratives Inventar statt alter Momentaufnahme

Vier Verwaltungsebenen bleiben bestehen:

- **A — Keycloak-Operator:** Realm, Clients, Gruppen, Rollen und Mapper.
- **B — Terraform:** Cloudflare Access und NetBird-Grundobjekte.
- **C — App-Datenbank:** app-eigene Rollen und Mitgliedschaften.
- **D — manuell/live:** NetBird-Ressourcen, Router und Zuweisungen, die nicht
  deklarativ erfasst sind.

Die alte Aussage „nur OpenShell und agentgateway-MCP sind Keycloak-geführt“
ist überholt. Die aktive Kustomization enthält unter anderem:

| App/Bereich | Deklarative Keycloak-Objekte | Wo wirken sie? |
|---|---|---|
| Headlamp | Gruppen `headlamp-admins`, `headlamp-viewers`; Audience-/Groups-Mapper | Kubernetes-RBAC in `k3s/headlamp/rbac.yaml` |
| Grafana | Gruppe `grafana-admins` + Groups-Mapper | Grafana-/App-Rollen; konkrete Live-Zuweisung prüfen |
| Jenkins | Gruppe `jenkins-admins` + Groups-Mapper | Jenkins-/OIDC-Rollen |
| Nextcloud | Gruppen `nextcloud-admins`, `nextcloud-users` + Mapper | `oidc_groups_mapping` in Nextcloud |
| LibreChat | Gruppe `librechat`, Realm-Rolle `librechat-admin` | Gruppen- und rollenbasierte App-Logik |
| agentgateway/MCP | Kategoriegruppen wie `mcp-users`, `mcp-admin`, `mcp-docs`, `mcp-monitoring`, `mcp-scraping`, `mcp-search`, `mcp-memory`, `mcp-tools` | MCP-/Gateway-Policies |
| OpenShell | **Realm-Rollen** `openshell-admin`, `openshell-user` | OpenShell-Autorisierung; `openshell-user` ist keine Gruppe |
| Windmill | Client + Groups-Mapper | SSO funktioniert im OSS-Umfang, aber **kein** SSO-Group-Sync; App-Zuweisungen separat |

Mitgliedschaften, app-interne Admin-Zuweisungen und tatsächliche Live-Rollen
sind weiterhin separat zu prüfen. Nicht jede App verwendet Gruppen-Claims;
Rollen, Gruppen und App-Datenbank nicht gleichsetzen.

## OIDC-Umsetzer-Runbook: Headlamp und MCP

### Headlamp / kube-apiserver

1. API-Server-Flags, Issuer, Audience und Discovery/JWKS-Erreichbarkeit
   prüfen.
2. **`useAccessToken: true` ist Pflicht.** Das standardmäßig weitergeleitete
   ID-Token enthält die benötigten Claims nicht.
3. Audience und Groups als eigene `KeycloakProtocolMapper`-Ressourcen ins
   **Access-Token** legen; beim Groups-Mapper `full.path: false`, damit nur
   der Gruppenname statt eines Hierarchiepfads im Claim landet.
4. Kubernetes-RBAC getrennt vom Login prüfen, z. B. mit
   `kubectl auth can-i … --as=<user> --as-group=headlamp-admins`.
5. Nach Mapper-/Client-Änderungen **neu einloggen**; alte Tokens ändern sich
   nicht nachträglich. Bei `Forbidden` Token-Claims und RBAC getrennt
   diagnostizieren.
6. `unsafeUseServiceAccountToken` bleibt verworfen; nicht als Workaround
   reaktivieren.

### agentgateway-MCP

- Kein Dynamic Client Registration: vorregistrierter **Public Client mit
  PKCE** und `mcp.clientId` verwenden.
- Loopback-Redirects müssen variable lokale Ports zulassen
  (`http://localhost/*`-Konvention).
- `defaultDefaultClientScopes` wird von Keycloak 26 in der
  Realm-Representation nicht wie erwartet angewendet; benötigte Mapper als
  eigene Ressourcen deklarieren und die tatsächlichen Access-Token prüfen.

## App-Betriebsnotizen

### Studio (micro-lc)

micro-lc enthält kein eigenes Auth; die aktuelle Kette ist
**HTTPRoute → oauth2-proxy → micro-lc**. OIDC-Discovery funktioniert wieder
normal über CoreDNS/Cilium-Gateway; das alte `--skip-oidc-discovery` und die
zwei Traefik-/Forward-Auth-Ingresses sind ersetzt. Der `nodeSelector` auf
nixda bleibt ein aktueller Placement-Workaround. Iframe vs. `target:_blank`
weiterhin anhand `X-Frame-Options` entscheiden.

### Windmill

- Aktuell läuft das **OSS-Image**, `enterprise.enabled: false`. Das alte
  `windmill-ee`-ohne-Lizenz-Modell ist verworfen; EE-Worker konnten ohne
  Lizenz dauerhaft keine Jobs holen.
- Keycloak-SSO bleibt im OSS-Umfang bestehen. Nicht vorhanden sind unter
  anderem EE-Metriken, Indexer und **SSO-Group-Sync**.
- Kein chart-eigenes Postgres/MinIO. Die System-DB nutzt eine **direkte
  Supabase-Verbindung**, nicht mehr den alten Session-Pooler. Das aktuelle
  `DATABASE_CONNECTIONS`-Budget beträgt 24 für die Windmill-Prozesse; die
  Reserve gegen das 60-Verbindungen-Projektbudget ist in `values.yaml`
  dokumentiert und muss bei Änderungen neu gerechnet werden.
- Instance-Settings werden per Operator synchronisiert. Superadmin- und
  Workspace-Bootstrap bleiben im OSS-Umfang manuell.
- **Erstlogin-Sicherheit:** Das bekannte Initialkonto
  `admin@windmill.dev`/`changeme` sofort durch eigene E-Mail und ein
  eigenes Passwort ersetzen; „Skip“ lässt das Initialpasswort aktiv.
  Anschließend den ersten Workspace/Superadmin nach `k3s/windmill/README.md`
  einrichten.
- Zwei PostgreSQL-basierte KEDA-Workergruppen skalieren aktiv auf null;
  Details: [Storage & Placement](k3s-storage-placement.md).

### Jenkins

- `latestPlugins: true` ist weiterhin nicht vollständig reproduzierbar;
  Plugin-Pinning ist offen.
- IPv6: Controller **und Build-Agents** benötigen
  `JAVA_TOOL_OPTIONS=-Djava.net.preferIPv6Addresses=true`, sonst können
  Java-/Plugin-Downloads trotz DNS64/NAT64 scheitern.
- Der Operator benötigt für bestimmte `/scriptText`-POSTs einen CSRF-Crumb,
  kann diesen Flow aber nicht fahren. Globaler CSRF-Schutz ist deshalb
  aktuell deaktiviert — ein ausdrücklicher Security-Trade-off, kein
  empfohlener Dauerzustand.
- `JENKINS_HOME` liegt im `emptyDir` des Controller-Pods. Der Backup-Sidecar
  synct alle 30 s nach JuiceFS, sichert aber nicht alles: Insbesondere die
  Job-`config.xml` auf oberster Ebene fehlt laut Betriebsnotiz; nur
  verschachtelte Job-Historie ist enthalten. Restore ist nicht als
  vollständig getestet dokumentiert.
- Offen: Operator-Secret nach Infisical, Baseline-NetworkPolicy plus
  explizite Allows, Plugin-Pinning und IPv6-Agent-Images.

### Nextcloud

OIDC-/Gruppenmapping, Storage-Matrix und Install-/Cron-Fallen sind unter
[Storage & Placement](k3s-storage-placement.md) und
[Betrieb](observability-betrieb.md) beschrieben. Nextcloud verwendet den
öffentlichen Keycloak-Issuer-Host und bleibt auf nixda gepinnt.

## NetBird und WireGuard: zwei koexistierende Ebenen

- **NixOS-WireGuard:** nixda-Hub + racknerd-Client sind deklarativ aktiv;
  racknerds k3s-Node-IP und Control-Plane-Zugriff laufen darüber. Der
  zweite nixda-Peer ist im Code nicht einem Host zugeordnet. rpi4-4g nutzt
  dagegen den direkten LAN/GUA-Pfad. Details: [Hosts](nixxen-hosts.md).
- **NetBird:** Gerätezugang, `intra.0x84.ch`-DNS und Cluster-Proxy. Der
  Operator `netbird-operator 0.9.0` läuft im Cluster; ExternalDNS schreibt
  HTTPRoute-Hostnamen in die Zone. NetBird ersetzt den racknerd-WG-Tunnel
  **nicht**.
- Terraform deklariert die Gruppen **`kubernetes-clients`** und
  **`kubernetes-services`** (Namen mit Bindestrich). `policies.tf` ist leer;
  das heißt nicht Deny-by-default. Die damals dokumentierte
  Default-All-to-All-Policy ist live zu prüfen und ausdrücklich zu
  deaktivieren/zu ersetzen.
- Die Gateway-Netzwerkressource wird einmalig **manuell** angelegt
  (`k3s/netbird/gateway-networkresource.md`) und ist ein notwendiger
  Bring-up-Schritt, kein vollständig deklaratives Operator-Objekt.
- `Nixxen/modules/vpn/netbird.nix` ist eine unverdrahtete Vorlage und wird
  von keinem Host importiert.

## Quellen

- `/home/mal-2/Git/meta-project/k3s/keycloak/`, insbesondere `helmrelease.yaml`, `values.yaml`, `httproute.yaml`, `operator/intra-realm/`
- `/home/mal-2/Git/meta-project/k3s/headlamp/values.yaml`, `/home/mal-2/Git/meta-project/k3s/headlamp/rbac.yaml`
- `/home/mal-2/Git/meta-project/k3s/studio/oauth2-proxy.yaml`, `/home/mal-2/Git/meta-project/k3s/studio/oauth2-proxy-alpha-config.yaml`
- `/home/mal-2/Git/meta-project/k3s/windmill/values.yaml`, `/home/mal-2/Git/meta-project/k3s/windmill/README.md`, `/home/mal-2/Git/meta-project/k3s/windmill/keda-workers.yaml`
- `/home/mal-2/Git/meta-project/k3s/jenkins/values.yaml`
- `/home/mal-2/Git/meta-project/k3s/infisical/`, `/home/mal-2/Git/meta-project/k3s/netbird/`
- `/home/mal-2/Git/meta-project/terraform/keycloak/`, `/home/mal-2/Git/meta-project/terraform/netbird/`, `/home/mal-2/Git/meta-project/terraform/secrets.tf`
- `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/server.nix`, `/home/mal-2/Git/meta-project/Nixxen/hosts/`
- `/home/mal-2/Git/meta-project/notes/summaries/k3s-oidc-headlamp.md`, `/home/mal-2/Git/meta-project/notes/summaries/agentgateway-integration.md`
- `/home/mal-2/Git/meta-project/notes/summaries/studio-micro-lc.md`, `/home/mal-2/Git/meta-project/notes/summaries/windmill-selfhost.md`, `/home/mal-2/Git/meta-project/notes/summaries/jenkins-operator-k3s.md`
- `/home/mal-2/Git/meta-project/notes/summaries/rolleninventar-keycloak-sso.md`, `/home/mal-2/Git/meta-project/notes/summaries/rollen-verwaltungsmatrix.md`
