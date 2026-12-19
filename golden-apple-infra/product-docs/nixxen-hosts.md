# Nixxen — Hosts & NixOS

`Nixxen/` ist der NixOS-Flake für alle Hosts. Terraform deklariert das
GitHub-Repo als `visibility = "public"`; die tatsächliche Sichtbarkeit ist
live zu prüfen. Einstieg:
`Nixxen/flake.nix` (Inputs: `nixpkgs/nixos-26.11`,
`home-manager/release-26.11`, `nixos-hardware`, `sops-nix`; Systeme
`x86_64-linux` + `aarch64-linux`). Gemeinsame Basis aller Hosts ist
`hosts/common/default.nix`: Flakes aktiviert, Garbage Collection wöchentlich
(30 Tage), `allowUnfree`, SSH nur per Key (`PasswordAuthentication=false`,
Root `prohibit-password`), User `mal-2` (wheel) plus Root-Notfall-Key,
Zeitzone `Europe/Berlin`, US-Tastatur. `sops-nix` ist importiert, aber laut
Kommentar erst aktiv, sobald `sops.*` konfiguriert ist — der künftige
Secret-Kanal für k3s-Token, WireGuard-Keys und Passwort-Hashes.

## Host-Inventar

| Host | Pfad | Hardware / Rolle | Besonderheiten |
|---|---|---|---|
| **tsathoggua** | `hosts/tsathoggua/` | Lenovo ThinkPad (Ryzen 7 5700U, 16 GB, Dock) — Main Desktop, Hyprland + Home-Manager | amdgpu/Mesa; Cross-Build-Ausgangshost (x86_64) für ARM-Images |
| **nixda** | `hosts/nixda/` | HP EliteDesk (Intel 4-Core/32 GB), headless — Build-Server, k3s-Control-Plane, Spielwiese | s. u. |
| **rpi4-4g** | `hosts/rpi4-4g/` | Raspberry Pi 4 (4 GB) — k3s-Worker | NixOS auf USB-Stick, Boot via RPi-Firmware + u-boot |
| **rpi4-8g** | `hosts/rpi4-8g/` | Raspberry Pi 4 (8 GB) — **geplanter** k3s-Worker | Agent-Modul importiert und `services.k3s.enable=true`; SD-Image-Import, WG und `nodeIP` offen, Deployment/Live-Status nicht belegt |
| **xiaomi-begonia** | `hosts/xiaomi-begonia/` | Redmi Note 8 Pro (MT6785) — **Zielbild:** k3s-Worker via USB-Ethernet an nixda | Custom-Kernel + Android-Boot-Image; Installationsworkflow unfertig, kein fertig betriebener Node (s. u.) |
| **racknerd** | `hosts/racknerd/` | VPS bei RackNerd (x86_64) — externer k3s-Worker | s. u. |

WireGuard-Ist und Zielbild je Host unterscheiden:

| Host | Deklarativer Netzpfad |
|---|---|
| nixda | WG-Hub `10.142.7.1/24`, ULA `fd42:7::1/64`; ein weiterer aktiver Peer `10.142.7.2/32` ist **nicht einem Host zugeordnet** und live zu klären |
| racknerd | WG-Client aktiv; `nodeIP=fd42:7::4`, Control-Plane-Zugriff über den Hub — k3s-over-WireGuard ist hier real |
| rpi4-4g | kein WG-Client konfiguriert; eigene GUA-`nodeIP` und direkter LAN-Pfad zur GUA-`serverAddr` von nixda |
| rpi4-8g / xiaomi-begonia | WG-Block auskommentiert; Agent zwar aktiviert, Deployment/Live-Status offen |

Das allgemeine Ziel „alle Worker über WG“ ist aus dem Code daher nicht
abgeleitet. NetBird ist eine zusätzliche Geräte-/Service-Zugriffsebene,
kein Ersatz des racknerd-Node-Tunnels. Die Server-Adresse ist im
Agent-Modul als IPv6-Literal hinterlegt, weil mDNS/DNS beim Boot oft noch
nicht verfügbar ist.

### nixda (Main Server)

