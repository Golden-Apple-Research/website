# Command Line

## Usage

```console
coder [global-flags] <subcommand>
```

## Description

```console
Coder — A tool for provisioning self-hosted development environments with Terraform.
  - Start a Coder server:

     $ coder server

  - Get started by creating a template from an example:

     $ coder templates init
```

## Subcommands

| Name                                                                            | Purpose                                                                                                                      |
| ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| [`completion`](/broken/pages/8a4a6a338a97b4f25fbe1d44ce045ed7fb730818)          | Install or update shell completion scripts for the detected or chosen shell.                                                 |
| [`dotfiles`](/broken/pages/1ceef3037b58c22580f205b8dacf2c8cb6833031)            | Personalize your workspace by applying a canonical dotfiles repository                                                       |
| [`external-auth`](/broken/pages/f2cac378ab8c3c183ffaa08d9292f5a435d60a69)       | Manage external authentication                                                                                               |
| [`login`](/broken/pages/5f253eb09ef0470d640903e01cefa9e811053a11)               | Authenticate with Coder deployment                                                                                           |
| [`logout`](/broken/pages/17a62f7f1b342c77bed503f3dfb0efb8af4d63a3)              | Unauthenticate your local session                                                                                            |
| [`netcheck`](/broken/pages/9db1abff961a19fa3454193d56843c5124dfce90)            | Print network debug information for DERP and STUN                                                                            |
| [`notifications`](/broken/pages/fce0d1c829f1bd6108f67762a5e7a1813145f0ed)       | Manage Coder notifications                                                                                                   |
| [`oauth2-provider`](/broken/pages/a06ef7c37631792f3bf3b97e735f10979664ee5e)     | Manage Coder OAuth2 provider settings                                                                                        |
| [`organizations`](/broken/pages/177b717258bc94aa973f1f8ac4751a5320b31ac5)       | Organization related commands                                                                                                |
| [`port-forward`](/broken/pages/c9aa18b094742177de305da15b16136eef264ff6)        | Forward ports from a workspace to the local machine. For reverse port forwarding, use "coder ssh -R".                        |
| [`publickey`](/broken/pages/98dcb0b58e7ad231d192f107d6cec928b604f9b3)           | Output your Coder public key used for Git operations                                                                         |
| [`reset-password`](/broken/pages/cbe472abf0529e6b8cafc3e0c156ddcea0d3d3af)      | Directly connect to the database to reset a user's password                                                                  |
| [`secret`](/broken/pages/3d79c53d56467b7fd7282e7064364b456672fc54)              | Manage secrets                                                                                                               |
| [`sharing`](/broken/pages/864f086022155f6355c8d5e47731e4222b995035)             | Commands for managing shared workspaces                                                                                      |
| [`state`](/broken/pages/5fd6406a565628b5cf6cf055327c83598da40ee7)               | Manually manage Terraform state to fix broken workspaces                                                                     |
| [`templates`](/broken/pages/8e54795ed05150010824b9193ab347e4691898f1)           | Manage templates                                                                                                             |
| [`tokens`](/broken/pages/5a8f4ffcb9e593dd0119e7f893b888c38ba247b8)              | Manage personal access tokens                                                                                                |
| [`users`](users/)                                                               | Manage users                                                                                                                 |
| [`version`](coder-version.md)                                                   | Show coder version                                                                                                           |
| [`autoupdate`](/broken/pages/b31806bb6f96960f5e5f86c8318edba2895393a2)          | Toggle auto-update policy for a workspace                                                                                    |
| [`config-ssh`](/broken/pages/7ece6d64b9055f26e0842c73ece1f6c27d736778)          | Add an SSH Host entry for your workspaces "ssh workspace.coder"                                                              |
| [`create`](/broken/pages/25728b6261d76d7f1d348c82673a43a470f2ce67)              | Create a workspace                                                                                                           |
| [`delete`](/broken/pages/a7254be605ad578bd8f6d0cecbf512e88a0021b9)              | Delete a workspace                                                                                                           |
| [`favorite`](/broken/pages/d5e3dc6cd22551b83e5f5f940b31f6ee765ac493)            | Add a workspace to your favorites                                                                                            |
| [`list`](/broken/pages/5bbf105f19f37c53b2146752e071602b95f6fdd7)                | List workspaces                                                                                                              |
| [`logs`](/broken/pages/1e28f048efda18028d1961a2e84788507120ef0a)                | View logs for a workspace                                                                                                    |
| [`open`](/broken/pages/5c4924166722d11ae65f286a244b816cd1df3436)                | Open a workspace                                                                                                             |
| [`ping`](/broken/pages/fd7573d21c9ea04a2234df96f3a56165a6d19e48)                | Ping a workspace                                                                                                             |
| [`rename`](/broken/pages/0dce9209ea8de03fccd1f30ae1f8f65eaccde023)              | Rename a workspace                                                                                                           |
| [`restart`](/broken/pages/88d676abf7624a849d64d018aafe01ca823a41f1)             | Restart a workspace                                                                                                          |
| [`schedule`](/broken/pages/e63c13d7d32cc608b204b531da462b3e880f90b0)            | Schedule automated start and stop times for workspaces                                                                       |
| [`show`](/broken/pages/7cf30f132e7617d49d26a5566558589e76918a16)                | Display details of a workspace's resources and agents                                                                        |
| [`speedtest`](/broken/pages/50c7cae3de7218e6e63de0156977bd59cbb9520c)           | Run upload and download tests from your machine to a workspace                                                               |
| [`ssh`](/broken/pages/909041670cad8eb238300d97aef782e5b869f9e3)                 | Start a shell into a workspace or run a command                                                                              |
| [`start`](/broken/pages/449d64be841ae8d9bd98370535a4c1f503bfd05e)               | Start a workspace                                                                                                            |
| [`stat`](/broken/pages/720682ea4635ca7ab09f2980a2ec1febc1f866bc)                | Show resource usage for the current workspace.                                                                               |
| [`stop`](/broken/pages/695106a931a70b7344318312e5a72f8c55af0090)                | Stop a workspace                                                                                                             |
| [`unfavorite`](/broken/pages/7b5edd96ce38d71df421741cff534975577c635f)          | Remove a workspace from your favorites                                                                                       |
| [`update`](/broken/pages/5bd8589b3638d746b1168bbd67726167f843a818)              | Will update and start a given workspace if it is out of date. If the workspace is already running, it will be stopped first. |
| [`whoami`](/broken/pages/275f19e65ac40c7d52196d337d7e95a7b63f7ca5)              | Fetch authenticated user info for Coder deployment                                                                           |
| [`support`](/broken/pages/897eb7e90e388e374cb17491a19246690d4cea8f)             | Commands for troubleshooting issues with a Coder deployment.                                                                 |
| [`server`](coder-server.md)                                                     | Start a Coder server                                                                                                         |
| [`provisioner`](/broken/pages/4da9690099db03e07f9466f24bf2b9597371fcc9)         | View and manage provisioner daemons and jobs                                                                                 |
| [`ai-gateway`](/broken/pages/78aa0f24144ddff1adec9e7d17bf0676c6a9e45f)          | Manage AI Gateway                                                                                                            |
| [`agent-firewall`](/broken/pages/e432ef104eb95c75168e4f12cd1447f4b709c727)      | Network isolation tool for monitoring and restricting HTTP/HTTPS requests                                                    |
| [`workspace-proxy`](/broken/pages/9a51abe37564ccd009d4e3992acaff7a7c17af20)     | Workspace proxies provide low-latency experiences for geo-distributed teams.                                                 |
| [`features`](/broken/pages/676075c785efe1695ccc1f3a78b0536139037630)            | List license features and entitlements                                                                                       |
| [`licenses`](/broken/pages/cb21d204ca4fd7067f1a0fe7935b4244675d0ac0)            | Add, delete, and list licenses                                                                                               |
| [`groups`](/broken/pages/7e3060ceddd772ab619f8675a73e1bfba6245607)              | Manage groups                                                                                                                |
| [`prebuilds`](/broken/pages/654455970c842a3286561a9b839db9044e1c8088)           | Manage Coder prebuilds                                                                                                       |
| [`external-workspaces`](/broken/pages/85d31251dbd23a92fd934e8f86e34c6c9ab3b311) | Create or manage external workspaces                                                                                         |

