# Observability & Betrieb

> „Aktiv“ bedeutet hier deklarativ in Flux verdrahtet. Pod-Gesundheit,
> letzte erfolgreiche Backups, Alert-Zustellung und Live-Routen sind nicht
> aus dem Repo ableitbar und müssen am System geprüft werden.

## Monitoring-Stack (`k3s/monitoring/`)

- **kube-prometheus-stack 94.5.0** auf nixda, Grafana-Operator und
  Blackbox-Exporter sind aktiv.
- **Loki und Alloy sind nicht aktiv deployed:** Beide Ressourcen sind in
  `monitoring/kustomization.yaml` auskommentiert. Manifeste, Loki-Datasource
  und Log-Dashboards sind vorbereitet, bilden aber ohne Loki/Alloy keine
  aktive Log-Pipeline.
- Storage: Prometheus/Alertmanager auf `juicefs-sc`; Grafana bewusst auf
  `local-path` mit Litestream. Loki ist kein aktueller Storage-Konsument.
- Dashboards enthalten unter anderem Nextcloud-, Keycloak- und
  Windmill-Panels.

## Alerting

Alertmanager ist aktiv (1 Replica auf nixda, `juicefs-sc`). Default-Regeln
sind aktiviert; app-spezifische `PrometheusRule`s liegen unter anderem in
`cache/` und `nextcloud/`. `nextcloud/probe.yaml` plus Blackbox-Exporter
prüfen HTTPS-Erreichbarkeit und Zertifikatslaufzeit.

**Wichtige Lücke:** Im Repo ist kein `AlertmanagerConfig` und keine
Receiver-/Routing-Konfiguration für externe Benachrichtigungen deklariert.
„Ein Alert feuert“ bedeutet daher nicht automatisch „jemand wird
benachrichtigt“. Receiver, Secrets und ein getesteter Benachrichtigungsweg
sind als offener Betriebspunkt zu behandeln.

## Grafana-Persistenz: SQLite + Litestream

- Grafana speichert SQLite auf einem 2-Gi-`local-path`-PVC. JuiceFS als
  Dateisystem war wegen Metadatenlatenz/Liveness-Kills ungeeignet.
- Litestream 0.3.13 streamt die DB zum JuiceFS-S3-Gateway; ein
  Restore-Init-Container ist vorbereitet.
- Pflicht: `[database] wal=true` **und** DSN mit
  `_pragma=busy_timeout(10000)`; beides im Chart setzen.
- `deploymentStrategy: Recreate` bleibt Pflicht, damit nicht zwei Pods
  gleichzeitig auf derselben node-lokalen SQLite-Datei arbeiten.
- Grafana-Operator: CR und CRD müssen zusammen installierbar sein. Mit
  `crds.immutable: true` aktualisiert Helm die CRDs aus `crds/` bei
  Upgrades **nicht**; CRD-Versionen manuell nachziehen und zum Operator/CR
  passen.
- Ein vollständig getesteter Restore ist in den Quellen nicht belegt. Beim
  Restore benötigt Litestream den DB-Pfad als positionelles Argument; vor
  dem ersten Ernstfall Restore und anschließende Dashboard-/Datasource-
  Prüfung tatsächlich durchspielen.

### Bereits behobene/isolierte Fehlerkette vom 2026-12-06

1. `GF_PATHS_PLUGINS` nicht zusätzlich zu `grafana.ini.paths.plugins`
   setzen — das Chart leitet die Env selbst ab; ein Duplikat erzeugt einen
   SSA-Apply-Fehler.
2. Grafana-Operator-CR und CRD müssen zusammenpassen.
3. Der Plugin-`emptyDir`-Mount gehört in den Grafana-Container.

**Datierter Live-Punkt:** node-exporter auf rpi4-4g war am 2026-12-04 wegen
veralteter Node-IP im CrashLoopBackOff. Damalige Remediation: kubelet mit
stabiler Adresse neu starten, danach Flux reconcilen. Heutiger Status und
Adresse live prüfen, nicht als Dauerzustand übernehmen.

## Backups und Restore-Status

| System | Deklarierte Sicherung | Was vor Verlass darauf zu prüfen ist |
|---|---|---|
| k3s/etcd | S3-Snapshots alle 6 h, Retention 10, Timeout 5 min | Credentials aus optionaler Environment-Datei; entfernte Snapshots ausdrücklich mit denselben `--etcd-s3*`-Parametern auf R2 auflisten (Befehl unten). Dienststart ohne Credentials bedeutet **keinen** erfolgreichen Upload |
| JuiceFS-Postgres-Metadaten | CronJob täglich 03:17: `pg_dump`, S3-Upload und HEAD-Prüfung | letzten erfolgreichen Lauf und Objekt prüfen; Restore-Prozedur testen |
| Grafana | Litestream-Replikation der SQLite-DB | Restore tatsächlich ausführen und verifizieren; Konfiguration allein ist kein Recovery-Nachweis |
| Nextcloud | Nutzerdaten in R2; kleines JuiceFS-Data-Volume inkl. `config.php`-Backup | Code/`custom_apps` auf `local-path` und nicht deklarativ installierte Apps sind davon nicht vollständig abgedeckt |
| Jenkins | Backup-Sidecar alle 30 s nach JuiceFS | bekannter Umfang reicht nicht für vollständiges Recovery; Job-`config.xml` auf oberster Ebene fehlt laut Notiz |