- systemd-boot/EFI. `networkd`-Bridge `br0` (eno1 + USB-Ethernet) mit
  **gepinnter MAC**: DHCP-Lease und SLAAC/EUI-64-IPv6 hängen an der MAC —
  ändert sich die Identität, brechen `nodeIP`, TLS-SANs und der Jool-Pool
  (Vorfall vom 2026-12-05, s. [Betrieb](observability-betrieb.md)).
- `restartIfChanged=false` für networkd/Jool/k3s, damit ein nixpkgs-Bump
  nicht mitten im Update Netz/Cluster neu startet. **Konsequenz:** Solche
  Änderungen werden durch `nixos-rebuild switch` nicht automatisch aktiv.
  Größere nixpkgs-/Netz-/k3s-Änderungen mit `nixos-rebuild boot` und
  geplantem Reboot ausrollen; alternativ die betroffene Unit ausdrücklich
  neu starten. `sshd` bleibt bewusst außerhalb der Sperre. Nach dem Start
  Adresse, k3s und Nodes prüfen.
- aarch64-BinFmt-Emulation + Remote-Builder (`trusted-users`
  konfiguriert); Host-Key dient als GitHub-Deploy-Key.
- WireGuard-Hub `10.142.7.1/24` (+ULA `fd42:7::1/64`); Peers teils
  auskommentiert.
- Auf nixda selbst ist `auth.intra.0x84.ch` per `extraHosts` auf die
  Gateway-VIP gepinnt (der Host selbst löst intra-Namen nicht über
  NetBird auf).

### rpi4-4g