## Options

### --url

| Property    | Value        |
| ----------- | ------------ |
| Type        | `url`        |
| Environment | `$CODER_URL` |

URL to a deployment.

### --debug-options

| Property | Value  |
| -------- | ------ |
| Type     | `bool` |

Print all options, how they're set, then exit.

### --token

| Property    | Value                  |
| ----------- | ---------------------- |
| Type        | `string`               |
| Environment | `$CODER_SESSION_TOKEN` |

Specify an authentication token. For security reasons setting CODER\_SESSION\_TOKEN is preferred.

### --no-version-warning

| Property    | Value                       |
| ----------- | --------------------------- |
| Type        | `bool`                      |
| Environment | `$CODER_NO_VERSION_WARNING` |

Suppress warning when client and server versions do not match.

### --no-feature-warning

| Property    | Value                       |
| ----------- | --------------------------- |
| Type        | `bool`                      |
| Environment | `$CODER_NO_FEATURE_WARNING` |

Suppress warnings about unlicensed features.

### --allow-redirects

| Property    | Value                    |
| ----------- | ------------------------ |
| Type        | `bool`                   |
| Environment | `$CODER_ALLOW_REDIRECTS` |

Follow HTTP redirects from the server instead of returning an error. Following redirects may alter the request method and/or drop its body.