Für den **R2-Nachweis** reicht ein lokales `k3s etcd-snapshot ls` nicht.
Auf nixda die root-only Environment-Datei laden und denselben Endpoint wie
in `Nixxen/modules/k3s/server.nix` verwenden (Platzhalter vor Ausführung
setzen, keine Credentials ins Git kopieren):

```bash
sudo -i
set -a
. /root/secrets/k3s-etcd-s3.env
set +a
ETCD_S3_ENDPOINT='<Wert aus Nixxen/modules/k3s/server.nix>'
k3s etcd-snapshot ls \
  --etcd-s3 \
  --etcd-s3-bucket=k3s-etcd-backup \
  --etcd-s3-endpoint="$ETCD_S3_ENDPOINT" \
  --etcd-s3-region=auto
```

Fehlt die optionale Environment-Datei, ist gerade das der offene
Backup-Defekt. Lokale und entfernte Snapshots getrennt prüfen.

Zusätzlich sind etcd-Scraping und Default-etcd-Alerts im
kube-prometheus-stack deaktiviert; ein Snapshot-Erfolgsalert ist nicht
deklariert. **Kein vollständiger Restore-Test ist für diese Systeme in den
Quellen belegt.** Deshalb hier bewusst keine erfundenen Restore-Kommandos:
Runbooks erst nach einem dokumentierten Test als verbindlich ergänzen.

## Trivy

Aqua Trivy-Operator (`k3s/trivy-operator/`) erzeugt Vulnerability- und
Config-Audits als CRDs (u. a. `VulnerabilityReport`, `ConfigAuditReport`).
Auswertung über `kubectl` und die Metriken des Monitoring-Stacks.

## Runbooks

### Reboot vs. Fresh Bootstrap und Routing

Ein Reboot ist **kein** manuell sequenzierter Boot: Kubelet und Controller
wiederholen ihre Starts. Verbindliches „CNI → DNS → Rest“ betrifft vor
allem den Fresh Bootstrap, nicht jeden normalen Neustart.

Der Vorfall vom 2026-12-04 hatte zwei Ebenen:

- Bei Cilium Native Routing fehlten Inter-Node-Routen; der dauerhafte Fix
  ist `autoDirectNodeRoutes: true`. Nach Änderungen Cilium- und Node-Routen
  auf allen Nodes prüfen.
- CoreDNS lief mit nur einer Replica und wurde nach dem nixda-Reboot auf
  rpi4-4g reschedult, ohne den API-Server zu erreichen. Der Livepatch auf
  zwei Replicas/Affinity war ein Zwischenschritt.

**Noch offen:** CoreDNS-Ownership zweiphasig an Flux übergeben. Aktuell ist
`--disable=coredns` in `server.nix` nur auskommentiert; aktiv verwaltet ist
nur die `coredns-custom`-ConfigMap. Für den Erstaufbau wurde Cilium einmalig
vor Flux installiert und anschließend adoptiert — diesen Schritt nicht mit
einem normalen Reboot verwechseln.

Packaged k3s-Addons nur über ihre `--disable`-Option entfernen. Gleichnamige
Manifeste, `.skip`-Dateien oder Init-/Lifecycle-Container ersetzen das
Addon-Management nicht.

### nixda-Updates ohne Identitätswechsel

Die `br0`-Bridge mit gepinnter MAC stabilisiert DHCP-Lease und
SLAAC/EUI-64-Adresse. Der Vorfall vom 2026-12-05 war ein Adresswechsel,
kein Crash: k3s-`nodeIP`, TLS-SANs und Jool-Pool hingen an der alten
Identität.

`restartIfChanged=false` für networkd/Jool/k3s verhindert ungeplante
Restarts, erfordert aber einen bewussten Ausrollweg:

1. Größere nixpkgs-, Netz- oder k3s-Änderungen mit `nixos-rebuild boot`
   aktivieren und einen geplanten Reboot durchführen.
2. Alternativ die konkret betroffene Unit nach `switch` ausdrücklich neu
   starten; nicht annehmen, dass die Sperre Änderungen aktiviert.
3. `sshd` nicht in die Restart-Sperre aufnehmen — SSH muss für Recovery und
   Konfigurationsänderungen erreichbar bleiben.