NixOS auf USB-Stick (Boot via RPi-Firmware + u-boot); Ausgangslage war
Ubuntu Core 24 ohne GRUB. Das alte Ubuntu ist nur noch ein Datei-Backup,
**kein bootfähiger Fallback**: Seine Bootdateien liegen unter
`ubuntu-seed/disabled/`. Eigene GUA-`nodeIP`, direkter LAN-Pfad zum
API-Server. Typische Build-Falle: Cross-Build vom x86_64-Desktop
tsathoggua. Rolle im Cluster: Puffer („Buffer"), CPU-gebundene Last vor
speicherhungriger. `nixos-rebuild` aktualisiert außerdem **nicht** die
statische Firmware-/u-boot-Partition; Firmware und u-boot sind separat zu
pflegen.

### racknerd (externer VPS-Node)

- NixOS-Wiederherstellung: unbeaufsichtigter Boot, SSH nur per PubKey,
  Recovery-SSHD und Console-Passwort abgeschaltet; alter Ubuntu-Stand
  (`/old-root`) entfernt.
- Feste IPv4 auf `ens3`, GRUB/iPXE-Netboot-Profileintrag (netboot.xyz).
- Zwei WireGuard-Uplinks direkt im Host-Modul: `route64` (IPv6-Routing,
  RackNerd-Adresse `fd42:7::4` im Overlay) + `mikrotik`
  (Listen-Port 51821). Private Keys liegen als Dateien unter
  `/etc/wireguard` — bewusst nicht im Git/Nix-Store.
- Zonenlabel wird auf `wan` übersteuert (sonst `lan`); nur kleine Apps +
  CSI/CNI + Log/Trace/Meter (s. [Placement](k3s-storage-placement.md)).
  Cilium + Envoy + JuiceFS-CSI laufen auch dort. Der gewünschte
  `dedicated=racknerd-apps:NoSchedule`-Taint ist **nicht** im Nix-Host
  deklariert; er wurde manuell gesetzt und muss live geprüft bzw. für einen
  Wiederaufbau nachgezogen werden.

## Modul-Landkarte (`Nixxen/modules/`)

| Modul | Zweck | Aktiv? |
|---|---|---|
| `k3s/server.nix` | Control Plane: embedded etcd (`--cluster-init`), Cilium statt Flannel/kube-proxy/Traefik/ServiceLB, Single-Stack-IPv6, etcd-Snapshots alle 6 h nach Cloudflare R2 (Retention 10, Credentials per EnvironmentFile), OIDC-Flags für den API-Server | Aktiv (nur nixda) |
| `k3s/agent.nix` | Worker: Server-Adresse als IPv6-Literal, Token per `tokenFile` (TODO: sops-nix), Zonenlabel `lan` (racknerd: `wan`), Firewall-Lockerungen für Cilium (`rpfilter loose`, `cilium_host`/`cilium_net` trusted, Ports 10250/4240/4244) | Importiert und `enable=true` bei rpi4-4g/-8g, xiaomi, racknerd; Live-Status rpi4-8g/xiaomi offen |
| `networking/nat64-dns64.nix` | Jool-NAT64 (Pool `…63ff::/96`, maskiert auf die br0-IPv4) + Unbound-DNS64 — nötig, weil der Cluster IPv6-only ist | Aktiv (nur nixda) |
| `vpn/wireguard.nix` | Eigenes Overlay-Modul (`services.nixxen.wireguard`: server/client, Adressen, Peers); Private Key pro Host unter `/etc/wireguard/wg0.key` (später sops-nix) | Importiert von allen k3s-Hosts; `enable` nur nixda + racknerd (rpi4-4g live prüfen; rpi4-8g/xiaomi-Begonia-Block auskommentiert) |
| `hardware/rpi4.nix` | Pi-4-Basis: `generic-extlinux`-Bootloader, cgroup-Kernelparameter (Pflicht für k3s), Root auf `NIXOS_SD`-Label | Aktiv (beide RPis) |
| `hardware/xiaomi-begonia/` | Kernel + Android-`boot.img` für das Redmi Note 8 Pro | In Arbeit (s. u.) |
| `desktop/hyprland.nix` | Hyprland + XWayland, PipeWire, NetworkManager, Wayland-Helfer | Nur tsathoggua |
| `boot/lanzaboot.nix` | Secure Boot via Lanzaboote (securix-Vorlage) | **Von keinem Host importiert** |
| `tpm/ssh-tpm-agent.nix` | SSH-/Host-Keys im TPM versiegeln (securix-Vorlage); auf nixda existiert ein diskreter TPM 2.0 | **Von keinem Host importiert** |
| `vpn/netbird.nix` | Profilbasierte NetBird-Clients (securix-Vorlage) | **Von keinem Host importiert** — NetBird läuft real über k3s-Operator + `terraform/netbird` |
| `yubikey/security-keys.nix` | YubiKey-Personalization, `pcscd`, `yubikey-agent` | **Von keinem Host importiert** |

Drei Key-Typen strikt trennen (Notiz zur Versionierung): SSH-Hostkeys ≠
Client-Keys ≠ GitHub-Deploy-Keys. Der TPM-Weg (`ssh-tpm-agent`) ist die
Favoriten-Option für nixda; für die RPi4 ist „TPM kaufen vs. DIY" offen.

### Versionierung des Flakes

Branch-Ref-/Lock-Strategie (deklarativ öffentliches Flake-Repo): `nixpkgs` als
`nixos-26.11`-Branch-Referenz mit eingefrorenem Lock; der Bump auf
`26.11` erfolgte am 2026-12-04. Vor Aussagen zum Flake-Stand immer den
aktuellen Lock in `Nixxen/flake.lock` gegenprüfen — die Notiz vom
2026-08-29 beschreibt die Strategie, nicht den aktuellen Stand.

Der Build-Loop bleibt **Client → GitHub → nixda**: nixda besitzt nur einen
read-only Deploy-Key und testet den gefetchten Stand. Ein Lock-Commit wird
erst nach erfolgreichem Rebuild erstellt; der Client fetched/merged ihn
von nixda und pusht anschließend ins Origin. nixda selbst pusht nicht.

## Xiaomi-begonia-Workflow (Redmi Note 8 Pro als Node)

Das Telefon **soll** als regulärer k3s-Worker (historisch `worker-01`)
betrieben werden. Der Plattformwechsel postmarketOS/apk → NixOS ist in
Arbeit; ein erfolgreich installierter und gejointes NixOS-Phone ist aus dem
Repo nicht belegt. Die alte Notiz vom 2026-09-11 ist als
Diagnose-Nachschlagewerk wertvoll (k3s-Service-PATH für `iptables`,
containerd-Packaging-Bug, Diagnose per `crictl`), aber **nicht** als
Ist-Zustand des Phone-Nodes zu zitieren — ServiceLB/`svclb`-Pods gibt es
heute nicht mehr (Cilium-LB-IPAM).

**Kernel-Build:** pmOS-Mainline-Fork für MT6785 (Version `6.16.4-r0`,
Quelle gitlab.postmarketos.org, `linuxManualConfig` mit eingecheckter
`kconfig.aarch64` vom Gerät). Cross-Build auf nixda:
`nix build .#packages.x86_64-linux.xiaomi-begonia-kernel`
(`pkgsCross.aarch64-multiplatform`). **Offen:** `hash = lib.fakeHash` ist
noch TODO.

**Boot (kein UEFI/U-Boot):** `boot.nix` baut per `mkbootimg` (Header v2,
feste Adressen/Offsets aus pmOS-deviceinfo) eine Android-`boot.img`
(Kernel + Initrd + DTB `mt6785-xiaomi-begonia.dtb`). NixOS-Generationen
leben normal auf der `userdata`-Partition; geflasht wird nur bei
Kernel-/Initrd-Änderungen (`hardware.xiaomiBegonia.flashBoot`,
SHA-Vergleich in `/var/lib/xiaomi-begonia-boot.sha256`). Einmalige
Voraussetzung: leeres recovery-DTBO vom laufenden pmOS kopieren — **noch
nicht erledigt** (`recoveryDtbo` ist `null`).

**Installation — verbindliche Reihenfolge:**

1. Auf pmOS `CONFIG_KEXEC=y` und die Partitionen (`boot`, `userdata`, …)
   prüfen.
2. Leeres recovery-DTBO ins Repo kopieren und
   `hardware.xiaomiBegonia.recoveryDtbo` darauf setzen.
3. Kernel bauen, den erwarteten Hash aus dem ersten Fehlschlag übernehmen
   und `lib.fakeHash` ersetzen.
4. Root-Dateisystem auf `userdata` (ext4) anlegen — disko oder manuell —
   und `fileSystems."/"` setzen. Ohne diesen Schritt ist die aktuelle
   Hostkonfiguration nicht installationsfähig.
5. Erst jetzt `nixos-anywhere --flake .#xiaomi-begonia root@begonia`
   ausführen.
6. Ersten Boot erfolgreich prüfen; danach
   `hardware.xiaomiBegonia.flashBoot=true` aktivieren.

Die USB-Bridge auf nixda ist derzeit deaktiviert (Fehlerisolierung
2026-12-05). Der Host ist also **geplant/in Arbeit**, nicht fertig.

## Quellen

- `/home/mal-2/Git/meta-project/Nixxen/flake.nix`
- `/home/mal-2/Git/meta-project/Nixxen/hosts/common/default.nix`
- `/home/mal-2/Git/meta-project/Nixxen/hosts/nixda/default.nix`, `/home/mal-2/Git/meta-project/Nixxen/hosts/nixda/ethernet-gateway.nix`
- `/home/mal-2/Git/meta-project/Nixxen/hosts/rpi4-4g/default.nix`, `/home/mal-2/Git/meta-project/Nixxen/hosts/rpi4-8g/default.nix`, `/home/mal-2/Git/meta-project/Nixxen/hosts/racknerd/default.nix`, `/home/mal-2/Git/meta-project/Nixxen/hosts/xiaomi-begonia/default.nix`
- `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/server.nix`, `/home/mal-2/Git/meta-project/Nixxen/modules/k3s/agent.nix`
- `/home/mal-2/Git/meta-project/Nixxen/modules/networking/nat64-dns64.nix`, `/home/mal-2/Git/meta-project/Nixxen/modules/vpn/wireguard.nix`, `/home/mal-2/Git/meta-project/Nixxen/modules/hardware/rpi4.nix`
- `/home/mal-2/Git/meta-project/Nixxen/modules/hardware/xiaomi-begonia/kernel-pkg.nix`, `/home/mal-2/Git/meta-project/Nixxen/README.md`
- `/home/mal-2/Git/meta-project/notes/summaries/nixxen-nixpkgs-versioning-tpm-ssh-hostkeys.md`
- `/home/mal-2/Git/meta-project/notes/summaries/nixda-update-identitaetswechsel.md`
- `/home/mal-2/Git/meta-project/notes/summaries/nixos-rpi4-4g-usb-install.md`
- `/home/mal-2/Git/meta-project/notes/summaries/racknerd-nixos-k3s.md`
- `/home/mal-2/Git/meta-project/notes/summaries/phone-node-k3s-bringup.md`