### --header

| Property    | Value           |
| ----------- | --------------- |
| Type        | `string-array`  |
| Environment | `$CODER_HEADER` |

Additional HTTP headers added to all requests. Provide as key=value. Can be specified multiple times.

### --header-command

| Property    | Value                   |
| ----------- | ----------------------- |
| Type        | `string`                |
| Environment | `$CODER_HEADER_COMMAND` |

An external command that outputs additional HTTP headers added to all requests. The command must output each header as `key=value` on its own line. If a header value is a JWT, it will be refreshed based on the value in its `exp` field.

### --force-tty

| Property    | Value              |
| ----------- | ------------------ |
| Type        | `bool`             |
| Environment | `$CODER_FORCE_TTY` |

Force the use of a TTY.

### -v, --verbose

| Property    | Value            |
| ----------- | ---------------- |
| Type        | `bool`           |
| Environment | `$CODER_VERBOSE` |

Enable verbose output.

### --flight-recorder-size

| Property    | Value                         |
| ----------- | ----------------------------- |
| Type        | `int`                         |
| Environment | `$CODER_FLIGHT_RECORDER_SIZE` |
| Default     | `10`                          |

Number of log entries below the current log level to keep in memory and emit on errors. Set to 0 to disable the flight recorder.

### --disable-direct-connections

| Property    | Value                               |
| ----------- | ----------------------------------- |
| Type        | `bool`                              |
| Environment | `$CODER_DISABLE_DIRECT_CONNECTIONS` |

Disable direct (P2P) connections to workspaces.

### --disable-network-telemetry

| Property    | Value                              |
| ----------- | ---------------------------------- |
| Type        | `bool`                             |
| Environment | `$CODER_DISABLE_NETWORK_TELEMETRY` |

Disable network telemetry. Network telemetry is collected when connecting to workspaces using the CLI, and is forwarded to the server. If telemetry is also enabled on the server, it may be sent to Coder. Network telemetry is used to measure network quality and detect regressions.

### --client-tls-ca-file

| Property    | Value                       |
| ----------- | --------------------------- |
| Type        | `string`                    |
| Environment | `$CODER_CLIENT_TLS_CA_FILE` |

Path to a CA certificate file to trust for API and DERP connections.

### --client-tls-cert-file

| Property    | Value                         |
| ----------- | ----------------------------- |
| Type        | `string`                      |
| Environment | `$CODER_CLIENT_TLS_CERT_FILE` |

Path to a client certificate file for mTLS authentication with API and DERP. Requires --client-tls-key-file.

### --client-tls-key-file

| Property    | Value                        |
| ----------- | ---------------------------- |
| Type        | `string`                     |
| Environment | `$CODER_CLIENT_TLS_KEY_FILE` |

Path to a client private key file for mTLS authentication with API and DERP. Requires --client-tls-cert-file.

### --use-keyring

| Property    | Value                |
| ----------- | -------------------- |
| Type        | `bool`               |
| Environment | `$CODER_USE_KEYRING` |
| Default     | `true`               |

Store and retrieve session tokens using the operating system keyring. File-based storage is used when keyring usage is not supported on the current platform, or when --global-config is set and this option is not. Set to false to force file-based storage on supported platforms.

### --global-config

| Property    | Value               |
| ----------- | ------------------- |
| Type        | `string`            |
| Environment | `$CODER_CONFIG_DIR` |
| Default     | `~/.config/coderv2` |

Path to the global `coder` config directory.