4. Nach dem Start br0-Adresse, k3s, TLS-/Node-Identität, Jool und alle Nodes
   prüfen.

### racknerd: Überlast und App-Isolation

Der Vorfall vom 2026-12-07 kombinierte Überlast (2 vCPU/2,25 GiB, 27 Pods)
mit echten Bugs und 1-s-Probes hinter NetBird-MTU 1280. LibreChat lief
**damals** mit 0 Replicas gegen den Helm-Wait; aktuell ist
`minReplicaCount: 1`, Maximum 2. Die aktiven KEDA-Mechanismen stehen unter
[Storage & Placement](k3s-storage-placement.md).

Für den manuellen `dedicated=racknerd-apps:NoSchedule`-Taint gilt:
erst Tolerations/Affinity deployen, dann den Taint setzen, danach gezielt
nicht mehr passende Deployment-Pods ersetzen. Kein pauschales `NoExecute`
und keine JuiceFS-Mount-Pods löschen. Der Taint ist nicht im Nix-Host
deklariert und muss bei Wiederaufbau live nachgezogen werden.

### Nextcloud: Install-Marathon und Cron

Die vier tatsächlichen, überlagerten Install-Ursachen waren:

1. **JuiceFS/rsync-Metadatenlatenz und `fsGroup`-Verhalten:** Der
   Image-Entrypoint kopierte ~28.731 Dateien mit ungefähr einer Datei/s;
   deshalb Code/`custom_apps` auf `local-path`.
2. **libpq-Client-Zertifikatspfad:** `su -p www-data` behielt
   `HOME=/root` (0700), wodurch libpq das Client-Zertifikat nicht lesen
   konnte.
3. **Dynamisch angelegter DB-User am Pooler:** Der Installationsprozess
   legte einen Benutzer an, den der Pooler nicht provisioniert hatte;
   anschließende Authentifizierung schlug fehl.
4. **Entrypoint-Skip nach Fehlinstall:** Eine bereits vorhandene
   `version.php` ließ den Entrypoint den Installationszustand falsch
   bewerten — nicht mit `config.php` verwechseln.

Eine kaputte App kann den gesamten Cron blockieren. Diagnose über
Cron-Pod/Logs, `occ background-job:list` und bei Bedarf `oc_jobs`. Das
bloße Löschen von `oc_jobs`-Zeilen reicht nicht, wenn die defekte App die
Jobs erneut registriert; Ursache/App beheben. Nicht alle Apps sind heute
deklarativ installiert — der Hook deckt nur `user_oidc` und
`oidc_groups_mapping` ab. Storage und Backup-Grenzen:
[Storage & Placement](k3s-storage-placement.md).

### Phone-Node-Diagnose (historisch)

Die pmOS-Episode des Redmi Note 8 Pro (`worker-01`) enthielt einen
fehlenden `iptables`-PATH im k3s-Service und einen
containerd-Packaging-Bug; `crictl` war das Diagnosewerkzeug. Paketversionen,
`svclb` und der damalige Join-Zustand sind historisch. Der aktuelle
NixOS-Workflow ist weiterhin unfertig (s. [Hosts](nixxen-hosts.md)).

## Quellen

- `/home/mal-2/Git/meta-project/k3s/monitoring/`, insbesondere `kustomization.yaml`, `helmrelease.yaml`, `values.yaml`, `grafana-operator.yaml`
- `/home/mal-2/Git/meta-project/k3s/trivy-operator/`
- `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/server.nix`, `/home/mal-2/Git/meta-project/Nixxen/hosts/nixda/default.nix`
- `/home/mal-2/Git/meta-project/k3s/cilium/helmrelease.yaml`, `/home/mal-2/Git/meta-project/k3s/coredns-custom/configmap.yaml`
- `/home/mal-2/Git/meta-project/k3s/juicefs/postgres/backup-cronjob.yaml`, `/home/mal-2/Git/meta-project/k3s/nextcloud/values.yaml`, `/home/mal-2/Git/meta-project/k3s/jenkins/values.yaml`
- `/home/mal-2/Git/meta-project/notes/summaries/monitoring-stack-k3s.md`, `/home/mal-2/Git/meta-project/notes/summaries/grafana-sqlite-litestream.md`
- `/home/mal-2/Git/meta-project/notes/summaries/k3s-reboot-routing-bootreihenfolge.md`, `/home/mal-2/Git/meta-project/notes/summaries/nixda-update-identitaetswechsel.md`
- `/home/mal-2/Git/meta-project/notes/summaries/nextcloud-k3s.md`, `/home/mal-2/Git/meta-project/notes/summaries/racknerd-app-node-isolation.md`
- `/home/mal-2/Git/meta-project/notes/summaries/jenkins-operator-k3s.md`, `/home/mal-2/Git/meta-project/notes/summaries/phone-node-k3s-bringup.md`
