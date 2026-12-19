# API

Experimental HttpApi surface for selected instance routes. The reference covers 217 operations and 633 schemas from the [OpenAPI 3.1.0 document](/broken/pages/c09fa6b4f647f3936d509c13eea1b556a5cfbd81).

## Server <a href="#tag-server" id="tag-server"></a>

<details>

<summary>get<code>/api/info</code>Get server info</summary>

Return the server identity, connection URLs, paths, and readiness status.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | [ServerInfo](api.md#schema-ServerInfo)                                 | ServerInfo          |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `server.info`

</details>

<details>

<summary>post<code>/api/pair</code>Create pairing code</summary>

Create a short-lived, single-use code for a /auth/connect/:code pairing link.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | [PairingCode](api.md#schema-PairingCode)                               | PairingCode         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)           | ForbiddenError      |

Operation ID `server.pair`

</details>

<details>

<summary>get<code>/auth/connect/{code}</code>Redeem pairing code</summary>

Redeem a pairing code. Browsers receive a session cookie and a redirect to the web app; requests that accept JSON receive a session token to use as the password.

| Parameter | In   | Type   | Required | Description |
| --------- | ---- | ------ | -------- | ----------- |
| `code`    | path | string | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | [PairingSession](api.md#schema-PairingSession)                         | PairingSession      |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)           | ForbiddenError      |

Operation ID `server.connect`

</details>

## Location <a href="#tag-location" id="tag-location"></a>

<details>

<summary>get<code>/api/location</code>Get location</summary>

Resolve the requested location or the server default location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | [Location.PublicInfo](api.md#schema-Location.PublicInfo)                   | Location.PublicInfo   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `location.get`

</details>

<details>

<summary>post<code>/api/location/reload</code>Reload configuration</summary>

Shut down and rebuild every loaded location. Pending permissions and forms are cancelled; running sessions continue with fresh services at the next step boundary. Emits location.shutdown for client recovery and responds once all replacement builds settle.

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `204`  | empty                                                                          | \<No Content>           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `location.reload`

</details>

## Agent <a href="#tag-agent" id="tag-agent"></a>

<details>

<summary>get<code>/api/agent</code>List agents</summary>

Retrieve currently registered agents.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `agent.list`

</details>

<details>

<summary>get<code>/api/agent/{agentID}</code>Get agent</summary>

Retrieve a single currently registered agent.

| Parameter  | In    | Type                               | Required | Description                                                                                              |
| ---------- | ----- | ---------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `agentID`  | path  | [Agent.ID](api.md#schema-Agent.ID) | Required |                                                                                                          |
| `location` | query | object                             | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                               | Description                                 |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| `200`  | object                                                                                                                                             | Success                                     |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                             | InvalidRequestError                         |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                 | UnauthorizedError                           |
| `404`  | [AgentNotFoundErrorEncoded](api.md#schema-AgentNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | AgentNotFoundError \| LocationNotFoundError |

Operation ID `agent.get`

</details>

## Plugin <a href="#tag-plugin" id="tag-plugin"></a>

Experimental plugin routes.

<details>

<summary>get<code>/api/plugin</code>List plugins</summary>

Retrieve enabled server plugins and their current status.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `plugin.list`

</details>

<details>

<summary>get<code>/api/plugin/gui</code>Read plugin GUI manifest</summary>

Read an active plugin's Psychoscript \`./gui-experimental\` manifest descriptor (\`directory\`, \`manifest\`, \`revision\`, and \`options\`). Fails with not found when no active plugin has the id or the plugin exports no supported \`./gui-experimental\` manifest.

| Parameter  | In    | Type                                 | Required | Description                                                                                              |
| ---------- | ----- | ------------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object                               | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `id`       | query | [Plugin.ID](api.md#schema-Plugin.ID) | Required |                                                                                                          |

| Status | Type                                                                                                                                                 | Description                                  |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| `200`  | object                                                                                                                                               | Success                                      |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                               | InvalidRequestError                          |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                   | UnauthorizedError                            |
| `404`  | [PluginNotFoundErrorEncoded](api.md#schema-PluginNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | PluginNotFoundError \| LocationNotFoundError |

Operation ID `plugin.gui`

</details>

<details>

<summary>post<code>/api/plugin/check</code>Check plugin updates</summary>

Check one or all package plugins for available updates.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `plugin.check`

</details>

<details>

<summary>post<code>/api/plugin/update</code>Update plugins</summary>

Update package plugins concurrently and notify active locations to reload them. Responds once every update has finished; fails when any update fails.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `204`  | empty                                                                          | \<No Content>           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `plugin.update`

</details>

## Session <a href="#tag-session" id="tag-session"></a>

Experimental session routes.

<details>

<summary>get<code>/api/session</code>List sessions</summary>

Retrieve sessions in the requested order. Items keep that order across pages; use cursor.next or cursor.previous to move through the ordered list.

| Parameter   | In    | Type                                             | Required | Description                                                                                                                                  |
| ----------- | ----- | ------------------------------------------------ | -------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `limit`     | query | string                                           | Optional | Maximum number of sessions to return. Defaults to the newest 50 sessions.                                                                    |
| `order`     | query | "asc" \| "desc"                                  | Optional | Session order for the first page. Use desc for newest first or asc for oldest first.                                                         |
| `search`    | query | string                                           | Optional | Only sessions whose title contains this text, ignoring case. % and \_ act as wildcards.                                                      |
| `parentID`  | query | [Session.ID](api.md#schema-Session.ID) \| "null" | Optional | Filter by parent session. Use null to return only root sessions.                                                                             |
| `archived`  | query | "true" \| "false"                                | Optional | Filter by archive state. Use true to return only archived sessions or false to exclude them. Omit to include both.                           |
| `directory` | query | [AbsolutePath](api.md#schema-AbsolutePath)       | Optional | Only sessions whose directory is exactly this absolute path.                                                                                 |
| `project`   | query | [Project.ID](api.md#schema-Project.ID)           | Optional |                                                                                                                                              |
| `subpath`   | query | [RelativePath](api.md#schema-RelativePath)       | Optional | With project, only sessions at this path relative to the project directory.                                                                  |
| `cursor`    | query | [SessionsCursor](api.md#schema-SessionsCursor)   | Optional | Opaque cursor from a previous page's cursor.next or cursor.previous. It carries that page's filters and order, so other filters are ignored. |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | [SessionsResponse](api.md#schema-SessionsResponse)                                                                                             | SessionsResponse                          |
| `400`  | [InvalidCursorErrorEncoded](api.md#schema-InvalidCursorErrorEncoded) \| [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidCursorError \| InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |

Operation ID `session.list`

</details>

<details>

<summary>post<code>/api/session</code>Create session</summary>

Create a session at the requested location. A parentID creates a linked child session at its parent's location.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.create`

</details>

<details>

<summary>get<code>/api/experimental/session/stats</code>Get session statistics</summary>

Aggregate local session activity, usage, and tool reliability for a time range.

| Parameter  | In    | Type                                   | Required | Description                                                                                    |
| ---------- | ----- | -------------------------------------- | -------- | ---------------------------------------------------------------------------------------------- |
| `from`     | query | string                                 | Optional | Start of the range in Unix milliseconds, inclusive. Defaults to the earliest recorded message. |
| `to`       | query | string                                 | Optional | End of the range in Unix milliseconds, exclusive. Defaults to now.                             |
| `project`  | query | [Project.ID](api.md#schema-Project.ID) | Optional |                                                                                                |
| `timezone` | query | string                                 | Optional | IANA time zone used to group activity by day. Defaults to UTC.                                 |
| `tools`    | query | "none" \| "summary" \| "detail"        | Optional | How much tool usage to report: none, summary totals, or per-tool detail. Defaults to summary.  |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.session.stats`

</details>

<details>

<summary>post<code>/api/experimental/session/import</code>Import session</summary>

Import a projected session transcript at the requested location. Accepts transcripts exported by earlier releases. If parentID is supplied, the parent session must already exist; import parents before children.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)               | ConflictError        |

Operation ID `experimental.session.import`

</details>

<details>

<summary>get<code>/api/experimental/session/{sessionID}/export</code>Export session</summary>

Export a complete projected session transcript.

| Parameter   | In    | Type                                   | Required | Description                                                                                |
| ----------- | ----- | -------------------------------------- | -------- | ------------------------------------------------------------------------------------------ |
| `sessionID` | path  | [Session.ID](api.md#schema-Session.ID) | Required |                                                                                            |
| `sanitize`  | query | "true" \| "false"                      | Optional | Set to true to redact titles, message text, file data, paths and metadata from the export. |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                 | UnknownError         |

Operation ID `experimental.session.export`

</details>

<details>

<summary>get<code>/api/session/active</code>List active sessions</summary>

List the sessions whose agent is running right now in this server process. Sessions missing from the result are idle.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `session.active`

</details>

<details>

<summary>get<code>/api/session/{sessionID}</code>Get session</summary>

Retrieve a session by ID.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.get`

</details>

<details>

<summary>patch<code>/api/session/{sessionID}</code>Update session</summary>

Update mutable session properties.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `204`  | empty                                                                                                                                                  | \<No Content>                                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |

Operation ID `session.update`

</details>

<details>

<summary>delete<code>/api/session/{sessionID}</code>Delete session</summary>

Delete a session and its child sessions.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.remove`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/fork</code>Fork session</summary>

Create a child session with this session's history before a message. Omit before to copy the full history.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                 | Description                                  |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| `200`  | object                                                                                                                                               | Success                                      |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                               | InvalidRequestError                          |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                   | UnauthorizedError                            |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [MessageNotFoundErrorEncoded](api.md#schema-MessageNotFoundErrorEncoded) | SessionNotFoundError \| MessageNotFoundError |

Operation ID `session.fork`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/agent</code>Switch session agent</summary>

Change the agent the session uses from its next model call on.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.switchAgent`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/model</code>Switch session model</summary>

Change the model the session uses from its next model call on.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.switchModel`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/move</code>Move session</summary>

Move a session to another project directory at the requested delivery boundary.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.move`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/prompt</code>Send message</summary>

Send a user message and start the agent unless resume is false. Returns once the message is queued, not when the agent finishes: wait with POST /api/experimental/session/:sessionID/wait or the session.execution.\* events, then read the reply with GET /api/session/:sessionID/message.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `200`  | object                                                                                                                                                 | Success                                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                                                                                             | ConflictError                                 |
| `502`  | [SkillLoadErrorEncoded](api.md#schema-SkillLoadErrorEncoded)                                                                                           | SkillLoadError                                |

Operation ID `session.prompt`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/command</code>Run command</summary>

Run a named command in the session. Most commands send a prompt, so like session.prompt this returns before the agent finishes.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                               | Description                                                           |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `204`  | empty                                                                                                                                                                                                                              | \<No Content>                                                         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                             | InvalidRequestError                                                   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                 | UnauthorizedError                                                     |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [CommandNotFoundErrorEncoded](api.md#schema-CommandNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| CommandNotFoundError \| LocationNotFoundError |
| `500`  | [CommandExecutionErrorEncoded](api.md#schema-CommandExecutionErrorEncoded)                                                                                                                                                         | CommandExecutionError                                                 |

Operation ID `session.command`

</details>

<details>

<summary>post<code>/api/experimental/session/{sessionID}/skill</code>Activate skill</summary>

Activate a skill for a session by appending a skill message and resuming execution.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                           | Description                                                         |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------- |
| `204`  | empty                                                                                                                                                                                                                          | \<No Content>                                                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                         | InvalidRequestError                                                 |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                             | UnauthorizedError                                                   |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [SkillNotFoundErrorEncoded](api.md#schema-SkillNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| SkillNotFoundError \| LocationNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                                                                                                                                                                     | ConflictError                                                       |
| `502`  | [SkillLoadErrorEncoded](api.md#schema-SkillLoadErrorEncoded)                                                                                                                                                                   | SkillLoadError                                                      |

Operation ID `experimental.session.skill`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/synthetic</code>Add synthetic message</summary>

Add a message the model reads as user input but the user didn't type, such as a notification. Starts the agent unless resume is false or the session has a staged revert.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)               | ConflictError        |

Operation ID `session.synthetic`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/shell</code>Run shell command</summary>

Execute one shell command in the session's working directory. Emits a shell.started event before execution and a shell.ended event with the merged output after.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `204`  | empty                                                                                                                                                  | \<No Content>                                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                                                                                             | ConflictError                                 |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                         | ServiceUnavailableError                       |

Operation ID `session.shell`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/compact</code>Compact session</summary>

Queue a summary of the session's history. Steers by default: it runs before the next model call, ahead of queued messages.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)               | ConflictError        |

Operation ID `session.compact`

</details>

<details>

<summary>post<code>/api/experimental/session/{sessionID}/wait</code>Wait for session</summary>

Wait until the session's agent stops running in this server process. Returns at once when idle. Experimental: may change without compatibility guarantees.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `204`  | empty                                                                          | \<No Content>           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded)       | SessionNotFoundError    |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.session.wait`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/revert/stage</code>Stage session revert</summary>

Stage or move a reversible session boundary and optionally apply its file changes.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                               | Description                                                           |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `200`  | object                                                                                                                                                                                                                             | Success                                                               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                             | InvalidRequestError                                                   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                 | UnauthorizedError                                                     |
| `404`  | [MessageNotFoundErrorEncoded](api.md#schema-MessageNotFoundErrorEncoded) \| [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | MessageNotFoundError \| SessionNotFoundError \| LocationNotFoundError |
| `409`  | [SessionBusyErrorEncoded](api.md#schema-SessionBusyErrorEncoded)                                                                                                                                                                   | SessionBusyError                                                      |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                                                                                                                                                                           | UnknownError                                                          |

Operation ID `session.revert.stage`

</details>

<details>

<summary>delete<code>/api/session/{sessionID}/revert</code>Clear staged revert</summary>

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `204`  | empty                                                                                                                                                  | \<No Content>                                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |
| `409`  | [SessionBusyErrorEncoded](api.md#schema-SessionBusyErrorEncoded)                                                                                       | SessionBusyError                              |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                                                                                               | UnknownError                                  |

Operation ID `session.revert.clear`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/revert/commit</code>Commit staged revert</summary>

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `409`  | [SessionBusyErrorEncoded](api.md#schema-SessionBusyErrorEncoded)         | SessionBusyError     |

Operation ID `session.revert.commit`

</details>

<details>

<summary>get<code>/api/experimental/session/{sessionID}/context/usage</code>Get session context usage</summary>

Experimental: may change without compatibility guarantees. Compute per-step provider-delta context occupancy and bucket breakdown for a session's active epoch.

| Parameter     | In    | Type                                   | Required | Description                                                                                                      |
| ------------- | ----- | -------------------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------- |
| `sessionID`   | path  | [Session.ID](api.md#schema-Session.ID) | Required |                                                                                                                  |
| `topItems`    | query | string                                 | Optional | Maximum number of top items returned per bucket (1-50). Defaults to 12.                                          |
| `includeText` | query | "true" \| "false"                      | Optional | When true, include verbatim text/JSON bodies on prompt.system\[] and prompt.tools\[] entries. Defaults to false. |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                 | UnknownError         |

Operation ID `experimental.session.contextUsage`

</details>

<details>

<summary>get<code>/api/experimental/session/{sessionID}/context/raw</code>Get ordered raw session context index</summary>

Experimental: may change without compatibility guarantees. Return a lightweight wire-ordered index of system prompt slices, tool definitions, and active epoch messages.

| Parameter       | In    | Type                                   | Required | Description                                                                                                  |
| --------------- | ----- | -------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------ |
| `sessionID`     | path  | [Session.ID](api.md#schema-Session.ID) | Required |                                                                                                              |
| `includePrompt` | query | "true" \| "false"                      | Optional | When true, embed verbatim text on system and tools parts only (message bodies stay lazy). Defaults to false. |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                 | UnknownError         |

Operation ID `experimental.session.contextRaw`

</details>

<details>

<summary>get<code>/api/experimental/session/{sessionID}/asset</code>List session assets</summary>

Experimental: may change without compatibility guarantees. Behind the session\_asset flag; 503 while it is off. List the images, videos, audio files and documents a session's transcript shows, oldest first: user attachments, tool files, documents the read tool read, generated media, files finished replies name that exist, and media files and documents the write tool wrote. Text files, as Markdown, plain text and code, are not listed. Leaves out messages at or after a staged revert. session.asset.added, session.asset.updated and session.asset.removed events keep a listed session current; staging or clearing a revert changes what this returns without them, so list again on session.revert.staged and session.revert.cleared.

| Parameter   | In    | Type                                                                                                            | Required | Description                                                                                                        |
| ----------- | ----- | --------------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------ |
| `sessionID` | path  | [Session.ID](api.md#schema-Session.ID)                                                                          | Required |                                                                                                                    |
| `type`      | query | [SessionAsset.Type](api.md#schema-SessionAsset.Type) \| [SessionAsset.Type](api.md#schema-SessionAsset.Type)\[] | Optional | Only these types. Repeat it for several, as in type=image\&type=video.                                             |
| `order`     | query | [SessionAsset.Order](api.md#schema-SessionAsset.Order)                                                          | Optional | asc, oldest first (the default), or desc, newest first.                                                            |
| `counts`    | query | "true" \| "false"                                                                                               | Optional | When true, also return how many images, videos, audio files and documents match the other filters, for tab badges. |
| `source`    | query | [SessionAsset.Source](api.md#schema-SessionAsset.Source)                                                        | Optional |                                                                                                                    |
| `messageID` | query | [Session.Message.ID](api.md#schema-Session.Message.ID)                                                          | Optional | Only the assets this message shows.                                                                                |
| `distinct`  | query | "true" \| "false"                                                                                               | Optional | Only the first appearance of each file, by key, whatever the order. Defaults to false.                             |
| `limit`     | query | string                                                                                                          | Optional | Maximum number of assets to return. Defaults to 100.                                                               |
| `cursor`    | query | [SessionAsset.ListCursor](api.md#schema-SessionAsset.ListCursor)                                                | Optional | Opaque cursor from a previous page's cursor.next, with the same filters.                                           |

| Status | Type                                                                           | Description               |
| ------ | ------------------------------------------------------------------------------ | ------------------------- |
| `200`  | [SessionAsset.ListResponse](api.md#schema-SessionAsset.ListResponse)           | SessionAsset.ListResponse |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError       |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError         |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded)       | SessionNotFoundError      |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                       | UnknownError              |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError   |

Operation ID `experimental.session.asset`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/context</code>Get session context</summary>

Retrieve the active context messages for a session (all messages after the last compaction).

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                 | UnknownError         |

Operation ID `session.context`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/diff</code>Diff session turns</summary>

Structured per-file diffs of the files a turn changed. A turn runs from the first prompt after the session was last idle until its next idle marker, so prompts steered in while it was busy belong to the same turn; \`to\` extends the range through a later turn. Compares the range's first recorded snapshot with its last; a step still running in the active session compares against the working copy. Ranges that span a location change are rejected. In sessions without any idle marker, a prompt's turn spans until the next user message.

| Parameter   | In    | Type                                                   | Required | Description                                                                           |
| ----------- | ----- | ------------------------------------------------------ | -------- | ------------------------------------------------------------------------------------- |
| `sessionID` | path  | [Session.ID](api.md#schema-Session.ID)                 | Required |                                                                                       |
| `from`      | query | [Session.Message.ID](api.md#schema-Session.Message.ID) | Optional | User message whose turn to diff. Defaults to the turn of the newest user message.     |
| `to`        | query | [Session.Message.ID](api.md#schema-Session.Message.ID) | Optional | Later user message whose turn ends the range. Defaults to the turn of \`from\` alone. |
| `context`   | query | string                                                 | Optional | Unchanged lines around each hunk. Omit for full-file patches.                         |

| Status | Type                                                                                                                                                                                                                               | Description                                                           |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `200`  | object                                                                                                                                                                                                                             | Success                                                               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                             | InvalidRequestError                                                   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                 | UnauthorizedError                                                     |
| `404`  | [MessageNotFoundErrorEncoded](api.md#schema-MessageNotFoundErrorEncoded) \| [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | MessageNotFoundError \| SessionNotFoundError \| LocationNotFoundError |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                                                                                                                                                                           | UnknownError                                                          |

Operation ID `session.diff`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/inbox</code>List session inbox</summary>

List user, synthetic, compaction and move items not yet delivered to the agent, oldest first. Delivered user and synthetic items move to session.message.list.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.inbox.list`

</details>

<details>

<summary>patch<code>/api/session/{sessionID}/inbox/{inboxID}</code>Update inbox item</summary>

Change a pending inbox item's delivery mode. Steering wakes session execution.

| Parameter   | In   | Type                                                   | Required | Description |
| ----------- | ---- | ------------------------------------------------------ | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)                 | Required |             |
| `inboxID`   | path | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)               | ConflictError        |

Operation ID `session.inbox.update`

</details>

<details>

<summary>delete<code>/api/session/{sessionID}/inbox/{inboxID}</code>Cancel inbox input</summary>

Cancel an inbox item that has not yet been delivered. Unavailable items are a no-op.

| Parameter   | In   | Type                                                   | Required | Description |
| ----------- | ---- | ------------------------------------------------------ | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)                 | Required |             |
| `inboxID`   | path | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.inbox.cancel`

</details>

<details>

<summary>get<code>/api/experimental/session/{sessionID}/instructions/entries</code>List instruction entries</summary>

List API-managed instruction entries attached to the session.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `experimental.session.instructions.entry.list`

</details>

<details>

<summary>put<code>/api/experimental/session/{sessionID}/instructions/entries/{key}</code>Put instruction entry</summary>

Attach or replace one durable instruction entry. Changes announce as updates at the next step boundary.

| Parameter   | In   | Type                                                       | Required | Description |
| ----------- | ---- | ---------------------------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)                     | Required |             |
| `key`       | path | [InstructionEntry.Key](api.md#schema-InstructionEntry.Key) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                 | Description                        |
| ------ | ---------------------------------------------------------------------------------------------------- | ---------------------------------- |
| `204`  | empty                                                                                                | \<No Content>                      |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                               | InvalidRequestError                |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                   | UnauthorizedError                  |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded)                             | SessionNotFoundError               |
| `413`  | [InstructionEntryValueTooLargeErrorEncoded](api.md#schema-InstructionEntryValueTooLargeErrorEncoded) | InstructionEntryValueTooLargeError |

Operation ID `experimental.session.instructions.entry.put`

</details>

<details>

<summary>delete<code>/api/experimental/session/{sessionID}/instructions/entries/{key}</code>Remove instruction entry</summary>

Remove one instruction entry; the removal is announced to the model at the next step boundary.

| Parameter   | In   | Type                                                       | Required | Description |
| ----------- | ---- | ---------------------------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)                     | Required |             |
| `key`       | path | [InstructionEntry.Key](api.md#schema-InstructionEntry.Key) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `experimental.session.instructions.entry.remove`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/generate</code>Generate text from session context</summary>

Generate transient text from the current session context without mutating session history. Its tokens and cost count toward the session's totals.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `200`  | [SessionGenerateResponse](api.md#schema-SessionGenerateResponse)                                                                                       | SessionGenerateResponse                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |
| `502`  | [SkillLoadErrorEncoded](api.md#schema-SkillLoadErrorEncoded)                                                                                           | SkillLoadError                                |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                         | ServiceUnavailableError                       |

Operation ID `session.generate`

</details>

<details>

<summary>get<code>/api/experimental/session/{sessionID}/log</code>Read the session log</summary>

Experimental durable session event log. Reads events after an exclusive aggregate sequence and continues with live events when follow=true.

| Parameter   | In    | Type                                   | Required | Description                                                                     |
| ----------- | ----- | -------------------------------------- | -------- | ------------------------------------------------------------------------------- |
| `sessionID` | path  | [Session.ID](api.md#schema-Session.ID) | Required |                                                                                 |
| `after`     | query | string                                 | Optional | Only return events after this sequence number.                                  |
| `follow`    | query | "true" \| "false"                      | Optional | Set to true to keep the stream open and send live events after the stored ones. |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `experimental.session.log`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/interrupt</code>Interrupt session execution</summary>

Stop the session's agent if it is running in this server process; interrupted=false means nothing was running. With resume=true it continues with pending steer items, compaction and moves, while queued messages keep waiting.

| Parameter   | In    | Type                                   | Required | Description                                                                                     |
| ----------- | ----- | -------------------------------------- | -------- | ----------------------------------------------------------------------------------------------- |
| `sessionID` | path  | [Session.ID](api.md#schema-Session.ID) | Required |                                                                                                 |
| `resume`    | query | "true" \| "false"                      | Optional | Set to true to resume pending steering input and next-in-line control items after interrupting. |

| Status | Type                                                                     | Description              |
| ------ | ------------------------------------------------------------------------ | ------------------------ |
| `200`  | [SessionInterruptResponse](api.md#schema-SessionInterruptResponse)       | SessionInterruptResponse |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError      |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError        |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError     |

Operation ID `session.interrupt`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/background</code>Background blocking session tools</summary>

Move active foreground backgroundable tools for this session into background observation. Idle requests are a no-op.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.background`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/message/{messageID}</code>Get session message</summary>

Retrieve one message of the session by ID.

| Parameter   | In   | Type                                                   | Required | Description |
| ----------- | ---- | ------------------------------------------------------ | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)                 | Required |             |
| `messageID` | path | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |

| Status | Type                                                                                                                                                 | Description                                  |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| `200`  | object                                                                                                                                               | Success                                      |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                               | InvalidRequestError                          |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                   | UnauthorizedError                            |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [MessageNotFoundErrorEncoded](api.md#schema-MessageNotFoundErrorEncoded) | SessionNotFoundError \| MessageNotFoundError |

Operation ID `session.message.get`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/form</code>List session forms</summary>

Retrieve pending forms for a session.

| Parameter   | In   | Type   | Required | Description |
| ----------- | ---- | ------ | -------- | ----------- |
| `sessionID` | path | string | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `200`  | object                                                                                                                                                 | Success                                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |

Operation ID `session.form.list`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/form</code>Create session form</summary>

Create a form for a session.

| Parameter   | In   | Type   | Required | Description |
| ----------- | ---- | ------ | -------- | ----------- |
| `sessionID` | path | string | Required |             |

| Request body       | Type                                                   | Required | Description |
| ------------------ | ------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Form.CreatePayload](api.md#schema-Form.CreatePayload) | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `200`  | object                                                                                                                                                 | Success                                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                                                                                             | ConflictError                                 |

Operation ID `session.form.create`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/form/{formID}</code>Get session form</summary>

Retrieve a form and its current state for a session.

| Parameter   | In   | Type                             | Required | Description |
| ----------- | ---- | -------------------------------- | -------- | ----------- |
| `sessionID` | path | string                           | Required |             |
| `formID`    | path | [Form.ID](api.md#schema-Form.ID) | Required |             |

| Status | Type                                                                                                                                                                                                                         | Description                                                        |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| `200`  | object                                                                                                                                                                                                                       | Success                                                            |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                       | InvalidRequestError                                                |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                           | UnauthorizedError                                                  |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [FormNotFoundErrorEncoded](api.md#schema-FormNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| FormNotFoundError \| LocationNotFoundError |

Operation ID `session.form.get`

</details>

<details>

<summary>delete<code>/api/session/{sessionID}/form/{formID}</code>Cancel form</summary>

Cancel a pending form, optionally telling the asker why it was not answered.

| Parameter   | In    | Type                             | Required | Description                                            |
| ----------- | ----- | -------------------------------- | -------- | ------------------------------------------------------ |
| `sessionID` | path  | string                           | Required |                                                        |
| `formID`    | path  | [Form.ID](api.md#schema-Form.ID) | Required |                                                        |
| `message`   | query | string                           | Optional | Why the form was not answered, passed on to the asker. |

| Status | Type                                                                                                                                                                                                                         | Description                                                        |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| `204`  | empty                                                                                                                                                                                                                        | \<No Content>                                                      |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                       | InvalidRequestError                                                |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                           | UnauthorizedError                                                  |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [FormNotFoundErrorEncoded](api.md#schema-FormNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| FormNotFoundError \| LocationNotFoundError |
| `409`  | [FormAlreadySettledErrorEncoded](api.md#schema-FormAlreadySettledErrorEncoded)                                                                                                                                               | FormAlreadySettledError                                            |

Operation ID `session.form.cancel`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/form/{formID}/reply</code>Reply to form</summary>

Submit an answer to a pending form.

| Parameter   | In   | Type                             | Required | Description |
| ----------- | ---- | -------------------------------- | -------- | ----------- |
| `sessionID` | path | string                           | Required |             |
| `formID`    | path | [Form.ID](api.md#schema-Form.ID) | Required |             |

| Request body       | Type                                   | Required | Description |
| ------------------ | -------------------------------------- | -------- | ----------- |
| `application/json` | [Form.Reply](api.md#schema-Form.Reply) | Required |             |

| Status | Type                                                                                                                                                                                                                         | Description                                                        |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| `204`  | empty                                                                                                                                                                                                                        | \<No Content>                                                      |
| `400`  | [FormInvalidAnswerErrorEncoded](api.md#schema-FormInvalidAnswerErrorEncoded) \| [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                       | FormInvalidAnswerError \| InvalidRequestError                      |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                           | UnauthorizedError                                                  |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [FormNotFoundErrorEncoded](api.md#schema-FormNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| FormNotFoundError \| LocationNotFoundError |
| `409`  | [FormAlreadySettledErrorEncoded](api.md#schema-FormAlreadySettledErrorEncoded)                                                                                                                                               | FormAlreadySettledError                                            |

Operation ID `session.form.reply`

</details>

<details>

<summary>put<code>/api/session/{sessionID}/environment</code>Set session environment</summary>

Replace the process environment used by local shell commands for this session.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.environment`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/view</code>View session</summary>

Mark the idle transition observed by the viewer as viewed.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `session.view`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/message</code>Get session messages</summary>

List a session's messages, optionally filtered by type. Follow cursor.next or cursor.previous with the same type filter. Items still in the inbox aren't included.

| Parameter   | In    | Type                                                                                                                                                            | Required | Description                                                                                                                        |
| ----------- | ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `sessionID` | path  | [Session.ID](api.md#schema-Session.ID)                                                                                                                          | Required |                                                                                                                                    |
| `limit`     | query | string                                                                                                                                                          | Optional | Maximum number of messages to return. When omitted, the endpoint returns its default page size.                                    |
| `order`     | query | "asc" \| "desc"                                                                                                                                                 | Optional | Message order for the first page. Use desc for newest first or asc for oldest first.                                               |
| `cursor`    | query | string                                                                                                                                                          | Optional | Opaque pagination cursor returned as cursor.previous or cursor.next in the previous response. Do not combine with order.           |
| `type`      | query | "agent-switched" \| "model-switched" \| "location-switched" \| "user" \| "synthetic" \| "system" \| "skill" \| "shell" \| "assistant" \| "compaction" \| "idle" | Optional | Filter by message type before pagination. When omitted, all message types are returned. Pass the same type when following cursors. |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | [SessionMessagesResponse](api.md#schema-SessionMessagesResponse)                                                                               | SessionMessagesResponse                   |
| `400`  | [InvalidCursorErrorEncoded](api.md#schema-InvalidCursorErrorEncoded) \| [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidCursorError \| InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded)                                                                       | SessionNotFoundError                      |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)                                                                                       | UnknownError                              |

Operation ID `session.message.list`

</details>

## Model <a href="#tag-model" id="tag-model"></a>

Experimental model routes.

<details>

<summary>get<code>/api/model</code>List models</summary>

Retrieve the current snapshot of available models of the requested types, chat by default, ordered by release date within each type. The snapshot may precede initial plugin settlement.

| Parameter  | In    | Type                                                                                | Required | Description                                                                                              |
| ---------- | ----- | ----------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object                                                                              | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `types`    | query | [Model.Type](api.md#schema-Model.Type) \| [Model.Type](api.md#schema-Model.Type)\[] | Optional | Only list models of these types. Defaults to chat, the only type offered for sessions.                   |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `model.list`

</details>

<details>

<summary>get<code>/api/model/default</code>Get default model</summary>

Retrieve the model used when a session has no explicit model selection.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `model.default`

</details>

## Generate <a href="#tag-generate" id="tag-generate"></a>

Experimental one-shot generation routes.

<details>

<summary>post<code>/api/experimental/generate/text</code>Generate text</summary>

Run one stateless model generation using the server's base configuration and return the assistant text. Uses the base configuration's default model when none is specified.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                             | Description                                                          |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `200`  | [GenerateTextResponse](api.md#schema-GenerateTextResponse)                                                                                                                                                                       | GenerateTextResponse                                                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                           | InvalidRequestError                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                               | UnauthorizedError                                                    |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ModelNotFoundErrorEncoded](api.md#schema-ModelNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ModelNotFoundError \| LocationNotFoundError |
| `422`  | [UnsupportedModelErrorEncoded](api.md#schema-UnsupportedModelErrorEncoded)                                                                                                                                                       | UnsupportedModelError                                                |
| `502`  | [ProviderRequestErrorEncoded](api.md#schema-ProviderRequestErrorEncoded)                                                                                                                                                         | ProviderRequestError                                                 |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                   | ServiceUnavailableError                                              |

Operation ID `experimental.generate.text`

</details>

<details>

<summary>post<code>/api/experimental/generate</code>Generate text (deprecated path)</summary>

Deprecated alias of POST /api/experimental/generate/text.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                             | Description                                                          |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `200`  | [GenerateTextResponse](api.md#schema-GenerateTextResponse)                                                                                                                                                                       | GenerateTextResponse                                                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                           | InvalidRequestError                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                               | UnauthorizedError                                                    |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ModelNotFoundErrorEncoded](api.md#schema-ModelNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ModelNotFoundError \| LocationNotFoundError |
| `422`  | [UnsupportedModelErrorEncoded](api.md#schema-UnsupportedModelErrorEncoded)                                                                                                                                                       | UnsupportedModelError                                                |
| `502`  | [ProviderRequestErrorEncoded](api.md#schema-ProviderRequestErrorEncoded)                                                                                                                                                         | ProviderRequestError                                                 |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                   | ServiceUnavailableError                                              |

Operation ID `experimental.generate.textLegacy`

</details>

<details>

<summary>post<code>/api/experimental/generate/image</code>Generate images</summary>

Generate or edit images with an image model using the server's base configuration and return them as base64. Stateless: nothing is stored.

| Request body       | Type                                                         | Required | Description |
| ------------------ | ------------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Generate.ImageRequest](api.md#schema-Generate.ImageRequest) | Required |             |

| Status | Type                                                                                                                                                                                                                             | Description                                                          |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `200`  | [GenerateImageResponse](api.md#schema-GenerateImageResponse)                                                                                                                                                                     | GenerateImageResponse                                                |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                           | InvalidRequestError                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                               | UnauthorizedError                                                    |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ModelNotFoundErrorEncoded](api.md#schema-ModelNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ModelNotFoundError \| LocationNotFoundError |
| `422`  | [UnsupportedModelErrorEncoded](api.md#schema-UnsupportedModelErrorEncoded)                                                                                                                                                       | UnsupportedModelError                                                |
| `502`  | [ProviderRequestErrorEncoded](api.md#schema-ProviderRequestErrorEncoded)                                                                                                                                                         | ProviderRequestError                                                 |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                   | ServiceUnavailableError                                              |

Operation ID `experimental.generate.image`

</details>

<details>

<summary>post<code>/api/experimental/generate/speech</code>Generate speech</summary>

Speak text with a speech model using the server's base configuration and stream the audio back as the provider makes it, with the format's media type, such as audio/mpeg for mp3. Stateless: nothing is stored.

| Request body       | Type                                                           | Required | Description |
| ------------------ | -------------------------------------------------------------- | -------- | ----------- |
| `application/json` | [Generate.SpeechRequest](api.md#schema-Generate.SpeechRequest) | Required |             |

| Status | Type                                                                                                                                                                                                                             | Description                                                          |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `200`  | string\<binary>                                                                                                                                                                                                                  | Success                                                              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                           | InvalidRequestError                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                               | UnauthorizedError                                                    |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ModelNotFoundErrorEncoded](api.md#schema-ModelNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ModelNotFoundError \| LocationNotFoundError |
| `422`  | [UnsupportedModelErrorEncoded](api.md#schema-UnsupportedModelErrorEncoded)                                                                                                                                                       | UnsupportedModelError                                                |
| `502`  | [ProviderRequestErrorEncoded](api.md#schema-ProviderRequestErrorEncoded)                                                                                                                                                         | ProviderRequestError                                                 |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                   | ServiceUnavailableError                                              |

Operation ID `experimental.generate.speech`

</details>

<details>

<summary>post<code>/api/experimental/generate/transcription</code>Transcribe audio</summary>

Transcribe base64 audio, such as audio/wav, audio/mpeg or audio/webm, with a transcription model or an audio-capable chat model using the server's base configuration and return the text. Dedicated transcription models also accept timestamps; chat-based models do not. Optional images are accepted by audio-capable chat models that also support image input. Stateless: nothing is stored. Experimental: may change without compatibility guarantees.

| Request body       | Type                                                                         | Required | Description |
| ------------------ | ---------------------------------------------------------------------------- | -------- | ----------- |
| `application/json` | [Generate.TranscriptionRequest](api.md#schema-Generate.TranscriptionRequest) | Required |             |

| Status | Type                                                                                                                                                                                                                             | Description                                                          |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `200`  | [GenerateTranscriptionResponse](api.md#schema-GenerateTranscriptionResponse)                                                                                                                                                     | GenerateTranscriptionResponse                                        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                           | InvalidRequestError                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                               | UnauthorizedError                                                    |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ModelNotFoundErrorEncoded](api.md#schema-ModelNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ModelNotFoundError \| LocationNotFoundError |
| `422`  | [UnsupportedModelErrorEncoded](api.md#schema-UnsupportedModelErrorEncoded)                                                                                                                                                       | UnsupportedModelError                                                |
| `502`  | [ProviderRequestErrorEncoded](api.md#schema-ProviderRequestErrorEncoded)                                                                                                                                                         | ProviderRequestError                                                 |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                   | ServiceUnavailableError                                              |

Operation ID `experimental.generate.transcription`

</details>

<details>

<summary>post<code>/api/experimental/generate/video</code>Create a video generation</summary>

Submit a video job to a video model using the server's base configuration and return its ID once the provider accepted it. The server polls the job and stores the finished videos as blobs; read the job with GET /api/experimental/generate/video/:id and the video with GET /api/experimental/blob/:blobID/content. Experimental: may change without compatibility guarantees.

| Request body       | Type                                                         | Required | Description |
| ------------------ | ------------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Generate.VideoRequest](api.md#schema-Generate.VideoRequest) | Required |             |

| Status | Type                                                                                                                                                                                                                             | Description                                                          |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `200`  | [GenerateVideoCreateResponse](api.md#schema-GenerateVideoCreateResponse)                                                                                                                                                         | GenerateVideoCreateResponse                                          |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                           | InvalidRequestError                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                               | UnauthorizedError                                                    |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ModelNotFoundErrorEncoded](api.md#schema-ModelNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ModelNotFoundError \| LocationNotFoundError |
| `422`  | [UnsupportedModelErrorEncoded](api.md#schema-UnsupportedModelErrorEncoded)                                                                                                                                                       | UnsupportedModelError                                                |
| `502`  | [ProviderRequestErrorEncoded](api.md#schema-ProviderRequestErrorEncoded)                                                                                                                                                         | ProviderRequestError                                                 |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                   | ServiceUnavailableError                                              |

Operation ID `experimental.generate.video.create`

</details>

<details>

<summary>get<code>/api/experimental/generate/video/{id}</code>Read a video generation</summary>

Read a video job: running, completed with its videos' blobs, or error with a reason. Jobs survive a server restart, which resumes polling running ones. A job is not found 24 hours after it finished, or once none of its blobs remain. Experimental: may change without compatibility guarantees.

| Parameter | In   | Type                                               | Required | Description |
| --------- | ---- | -------------------------------------------------- | -------- | ----------- |
| `id`      | path | [Generate.VideoID](api.md#schema-Generate.VideoID) | Required |             |

| Status | Type                                                                                                                                               | Description                                 |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| `200`  | [GenerateVideoGetResponse](api.md#schema-GenerateVideoGetResponse)                                                                                 | GenerateVideoGetResponse                    |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                             | InvalidRequestError                         |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                 | UnauthorizedError                           |
| `404`  | [VideoNotFoundErrorEncoded](api.md#schema-VideoNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | VideoNotFoundError \| LocationNotFoundError |

Operation ID `experimental.generate.video.get`

</details>

<details>

<summary>post<code>/api/experimental/generate/decisions</code>Generate decisions</summary>

Ask a decision model typed predicate, choice and score questions about the input and return one probability-bearing answer per question, in question order. Stateless: nothing is stored.

| Request body       | Type                                                               | Required | Description |
| ------------------ | ------------------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Generate.DecisionRequest](api.md#schema-Generate.DecisionRequest) | Required |             |

| Status | Type                                                                                                                                                                                                                             | Description                                                          |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `200`  | [GenerateDecisionsResponse](api.md#schema-GenerateDecisionsResponse)                                                                                                                                                             | GenerateDecisionsResponse                                            |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                           | InvalidRequestError                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                               | UnauthorizedError                                                    |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ModelNotFoundErrorEncoded](api.md#schema-ModelNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ModelNotFoundError \| LocationNotFoundError |
| `422`  | [UnsupportedModelErrorEncoded](api.md#schema-UnsupportedModelErrorEncoded)                                                                                                                                                       | UnsupportedModelError                                                |
| `502`  | [ProviderRequestErrorEncoded](api.md#schema-ProviderRequestErrorEncoded)                                                                                                                                                         | ProviderRequestError                                                 |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                   | ServiceUnavailableError                                              |

Operation ID `experimental.generate.decisions`

</details>

## Voice <a href="#tag-voice" id="tag-voice"></a>

Experimental server-brokered voice session routes.

<details>

<summary>get<code>/api/experimental/voice/models</code>List voice models</summary>

List supported voice models, their transports, and whether the server has a usable API key for each provider.

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | [VoiceModelsResponse](api.md#schema-VoiceModelsResponse)                       | VoiceModelsResponse     |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.voice.models`

</details>

<details>

<summary>post<code>/api/experimental/voice/session</code>Create voice session</summary>

Create a server-brokered voice session using the server's configured provider credentials and return the WebRTC SDP answer or WebSocket ephemeral token.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | [VoiceSessionResponse](api.md#schema-VoiceSessionResponse)                     | VoiceSessionResponse    |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.voice.session`

</details>

## Provider <a href="#tag-provider" id="tag-provider"></a>

Experimental provider routes.

<details>

<summary>get<code>/api/provider</code>List providers</summary>

Retrieve active AI providers so clients can show provider availability and configuration.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `provider.list`

</details>

<details>

<summary>get<code>/api/provider/{providerID}</code>Get provider</summary>

Retrieve a single AI provider so clients can inspect its availability and endpoint settings.

| Parameter    | In    | Type                                     | Required | Description                                                                                              |
| ------------ | ----- | ---------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `providerID` | path  | [Provider.ID](api.md#schema-Provider.ID) | Required |                                                                                                          |
| `location`   | query | object                                   | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                     | Description                                    |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| `200`  | object                                                                                                                                                   | Success                                        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                   | InvalidRequestError                            |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                       | UnauthorizedError                              |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                           | ServiceUnavailableError                        |

Operation ID `provider.get`

</details>

## Integration <a href="#tag-integration" id="tag-integration"></a>

Integration discovery and authentication routes.

<details>

<summary>get<code>/api/integration</code>List integrations</summary>

Retrieve available integrations and their authentication methods.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `integration.list`

</details>

<details>

<summary>get<code>/api/integration/{integrationID}</code>Get integration</summary>

Retrieve one integration and its authentication methods.

| Parameter       | In    | Type                                           | Required | Description                                                                                              |
| --------------- | ----- | ---------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID) | Required |                                                                                                          |
| `location`      | query | object                                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                           | Description                                       |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| `200`  | object                                                                                                                                                         | Success                                           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                         | InvalidRequestError                               |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                             | UnauthorizedError                                 |
| `404`  | [IntegrationNotFoundErrorEncoded](api.md#schema-IntegrationNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | IntegrationNotFoundError \| LocationNotFoundError |

Operation ID `integration.get`

</details>

<details>

<summary>post<code>/api/experimental/integration/wellknown</code>Add wellknown integration</summary>

Discover and persist an experimental wellknown integration source.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `204`  | empty                                                                      | \<No Content>         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `experimental.integration.wellknown.add`

</details>

<details>

<summary>post<code>/api/integration/{integrationID}/connect/key</code>Connect with key</summary>

Run a key authentication method and store the resulting credential.

| Parameter       | In    | Type                                           | Required | Description                                                                                              |
| --------------- | ----- | ---------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID) | Required |                                                                                                          |
| `location`      | query | object                                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                           | Description                                       |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| `204`  | empty                                                                                                                                                          | \<No Content>                                     |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                         | InvalidRequestError                               |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                             | UnauthorizedError                                 |
| `404`  | [IntegrationNotFoundErrorEncoded](api.md#schema-IntegrationNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | IntegrationNotFoundError \| LocationNotFoundError |

Operation ID `integration.connect.key`

</details>

<details>

<summary>post<code>/api/integration/{integrationID}/connect/external</code>Connect with external credentials</summary>

Run an external authentication method and store a reference to its credential source.

| Parameter       | In    | Type                                           | Required | Description                                                                                              |
| --------------- | ----- | ---------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID) | Required |                                                                                                          |
| `location`      | query | object                                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                           | Description                                       |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| `204`  | empty                                                                                                                                                          | \<No Content>                                     |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                         | InvalidRequestError                               |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                             | UnauthorizedError                                 |
| `404`  | [IntegrationNotFoundErrorEncoded](api.md#schema-IntegrationNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | IntegrationNotFoundError \| LocationNotFoundError |

Operation ID `integration.connect.external`

</details>

<details>

<summary>post<code>/api/integration/{integrationID}/connect/oauth</code>Begin OAuth connection</summary>

Start an OAuth attempt and return the authorization details.

| Parameter       | In    | Type                                           | Required | Description                                                                                              |
| --------------- | ----- | ---------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID) | Required |                                                                                                          |
| `location`      | query | object                                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `integration.oauth.connect`

</details>

<details>

<summary>get<code>/api/integration/{integrationID}/connect/oauth/{attemptID}</code>Get OAuth attempt status</summary>

Poll the current status of an OAuth attempt.

| Parameter       | In    | Type                                                         | Required | Description                                                                                              |
| --------------- | ----- | ------------------------------------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID)               | Required |                                                                                                          |
| `attemptID`     | path  | [Integration.AttemptID](api.md#schema-Integration.AttemptID) | Required |                                                                                                          |
| `location`      | query | object                                                       | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                                                                                                                             | Description                                                                          |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `200`  | object                                                                                                                                                                                                                                                           | Success                                                                              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                                           | InvalidRequestError                                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                                               | UnauthorizedError                                                                    |
| `404`  | [IntegrationNotFoundErrorEncoded](api.md#schema-IntegrationNotFoundErrorEncoded) \| [IntegrationAttemptNotFoundErrorEncoded](api.md#schema-IntegrationAttemptNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | IntegrationNotFoundError \| IntegrationAttemptNotFoundError \| LocationNotFoundError |

Operation ID `integration.oauth.status`

</details>

<details>

<summary>delete<code>/api/integration/{integrationID}/connect/oauth/{attemptID}</code>Cancel OAuth connection</summary>

Cancel an OAuth attempt and release its resources.

| Parameter       | In    | Type                                                         | Required | Description                                                                                              |
| --------------- | ----- | ------------------------------------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID)               | Required |                                                                                                          |
| `attemptID`     | path  | [Integration.AttemptID](api.md#schema-Integration.AttemptID) | Required |                                                                                                          |
| `location`      | query | object                                                       | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `204`  | empty                                                                      | \<No Content>         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `integration.oauth.cancel`

</details>

<details>

<summary>post<code>/api/integration/{integrationID}/connect/oauth/{attemptID}/complete</code>Complete OAuth connection</summary>

Complete a code-based OAuth attempt and store the resulting credential. For an automatic attempt with \`paste\`, \`code\` is the redirect URL copied from the browser, and the result arrives through the attempt status.

| Parameter       | In    | Type                                                         | Required | Description                                                                                              |
| --------------- | ----- | ------------------------------------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID)               | Required |                                                                                                          |
| `attemptID`     | path  | [Integration.AttemptID](api.md#schema-Integration.AttemptID) | Required |                                                                                                          |
| `location`      | query | object                                                       | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                                                             | Description                                                                          |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `204`  | empty                                                                                                                                                                                                                                                            | \<No Content>                                                                        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                                           | InvalidRequestError                                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                                               | UnauthorizedError                                                                    |
| `404`  | [IntegrationNotFoundErrorEncoded](api.md#schema-IntegrationNotFoundErrorEncoded) \| [IntegrationAttemptNotFoundErrorEncoded](api.md#schema-IntegrationAttemptNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | IntegrationNotFoundError \| IntegrationAttemptNotFoundError \| LocationNotFoundError |

Operation ID `integration.oauth.complete`

</details>

<details>

<summary>post<code>/api/integration/{integrationID}/connect/command</code>Begin command connection</summary>

Start a command authentication attempt.

| Parameter       | In    | Type                                           | Required | Description                                                                                              |
| --------------- | ----- | ---------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID) | Required |                                                                                                          |
| `location`      | query | object                                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                                                           | Description                                                                         |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `200`  | object                                                                                                                                                                                                                                                         | Success                                                                             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                                         | InvalidRequestError                                                                 |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                                             | UnauthorizedError                                                                   |
| `404`  | [IntegrationNotFoundErrorEncoded](api.md#schema-IntegrationNotFoundErrorEncoded) \| [IntegrationMethodNotFoundErrorEncoded](api.md#schema-IntegrationMethodNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | IntegrationNotFoundError \| IntegrationMethodNotFoundError \| LocationNotFoundError |

Operation ID `integration.command.connect`

</details>

<details>

<summary>get<code>/api/integration/{integrationID}/connect/command/{attemptID}</code>Get command attempt status</summary>

Poll the current status and output of a command authentication attempt.

| Parameter       | In    | Type                                                         | Required | Description                                                                                              |
| --------------- | ----- | ------------------------------------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID)               | Required |                                                                                                          |
| `attemptID`     | path  | [Integration.AttemptID](api.md#schema-Integration.AttemptID) | Required |                                                                                                          |
| `location`      | query | object                                                       | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                                                                                                                             | Description                                                                          |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `200`  | object                                                                                                                                                                                                                                                           | Success                                                                              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                                           | InvalidRequestError                                                                  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                                               | UnauthorizedError                                                                    |
| `404`  | [IntegrationNotFoundErrorEncoded](api.md#schema-IntegrationNotFoundErrorEncoded) \| [IntegrationAttemptNotFoundErrorEncoded](api.md#schema-IntegrationAttemptNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | IntegrationNotFoundError \| IntegrationAttemptNotFoundError \| LocationNotFoundError |

Operation ID `integration.command.status`

</details>

<details>

<summary>delete<code>/api/integration/{integrationID}/connect/command/{attemptID}</code>Cancel command connection</summary>

Cancel a command authentication attempt and terminate its process.

| Parameter       | In    | Type                                                         | Required | Description                                                                                              |
| --------------- | ----- | ------------------------------------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `integrationID` | path  | [Integration.ID](api.md#schema-Integration.ID)               | Required |                                                                                                          |
| `attemptID`     | path  | [Integration.AttemptID](api.md#schema-Integration.AttemptID) | Required |                                                                                                          |
| `location`      | query | object                                                       | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `204`  | empty                                                                      | \<No Content>         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `integration.command.cancel`

</details>

## MCP <a href="#tag-mcp" id="tag-mcp"></a>

MCP server and resource routes.

<details>

<summary>get<code>/api/mcp</code>List MCP servers</summary>

Retrieve configured MCP servers and their connection status.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `mcp.list`

</details>

<details>

<summary>put<code>/api/experimental/mcp/{server}</code>Add MCP server</summary>

Add an MCP server at runtime or replace an existing one, connecting it immediately.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `server`   | path  | string | Required |                                                                                                          |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `204`  | empty                                                                      | \<No Content>         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `experimental.mcp.add`

</details>

<details>

<summary>delete<code>/api/experimental/mcp/{server}</code>Remove MCP server</summary>

Stop an MCP server and remove it from the runtime set until restart.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `server`   | path  | string | Required |                                                                                                          |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                       | Description                                     |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| `204`  | empty                                                                                                                                                      | \<No Content>                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                     | InvalidRequestError                             |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                         | UnauthorizedError                               |
| `404`  | [McpServerNotFoundErrorEncoded](api.md#schema-McpServerNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | McpServerNotFoundError \| LocationNotFoundError |

Operation ID `experimental.mcp.remove`

</details>

<details>

<summary>post<code>/api/experimental/mcp/{server}/connect</code>Connect MCP server</summary>

Connect an MCP server at runtime, overriding a disabled configuration until restart.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `server`   | path  | string | Required |                                                                                                          |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                       | Description                                     |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| `204`  | empty                                                                                                                                                      | \<No Content>                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                     | InvalidRequestError                             |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                         | UnauthorizedError                               |
| `404`  | [McpServerNotFoundErrorEncoded](api.md#schema-McpServerNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | McpServerNotFoundError \| LocationNotFoundError |

Operation ID `experimental.mcp.connect`

</details>

<details>

<summary>post<code>/api/experimental/mcp/{server}/disconnect</code>Disconnect MCP server</summary>

Disconnect an MCP server at runtime, removing its tools until reconnected.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `server`   | path  | string | Required |                                                                                                          |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                       | Description                                     |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| `204`  | empty                                                                                                                                                      | \<No Content>                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                     | InvalidRequestError                             |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                         | UnauthorizedError                               |
| `404`  | [McpServerNotFoundErrorEncoded](api.md#schema-McpServerNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | McpServerNotFoundError \| LocationNotFoundError |

Operation ID `experimental.mcp.disconnect`

</details>

<details>

<summary>get<code>/api/mcp/resource</code>List MCP resources</summary>

Retrieve resources and resource templates from connected MCP servers.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `mcp.resource.catalog`

</details>

<details>

<summary>post<code>/api/experimental/mcp/{server}/app/resource</code>Read MCP App resource</summary>

Read a resource of an MCP server for its MCP App's view shown in a Session, such as the view's own ui:// document. Resources other than ui:// ones are asked for as the read\_mcp\_resource tool asks. Requires the mcp\_apps flag. Experimental: may change without compatibility guarantees.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `server`   | path  | string | Required |                                                                                                          |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                                   | Description                                                             |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `200`  | object                                                                                                                                                                                                                                 | Success                                                                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                 | InvalidRequestError                                                     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                     | UnauthorizedError                                                       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                                                                                                           | ForbiddenError                                                          |
| `404`  | [McpServerNotFoundErrorEncoded](api.md#schema-McpServerNotFoundErrorEncoded) \| [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | McpServerNotFoundError \| SessionNotFoundError \| LocationNotFoundError |

Operation ID `experimental.mcp.app.resource`

</details>

<details>

<summary>post<code>/api/experimental/mcp/{server}/app/call</code>Call MCP tool from an MCP App</summary>

Call a tool of an MCP server for its MCP App's view shown in a Session, asking for permission as the model's call of the tool would. Only tools the server lets its app call run; a failed call returns a result with isError. Requires the mcp\_apps flag. Experimental: may change without compatibility guarantees.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `server`   | path  | string | Required |                                                                                                          |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `200`  | object                                                                                                                                                 | Success                                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                           | ForbiddenError                                |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |

Operation ID `experimental.mcp.app.call`

</details>

<details>

<summary>post<code>/api/experimental/client-mcp/token</code>Create client MCP WebSocket token</summary>

Create a short-lived single-use ticket for opening a client MCP WebSocket connection from a browser.

| Parameter           | In     | Type   | Required | Description                                                                                              |
| ------------------- | ------ | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `x-opencode-ticket` | header | string | Optional | Must be 1; requests without it are refused.                                                              |
| `location`          | query  | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `name`              | query  | string | Required | Name of the MCP server the client hosts.                                                                 |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)               | ForbiddenError        |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `experimental.mcp.client.token`

</details>

<details>

<summary>get<code>/api/experimental/client-mcp</code>Attach client MCP server</summary>

Upgrade to a WebSocket over which the client hosts an MCP server named after \`name\`; its tools stay available while the socket is open. One JSON-RPC message per text frame. Experimental: may change without compatibility guarantees.

| Parameter  | In    | Type   | Required | Description                                                                                                          |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location.             |
| `name`     | query | string | Required | Name of the MCP server the client hosts.                                                                             |
| `ticket`   | query | string | Optional | Single-use ticket from experimental.mcp.client.token, which authorizes the connection without the usual credentials. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | boolean                                                                    | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)               | ForbiddenError        |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `experimental.mcp.client`

</details>

## Credential <a href="#tag-credential" id="tag-credential"></a>

<details>

<summary>get<code>/api/credential</code>List credentials</summary>

List every stored integration credential, including its secret value.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `credential.list`

</details>

<details>

<summary>post<code>/api/credential</code>Create credential</summary>

Store an integration credential. It becomes the integration's active credential unless activate is false and the integration already has one. Fails with a conflict when the requested ID already exists, and with an invalid request when an \`integration.connect\` policy denies the integration.

| Request body       | Type                                                           | Required | Description |
| ------------------ | -------------------------------------------------------------- | -------- | ----------- |
| `application/json` | [Credential.CreateInput](api.md#schema-Credential.CreateInput) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)             | ConflictError       |

Operation ID `credential.create`

</details>

<details>

<summary>patch<code>/api/credential/{credentialID}</code>Update credential</summary>

Update a stored credential label.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `credentialID` | path | [Credential.ID](api.md#schema-Credential.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `credential.update`

</details>

<details>

<summary>delete<code>/api/credential/{credentialID}</code>Remove credential</summary>

Remove a stored integration credential.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `credentialID` | path | [Credential.ID](api.md#schema-Credential.ID) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `credential.remove`

</details>

<details>

<summary>post<code>/api/credential/{credentialID}/activate</code>Activate credential</summary>

Activate a stored integration credential.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `credentialID` | path | [Credential.ID](api.md#schema-Credential.ID) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `credential.activate`

</details>

## Project <a href="#tag-project" id="tag-project"></a>

Project routes.

<details>

<summary>get<code>/api/project</code>List projects</summary>

List known projects. Archived projects are excluded unless archived=true.

| Parameter  | In    | Type              | Required | Description                               |
| ---------- | ----- | ----------------- | -------- | ----------------------------------------- |
| `archived` | query | "true" \| "false" | Optional | Set to true to include archived projects. |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | [Project](api.md#schema-Project)\[]                                    | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `project.list`

</details>

<details>

<summary>patch<code>/api/project/{projectID}</code>Update project</summary>

Update the project canonical directory, display metadata, and workspace commands.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `projectID` | path | [Project.ID](api.md#schema-Project.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | [Project](api.md#schema-Project)                                         | Project              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [ProjectNotFoundErrorEncoded](api.md#schema-ProjectNotFoundErrorEncoded) | ProjectNotFoundError |

Operation ID `project.update`

</details>

## Form <a href="#tag-form" id="tag-form"></a>

Location form routes.

<details>

<summary>get<code>/api/form</code>List pending forms</summary>

Retrieve pending forms for a location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `form.list`

</details>

## Permission <a href="#tag-permission" id="tag-permission"></a>

Experimental permission routes.

<details>

<summary>get<code>/api/permission/request</code>List pending permission requests</summary>

Retrieve pending permission requests for a location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `permission.request.list`

</details>

<details>

<summary>get<code>/api/permission/saved</code>List saved permissions</summary>

Retrieve saved permissions, optionally filtered by project.

| Parameter   | In    | Type                                   | Required | Description                                                                                 |
| ----------- | ----- | -------------------------------------- | -------- | ------------------------------------------------------------------------------------------- |
| `projectID` | query | [Project.ID](api.md#schema-Project.ID) | Optional | Project whose saved permissions to list. Defaults to the project of the requested location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `permission.saved.list`

</details>

<details>

<summary>patch<code>/api/permission/saved/{id}</code>Update saved permission</summary>

Change the action or resource of a saved permission. Fails with a conflict when the project already has a saved permission with the same action and resource.

| Parameter | In   | Type                                                   | Required | Description |
| --------- | ---- | ------------------------------------------------------ | -------- | ----------- |
| `id`      | path | [PermissionSaved.ID](api.md#schema-PermissionSaved.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                     | Description                  |
| ------ | ---------------------------------------------------------------------------------------- | ---------------------------- |
| `200`  | object                                                                                   | Success                      |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                   | InvalidRequestError          |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                       | UnauthorizedError            |
| `404`  | [PermissionSavedNotFoundErrorEncoded](api.md#schema-PermissionSavedNotFoundErrorEncoded) | PermissionSavedNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                               | ConflictError                |

Operation ID `permission.saved.update`

</details>

<details>

<summary>delete<code>/api/permission/saved/{id}</code>Remove saved permission</summary>

Remove a saved permission by ID.

| Parameter | In   | Type                                                   | Required | Description |
| --------- | ---- | ------------------------------------------------------ | -------- | ----------- |
| `id`      | path | [PermissionSaved.ID](api.md#schema-PermissionSaved.ID) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `permission.saved.remove`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/permission</code>List session permission requests</summary>

Retrieve pending permission requests owned by a session.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `200`  | object                                                                                                                                                 | Success                                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |

Operation ID `session.permission.list`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/permission</code>Create permission request</summary>

Evaluate and, when approval is required, create a permission request for a session.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `200`  | object                                                                                                                                                 | Success                                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                                                                                             | ConflictError                                 |

Operation ID `session.permission.create`

</details>

<details>

<summary>get<code>/api/session/{sessionID}/permission/{requestID}</code>Get permission request</summary>

Retrieve a pending permission request owned by a session.

| Parameter   | In   | Type                                         | Required | Description |
| ----------- | ---- | -------------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)       | Required |             |
| `requestID` | path | [Permission.ID](api.md#schema-Permission.ID) | Required |             |

| Status | Type                                                                                                                                                                                                                                     | Description                                                              |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| `200`  | object                                                                                                                                                                                                                                   | Success                                                                  |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                   | InvalidRequestError                                                      |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                       | UnauthorizedError                                                        |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [PermissionNotFoundErrorEncoded](api.md#schema-PermissionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| PermissionNotFoundError \| LocationNotFoundError |

Operation ID `session.permission.get`

</details>

<details>

<summary>post<code>/api/session/{sessionID}/permission/{requestID}/reply</code>Reply to pending permission request</summary>

Respond to a pending permission request owned by a session.

| Parameter   | In   | Type                                         | Required | Description |
| ----------- | ---- | -------------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)       | Required |             |
| `requestID` | path | [Permission.ID](api.md#schema-Permission.ID) | Required |             |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                                                                                                                     | Description                                                              |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| `204`  | empty                                                                                                                                                                                                                                    | \<No Content>                                                            |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                   | InvalidRequestError                                                      |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                       | UnauthorizedError                                                        |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [PermissionNotFoundErrorEncoded](api.md#schema-PermissionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| PermissionNotFoundError \| LocationNotFoundError |

Operation ID `session.permission.reply`

</details>

## Filesystem <a href="#tag-filesystem" id="tag-filesystem"></a>

Experimental location-scoped filesystem routes.

<details>

<summary>get<code>/api/fs/read/*</code>Read file</summary>

Stream one file relative to the requested location with ETag, Last-Modified, and single-range HTTP Range support (206 Partial Content, 416 Range Not Satisfiable, and 304 Not Modified; multi-range and malformed Range headers fall back to 200).

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                             | Description                                |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------ |
| `200`  | string\<binary>                                                                                                                                  | Success                                    |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                           | InvalidRequestError                        |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                               | UnauthorizedError                          |
| `404`  | [FileNotFoundErrorEncoded](api.md#schema-FileNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | FileNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                   | ServiceUnavailableError                    |

Operation ID `fs.read`

</details>

<details>

<summary>get<code>/api/fs/list</code>List directory</summary>

List direct children using an absolute path or a path relative to the requested location, including parents and siblings outside its directory. Entry paths remain relative to the requested location; listing does not switch locations.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `path`     | query | string | Optional | An absolute path or a path relative to the requested location. Defaults to the location directory.       |

| Status | Type                                                                                                                                             | Description                                |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------ |
| `200`  | object                                                                                                                                           | Success                                    |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                           | InvalidRequestError                        |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                               | UnauthorizedError                          |
| `404`  | [FileNotFoundErrorEncoded](api.md#schema-FileNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | FileNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                   | ServiceUnavailableError                    |

Operation ID `fs.list`

</details>

<details>

<summary>get<code>/api/fs/find</code>Find files</summary>

Find recursively ranked filesystem entries relative to the requested location.

| Parameter  | In    | Type                  | Required | Description                                                                                              |
| ---------- | ----- | --------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object                | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `query`    | query | string                | Required |                                                                                                          |
| `type`     | query | "file" \| "directory" | Optional |                                                                                                          |
| `limit`    | query | string                | Optional |                                                                                                          |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `fs.find`

</details>

<details>

<summary>post<code>/api/experimental/fs/write</code>Write file</summary>

Write the raw request body to an absolute path or a path relative to the requested location, creating parent directories, and return the resolved absolute path. Unlike read, the target is not confined to the location. Experimental: may change without compatibility guarantees.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `path`     | query | string | Required | An absolute path or a path relative to the requested location. Missing parent directories are created.   |

| Request body               | Type            | Required | Description |
| -------------------------- | --------------- | -------- | ----------- |
| `application/octet-stream` | string\<binary> | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.fs.write`

</details>

<details>

<summary>post<code>/api/experimental/fs/watch</code>Watch file</summary>

Watch one file relative to the requested location for 24 hours, publishing filesystem.changed on that location when it changes. Watching an already watched file resets its expiry. Paths follow read confinement. Experimental: may change without compatibility guarantees.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                             | Description                                |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------ |
| `204`  | empty                                                                                                                                            | \<No Content>                              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                           | InvalidRequestError                        |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                               | UnauthorizedError                          |
| `404`  | [FileNotFoundErrorEncoded](api.md#schema-FileNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | FileNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                   | ServiceUnavailableError                    |

Operation ID `experimental.fs.watch`

</details>

<details>

<summary>delete<code>/api/experimental/fs/watch</code>Unwatch file</summary>

Stop watching one file relative to the requested location. Experimental: may change without compatibility guarantees.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `204`  | empty                                                                      | \<No Content>         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `experimental.fs.unwatch`

</details>

## Command <a href="#tag-command" id="tag-command"></a>

Experimental command routes.

<details>

<summary>get<code>/api/command</code>List commands</summary>

Retrieve currently registered commands.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `command.list`

</details>

## Skill <a href="#tag-skill" id="tag-skill"></a>

Experimental skill routes.

<details>

<summary>get<code>/api/skill</code>List skills</summary>

Retrieve currently registered skills.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `skill.list`

</details>

## Experimental <a href="#tag-experimental" id="tag-experimental"></a>

<details>

<summary>get<code>/api/experimental/skill/{skillID}/file/*</code>Read skill file</summary>

Read one file of a skill, loading it when the skill serves it on demand. SKILL.md returns the body without frontmatter. Experimental: may change without compatibility guarantees.

| Parameter  | In    | Type                               | Required | Description                                                                                              |
| ---------- | ----- | ---------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `skillID`  | path  | [Skill.ID](api.md#schema-Skill.ID) | Required |                                                                                                          |
| `location` | query | object                             | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                                                                                     | Description                                                      |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------- |
| `200`  | string\<binary>                                                                                                                                                                                                          | Success                                                          |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                   | InvalidRequestError                                              |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                       | UnauthorizedError                                                |
| `404`  | [SkillNotFoundErrorEncoded](api.md#schema-SkillNotFoundErrorEncoded) \| [FileNotFoundErrorEncoded](api.md#schema-FileNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SkillNotFoundError \| FileNotFoundError \| LocationNotFoundError |
| `502`  | [SkillLoadErrorEncoded](api.md#schema-SkillLoadErrorEncoded)                                                                                                                                                             | SkillLoadError                                                   |

Operation ID `experimental.skill.file`

</details>

<details>

<summary>get<code>/api/experimental/media/{hash}</code>Read media blob</summary>

Read a content-addressed media blob by SHA-256 hash with immutable Cache-Control, ETag, and 304 Not Modified support. Only blobs a stored message or inbox item still references are served. Experimental: may change without compatibility guarantees.

| Parameter | In   | Type                                 | Required | Description |
| --------- | ---- | ------------------------------------ | -------- | ----------- |
| `hash`    | path | [MediaHash](api.md#schema-MediaHash) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | string\<binary>                                                        | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `404`  | [FileNotFoundErrorEncoded](api.md#schema-FileNotFoundErrorEncoded)     | FileNotFoundError   |

Operation ID `experimental.media.get`

</details>

<details>

<summary>get<code>/api/experimental/blob</code>List blobs</summary>

List stored blobs newest first, one session's or every blob, or those whose mime type starts with a prefix. Use cursor.next or cursor.previous to move through the pages. Experimental: may change without compatibility guarantees.

| Parameter   | In    | Type                                             | Required | Description                                                                                                                            |
| ----------- | ----- | ------------------------------------------------ | -------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `sessionID` | query | [Session.ID](api.md#schema-Session.ID)           | Optional | Only blobs made in this session.                                                                                                       |
| `mime`      | query | string                                           | Optional | Only blobs whose mime type starts with this, matched case-sensitively: video/ for every video, image/png for PNGs.                     |
| `limit`     | query | string                                           | Optional | Maximum number of blobs to return. Defaults to 50.                                                                                     |
| `cursor`    | query | [Blob.ListCursor](api.md#schema-Blob.ListCursor) | Optional | Opaque cursor from a previous page's cursor.next or cursor.previous. It carries that page's filter, so sessionID and mime are ignored. |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | [Blob.ListResponse](api.md#schema-Blob.ListResponse)                                                                                           | Blob.ListResponse                         |
| `400`  | [InvalidCursorErrorEncoded](api.md#schema-InvalidCursorErrorEncoded) \| [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidCursorError \| InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |

Operation ID `experimental.blob.list`

</details>

<details>

<summary>post<code>/api/experimental/blob</code>Create blob</summary>

Store the raw request body as a new blob. Its type is read from its first bytes, falling back to the request's content-type; an image's or video's size and a video's length are read from its headers. Experimental: may change without compatibility guarantees.

| Parameter   | In    | Type                                   | Required | Description                                                                           |
| ----------- | ----- | -------------------------------------- | -------- | ------------------------------------------------------------------------------------- |
| `name`      | query | string                                 | Optional | A display name, such as the file name.                                                |
| `sessionID` | query | [Session.ID](api.md#schema-Session.ID) | Optional | The session the blob belongs with. A label only: deleting the session keeps the blob. |

| Request body               | Type            | Required | Description |
| -------------------------- | --------------- | -------- | ----------- |
| `application/octet-stream` | string\<binary> | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded)       | SessionNotFoundError    |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.blob.create`

</details>

<details>

<summary>get<code>/api/experimental/blob/{blobID}</code>Get blob</summary>

Read a stored blob's info. Its bytes are at /content. Experimental: may change without compatibility guarantees.

| Parameter | In   | Type                             | Required | Description |
| --------- | ---- | -------------------------------- | -------- | ----------- |
| `blobID`  | path | [Blob.ID](api.md#schema-Blob.ID) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `404`  | [BlobNotFoundErrorEncoded](api.md#schema-BlobNotFoundErrorEncoded)     | BlobNotFoundError   |

Operation ID `experimental.blob.get`

</details>

<details>

<summary>patch<code>/api/experimental/blob/{blobID}</code>Update blob</summary>

Change a blob's name or metadata. Its bytes, and what was read from them, never change. Experimental: may change without compatibility guarantees.

| Parameter | In   | Type                             | Required | Description |
| --------- | ---- | -------------------------------- | -------- | ----------- |
| `blobID`  | path | [Blob.ID](api.md#schema-Blob.ID) | Required |             |

| Request body       | Type                                                   | Required | Description |
| ------------------ | ------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Blob.UpdatePayload](api.md#schema-Blob.UpdatePayload) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `404`  | [BlobNotFoundErrorEncoded](api.md#schema-BlobNotFoundErrorEncoded)     | BlobNotFoundError   |

Operation ID `experimental.blob.update`

</details>

<details>

<summary>delete<code>/api/experimental/blob/{blobID}</code>Delete blob</summary>

Delete a blob and its bytes. Returns 409 if it is still referenced by a session. Experimental: may change without compatibility guarantees.

| Parameter | In   | Type                             | Required | Description |
| --------- | ---- | -------------------------------- | -------- | ----------- |
| `blobID`  | path | [Blob.ID](api.md#schema-Blob.ID) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `404`  | [BlobNotFoundErrorEncoded](api.md#schema-BlobNotFoundErrorEncoded)     | BlobNotFoundError   |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)             | ConflictError       |

Operation ID `experimental.blob.remove`

</details>

<details>

<summary>get<code>/api/experimental/blob/{blobID}/content</code>Read blob content</summary>

Stream a stored blob's bytes, such as a generated video, with single byte Range, ETag and 304 Not Modified support. Experimental: may change without compatibility guarantees.

| Parameter | In   | Type                             | Required | Description |
| --------- | ---- | -------------------------------- | -------- | ----------- |
| `blobID`  | path | [Blob.ID](api.md#schema-Blob.ID) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | string\<binary>                                                        | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `404`  | [BlobNotFoundErrorEncoded](api.md#schema-BlobNotFoundErrorEncoded)     | BlobNotFoundError   |

Operation ID `experimental.blob.content`

</details>

<details>

<summary>get<code>/api/experimental/browser/tunnel</code>Open a browser attachment binary stream tunnel</summary>

Upgrade to a binary WebSocket carrying multiplexed TCP streams for one live desktop browser attachment. Requires a short-lived, single-use attachment-bound ticket in the x-opencode-browser-ticket header minted through authenticated browser RPC. Never accepts a session ID or browser cookie alone. Experimental: may change without compatibility guarantees.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | boolean                                                                | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)           | ForbiddenError      |

Operation ID `experimental.browser.tunnel`

</details>

<details>

<summary>get<code>/api/experimental/automation</code>List automations</summary>

List automations, oldest first. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter   | In    | Type                                   | Required | Description                                               |
| ----------- | ----- | -------------------------------------- | -------- | --------------------------------------------------------- |
| `sessionID` | query | [Session.ID](api.md#schema-Session.ID) | Optional | Only automations created by this Session.                 |
| `directory` | query | string                                 | Optional | Only automations in the project that owns this directory. |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)             | ForbiddenError       |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `experimental.automation.list`

</details>

<details>

<summary>post<code>/api/experimental/automation</code>Create automation</summary>

Create an automation that sends a prompt, runs a Code Mode program, or runs a shell command at a time, every interval, or on a cron. Creating an MCP event watch requires the automation\_create tool in a local session; a session ID over HTTP is not a watch authorization. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Request body       | Type                                                               | Required | Description |
| ------------------ | ------------------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Automation.CreatePayload](api.md#schema-Automation.CreatePayload) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)             | ForbiddenError       |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `experimental.automation.create`

</details>

<details>

<summary>get<code>/api/experimental/automation/{automationID}</code>Get automation</summary>

Read one automation. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `automationID` | path | [Automation.ID](api.md#schema-Automation.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [AutomationNotFoundErrorEncoded](api.md#schema-AutomationNotFoundErrorEncoded) | AutomationNotFoundError |

Operation ID `experimental.automation.get`

</details>

<details>

<summary>patch<code>/api/experimental/automation/{automationID}</code>Update automation</summary>

Update an automation in place, keeping its id, session, run count, and omitted fields. A new trigger or expires reactivates a done automation (a paused one stays paused), and runs in progress finish with the old settings. Updating an MCP event watch requires the automation\_update tool in a local session. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `automationID` | path | [Automation.ID](api.md#schema-Automation.ID) | Required |             |

| Request body       | Type                                                               | Required | Description |
| ------------------ | ------------------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Automation.UpdatePayload](api.md#schema-Automation.UpdatePayload) | Required |             |

| Status | Type                                                                                                                                                       | Description                                     |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| `200`  | object                                                                                                                                                     | Success                                         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                     | InvalidRequestError                             |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                         | UnauthorizedError                               |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                               | ForbiddenError                                  |
| `404`  | [AutomationNotFoundErrorEncoded](api.md#schema-AutomationNotFoundErrorEncoded) \| [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | AutomationNotFoundError \| SessionNotFoundError |

Operation ID `experimental.automation.update`

</details>

<details>

<summary>delete<code>/api/experimental/automation/{automationID}</code>Delete automation</summary>

Delete an automation. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `automationID` | path | [Automation.ID](api.md#schema-Automation.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `204`  | empty                                                                          | \<No Content>           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [AutomationNotFoundErrorEncoded](api.md#schema-AutomationNotFoundErrorEncoded) | AutomationNotFoundError |

Operation ID `experimental.automation.delete`

</details>

<details>

<summary>post<code>/api/experimental/automation/{automationID}/pause</code>Pause automation</summary>

Stop an automation from running until it is resumed. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `automationID` | path | [Automation.ID](api.md#schema-Automation.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [AutomationNotFoundErrorEncoded](api.md#schema-AutomationNotFoundErrorEncoded) | AutomationNotFoundError |

Operation ID `experimental.automation.pause`

</details>

<details>

<summary>post<code>/api/experimental/automation/{automationID}/resume</code>Resume automation</summary>

Resume a paused automation. A missed \`at\` runs once; repeating timers resume at their next slot. Event watches request replay from their saved cursor. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `automationID` | path | [Automation.ID](api.md#schema-Automation.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [AutomationNotFoundErrorEncoded](api.md#schema-AutomationNotFoundErrorEncoded) | AutomationNotFoundError |

Operation ID `experimental.automation.resume`

</details>

<details>

<summary>post<code>/api/experimental/automation/{automationID}/run</code>Run automation now</summary>

Run an active timer automation once now. Its schedule stays as it was, so it still runs at its next slot. Event automations run only when their event arrives. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter      | In   | Type                                         | Required | Description |
| -------------- | ---- | -------------------------------------------- | -------- | ----------- |
| `automationID` | path | [Automation.ID](api.md#schema-Automation.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [AutomationNotFoundErrorEncoded](api.md#schema-AutomationNotFoundErrorEncoded) | AutomationNotFoundError |

Operation ID `experimental.automation.run`

</details>

<details>

<summary>get<code>/api/experimental/artifacts/providers</code>List artifact providers</summary>

Return active artifact providers and default. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.artifacts.providers`

</details>

<details>

<summary>get<code>/api/experimental/artifacts</code>List artifacts</summary>

List published artifacts, newest update first. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter   | In    | Type                                   | Required | Description                                                                                              |
| ----------- | ----- | -------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `location`  | query | object                                 | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `sessionID` | query | [Session.ID](api.md#schema-Session.ID) | Optional |                                                                                                          |
| `provider`  | query | string                                 | Optional |                                                                                                          |

| Status | Type                                                                                                                                                   | Description                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `200`  | object                                                                                                                                                 | Success                                       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                 | InvalidRequestError                           |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                     | UnauthorizedError                             |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                           | ForbiddenError                                |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | SessionNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                         | ServiceUnavailableError                       |

Operation ID `experimental.artifacts.list`

</details>

<details>

<summary>post<code>/api/experimental/artifacts</code>Create artifact</summary>

Publish a new artifact through the selected or default artifact provider. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type                                                       | Required | Description |
| ------------------ | ---------------------------------------------------------- | -------- | ----------- |
| `application/json` | [Artifact.CreateInput](api.md#schema-Artifact.CreateInput) | Required |             |

| Status | Type                                                                                                                                                                                                                                 | Description                                                            |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------- |
| `200`  | object                                                                                                                                                                                                                               | Success                                                                |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                               | InvalidRequestError                                                    |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                   | UnauthorizedError                                                      |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                                                                                                         | ForbiddenError                                                         |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| SessionNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                       | ServiceUnavailableError                                                |

Operation ID `experimental.artifacts.create`

</details>

<details>

<summary>get<code>/api/experimental/artifacts/{artifactID}</code>Read artifact</summary>

Read an artifact's metadata and file contents. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter    | In    | Type                                     | Required | Description                                                                                              |
| ------------ | ----- | ---------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `artifactID` | path  | [Artifact.ID](api.md#schema-Artifact.ID) | Required |                                                                                                          |
| `location`   | query | object                                   | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                                                                                                   | Description                                                             |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `200`  | object                                                                                                                                                                                                                                 | Success                                                                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                 | InvalidRequestError                                                     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                     | UnauthorizedError                                                       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                                                                                                           | ForbiddenError                                                          |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ArtifactNotFoundErrorEncoded](api.md#schema-ArtifactNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ArtifactNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                         | ServiceUnavailableError                                                 |

Operation ID `experimental.artifacts.get`

</details>

<details>

<summary>patch<code>/api/experimental/artifacts/{artifactID}</code>Update artifact</summary>

Replace an artifact's files at the same ID and URL. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter    | In    | Type                                     | Required | Description                                                                                              |
| ------------ | ----- | ---------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `artifactID` | path  | [Artifact.ID](api.md#schema-Artifact.ID) | Required |                                                                                                          |
| `location`   | query | object                                   | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type                                                       | Required | Description |
| ------------------ | ---------------------------------------------------------- | -------- | ----------- |
| `application/json` | [Artifact.UpdateInput](api.md#schema-Artifact.UpdateInput) | Required |             |

| Status | Type                                                                                                                                                                                                                                                                                                               | Description                                                                                     |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| `200`  | object                                                                                                                                                                                                                                                                                                             | Success                                                                                         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                                                                                             | InvalidRequestError                                                                             |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                                                                                                 | UnauthorizedError                                                                               |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                                                                                                                                                                                       | ForbiddenError                                                                                  |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) \| [ArtifactNotFoundErrorEncoded](api.md#schema-ArtifactNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| SessionNotFoundError \| ArtifactNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                                                                                                     | ServiceUnavailableError                                                                         |

Operation ID `experimental.artifacts.update`

</details>

<details>

<summary>delete<code>/api/experimental/artifacts/{artifactID}</code>Delete artifact</summary>

Remove an artifact and its stored files. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter    | In    | Type                                     | Required | Description                                                                                              |
| ------------ | ----- | ---------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `artifactID` | path  | [Artifact.ID](api.md#schema-Artifact.ID) | Required |                                                                                                          |
| `location`   | query | object                                   | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                                                                                                   | Description                                                             |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `204`  | empty                                                                                                                                                                                                                                  | \<No Content>                                                           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                                 | InvalidRequestError                                                     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                                     | UnauthorizedError                                                       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                                                                                                           | ForbiddenError                                                          |
| `404`  | [ProviderNotFoundErrorEncoded](api.md#schema-ProviderNotFoundErrorEncoded) \| [ArtifactNotFoundErrorEncoded](api.md#schema-ArtifactNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ProviderNotFoundError \| ArtifactNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                         | ServiceUnavailableError                                                 |

Operation ID `experimental.artifacts.delete`

</details>

<details>

<summary>get<code>/api/experimental/artifacts/{artifactID}/view/*</code>View local artifact</summary>

Serve HTML and static files from the local provider. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter    | In    | Type                                     | Required | Description                                                                                              |
| ------------ | ----- | ---------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `artifactID` | path  | [Artifact.ID](api.md#schema-Artifact.ID) | Required |                                                                                                          |
| `location`   | query | object                                   | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                                                                                                           | Description                                                         |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------- |
| `200`  | string\<binary>                                                                                                                                                                                                                | Success                                                             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                                                                                                         | InvalidRequestError                                                 |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                                                                                             | UnauthorizedError                                                   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                                                                                                   | ForbiddenError                                                      |
| `404`  | [FileNotFoundErrorEncoded](api.md#schema-FileNotFoundErrorEncoded) \| [ArtifactNotFoundErrorEncoded](api.md#schema-ArtifactNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | FileNotFoundError \| ArtifactNotFoundError \| LocationNotFoundError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                                                                                                 | ServiceUnavailableError                                             |

Operation ID `experimental.artifacts.view`

</details>

<details>

<summary>get<code>/api/experimental/secret</code>List environment secrets</summary>

List stored environment secret metadata (names, scopes, timestamps). Secret values are never returned. Experimental: may change without compatibility guarantees.

| Parameter   | In    | Type                                             | Required | Description                                                                     |
| ----------- | ----- | ------------------------------------------------ | -------- | ------------------------------------------------------------------------------- |
| `projectID` | query | [Project.ID](api.md#schema-Project.ID)           | Optional | Optional project ID to include project-scoped secrets alongside global secrets. |
| `scope`     | query | [EnvSecret.Scope](api.md#schema-EnvSecret.Scope) | Optional | Optional scope filter: global or project.                                       |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)           | ForbiddenError      |

Operation ID `experimental.secret.list`

</details>

<details>

<summary>put<code>/api/experimental/secret</code>Set environment secret</summary>

Create or rotate a write-only environment secret in global or project scope. Experimental: may change without compatibility guarantees.

| Request body       | Type                                                   | Required | Description |
| ------------------ | ------------------------------------------------------ | -------- | ----------- |
| `application/json` | [EnvSecret.SetInput](api.md#schema-EnvSecret.SetInput) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)           | ForbiddenError      |

Operation ID `experimental.secret.set`

</details>

<details>

<summary>delete<code>/api/experimental/secret</code>Remove environment secret</summary>

Delete a stored environment secret by name and scope. Experimental: may change without compatibility guarantees.

| Parameter   | In    | Type                                             | Required | Description |
| ----------- | ----- | ------------------------------------------------ | -------- | ----------- |
| `name`      | query | [EnvSecret.Name](api.md#schema-EnvSecret.Name)   | Required |             |
| `scope`     | query | [EnvSecret.Scope](api.md#schema-EnvSecret.Scope) | Required |             |
| `projectID` | query | [Project.ID](api.md#schema-Project.ID)           | Optional |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)           | ForbiddenError      |

Operation ID `experimental.secret.remove`

</details>

<details>

<summary>get<code>/api/experimental/job</code>List background jobs</summary>

List active and unconsumed background jobs, optionally filtered by owning session, descendants, or kind. Experimental: may change without compatibility guarantees.

| Parameter     | In    | Type                                   | Required | Description                                                                                      |
| ------------- | ----- | -------------------------------------- | -------- | ------------------------------------------------------------------------------------------------ |
| `sessionID`   | query | [Session.ID](api.md#schema-Session.ID) | Optional | Filter to background jobs owned by this session.                                                 |
| `kind`        | query | [Job.Kind](api.md#schema-Job.Kind)     | Optional | Filter by background job kind.                                                                   |
| `status`      | query | [Job.Status](api.md#schema-Job.Status) | Optional | Filter by job status (running, completed, error, or cancelled).                                  |
| `descendants` | query | "true" \| "false"                      | Optional | When sessionID is set, also include background jobs owned by child and nested subagent sessions. |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [SessionNotFoundErrorEncoded](api.md#schema-SessionNotFoundErrorEncoded) | SessionNotFoundError |

Operation ID `experimental.job.list`

</details>

<details>

<summary>post<code>/api/experimental/job/{id}/cancel</code>Cancel background job</summary>

Cancel a running background job, interrupting the work it started. Cancelling a job that already finished does nothing. With quiet=true, no cancellation notice is queued because the caller reports it itself. Experimental: may change without compatibility guarantees.

| Parameter | In    | Type              | Required | Description                                                                                   |
| --------- | ----- | ----------------- | -------- | --------------------------------------------------------------------------------------------- |
| `id`      | path  | string            | Required |                                                                                               |
| `quiet`   | query | "true" \| "false" | Optional | When true, cancel without queuing a cancellation notice because the caller reports it itself. |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.job.cancel`

</details>

<details>

<summary>get<code>/api/experimental/machine/link</code>Connect a machine</summary>

Upgrade to a WebSocket that carries a machine's link to this server: binary messages only, each at most 65,535 bytes. It takes no server password. The link's own handshake, which starts with the machine's first message, is the only way in: it admits a key this server has paired or a valid join string, and closes the socket on anything else without saying why. Behind the machines flag; without it the route does not exist. Experimental: may change without compatibility guarantees.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | boolean                                                                | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.machine.link`

</details>

<details>

<summary>get<code>/api/experimental/machine</code>List machines</summary>

List known machines and the status of each. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)           | ForbiddenError      |

Operation ID `experimental.machine.list`

</details>

<details>

<summary>post<code>/api/experimental/machine</code>Add or invite a machine</summary>

Add a machine by name if it does not exist, then create a single-use join string carrying the given reach addresses. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Request body       | Type                                                   | Required | Description |
| ------------------ | ------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Machine.AddPayload](api.md#schema-Machine.AddPayload) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | object                                                                   | Success              |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)             | ForbiddenError       |
| `404`  | [MachineNotFoundErrorEncoded](api.md#schema-MachineNotFoundErrorEncoded) | MachineNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)               | ConflictError        |

Operation ID `experimental.machine.add`

</details>

<details>

<summary>delete<code>/api/experimental/machine/{name}</code>Remove a machine</summary>

Forget a machine by name, closing any live link and revoking its key. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In   | Type   | Required | Description |
| --------- | ---- | ------ | -------- | ----------- |
| `name`    | path | string | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `204`  | empty                                                                    | \<No Content>        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)             | ForbiddenError       |
| `404`  | [MachineNotFoundErrorEncoded](api.md#schema-MachineNotFoundErrorEncoded) | MachineNotFoundError |

Operation ID `experimental.machine.remove`

</details>

<details>

<summary>post<code>/api/experimental/machine/{name}/update</code>Update a machine's worker</summary>

Ask an online machine's worker to update itself to a version, fetched and verified from its own update source, and return its first answer. \`drain\` (the default) waits for running commands and port forwards to finish; \`force\` stops them. The machine lists the new version once it reconnects. An invalid version is a 400 InvalidRequestError, a worker that refuses is a 409 ConflictError, and an offline machine or one that does not answer is a 503 ServiceUnavailableError. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In   | Type   | Required | Description |
| --------- | ---- | ------ | -------- | ----------- |
| `name`    | path | string | Required |             |

| Request body       | Type                                                         | Required | Description |
| ------------------ | ------------------------------------------------------------ | -------- | ----------- |
| `application/json` | [Machine.UpdatePayload](api.md#schema-Machine.UpdatePayload) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [MachineNotFoundErrorEncoded](api.md#schema-MachineNotFoundErrorEncoded)       | MachineNotFoundError    |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                     | ConflictError           |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.machine.update`

</details>

<details>

<summary>post<code>/api/experimental/machine/file/ticket</code>Create a machine file URL</summary>

Create a read URL for one machine path that media elements can load without credentials. With a server password it carries a ticket valid for an hour, across any number of range requests, for that exact path only; changing the password revokes it. A path that is not a machine path is a 400 InvalidRequestError; the machine need not be online. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In    | Type   | Required | Description                                                                                                                                         |
| --------- | ----- | ------ | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `path`    | query | string | Required | A machine or workspace path, absolute or from its home: \`gpu:/work/a.png\`, \`gpu:\~/a.png\`, \`win:C:/Users/a.png\`, \`wrk\_…:/workspace/a.png\`. |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)           | ForbiddenError      |

Operation ID `experimental.machine.file.ticket`

</details>

<details>

<summary>get<code>/api/experimental/machine/file/read</code>Read a machine file</summary>

Stream one file on a paired machine or in a workspace with the same ETag, Last-Modified and single-range support as fs.read. A workspace is woken by the read. A relative path is a 400 InvalidRequestError, a ticket that is invalid, expired or for another path a 401 UnauthorizedError, a file the machine may not open a 403 ForbiddenError, an unknown machine or workspace or a missing file a 404, any other refusal by the machine a 409 ConflictError with its reason, and an offline machine or a workspace that cannot be woken a 503 ServiceUnavailableError. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In    | Type   | Required | Description                                                                                                                                         |
| --------- | ----- | ------ | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `path`    | query | string | Required | A machine or workspace path, absolute or from its home: \`gpu:/work/a.png\`, \`gpu:\~/a.png\`, \`win:C:/Users/a.png\`, \`wrk\_…:/workspace/a.png\`. |
| `ticket`  | query | string | Optional | A ticket from experimental.machine.file.ticket for this exact path, which authorizes the read without the usual credentials.                        |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | string\<binary>                                                                                                                                | Success                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                         | InvalidRequestError                       |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                   | ForbiddenError                            |
| `404`  | [MachineNotFoundErrorEncoded](api.md#schema-MachineNotFoundErrorEncoded) \| [FileNotFoundErrorEncoded](api.md#schema-FileNotFoundErrorEncoded) | MachineNotFoundError \| FileNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                                                                                     | ConflictError                             |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                 | ServiceUnavailableError                   |

Operation ID `experimental.machine.file.read`

</details>

<details>

<summary>get<code>/api/experimental/machine/file/list</code>List a machine directory</summary>

List the files and directories directly in a directory on a paired machine or in a workspace, directories first. A symlink is listed as what it points to, and a dangling one is left out. Errors as in file.read. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In    | Type   | Required | Description                                                                                                                                         |
| --------- | ----- | ------ | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `path`    | query | string | Required | A machine or workspace path, absolute or from its home: \`gpu:/work/a.png\`, \`gpu:\~/a.png\`, \`win:C:/Users/a.png\`, \`wrk\_…:/workspace/a.png\`. |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | object                                                                                                                                         | Success                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                         | InvalidRequestError                       |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                   | ForbiddenError                            |
| `404`  | [MachineNotFoundErrorEncoded](api.md#schema-MachineNotFoundErrorEncoded) \| [FileNotFoundErrorEncoded](api.md#schema-FileNotFoundErrorEncoded) | MachineNotFoundError \| FileNotFoundError |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                                                                                     | ConflictError                             |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)                                                                 | ServiceUnavailableError                   |

Operation ID `experimental.machine.file.list`

</details>

<details>

<summary>get<code>/api/experimental/push</code>Get push settings</summary>

List the registered phones with their choices, bells and pauses, the server-wide pause and the shared session bells. Never returns callback URLs or keys. Experimental: may change without compatibility guarantees.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.push.get`

</details>

<details>

<summary>put<code>/api/experimental/push/device/{deviceID}</code>Register a phone</summary>

Register or renew a phone's relay callback URL and public key, and answer with the server's public key for it. Keeps the phone's pause, session bells and, unless given, its level. Experimental: may change without compatibility guarantees.

| Parameter  | In   | Type                                         | Required | Description |
| ---------- | ---- | -------------------------------------------- | -------- | ----------- |
| `deviceID` | path | [Push.DeviceID](api.md#schema-Push.DeviceID) | Required |             |

| Request body       | Type                                         | Required | Description |
| ------------------ | -------------------------------------------- | -------- | ----------- |
| `application/json` | [Push.Register](api.md#schema-Push.Register) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.push.device.register`

</details>

<details>

<summary>patch<code>/api/experimental/push/device/{deviceID}</code>Update a phone</summary>

Pause or resume notifications to one phone, or change the level it gets by default. Experimental: may change without compatibility guarantees.

| Parameter  | In   | Type                                         | Required | Description |
| ---------- | ---- | -------------------------------------------- | -------- | ----------- |
| `deviceID` | path | [Push.DeviceID](api.md#schema-Push.DeviceID) | Required |             |

| Request body       | Type                                               | Required | Description |
| ------------------ | -------------------------------------------------- | -------- | ----------- |
| `application/json` | [Push.DevicePatch](api.md#schema-Push.DevicePatch) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [PushDeviceNotFoundErrorEncoded](api.md#schema-PushDeviceNotFoundErrorEncoded) | PushDeviceNotFoundError |

Operation ID `experimental.push.device.update`

</details>

<details>

<summary>delete<code>/api/experimental/push/device/{deviceID}</code>Remove a phone</summary>

Stop sending notifications to a phone. Experimental: may change without compatibility guarantees.

| Parameter  | In   | Type                                         | Required | Description |
| ---------- | ---- | -------------------------------------------- | -------- | ----------- |
| `deviceID` | path | [Push.DeviceID](api.md#schema-Push.DeviceID) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.push.device.remove`

</details>

<details>

<summary>put<code>/api/experimental/push/device/{deviceID}/session/{sessionID}</code>Set a phone's session bell</summary>

Choose what one phone gets for one session. Experimental: may change without compatibility guarantees.

| Parameter   | In   | Type                                         | Required | Description |
| ----------- | ---- | -------------------------------------------- | -------- | ----------- |
| `deviceID`  | path | [Push.DeviceID](api.md#schema-Push.DeviceID) | Required |             |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)       | Required |             |

| Request body       | Type                                 | Required | Description |
| ------------------ | ------------------------------------ | -------- | ----------- |
| `application/json` | [Push.Bell](api.md#schema-Push.Bell) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [PushDeviceNotFoundErrorEncoded](api.md#schema-PushDeviceNotFoundErrorEncoded) | PushDeviceNotFoundError |

Operation ID `experimental.push.device.session.set`

</details>

<details>

<summary>delete<code>/api/experimental/push/device/{deviceID}/session/{sessionID}</code>Clear a phone's session bell</summary>

Let one phone follow the shared bell or its default for one session again. Experimental: may change without compatibility guarantees.

| Parameter   | In   | Type                                         | Required | Description |
| ----------- | ---- | -------------------------------------------- | -------- | ----------- |
| `deviceID`  | path | [Push.DeviceID](api.md#schema-Push.DeviceID) | Required |             |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID)       | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `204`  | empty                                                                          | \<No Content>           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [PushDeviceNotFoundErrorEncoded](api.md#schema-PushDeviceNotFoundErrorEncoded) | PushDeviceNotFoundError |

Operation ID `experimental.push.device.session.remove`

</details>

<details>

<summary>put<code>/api/experimental/push/session/{sessionID}</code>Set a session bell</summary>

Choose what every phone gets for one session. Experimental: may change without compatibility guarantees.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type                                 | Required | Description |
| ------------------ | ------------------------------------ | -------- | ----------- |
| `application/json` | [Push.Bell](api.md#schema-Push.Bell) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.push.session.set`

</details>

<details>

<summary>delete<code>/api/experimental/push/session/{sessionID}</code>Clear a session bell</summary>

Let every phone follow its default for one session again. Experimental: may change without compatibility guarantees.

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.push.session.remove`

</details>

<details>

<summary>put<code>/api/experimental/push/settings</code>Pause all notifications</summary>

Pause or resume notifications to every phone. Experimental: may change without compatibility guarantees.

| Request body       | Type                                         | Required | Description |
| ------------------ | -------------------------------------------- | -------- | ----------- |
| `application/json` | [Push.Settings](api.md#schema-Push.Settings) | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.push.settings.set`

</details>

<details>

<summary>post<code>/api/experimental/space/write</code>Write values</summary>

Commit 1 to 1024 changes, across any spaces, in one transaction, their values at most 1 MiB of UTF-8 in total. A string value sets the space's key, replacing any previous value; null deletes it, and deleting an unset key changes nothing. In request order, each change that changes a key takes its space's next revision and goes to that space's subscribers as its own experimental.space.updated or experimental.space.deleted event, so a key that appears twice keeps its last value. Values are client-defined, such as JSON text, and sent back unchanged. Returns each space's revision after the write, in the order the spaces first appear. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a \`next\` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.space.write`

</details>

<details>

<summary>post<code>/api/experimental/space/sync</code>Sync spaces</summary>

Read one page for each of 1 to 100 distinct spaces, in request order, with at most 500 keys across all pages: a snapshot page, or a delta of the keys changed and deleted since the cursor. A delta whose deletions were purged comes back as a snapshot. Apply a delta page at once; apply a snapshot page's entries at once, and remove the keys none of the snapshot's pages held after its last one, the page without \`next\` or the one before a delta. Once the 500 keys are used up, the remaining spaces get no page: sync them again with the same cursor, together with the \`next\` of the pages that have one. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a \`next\` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.space.sync`

</details>

<details>

<summary>post<code>/api/experimental/space/subscribe</code>Subscribe stream</summary>

Send 1 to 100 distinct spaces' changes to an open event stream, replacing any earlier subscription of those spaces on it: first the changes since each cursor as experimental.space.updated and experimental.space.deleted events in revision order, then every later change the same way, none missed or repeated. The catch-ups read at most 500 changes together, in request order: a space whose changes do not fit what is left, every space after they are used up, and one whose cursor is unusable get experimental.space.resync instead. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a \`next\` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.space.subscribe`

</details>

<details>

<summary>post<code>/api/experimental/space/unsubscribe</code>Unsubscribe stream</summary>

Stop sending these 1 to 100 distinct spaces' changes to an open event stream, including a catch-up still going out. Spaces it does not follow are ignored. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a \`next\` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.space.unsubscribe`

</details>

<details>

<summary>post<code>/api/experimental/space/reset</code>Reset revisions</summary>

Replace the epoch, so every client's saved cursor becomes unusable and its next sync starts from a snapshot. A restored backup brings back its old epoch, and cursors issued after the backup would then get wrong deltas: after restoring one, call this before clients reconnect, and do not serve writes or subscribers until it has run. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a \`next\` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.space.reset`

</details>

<details>

<summary>post<code>/api/experimental/location/scratch</code>Create a scratch location</summary>

Experimental: may change without compatibility guarantees. Create a persistent working directory for a session without a project.

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | [Location.PublicRef](api.md#schema-Location.PublicRef)                         | Location.PublicRef      |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.location.scratch`

</details>

## RPC <a href="#tag-rpc" id="tag-rpc"></a>

Plugin RPC routes.

<details>

<summary>post<code>/api/rpc/{rpcID}/{method}</code>Call a plugin RPC</summary>

Dispatch a method to the currently registered RPC at the requested location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `rpcID`    | path  | string | Required |                                                                                                          |
| `method`   | path  | string | Required |                                                                                                          |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type                                 | Required | Description |
| ------------------ | ------------------------------------ | -------- | ----------- |
| `application/json` | [Rpc.Input](api.md#schema-Rpc.Input) | Required |             |

| Status | Type                                                                                                                       | Description                     |
| ------ | -------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| `200`  | [Rpc.Output](api.md#schema-Rpc.Output)                                                                                     | Rpc.Output                      |
| `400`  | [RpcErrorEncoded](api.md#schema-RpcErrorEncoded) \| [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | RpcError \| InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                         | UnauthorizedError               |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)                                                 | LocationNotFoundError           |
| `500`  | [RpcInternalErrorEncoded](api.md#schema-RpcInternalErrorEncoded)                                                           | RpcInternalError                |

Operation ID `rpc.call`

</details>

## Event <a href="#tag-event" id="tag-event"></a>

Experimental event stream routes.

<details>

<summary>get<code>/api/event</code>Subscribe to events</summary>

Subscribe to native events and plugin RPC events across all server locations. Volatile by contract: a slow consumer overflows and fails the stream, and events during disconnection are missed.

| Parameter | In    | Type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Required | Description                                                                                                  |
| --------- | ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------ |
| `types`   | query | "location.shutdown" \| "models-dev.refreshed" \| "credential.updated" \| "credential.switched" \| "integration.updated" \| "provider.updated" \| "model.updated" \| "agent.updated" \| "session.created" \| "session.agent.selected" \| "session.model.selected" \| "session.moved" \| "session.renamed" \| "session.metadata.updated" \| "session.permissions" \| "session.viewed" \| "session.archived" \| "session.unarchived" \| "session.usage.updated" \| "session.deleted" \| "session.forked" \| "session.inbox.delivered" \| "session.inbox.enqueued" \| "session.inbox.cancelled" \| "session.inbox.delivery.changed" \| "session.execution.started" \| "session.execution.succeeded" \| "session.execution.failed" \| "session.execution.interrupted" \| "session.instructions.updated" \| "session.synthetic" \| "session.skill.activated" \| "session.shell.started" \| "session.shell.ended" \| "session.step.started" \| "session.step.first-token" \| "session.step.streamed" \| "session.step.ended" \| "session.step.failed" \| "session.text.started" \| "session.text.delta" \| "session.text.ended" \| "session.reasoning.started" \| "session.reasoning.delta" \| "session.reasoning.ended" \| "session.tool.input.started" \| "session.tool.input.delta" \| "session.tool.input.ended" \| "session.tool.called" \| "session.tool.durable" \| "session.tool.progress" \| "session.tool.success" \| "session.tool.failed" \| "session.retry.scheduled" \| "session.compaction.started" \| "session.compaction.delta" \| "session.compaction.ended" \| "session.compaction.failed" \| "session.revert.staged" \| "session.revert.cleared" \| "session.revert.committed" \| "filesystem.changed" \| "reference.updated" \| "permission.asked" \| "permission.replied" \| "plugin.updated" \| "project.updated" \| "worktree.updated" \| "worktree.resolved" \| "command.updated" \| "config.updated" \| "skill.updated" \| "pty.created" \| "pty.updated" \| "pty.exited" \| "pty.deleted" \| "persistent-pty.added" \| "persistent-pty.removed" \| "persistent-pty.updated" \| "shell.created" \| "shell.exited" \| "shell.deleted" \| "experimental.job.updated" \| "form.created" \| "form.replied" \| "form.cancelled" \| "websearch.updated" \| "experimental.push.updated" \| "artifact.updated" \| "session.asset.added" \| "session.asset.updated" \| "session.asset.removed" \| "env\_secret.updated" \| "session.status" \| "session.idle" \| "tui.prompt.append" \| "tui.command.execute" \| "tui.toast.show" \| "tui.session.select" \| "installation.updated" \| "installation.update-available" \| "vcs.branch.updated" \| "mcp.status.changed" \| "mcp.resources.changed" \| "experimental.mcp.event" \| string \| "location.shutdown" \| "models-dev.refreshed" \| "credential.updated" \| "credential.switched" \| "integration.updated" \| "provider.updated" \| "model.updated" \| "agent.updated" \| "session.created" \| "session.agent.selected" \| "session.model.selected" \| "session.moved" \| "session.renamed" \| "session.metadata.updated" \| "session.permissions" \| "session.viewed" \| "session.archived" \| "session.unarchived" \| "session.usage.updated" \| "session.deleted" \| "session.forked" \| "session.inbox.delivered" \| "session.inbox.enqueued" \| "session.inbox.cancelled" \| "session.inbox.delivery.changed" \| "session.execution.started" \| "session.execution.succeeded" \| "session.execution.failed" \| "session.execution.interrupted" \| "session.instructions.updated" \| "session.synthetic" \| "session.skill.activated" \| "session.shell.started" \| "session.shell.ended" \| "session.step.started" \| "session.step.first-token" \| "session.step.streamed" \| "session.step.ended" \| "session.step.failed" \| "session.text.started" \| "session.text.delta" \| "session.text.ended" \| "session.reasoning.started" \| "session.reasoning.delta" \| "session.reasoning.ended" \| "session.tool.input.started" \| "session.tool.input.delta" \| "session.tool.input.ended" \| "session.tool.called" \| "session.tool.durable" \| "session.tool.progress" \| "session.tool.success" \| "session.tool.failed" \| "session.retry.scheduled" \| "session.compaction.started" \| "session.compaction.delta" \| "session.compaction.ended" \| "session.compaction.failed" \| "session.revert.staged" \| "session.revert.cleared" \| "session.revert.committed" \| "filesystem.changed" \| "reference.updated" \| "permission.asked" \| "permission.replied" \| "plugin.updated" \| "project.updated" \| "worktree.updated" \| "worktree.resolved" \| "command.updated" \| "config.updated" \| "skill.updated" \| "pty.created" \| "pty.updated" \| "pty.exited" \| "pty.deleted" \| "persistent-pty.added" \| "persistent-pty.removed" \| "persistent-pty.updated" \| "shell.created" \| "shell.exited" \| "shell.deleted" \| "experimental.job.updated" \| "form.created" \| "form.replied" \| "form.cancelled" \| "websearch.updated" \| "experimental.push.updated" \| "artifact.updated" \| "session.asset.added" \| "session.asset.updated" \| "session.asset.removed" \| "env\_secret.updated" \| "session.status" \| "session.idle" \| "tui.prompt.append" \| "tui.command.execute" \| "tui.toast.show" \| "tui.session.select" \| "installation.updated" \| "installation.update-available" \| "vcs.branch.updated" \| "mcp.status.changed" \| "mcp.resources.changed" \| "experimental.mcp.event" \| string\[] | Optional | Only send events of these types, plus the initial server.connected event. When omitted, all events are sent. |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `event.subscribe`

</details>

## PTY <a href="#tag-pty" id="tag-pty"></a>

Experimental location-scoped PTY routes.

<details>

<summary>get<code>/api/pty</code>List PTY sessions</summary>

List PTY sessions for a location, including exited sessions retained until removal.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `pty.list`

</details>

<details>

<summary>post<code>/api/pty</code>Create PTY session</summary>

Create a pseudo-terminal session for a location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `pty.create`

</details>

<details>

<summary>get<code>/api/pty/{ptyID}</code>Get PTY session</summary>

Get one PTY session, including its exit code once exited.

| Parameter  | In    | Type                           | Required | Description                                                                                              |
| ---------- | ----- | ------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `ptyID`    | path  | [Pty.ID](api.md#schema-Pty.ID) | Required |                                                                                                          |
| `location` | query | object                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | object                                                                                                                                         | Success                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                         | InvalidRequestError                       |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | PtyNotFoundError \| LocationNotFoundError |

Operation ID `pty.get`

</details>

<details>

<summary>put<code>/api/pty/{ptyID}</code>Update PTY session</summary>

Update the title or viewport size of one PTY session.

| Parameter  | In    | Type                           | Required | Description                                                                                              |
| ---------- | ----- | ------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `ptyID`    | path  | [Pty.ID](api.md#schema-Pty.ID) | Required |                                                                                                          |
| `location` | query | object                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | object                                                                                                                                         | Success                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                         | InvalidRequestError                       |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | PtyNotFoundError \| LocationNotFoundError |

Operation ID `pty.update`

</details>

<details>

<summary>delete<code>/api/pty/{ptyID}</code>Remove PTY session</summary>

Terminate and remove one PTY session.

| Parameter  | In    | Type                           | Required | Description                                                                                              |
| ---------- | ----- | ------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `ptyID`    | path  | [Pty.ID](api.md#schema-Pty.ID) | Required |                                                                                                          |
| `location` | query | object                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `204`  | empty                                                                                                                                          | \<No Content>                             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                         | InvalidRequestError                       |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | PtyNotFoundError \| LocationNotFoundError |

Operation ID `pty.remove`

</details>

<details>

<summary>post<code>/api/pty/{ptyID}/connect-token</code>Create PTY WebSocket token</summary>

Create a short-lived single-use ticket for opening a PTY WebSocket connection.

| Parameter           | In     | Type                           | Required | Description                                                                                              |
| ------------------- | ------ | ------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `ptyID`             | path   | [Pty.ID](api.md#schema-Pty.ID) | Required |                                                                                                          |
| `x-opencode-ticket` | header | string                         | Optional | Must be 1; requests without it are refused.                                                              |
| `location`          | query  | object                         | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | object                                                                                                                                         | Success                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                         | InvalidRequestError                       |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                   | ForbiddenError                            |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | PtyNotFoundError \| LocationNotFoundError |

Operation ID `pty.connect.token`

</details>

<details>

<summary>get<code>/api/pty/{ptyID}/connect</code>Connect to PTY session</summary>

Establish a WebSocket connection streaming PTY output and accepting terminal input.

| Parameter             | In    | Type                           | Required | Description                                                                                              |
| --------------------- | ----- | ------------------------------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `ptyID`               | path  | [Pty.ID](api.md#schema-Pty.ID) | Required |                                                                                                          |
| `location[directory]` | query | string                         | Optional | Absolute path of the location directory. Omit to use the server's default location.                      |
| `cursor`              | query | string                         | Optional | Output offset to replay from. Use -1 to start at the current end; omit to replay all retained output.    |
| `ticket`              | query | string                         | Optional | Single-use ticket from pty.connect.token, which authorizes the connection without the usual credentials. |

| Status | Type                                                                                                                                           | Description                               |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `200`  | boolean                                                                                                                                        | Success                                   |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                         | InvalidRequestError                       |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                             | UnauthorizedError                         |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                                                                                   | ForbiddenError                            |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | PtyNotFoundError \| LocationNotFoundError |

Operation ID `pty.connect`

</details>

## Persistent PTY <a href="#tag-persistentpty" id="tag-persistentpty"></a>

Prototype persistent PTY routes.

<details>

<summary>get<code>/api/experimental/session/{sessionID}/terminal/read</code>Read the session's most recently controlled terminal</summary>

Read the last physical rows without changing selection or taking control. Omitted lines uses the live terminal height; larger counts include retained history. Blank rows are preserved. Screen dimensions and cursor remain relative to the live screen. Returns null when no current terminal exists. Selection is server-local and resets on restart. Experimental: may change without compatibility guarantees.

| Parameter   | In    | Type                                   | Required | Description                                                                                                                 |
| ----------- | ----- | -------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------- |
| `sessionID` | path  | [Session.ID](api.md#schema-Session.ID) | Required |                                                                                                                             |
| `lines`     | query | string                                 | Optional | Number of trailing rows to read, up to 65535. Defaults to the live terminal height; larger counts include retained history. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.read`

</details>

<details>

<summary>get<code>/api/experimental/session/{sessionID}/terminal</code></summary>

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.list`

</details>

<details>

<summary>post<code>/api/experimental/session/{sessionID}/terminal</code></summary>

| Parameter   | In   | Type                                   | Required | Description |
| ----------- | ---- | -------------------------------------- | -------- | ----------- |
| `sessionID` | path | [Session.ID](api.md#schema-Session.ID) | Required |             |

| Request body       | Type                                                                 | Required | Description |
| ------------------ | -------------------------------------------------------------------- | -------- | ----------- |
| `application/json` | [PersistentPty.CreateInput](api.md#schema-PersistentPty.CreateInput) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.create`

</details>

<details>

<summary>post<code>/api/experimental/persistent-pty/shutdown</code></summary>

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `204`  | empty                                                                          | \<No Content>           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.shutdown`

</details>

<details>

<summary>post<code>/api/experimental/persistent-pty/handoff</code></summary>

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.handoff`

</details>

<details>

<summary>get<code>/api/experimental/persistent-pty/{ptyID}</code></summary>

| Parameter | In   | Type                           | Required | Description |
| --------- | ---- | ------------------------------ | -------- | ----------- |
| `ptyID`   | path | [Pty.ID](api.md#schema-Pty.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded)               | PtyNotFoundError        |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.get`

</details>

<details>

<summary>put<code>/api/experimental/persistent-pty/{ptyID}</code></summary>

Resize when size is present and rename when title is present; a null title clears the user title so the shell's title shows again. Renaming fails with 501 while the terminal service predates renaming.

| Parameter | In   | Type                           | Required | Description |
| --------- | ---- | ------------------------------ | -------- | ----------- |
| `ptyID`   | path | [Pty.ID](api.md#schema-Pty.ID) | Required |             |

| Request body       | Type                                                                 | Required | Description |
| ------------------ | -------------------------------------------------------------------- | -------- | ----------- |
| `application/json` | [PersistentPty.UpdateInput](api.md#schema-PersistentPty.UpdateInput) | Required |             |

| Status | Type                                                                                 | Description                |
| ------ | ------------------------------------------------------------------------------------ | -------------------------- |
| `200`  | object                                                                               | Success                    |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)               | InvalidRequestError        |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                   | UnauthorizedError          |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded)                     | PtyNotFoundError           |
| `501`  | [PtyFeatureUnsupportedErrorEncoded](api.md#schema-PtyFeatureUnsupportedErrorEncoded) | PtyFeatureUnsupportedError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)       | ServiceUnavailableError    |

Operation ID `experimental.persistentPty.update`

</details>

<details>

<summary>delete<code>/api/experimental/persistent-pty/{ptyID}</code></summary>

| Parameter | In   | Type                           | Required | Description |
| --------- | ---- | ------------------------------ | -------- | ----------- |
| `ptyID`   | path | [Pty.ID](api.md#schema-Pty.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `204`  | empty                                                                          | \<No Content>           |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded)               | PtyNotFoundError        |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.remove`

</details>

<details>

<summary>get<code>/api/experimental/persistent-pty/{ptyID}/snapshot</code></summary>

| Parameter | In   | Type                           | Required | Description |
| --------- | ---- | ------------------------------ | -------- | ----------- |
| `ptyID`   | path | [Pty.ID](api.md#schema-Pty.ID) | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded)               | PtyNotFoundError        |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.snapshot`

</details>

<details>

<summary>post<code>/api/experimental/persistent-pty/{ptyID}/connect-token</code></summary>

| Parameter           | In     | Type                           | Required | Description                                 |
| ------------------- | ------ | ------------------------------ | -------- | ------------------------------------------- |
| `ptyID`             | path   | [Pty.ID](api.md#schema-Pty.ID) | Required |                                             |
| `x-opencode-ticket` | header | string                         | Optional | Must be 1; requests without it are refused. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded)               | PtyNotFoundError        |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.connectToken`

</details>

<details>

<summary>get<code>/api/experimental/persistent-pty/{ptyID}/connect</code>Connect to a persistent PTY</summary>

Stream persistent PTY output through the OpenCode server.

| Parameter        | In    | Type                           | Required | Description                                                                                                                    |
| ---------------- | ----- | ------------------------------ | -------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `ptyID`          | path  | [Pty.ID](api.md#schema-Pty.ID) | Required |                                                                                                                                |
| `attachment_id`  | query | string                         | Optional |                                                                                                                                |
| `cursor`         | query | string                         | Optional | Output offset to replay from. Defaults to 0.                                                                                   |
| `role`           | query | string                         | Optional | Attach as controller (the default) or observer.                                                                                |
| `takeover`       | query | string                         | Optional | Set to true to take over control of the terminal.                                                                              |
| `input_protocol` | query | string                         | Optional | Set to 1 to send framed input messages instead of raw terminal input.                                                          |
| `ticket`         | query | string                         | Optional | Single-use ticket from experimental.persistentPty.connectToken, which authorizes the connection without the usual credentials. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | boolean                                                                        | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `403`  | [ForbiddenErrorEncoded](api.md#schema-ForbiddenErrorEncoded)                   | ForbiddenError          |
| `404`  | [PtyNotFoundErrorEncoded](api.md#schema-PtyNotFoundErrorEncoded)               | PtyNotFoundError        |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.persistentPty.connect`

</details>

## Shell <a href="#tag-shell" id="tag-shell"></a>

Location-scoped shell command routes.

<details>

<summary>get<code>/api/shell</code>List running shell commands</summary>

List currently running shell commands for a location. Exited commands are not included.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `shell.list`

</details>

<details>

<summary>post<code>/api/shell</code>Run shell command</summary>

Spawn one non-interactive shell command for a location. Combined stdout/stderr is captured to a file pageable via output.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `shell.create`

</details>

<details>

<summary>get<code>/api/shell/{id}</code>Get shell command</summary>

Get one shell command, including its status and exit code once exited.

| Parameter  | In    | Type                               | Required | Description                                                                                              |
| ---------- | ----- | ---------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `id`       | path  | [Shell.ID](api.md#schema-Shell.ID) | Required |                                                                                                          |
| `location` | query | object                             | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                                                                                               | Description                                 |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| `200`  | object                                                                                                                                             | Success                                     |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                             | InvalidRequestError                         |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                 | UnauthorizedError                           |
| `404`  | [ShellNotFoundErrorEncoded](api.md#schema-ShellNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ShellNotFoundError \| LocationNotFoundError |

Operation ID `shell.get`

</details>

<details>

<summary>delete<code>/api/shell/{id}</code>Remove shell command</summary>

Terminate and remove one shell command and its retained output.

| Parameter  | In    | Type                               | Required | Description                                                                                              |
| ---------- | ----- | ---------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `id`       | path  | [Shell.ID](api.md#schema-Shell.ID) | Required |                                                                                                          |
| `location` | query | object                             | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `204`  | empty                                                                      | \<No Content>         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `shell.remove`

</details>

<details>

<summary>get<code>/api/shell/{id}/output</code>Read shell output</summary>

Page through captured combined output by absolute byte cursor.

| Parameter  | In    | Type                               | Required | Description                                                                                              |
| ---------- | ----- | ---------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `id`       | path  | [Shell.ID](api.md#schema-Shell.ID) | Required |                                                                                                          |
| `location` | query | object                             | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `cursor`   | query | string                             | Optional | Byte offset to read from, such as the cursor of the previous page. Defaults to 0.                        |
| `limit`    | query | string                             | Optional | Maximum number of bytes to return. Defaults to 65536.                                                    |

| Status | Type                                                                                                                                               | Description                                 |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| `200`  | object                                                                                                                                             | Success                                     |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)                                                                             | InvalidRequestError                         |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                                 | UnauthorizedError                           |
| `404`  | [ShellNotFoundErrorEncoded](api.md#schema-ShellNotFoundErrorEncoded) \| [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | ShellNotFoundError \| LocationNotFoundError |

Operation ID `shell.output`

</details>

## Reference <a href="#tag-reference" id="tag-reference"></a>

Location-scoped project references.

<details>

<summary>get<code>/api/reference</code>List references</summary>

List references available in the requested location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `reference.list`

</details>

## Worktree <a href="#tag-worktree" id="tag-worktree"></a>

Project-based worktree management routes.

<details>

<summary>get<code>/api/worktree</code>List worktrees</summary>

Return the project's saved worktree inventory without loading configuration or running discovery.

| Parameter   | In    | Type                                   | Required | Description |
| ----------- | ----- | -------------------------------------- | -------- | ----------- |
| `projectID` | query | [Project.ID](api.md#schema-Project.ID) | Required |             |

| Status | Type                                                                     | Description          |
| ------ | ------------------------------------------------------------------------ | -------------------- |
| `200`  | [Worktree.List](api.md#schema-Worktree.List)                             | Worktree.List        |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)   | InvalidRequestError  |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)       | UnauthorizedError    |
| `404`  | [ProjectNotFoundErrorEncoded](api.md#schema-ProjectNotFoundErrorEncoded) | ProjectNotFoundError |

Operation ID `worktree.list`

</details>

<details>

<summary>post<code>/api/worktree</code>Create worktree</summary>

Load the project's canonical configuration, create a local worktree using its selected strategy, then run the project's setup script.

| Request body       | Type                                                       | Required | Description |
| ------------------ | ---------------------------------------------------------- | -------- | ----------- |
| `application/json` | [Worktree.CreateInput](api.md#schema-Worktree.CreateInput) | Required |             |

| Status | Type                                                                                                                                 | Description                          |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------ |
| `200`  | [Worktree.Info](api.md#schema-Worktree.Info)                                                                                         | Worktree.Info                        |
| `400`  | [WorktreeErrorEncoded](api.md#schema-WorktreeErrorEncoded) \| [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | WorktreeError \| InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                   | UnauthorizedError                    |
| `404`  | [ProjectNotFoundErrorEncoded](api.md#schema-ProjectNotFoundErrorEncoded)                                                             | ProjectNotFoundError                 |

Operation ID `worktree.create`

</details>

<details>

<summary>delete<code>/api/worktree</code>Remove worktree</summary>

Load the project's canonical configuration and remove a saved worktree using its recorded strategy.

| Request body       | Type                                                       | Required | Description |
| ------------------ | ---------------------------------------------------------- | -------- | ----------- |
| `application/json` | [Worktree.RemoveInput](api.md#schema-Worktree.RemoveInput) | Required |             |

| Status | Type                                                                                                                                 | Description                          |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------ |
| `204`  | empty                                                                                                                                | \<No Content>                        |
| `400`  | [WorktreeErrorEncoded](api.md#schema-WorktreeErrorEncoded) \| [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | WorktreeError \| InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                   | UnauthorizedError                    |
| `404`  | [ProjectNotFoundErrorEncoded](api.md#schema-ProjectNotFoundErrorEncoded)                                                             | ProjectNotFoundError                 |

Operation ID `worktree.remove`

</details>

<details>

<summary>post<code>/api/worktree/refresh</code>Refresh worktrees</summary>

Load the project's canonical configuration, discover worktrees across known checkout roots using all available strategies, and reconcile saved state.

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                                                                                 | Description                          |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------ |
| `204`  | empty                                                                                                                                | \<No Content>                        |
| `400`  | [WorktreeErrorEncoded](api.md#schema-WorktreeErrorEncoded) \| [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | WorktreeError \| InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)                                                                   | UnauthorizedError                    |
| `404`  | [ProjectNotFoundErrorEncoded](api.md#schema-ProjectNotFoundErrorEncoded)                                                             | ProjectNotFoundError                 |

Operation ID `worktree.refresh`

</details>

## VCS <a href="#tag-vcs" id="tag-vcs"></a>

Location-scoped version control routes.

<details>

<summary>post<code>/api/vcs/init</code>Initialize VCS repository</summary>

Initialize a repository using the selected VCS provider in a markerless project's directory and refresh its location services. Omitting provider defaults to git; built-in git and hg providers support initialization. An unknown provider returns 400; a registered provider without init returns 501.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `provider` | query | string | Optional | VCS provider to initialize. Defaults to git.                                                             |

| Status | Type                                                                             | Description              |
| ------ | -------------------------------------------------------------------------------- | ------------------------ |
| `204`  | empty                                                                            | \<No Content>            |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)           | InvalidRequestError      |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)               | UnauthorizedError        |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)       | LocationNotFoundError    |
| `409`  | [ConflictErrorEncoded](api.md#schema-ConflictErrorEncoded)                       | ConflictError            |
| `501`  | [VcsInitNotSupportedErrorEncoded](api.md#schema-VcsInitNotSupportedErrorEncoded) | VcsInitNotSupportedError |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded)   | ServiceUnavailableError  |

Operation ID `vcs.init`

</details>

<details>

<summary>get<code>/api/vcs</code>VCS info</summary>

Get current and default branch information for the requested location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `vcs.get`

</details>

<details>

<summary>get<code>/api/vcs/base</code>VCS review base</summary>

Infer a local review base from named branch creation history, or the repository default only when currently on that branch. Returns null before the first commit or when the provider lacks base metadata; ambiguous Git history requires an explicit base on diff requests.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `vcs.base`

</details>

<details>

<summary>get<code>/api/vcs/status</code>VCS status</summary>

List uncommitted working-copy changes relative to the requested location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `vcs.status`

</details>

<details>

<summary>get<code>/api/vcs/branch</code>VCS branches</summary>

List local and remote branches available at the requested location.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `search`   | query | string | Optional |                                                                                                          |
| `limit`    | query | string | Optional |                                                                                                          |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `vcs.branch.list`

</details>

<details>

<summary>get<code>/api/vcs/diff</code>VCS diff</summary>

Diff HEAD to the working copy (working), the base merge-base to the working copy (branch), or the base merge-base to HEAD (committed). Omitting base preserves repository-default comparison; supplying it overrides the comparison without saving it.

| Parameter   | In    | Type                                         | Required | Description                                                                                              |
| ----------- | ----- | -------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `location`  | query | object                                       | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |
| `mode`      | query | [Vcs.Mode](api.md#schema-Vcs.Mode)           | Required |                                                                                                          |
| `base`      | query | string                                       | Optional |                                                                                                          |
| `context`   | query | string                                       | Optional |                                                                                                          |
| `untracked` | query | [Vcs.Untracked](api.md#schema-Vcs.Untracked) | Optional |                                                                                                          |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `vcs.diff`

</details>

## Debug <a href="#tag-debug" id="tag-debug"></a>

<details>

<summary>post<code>/api/debug/heap-dump</code>Write a heap snapshot</summary>

Write a JavaScript heap snapshot of the server process into its log directory, or the requested directory, and return the server-local path once the file is complete. Pauses the server while the heap serializes and can temporarily increase its memory use. The snapshot can contain credentials, prompts, and file contents.

| Parameter   | In    | Type   | Required | Description                                                                                                               |
| ----------- | ----- | ------ | -------- | ------------------------------------------------------------------------------------------------------------------------- |
| `directory` | query | string | Optional | Absolute server-local directory to write the snapshot into, created when missing. Defaults to the server's log directory. |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object                                                                 | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |
| `500`  | [UnknownErrorEncoded](api.md#schema-UnknownErrorEncoded)               | UnknownError        |

Operation ID `debug.heapDump`

</details>

<details>

<summary>get<code>/api/debug/location</code>List loaded locations</summary>

List locations currently loaded by the server.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | [Location.PublicRef](api.md#schema-Location.PublicRef)\[]              | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `debug.location.list`

</details>

<details>

<summary>delete<code>/api/debug/location</code>Evict a loaded location</summary>

Dispose the requested location's cached services so its next use boots them fresh.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `204`  | empty                                                                  | \<No Content>       |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `debug.location.evict`

</details>

## Migration <a href="#tag-migration" id="tag-migration"></a>

<details>

<summary>get<code>/api/experimental/migration/v1</code>Get V1 migration status</summary>

Return the progress of the V1 to V2 session history migration.

| Status | Type                                                                   | Description         |
| ------ | ---------------------------------------------------------------------- | ------------------- |
| `200`  | object \| object \| object                                             | Success             |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded) | InvalidRequestError |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)     | UnauthorizedError   |

Operation ID `experimental.migration.v1.status`

</details>

## Web search <a href="#tag-websearch" id="tag-websearch"></a>

Location-scoped web search routes.

<details>

<summary>get<code>/api/websearch/provider</code>List web search providers</summary>

Return the registered web search providers.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `websearch.providers`

</details>

<details>

<summary>post<code>/api/websearch</code>Search the web</summary>

Run one web search through the selected provider. Specify a provider to override the configured default.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Request body       | Type   | Required | Description |
| ------------------ | ------ | -------- | ----------- |
| `application/json` | object | Required |             |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `websearch.query`

</details>

## Usage <a href="#tag-usage" id="tag-usage"></a>

Experimental usage limit routes.

<details>

<summary>get<code>/api/experimental/usage/limits</code>Get usage limits</summary>

Return the OpenCode Go allowance and Console budgets of the OpenCode Console workspace the location is signed in to, or null when it isn't signed in.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                           | Description             |
| ------ | ------------------------------------------------------------------------------ | ----------------------- |
| `200`  | object                                                                         | Success                 |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)         | InvalidRequestError     |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)             | UnauthorizedError       |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded)     | LocationNotFoundError   |
| `503`  | [ServiceUnavailableErrorEncoded](api.md#schema-ServiceUnavailableErrorEncoded) | ServiceUnavailableError |

Operation ID `experimental.usage.limits`

</details>

## Flag <a href="#tag-flag" id="tag-flag"></a>

Experimental feature flag routes.

<details>

<summary>get<code>/api/experimental/flag</code>Get feature flags</summary>

Experimental. Return the resolved feature flags the location's clients may act on, keyed by flag name. Flags not listed are off.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | object                                                                     | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `experimental.flag.get`

</details>

## Config <a href="#tag-config" id="tag-config"></a>

Location-scoped configuration routes.

<details>

<summary>get<code>/api/config</code>Get configuration</summary>

Return configuration documents and discovery sources for the requested location, from lowest to highest priority.

| Parameter  | In    | Type   | Required | Description                                                                                              |
| ---------- | ----- | ------ | -------- | -------------------------------------------------------------------------------------------------------- |
| `location` | query | object | Optional | Location to run the request in, sent as location\[directory]. Omit to use the server's default location. |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | [Config.Entry](api.md#schema-Config.Entry)\[]                              | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `config.get`

</details>

<details>

<summary>get<code>/api/config/shell</code>List available shells</summary>

Return shells available to terminal and agent execution.

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `200`  | [ConfigShell.Option](api.md#schema-ConfigShell.Option)\[]                  | Success               |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `config.shells`

</details>

<details>

<summary>patch<code>/api/experimental/config</code>Update global configuration</summary>

Patch supported fields in the highest-precedence global configuration document.

| Request body       | Type                                       | Required | Description |
| ------------------ | ------------------------------------------ | -------- | ----------- |
| `application/json` | [Config.Patch](api.md#schema-Config.Patch) | Required |             |

| Status | Type                                                                       | Description           |
| ------ | -------------------------------------------------------------------------- | --------------------- |
| `204`  | empty                                                                      | \<No Content>         |
| `400`  | [InvalidRequestErrorEncoded](api.md#schema-InvalidRequestErrorEncoded)     | InvalidRequestError   |
| `401`  | [UnauthorizedErrorEncoded](api.md#schema-UnauthorizedErrorEncoded)         | UnauthorizedError     |
| `404`  | [LocationNotFoundErrorEncoded](api.md#schema-LocationNotFoundErrorEncoded) | LocationNotFoundError |

Operation ID `experimental.config.update`

</details>

## Schemas <a href="#schemas" id="schemas"></a>

The data types the operations above refer to.

<details>

<summary><code>AbsolutePath</code>string</summary>

string

</details>

<details>

<summary><code>Agent.Color</code>string</summary>

string

</details>

<details>

<summary><code>Agent.ID</code>string</summary>

string

</details>

<details>

<summary><code>Agent.Info</code>object</summary>

| Field          | Type                                                   | Required | Description |
| -------------- | ------------------------------------------------------ | -------- | ----------- |
| `id`           | [Agent.ID](api.md#schema-Agent.ID)                     | Required |             |
| `name`         | string                                                 | Required |             |
| `model`        | [Model.Ref](api.md#schema-Model.Ref)                   | Optional |             |
| `request`      | [Provider.Request](api.md#schema-Provider.Request)     | Required |             |
| `system`       | string                                                 | Optional |             |
| `instructions` | string \| object                                       | Optional |             |
| `description`  | string                                                 | Optional |             |
| `mode`         | "subagent" \| "primary" \| "all"                       | Required |             |
| `hidden`       | boolean                                                | Required |             |
| `color`        | [Agent.Color](api.md#schema-Agent.Color)               | Optional |             |
| `steps`        | integer                                                | Optional |             |
| `permissions`  | [Permission.Ruleset](api.md#schema-Permission.Ruleset) | Required |             |

</details>

<details>

<summary><code>AgentNotFoundErrorEncoded</code>object</summary>

| Field     | Type                 | Required | Description |
| --------- | -------------------- | -------- | ----------- |
| `_tag`    | "AgentNotFoundError" | Required |             |
| `agentID` | string               | Required |             |
| `message` | string               | Required |             |

</details>

<details>

<summary><code>Artifact.Capability</code>"static" | "spa" | "server-code" | "sqlite" | "kv" | "blob" | "cron" | "durable-objects"</summary>

`"static" | "spa" | "server-code" | "sqlite" | "kv" | "blob" | "cron" | "durable-objects"`

</details>

<details>

<summary><code>Artifact.Content</code>object</summary>

| Field     | Type                                         | Required | Description |
| --------- | -------------------------------------------- | -------- | ----------- |
| `info`    | [Artifact.Info](api.md#schema-Artifact.Info) | Required |             |
| `files`   | object                                       | Required |             |
| `omitted` | object                                       | Required |             |
| `source`  | "live" \| "snapshot"                         | Required |             |

</details>

<details>

<summary><code>Artifact.CreateInput</code>object</summary>

| Field        | Type                                                     | Required | Description |
| ------------ | -------------------------------------------------------- | -------- | ----------- |
| `title`      | string                                                   | Required |             |
| `files`      | object                                                   | Required |             |
| `entry`      | string                                                   | Optional |             |
| `provider`   | string                                                   | Optional |             |
| `visibility` | [Artifact.Visibility](api.md#schema-Artifact.Visibility) | Optional |             |
| `sessionID`  | [Session.ID](api.md#schema-Session.ID)                   | Optional |             |

</details>

<details>

<summary><code>Artifact.ID</code>string</summary>

string

</details>

<details>

<summary><code>Artifact.Info</code>object</summary>

| Field        | Type                                                                   | Required | Description |
| ------------ | ---------------------------------------------------------------------- | -------- | ----------- |
| `id`         | [Artifact.ID](api.md#schema-Artifact.ID)                               | Required |             |
| `provider`   | [Artifact.ProviderIDEncoded](api.md#schema-Artifact.ProviderIDEncoded) | Required |             |
| `sessionID`  | [Session.ID](api.md#schema-Session.ID)                                 | Optional |             |
| `title`      | string                                                                 | Required |             |
| `entry`      | string                                                                 | Required |             |
| `url`        | string                                                                 | Required |             |
| `visibility` | [Artifact.Visibility](api.md#schema-Artifact.Visibility)               | Optional |             |
| `time`       | [Artifact.Time](api.md#schema-Artifact.Time)                           | Required |             |

</details>

<details>

<summary><code>Artifact.Provider</code>object</summary>

| Field             | Type                                                                   | Required | Description |
| ----------------- | ---------------------------------------------------------------------- | -------- | ----------- |
| `id`              | [Artifact.ProviderIDEncoded](api.md#schema-Artifact.ProviderIDEncoded) | Required |             |
| `name`            | string                                                                 | Required |             |
| `capabilities`    | [Artifact.Capability](api.md#schema-Artifact.Capability)\[]            | Required |             |
| `audiences`       | [Artifact.Visibility](api.md#schema-Artifact.Visibility)\[]            | Required |             |
| `defaultAudience` | [Artifact.Visibility](api.md#schema-Artifact.Visibility)               | Required |             |
| `default`         | boolean                                                                | Required |             |

</details>

<details>

<summary><code>Artifact.ProviderIDEncoded</code>string</summary>

string

</details>

<details>

<summary><code>Artifact.Time</code>object</summary>

| Field     | Type   | Required | Description |
| --------- | ------ | -------- | ----------- |
| `created` | number | Required |             |
| `updated` | number | Required |             |

</details>

<details>

<summary><code>Artifact.UpdateInput</code>object</summary>

| Field       | Type                                   | Required | Description |
| ----------- | -------------------------------------- | -------- | ----------- |
| `title`     | string                                 | Optional |             |
| `files`     | object                                 | Required |             |
| `entry`     | string                                 | Optional |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID) | Optional |             |

</details>

<details>

<summary><code>Artifact.Visibility</code>"local" | "private" | "public"</summary>

`"local" | "private" | "public"`

</details>

<details>

<summary><code>ArtifactNotFoundErrorEncoded</code>object</summary>

| Field        | Type                    | Required | Description |
| ------------ | ----------------------- | -------- | ----------- |
| `_tag`       | "ArtifactNotFoundError" | Required |             |
| `artifactID` | string                  | Required |             |
| `message`    | string                  | Required |             |

</details>

<details>

<summary><code>Automation.Action</code>Automation.Action.Prompt | Automation.Action.Code | Automation.Action.Shell</summary>

[Automation.Action.Prompt](api.md#schema-Automation.Action.Prompt) | [Automation.Action.Code](api.md#schema-Automation.Action.Code) | [Automation.Action.Shell](api.md#schema-Automation.Action.Shell)

</details>

<details>

<summary><code>Automation.Action.Code</code>object</summary>

| Field  | Type   | Required | Description |
| ------ | ------ | -------- | ----------- |
| `type` | "code" | Required |             |
| `code` | string | Required |             |
| `args` | object | Optional |             |

</details>

<details>

<summary><code>Automation.Action.Prompt</code>object</summary>

| Field    | Type                                                 | Required | Description |
| -------- | ---------------------------------------------------- | -------- | ----------- |
| `type`   | "prompt"                                             | Required |             |
| `prompt` | string                                               | Required |             |
| `to`     | [Automation.Target](api.md#schema-Automation.Target) | Required |             |

</details>

<details>

<summary><code>Automation.Action.Shell</code>object</summary>

| Field     | Type    | Required | Description |
| --------- | ------- | -------- | ----------- |
| `type`    | "shell" | Required |             |
| `command` | string  | Required |             |

</details>

<details>

<summary><code>Automation.ActionInput</code>Automation.PromptActionInput | Automation.CodeActionInput | Automation.ShellActionInput</summary>

What it does: { type: "prompt", prompt, to? } sends a prompt; { type: "code", code, args? } runs Code Mode; { type: "shell", command } runs a fixed shell command.

[Automation.PromptActionInput](api.md#schema-Automation.PromptActionInput) | [Automation.CodeActionInput](api.md#schema-Automation.CodeActionInput) | [Automation.ShellActionInput](api.md#schema-Automation.ShellActionInput)

</details>

<details>

<summary><code>Automation.CodeActionInput</code>object</summary>

| Field  | Type   | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ------ | ------ | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `type` | "code" | Required |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `code` | string | Required | Code Mode JavaScript run on each trigger with no model (32 KB output cap). Call tools statically as tools.\<ns>.\<tool>(...) or tools\["ns-name"].tool(...); each is authorized once at creation to run unattended. A shell command still running at its timeout is stopped and the call throws; it never moves to the background. Receives input = { state, now, runs, args } (also globals): state starts null, now is epoch ms, runs counts earlier runs. Event triggers also receive input.event = { id, timestamp, data }; data follows the event type's payloadSchema. Return nothing, or { state?, done?, send? }. JSON state is kept for the next run; done: true stops. lastOutput shows the delivery target and any logs. Return at most one send per run. { send: { prompt } } steers the creating session; { send: { prompt, to: { subagent, model? } } } starts a permitted child that does not report back, where model "providerID/modelID" (or "providerID/modelID#variant") picks the child's model. No session IDs. Omit send to stay quiet. A rejected send commits neither state nor done. Example code string: if (runs < 2) return; return { done: true, send: { prompt: "Three checks elapsed. Review the build." } } |
| `args` | object | Optional | JSON passed to every run as input.args.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

</details>

<details>

<summary><code>Automation.CreatePayload</code>object</summary>

| Field       | Type                                                           | Required | Description                                                                        |
| ----------- | -------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------- |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)                         | Optional |                                                                                    |
| `directory` | string                                                         | Optional | Where it runs when there is no Session. Defaults to the server user's home folder. |
| `name`      | string                                                         | Required | A short label shown in lists.                                                      |
| `trigger`   | [Automation.Trigger](api.md#schema-Automation.Trigger)         | Required |                                                                                    |
| `action`    | [Automation.ActionInput](api.md#schema-Automation.ActionInput) | Required |                                                                                    |
| `expires`   | string                                                         | Optional | When it stops for good: an instant, a wall-clock time in tz, or "in 8 hours".      |
| `timeout`   | string                                                         | Optional | Max run duration for code and shell only, like "10 minutes" (no limit if unset).   |
| `state`     | object                                                         | Optional | Initial JSON state (\`input.state\` for code actions). Defaults to \`null\`.       |

</details>

<details>

<summary><code>Automation.Duration</code>string</summary>

A duration such as "90 seconds", "5 minutes" or "2 hours".

string

</details>

<details>

<summary><code>Automation.ID</code>string</summary>

string

</details>

<details>

<summary><code>Automation.Info</code>object</summary>

| Field         | Type                                                        | Required | Description |
| ------------- | ----------------------------------------------------------- | -------- | ----------- |
| `id`          | [Automation.ID](api.md#schema-Automation.ID)                | Required |             |
| `name`        | string                                                      | Required |             |
| `projectID`   | [Project.ID](api.md#schema-Project.ID)                      | Required |             |
| `sessionID`   | [Session.ID](api.md#schema-Session.ID)                      | Optional |             |
| `directory`   | string                                                      | Required |             |
| `trigger`     | [Automation.Trigger\_1](api.md#schema-Automation.Trigger_1) | Required |             |
| `tz`          | string                                                      | Required |             |
| `action`      | [Automation.Action](api.md#schema-Automation.Action)        | Required |             |
| `expires`     | number                                                      | Optional |             |
| `status`      | [Automation.Status](api.md#schema-Automation.Status)        | Required |             |
| `nextDueAt`   | number                                                      | Optional |             |
| `runCount`    | integer                                                     | Required |             |
| `lastRunAt`   | number                                                      | Optional |             |
| `lastOutcome` | [Automation.Outcome](api.md#schema-Automation.Outcome)      | Optional |             |
| `lastOutput`  | string                                                      | Optional |             |
| `timeout`     | [Automation.Duration](api.md#schema-Automation.Duration)    | Optional |             |
| `running`     | boolean                                                     | Optional |             |
| `state`       | object                                                      | Optional |             |
| `time`        | object                                                      | Required |             |

</details>

<details>

<summary><code>Automation.Outcome</code>"fired" | "late" | "skipped" | "disabled" | "failed" | "expired"</summary>

`"fired" | "late" | "skipped" | "disabled" | "failed" | "expired"`

</details>

<details>

<summary><code>Automation.PromptActionInput</code>object</summary>

| Field    | Type                                                          | Required | Description                                                                                          |
| -------- | ------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------------------------- |
| `type`   | "prompt"                                                      | Required |                                                                                                      |
| `prompt` | string                                                        | Required | The message the target Session receives, with enough context to act on it without this conversation. |
| `to`     | [Automation.Target](api.md#schema-Automation.Target) & object | Optional |                                                                                                      |

</details>

<details>

<summary><code>Automation.ShellActionInput</code>object</summary>

| Field     | Type    | Required | Description                                                     |
| --------- | ------- | -------- | --------------------------------------------------------------- |
| `type`    | "shell" | Required |                                                                 |
| `command` | string  | Required | The fixed shell command to run on each trigger without a model. |

</details>

<details>

<summary><code>Automation.Status</code>"active" | "paused" | "done"</summary>

`"active" | "paused" | "done"`

</details>

<details>

<summary><code>Automation.Target</code>object | object</summary>

object | object

</details>

<details>

<summary><code>Automation.Trigger</code>Automation.Trigger.At | Automation.Trigger.Every | Automation.Trigger.Cron | Automation.Trigger.Event</summary>

When it runs: { type: "at", at: "in 20 minutes" | "2026-10-27T09:00" }, { type: "every", every: "1 hour" } or { type: "cron", cron: "0 9 \* \* 1-5" }, each with an optional tz. Or { type: "event", server, event, args? } for a connected MCP server advertising push delivery.

[Automation.Trigger.At](api.md#schema-Automation.Trigger.At) | [Automation.Trigger.Every](api.md#schema-Automation.Trigger.Every) | [Automation.Trigger.Cron](api.md#schema-Automation.Trigger.Cron) | [Automation.Trigger.Event](api.md#schema-Automation.Trigger.Event)

</details>

<details>

<summary><code>Automation.Trigger.At</code>object</summary>

| Field  | Type   | Required | Description                                                                                        |
| ------ | ------ | -------- | -------------------------------------------------------------------------------------------------- |
| `type` | "at"   | Required |                                                                                                    |
| `at`   | string | Required | An instant with an offset, a wall-clock time in tz such as "2026-10-27T09:00", or "in 10 minutes". |
| `tz`   | string | Optional | IANA time zone. Defaults to the configured timezone, then the server's local zone.                 |

</details>

<details>

<summary><code>Automation.Trigger.Cron</code>object</summary>

| Field  | Type   | Required | Description                                                                        |
| ------ | ------ | -------- | ---------------------------------------------------------------------------------- |
| `type` | "cron" | Required |                                                                                    |
| `cron` | string | Required |                                                                                    |
| `tz`   | string | Optional | IANA time zone. Defaults to the configured timezone, then the server's local zone. |

</details>

<details>

<summary><code>Automation.Trigger.Event</code>object</summary>

| Field    | Type    | Required | Description |
| -------- | ------- | -------- | ----------- |
| `type`   | "event" | Required |             |
| `server` | string  | Required |             |
| `event`  | string  | Required |             |
| `args`   | object  | Optional |             |

</details>

<details>

<summary><code>Automation.Trigger.Every</code>object</summary>

| Field   | Type                                                     | Required | Description                                                                        |
| ------- | -------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------- |
| `type`  | "every"                                                  | Required |                                                                                    |
| `every` | [Automation.Duration](api.md#schema-Automation.Duration) | Required |                                                                                    |
| `tz`    | string                                                   | Optional | IANA time zone. Defaults to the configured timezone, then the server's local zone. |

</details>

<details>

<summary><code>Automation.Trigger_1</code>Automation.Trigger.At | Automation.Trigger.Every | Automation.Trigger.Cron | Automation.Trigger.Event</summary>

[Automation.Trigger.At](api.md#schema-Automation.Trigger.At) | [Automation.Trigger.Every](api.md#schema-Automation.Trigger.Every) | [Automation.Trigger.Cron](api.md#schema-Automation.Trigger.Cron) | [Automation.Trigger.Event](api.md#schema-Automation.Trigger.Event)

</details>

<details>

<summary><code>Automation.UpdatePayload</code>object</summary>

| Field     | Type                                                           | Required | Description                                                                                    |
| --------- | -------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------------------- |
| `name`    | string                                                         | Optional | A short label shown in lists.                                                                  |
| `trigger` | [Automation.Trigger](api.md#schema-Automation.Trigger)         | Optional |                                                                                                |
| `action`  | [Automation.ActionInput](api.md#schema-Automation.ActionInput) | Optional |                                                                                                |
| `expires` | string \| false                                                | Optional | When it stops for good: an instant, a wall-clock time in tz, "in 8 hours", or false to remove. |
| `timeout` | string \| false                                                | Optional | Max run duration for code and shell only, like "10 minutes", or false to remove.               |
| `state`   | object                                                         | Optional |                                                                                                |

</details>

<details>

<summary><code>AutomationNotFoundErrorEncoded</code>object</summary>

| Field          | Type                      | Required | Description |
| -------------- | ------------------------- | -------- | ----------- |
| `_tag`         | "AutomationNotFoundError" | Required |             |
| `automationID` | string                    | Required |             |
| `message`      | string                    | Required |             |

</details>

<details>

<summary><code>Blob.Audio</code>object</summary>

| Field        | Type                                                 | Required | Description                                                                                  |
| ------------ | ---------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------- |
| `type`       | "audio"                                              | Required |                                                                                              |
| `id`         | [Blob.ID](api.md#schema-Blob.ID)                     | Required |                                                                                              |
| `sessionID`  | [Session.ID](api.md#schema-Session.ID) \| null       | Optional | The session the blob was made in. A label only: deleting the session keeps the blob.         |
| `mime`       | string                                               | Required |                                                                                              |
| `bytes`      | number                                               | Required |                                                                                              |
| `name`       | string \| null                                       | Optional |                                                                                              |
| `metadata`   | [Blob.Metadata](api.md#schema-Blob.Metadata) \| null | Optional |                                                                                              |
| `time`       | object                                               | Required |                                                                                              |
| `durationMs` | number \| null                                       | Optional | Length in milliseconds, read from the bytes when stored. Missing when the headers don't say. |

</details>

<details>

<summary><code>Blob.File</code>object</summary>

| Field       | Type                                                 | Required | Description                                                                          |
| ----------- | ---------------------------------------------------- | -------- | ------------------------------------------------------------------------------------ |
| `type`      | "file"                                               | Required |                                                                                      |
| `id`        | [Blob.ID](api.md#schema-Blob.ID)                     | Required |                                                                                      |
| `sessionID` | [Session.ID](api.md#schema-Session.ID) \| null       | Optional | The session the blob was made in. A label only: deleting the session keeps the blob. |
| `mime`      | string                                               | Required |                                                                                      |
| `bytes`     | number                                               | Required |                                                                                      |
| `name`      | string \| null                                       | Optional |                                                                                      |
| `metadata`  | [Blob.Metadata](api.md#schema-Blob.Metadata) \| null | Optional |                                                                                      |
| `time`      | object                                               | Required |                                                                                      |

</details>

<details>

<summary><code>Blob.ID</code>string</summary>

A stored blob, such as a generated video or an uploaded image

string

</details>

<details>

<summary><code>Blob.Image</code>object</summary>

| Field       | Type                                                 | Required | Description                                                                          |
| ----------- | ---------------------------------------------------- | -------- | ------------------------------------------------------------------------------------ |
| `type`      | "image"                                              | Required |                                                                                      |
| `id`        | [Blob.ID](api.md#schema-Blob.ID)                     | Required |                                                                                      |
| `sessionID` | [Session.ID](api.md#schema-Session.ID) \| null       | Optional | The session the blob was made in. A label only: deleting the session keeps the blob. |
| `mime`      | string                                               | Required |                                                                                      |
| `bytes`     | number                                               | Required |                                                                                      |
| `name`      | string \| null                                       | Optional |                                                                                      |
| `metadata`  | [Blob.Metadata](api.md#schema-Blob.Metadata) \| null | Optional |                                                                                      |
| `time`      | object                                               | Required |                                                                                      |
| `size`      | [Blob.Size](api.md#schema-Blob.Size) \| null         | Optional | Missing when the headers don't say.                                                  |

</details>

<details>

<summary><code>Blob.Info</code>Blob.Image | Blob.Video | Blob.Audio | Blob.File</summary>

[Blob.Image](api.md#schema-Blob.Image) | [Blob.Video](api.md#schema-Blob.Video) | [Blob.Audio](api.md#schema-Blob.Audio) | [Blob.File](api.md#schema-Blob.File)

</details>

<details>

<summary><code>Blob.ListCursor</code>string</summary>

Opaque pagination cursor returned as cursor.previous or cursor.next in the previous response.

string

</details>

<details>

<summary><code>Blob.ListResponse</code>object</summary>

| Field    | Type                                    | Required | Description |
| -------- | --------------------------------------- | -------- | ----------- |
| `data`   | [Blob.Info](api.md#schema-Blob.Info)\[] | Required |             |
| `cursor` | object                                  | Required |             |

</details>

<details>

<summary><code>Blob.Metadata</code>object</summary>

object

</details>

<details>

<summary><code>Blob.Size</code>object</summary>

Display size in pixels, rotation applied, read from the bytes when stored

| Field    | Type   | Required | Description |
| -------- | ------ | -------- | ----------- |
| `width`  | number | Required |             |
| `height` | number | Required |             |

</details>

<details>

<summary><code>Blob.UpdatePayload</code>object</summary>

| Field      | Type                                                 | Required | Description                                           |
| ---------- | ---------------------------------------------------- | -------- | ----------------------------------------------------- |
| `name`     | string \| null                                       | Optional |                                                       |
| `metadata` | [Blob.Metadata](api.md#schema-Blob.Metadata) \| null | Optional | Replaces the blob's metadata. At most 100 KB as JSON. |

</details>

<details>

<summary><code>Blob.Video</code>object</summary>

| Field        | Type                                                 | Required | Description                                                                                  |
| ------------ | ---------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------- |
| `type`       | "video"                                              | Required |                                                                                              |
| `id`         | [Blob.ID](api.md#schema-Blob.ID)                     | Required |                                                                                              |
| `sessionID`  | [Session.ID](api.md#schema-Session.ID) \| null       | Optional | The session the blob was made in. A label only: deleting the session keeps the blob.         |
| `mime`       | string                                               | Required |                                                                                              |
| `bytes`      | number                                               | Required |                                                                                              |
| `name`       | string \| null                                       | Optional |                                                                                              |
| `metadata`   | [Blob.Metadata](api.md#schema-Blob.Metadata) \| null | Optional |                                                                                              |
| `time`       | object                                               | Required |                                                                                              |
| `size`       | [Blob.Size](api.md#schema-Blob.Size) \| null         | Optional | Missing when the headers don't say.                                                          |
| `durationMs` | number \| null                                       | Optional | Length in milliseconds, read from the bytes when stored. Missing when the headers don't say. |

</details>

<details>

<summary><code>BlobNotFoundErrorEncoded</code>object</summary>

| Field     | Type                | Required | Description |
| --------- | ------------------- | -------- | ----------- |
| `_tag`    | "BlobNotFoundError" | Required |             |
| `blobID`  | string              | Required |             |
| `message` | string              | Required |             |

</details>

<details>

<summary><code>Command.Info</code>object</summary>

| Field         | Type   | Required | Description |
| ------------- | ------ | -------- | ----------- |
| `name`        | string | Required |             |
| `description` | string | Optional |             |

</details>

<details>

<summary><code>CommandExecutionErrorEncoded</code>object</summary>

| Field     | Type                    | Required | Description |
| --------- | ----------------------- | -------- | ----------- |
| `_tag`    | "CommandExecutionError" | Required |             |
| `command` | string                  | Required |             |
| `message` | string                  | Required |             |

</details>

<details>

<summary><code>CommandNotFoundErrorEncoded</code>object</summary>

| Field     | Type                   | Required | Description |
| --------- | ---------------------- | -------- | ----------- |
| `_tag`    | "CommandNotFoundError" | Required |             |
| `command` | string                 | Required |             |
| `message` | string                 | Required |             |

</details>

<details>

<summary><code>Config.AgentEncoded</code>object</summary>

| Field         | Type                                                           | Required | Description |
| ------------- | -------------------------------------------------------------- | -------- | ----------- |
| `model`       | [Config.ModelShort](api.md#schema-Config.ModelShort) \| object | Optional |             |
| `request`     | object                                                         | Optional |             |
| `system`      | string                                                         | Optional |             |
| `description` | string                                                         | Optional |             |
| `mode`        | "subagent" \| "primary" \| "all"                               | Optional |             |
| `hidden`      | boolean                                                        | Optional |             |
| `color`       | string                                                         | Optional |             |
| `steps`       | integer                                                        | Optional |             |
| `disabled`    | boolean                                                        | Optional |             |
| `permissions` | [Permission.Ruleset](api.md#schema-Permission.Ruleset)         | Optional |             |

</details>

<details>

<summary><code>Config.CommandEncoded</code>object</summary>

| Field         | Type                                                           | Required | Description                    |
| ------------- | -------------------------------------------------------------- | -------- | ------------------------------ |
| `template`    | string                                                         | Required |                                |
| `description` | string                                                         | Optional |                                |
| `agent`       | string                                                         | Optional |                                |
| `model`       | [Config.ModelShort](api.md#schema-Config.ModelShort) \| object | Optional |                                |
| `subagent`    | boolean                                                        | Optional |                                |
| `subtask`     | boolean                                                        | Optional | Deprecated alias for subagent. |

</details>

<details>

<summary><code>Config.Compaction.Percent</code>string</summary>

string

</details>

<details>

<summary><code>Config.DirectoryEncoded</code>object</summary>

| Field  | Type                                       | Required | Description |
| ------ | ------------------------------------------ | -------- | ----------- |
| `type` | "directory"                                | Required |             |
| `path` | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |

</details>

<details>

<summary><code>Config.DocumentEncoded</code>object</summary>

| Field  | Type                                                   | Required | Description |
| ------ | ------------------------------------------------------ | -------- | ----------- |
| `type` | "document"                                             | Required |             |
| `path` | [AbsolutePath](api.md#schema-AbsolutePath)             | Optional |             |
| `info` | [Config.InfoEncoded](api.md#schema-Config.InfoEncoded) | Required |             |

</details>

<details>

<summary><code>Config.Entry</code>Config.DocumentEncoded | Config.DirectoryEncoded</summary>

[Config.DocumentEncoded](api.md#schema-Config.DocumentEncoded) | [Config.DirectoryEncoded](api.md#schema-Config.DirectoryEncoded)

</details>

<details>

<summary><code>Config.Formatter.EntryEncoded</code>object</summary>

| Field         | Type      | Required | Description |
| ------------- | --------- | -------- | ----------- |
| `disabled`    | boolean   | Optional |             |
| `command`     | string\[] | Optional |             |
| `environment` | object    | Optional |             |
| `extensions`  | string\[] | Optional |             |

</details>

<details>

<summary><code>Config.Identity.CommandEncoded</code>object</summary>

| Field     | Type      | Required | Description                                                                                                                                                                                      |
| --------- | --------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `type`    | "command" | Required |                                                                                                                                                                                                  |
| `name`    | string    | Required | Name shown in messages, such as Acme SSO.                                                                                                                                                        |
| `command` | string\[] | Required | Program and arguments that print a token: either the bare token, or JSON with "token" and an optional "expires\_at" (ISO 8601 or Unix seconds). Runs on the machine running the opencode server. |

</details>

<details>

<summary><code>Config.Identity.OidcEncoded</code>object</summary>

| Field           | Type                                                         | Required | Description                                                                                      |
| --------------- | ------------------------------------------------------------ | -------- | ------------------------------------------------------------------------------------------------ |
| `type`          | "oidc"                                                       | Required |                                                                                                  |
| `name`          | string                                                       | Required | Name of the sign-in, such as Acme SSO. Providers offer it as "Sign in with \<name>" in /connect. |
| `issuer`        | string                                                       | Required | OpenID Connect issuer URL. Its endpoints are discovered from /.well-known/openid-configuration.  |
| `client_id`     | string                                                       | Required | Client ID registered with the identity provider.                                                 |
| `client_secret` | string                                                       | Optional |                                                                                                  |
| `scope`         | string                                                       | Optional |                                                                                                  |
| `token`         | [Config.Identity.Token](api.md#schema-Config.Identity.Token) | Optional |                                                                                                  |
| `callback_port` | integer                                                      | Optional |                                                                                                  |
| `redirect_uri`  | string                                                       | Optional |                                                                                                  |

</details>

<details>

<summary><code>Config.Identity.Token</code>"access" | "id"</summary>

Which token to send: "access" (default), the access token, or "id", the OpenID Connect ID token, for gateways that validate ID tokens.

`"access" | "id"`

</details>

<details>

<summary><code>Config.InfoEncoded</code>object</summary>

| Field           | Type                                                                                | Required | Description |
| --------------- | ----------------------------------------------------------------------------------- | -------- | ----------- |
| `$schema`       | string                                                                              | Optional |             |
| `shell`         | string                                                                              | Optional |             |
| `model`         | [Config.ModelShort](api.md#schema-Config.ModelShort) \| object                      | Optional |             |
| `default_agent` | string                                                                              | Optional |             |
| `update`        | "disable" \| "notify" \| "auto"                                                     | Optional |             |
| `share`         | "manual" \| "auto" \| "disabled"                                                    | Optional |             |
| `enterprise`    | object                                                                              | Optional |             |
| `username`      | string                                                                              | Optional |             |
| `timezone`      | string                                                                              | Optional |             |
| `automations`   | boolean                                                                             | Optional |             |
| `permissions`   | [Permission.Ruleset](api.md#schema-Permission.Ruleset)                              | Optional |             |
| `policies`      | object\[]                                                                           | Optional |             |
| `agents`        | object                                                                              | Optional |             |
| `snapshots`     | boolean                                                                             | Optional |             |
| `watcher`       | object                                                                              | Optional |             |
| `formatter`     | boolean \| object                                                                   | Optional |             |
| `lsp`           | boolean \| object                                                                   | Optional |             |
| `media`         | object                                                                              | Optional |             |
| `tool_output`   | object                                                                              | Optional |             |
| `mcp`           | object                                                                              | Optional |             |
| `compaction`    | object                                                                              | Optional |             |
| `skills`        | string\[]                                                                           | Optional |             |
| `commands`      | object                                                                              | Optional |             |
| `instructions`  | string\[]                                                                           | Optional |             |
| `references`    | object                                                                              | Optional |             |
| `websearch`     | false \| [ConfigWebSearch.InfoEncoded](api.md#schema-ConfigWebSearch.InfoEncoded)   | Optional |             |
| `plugins`       | string \| [Config.Plugin.EntryEncoded](api.md#schema-Config.Plugin.EntryEncoded)\[] | Optional |             |
| `worktree`      | [Config.Worktree](api.md#schema-Config.Worktree)                                    | Optional |             |
| `warming`       | boolean \| [Config.WarmingEncoded](api.md#schema-Config.WarmingEncoded)             | Optional |             |
| `providers`     | object                                                                              | Optional |             |
| `identities`    | object                                                                              | Optional |             |
| `experimental`  | object                                                                              | Optional |             |

</details>

<details>

<summary><code>Config.LSP.ServerEncoded</code>object</summary>

| Field            | Type      | Required | Description |
| ---------------- | --------- | -------- | ----------- |
| `command`        | string\[] | Required |             |
| `extensions`     | string\[] | Optional |             |
| `disabled`       | boolean   | Optional |             |
| `env`            | object    | Optional |             |
| `initialization` | object    | Optional |             |

</details>

<details>

<summary><code>Config.Model.Capabilities</code>object</summary>

| Field         | Type                                                           | Required | Description |
| ------------- | -------------------------------------------------------------- | -------- | ----------- |
| `tools`       | boolean                                                        | Optional |             |
| `freeform`    | [Tool.FreeformFormat](api.md#schema-Tool.FreeformFormat)\[]    | Optional |             |
| `input`       | string\[]                                                      | Optional |             |
| `output`      | string\[]                                                      | Optional |             |
| `temperature` | boolean                                                        | Optional |             |
| `reasoning`   | [Config.Model.Reasoning](api.md#schema-Config.Model.Reasoning) | Optional |             |

</details>

<details>

<summary><code>Config.Model.CostEncoded</code>object</summary>

| Field    | Type                                                                 | Required | Description |
| -------- | -------------------------------------------------------------------- | -------- | ----------- |
| `tier`   | object                                                               | Optional |             |
| `input`  | [Money.USDPerMillionTokens](api.md#schema-Money.USDPerMillionTokens) | Required |             |
| `output` | [Money.USDPerMillionTokens](api.md#schema-Money.USDPerMillionTokens) | Required |             |
| `cache`  | object                                                               | Optional |             |

</details>

<details>

<summary><code>Config.Model.Reasoning</code>object | object</summary>

object | object

</details>

<details>

<summary><code>Config.Model.Settings</code>object</summary>

| Field        | Type                                                     | Required | Description |
| ------------ | -------------------------------------------------------- | -------- | ----------- |
| `compaction` | [Provider.Compaction](api.md#schema-Provider.Compaction) | Optional |             |
| `cache`      | [Provider.Cache](api.md#schema-Provider.Cache)           | Optional |             |
| `encoding`   | [Provider.Encoding](api.md#schema-Provider.Encoding)     | Optional |             |

</details>

<details>

<summary><code>Config.Model.VariantSettings</code>object</summary>

| Field        | Type                                                     | Required | Description |
| ------------ | -------------------------------------------------------- | -------- | ----------- |
| `compaction` | [Provider.Compaction](api.md#schema-Provider.Compaction) | Optional |             |
| `encoding`   | [Provider.Encoding](api.md#schema-Provider.Encoding)     | Optional |             |

</details>

<details>

<summary><code>Config.ModelEncoded</code>object</summary>

| Field           | Type                                                                                                                                        | Required | Description                           |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------- |
| `modelID`       | string                                                                                                                                      | Optional |                                       |
| `type`          | [Model.Type](api.md#schema-Model.Type)                                                                                                      | Optional |                                       |
| `family`        | string                                                                                                                                      | Optional |                                       |
| `name`          | string                                                                                                                                      | Optional |                                       |
| `releaseDate`   | string                                                                                                                                      | Optional | Release date as YYYY-MM-DD or YYYY-MM |
| `compatibility` | [Model.Compatibility](api.md#schema-Model.Compatibility)                                                                                    | Optional |                                       |
| `package`       | string                                                                                                                                      | Optional |                                       |
| `realtime`      | [Model.Realtime](api.md#schema-Model.Realtime)                                                                                              | Optional |                                       |
| `settings`      | [Config.Model.Settings](api.md#schema-Config.Model.Settings)                                                                                | Optional |                                       |
| `headers`       | object                                                                                                                                      | Optional |                                       |
| `body`          | object                                                                                                                                      | Optional |                                       |
| `capabilities`  | [Config.Model.Capabilities](api.md#schema-Config.Model.Capabilities)                                                                        | Optional |                                       |
| `variants`      | object\[]                                                                                                                                   | Optional |                                       |
| `cost`          | [Config.Model.CostEncoded](api.md#schema-Config.Model.CostEncoded) \| [Config.Model.CostEncoded](api.md#schema-Config.Model.CostEncoded)\[] | Optional |                                       |
| `disabled`      | boolean                                                                                                                                     | Optional |                                       |
| `limit`         | object                                                                                                                                      | Optional |                                       |

</details>

<details>

<summary><code>Config.ModelShort</code>string</summary>

string

</details>

<details>

<summary><code>Config.Patch</code>object</summary>

| Field          | Type           | Required | Description |
| -------------- | -------------- | -------- | ----------- |
| `shell`        | string \| null | Optional |             |
| `agents`       | object         | Optional |             |
| `experimental` | object         | Optional |             |

</details>

<details>

<summary><code>Config.Plugin.EntryEncoded</code>object</summary>

| Field     | Type   | Required | Description |
| --------- | ------ | -------- | ----------- |
| `package` | string | Required |             |
| `options` | object | Optional |             |

</details>

<details>

<summary><code>Config.Provider.DiscoveryFormat</code>"openai" | "openrouter" | "litellm"</summary>

How to read the gateway's model list: \`openai\` reads model IDs, \`openrouter\` also limits, modalities, tool and reasoning support and prices, \`litellm\` reads LiteLLM's \`/v1/model/info\`.

`"openai" | "openrouter" | "litellm"`

</details>

<details>

<summary><code>Config.Provider.Settings</code>object</summary>

| Field           | Type                                                     | Required | Description |
| --------------- | -------------------------------------------------------- | -------- | ----------- |
| `timeout`       | number \| false                                          | Optional |             |
| `headerTimeout` | number \| false                                          | Optional |             |
| `chunkTimeout`  | number \| false                                          | Optional |             |
| `compaction`    | [Provider.Compaction](api.md#schema-Provider.Compaction) | Optional |             |
| `cache`         | [Provider.Cache](api.md#schema-Provider.Cache)           | Optional |             |
| `transport`     | [Provider.Transport](api.md#schema-Provider.Transport)   | Optional |             |
| `encoding`      | [Provider.Encoding](api.md#schema-Provider.Encoding)     | Optional |             |
| `tls`           | [Provider.Tls](api.md#schema-Provider.Tls)               | Optional |             |

</details>

<details>

<summary><code>Config.ProviderEncoded</code>object</summary>

| Field           | Type                                                               | Required | Description |
| --------------- | ------------------------------------------------------------------ | -------- | ----------- |
| `canonical`     | [Provider.ID](api.md#schema-Provider.ID)                           | Optional |             |
| `name`          | string                                                             | Optional |             |
| `env`           | string\[]                                                          | Optional |             |
| `package`       | string                                                             | Optional |             |
| `compatibility` | [Provider.Compatibility](api.md#schema-Provider.Compatibility)     | Optional |             |
| `settings`      | [Config.Provider.Settings](api.md#schema-Config.Provider.Settings) | Optional |             |
| `headers`       | object                                                             | Optional |             |
| `body`          | object                                                             | Optional |             |
| `identity`      | string                                                             | Optional |             |
| `discovery`     | object                                                             | Optional |             |
| `models`        | object                                                             | Optional |             |

</details>

<details>

<summary><code>Config.Reference.GitEncoded</code>object</summary>

| Field         | Type    | Required | Description |
| ------------- | ------- | -------- | ----------- |
| `repository`  | string  | Required |             |
| `branch`      | string  | Optional |             |
| `description` | string  | Optional |             |
| `hidden`      | boolean | Optional |             |

</details>

<details>

<summary><code>Config.Reference.LocalEncoded</code>object</summary>

| Field         | Type    | Required | Description |
| ------------- | ------- | -------- | ----------- |
| `path`        | string  | Required |             |
| `description` | string  | Optional |             |
| `hidden`      | boolean | Optional |             |

</details>

<details>

<summary><code>Config.WarmingEncoded</code>object</summary>

| Field      | Type             | Required | Description |
| ---------- | ---------------- | -------- | ----------- |
| `prompt`   | string           | Optional |             |
| `interval` | "auto" \| string | Optional |             |
| `duration` | string           | Optional |             |

</details>

<details>

<summary><code>Config.Worktree</code>object</summary>

| Field       | Type   | Required | Description |
| ----------- | ------ | -------- | ----------- |
| `directory` | string | Required |             |

</details>

<details>

<summary><code>ConfigShell.Option</code>object</summary>

| Field        | Type    | Required | Description |
| ------------ | ------- | -------- | ----------- |
| `path`       | string  | Required |             |
| `name`       | string  | Required |             |
| `acceptable` | boolean | Required |             |

</details>

<details>

<summary><code>ConfigWebSearch.InfoEncoded</code>object</summary>

| Field      | Type                                                   | Required | Description |
| ---------- | ------------------------------------------------------ | -------- | ----------- |
| `provider` | "random" \| [WebSearch.ID](api.md#schema-WebSearch.ID) | Required |             |

</details>

<details>

<summary><code>ConflictErrorEncoded</code>object</summary>

| Field      | Type            | Required | Description |
| ---------- | --------------- | -------- | ----------- |
| `_tag`     | "ConflictError" | Required |             |
| `message`  | string          | Required |             |
| `resource` | string \| null  | Optional |             |

</details>

<details>

<summary><code>Connection.CredentialInfo</code>object</summary>

| Field          | Type                                                 | Required | Description |
| -------------- | ---------------------------------------------------- | -------- | ----------- |
| `type`         | "credential"                                         | Required |             |
| `id`           | [Credential.ID](api.md#schema-Credential.ID)         | Required |             |
| `label`        | string                                               | Required |             |
| `method`       | "key" \| "oauth" \| "external"                       | Required |             |
| `status`       | [Connection.Status](api.md#schema-Connection.Status) | Optional |             |
| `experimental` | object                                               | Optional |             |

</details>

<details>

<summary><code>Connection.EnvInfo</code>object</summary>

| Field    | Type                                                 | Required | Description |
| -------- | ---------------------------------------------------- | -------- | ----------- |
| `type`   | "env"                                                | Required |             |
| `name`   | string                                               | Required |             |
| `status` | [Connection.Status](api.md#schema-Connection.Status) | Optional |             |

</details>

<details>

<summary><code>Connection.Info</code>Connection.CredentialInfo | Connection.EnvInfo</summary>

[Connection.CredentialInfo](api.md#schema-Connection.CredentialInfo) | [Connection.EnvInfo](api.md#schema-Connection.EnvInfo)

</details>

<details>

<summary><code>Connection.Status</code>object</summary>

| Field     | Type          | Required | Description |
| --------- | ------------- | -------- | ----------- |
| `status`  | "needs\_auth" | Required |             |
| `message` | string        | Required |             |
| `url`     | string        | Optional |             |

</details>

<details>

<summary><code>Credential.CreateInput</code>object</summary>

| Field           | Type                                               | Required | Description |
| --------------- | -------------------------------------------------- | -------- | ----------- |
| `id`            | [Credential.ID](api.md#schema-Credential.ID)       | Optional |             |
| `integrationID` | [Integration.ID](api.md#schema-Integration.ID)     | Required |             |
| `label`         | string                                             | Optional |             |
| `value`         | [Credential.Value](api.md#schema-Credential.Value) | Required |             |
| `activate`      | boolean                                            | Optional |             |

</details>

<details>

<summary><code>Credential.Entry</code>object</summary>

| Field           | Type                                               | Required | Description |
| --------------- | -------------------------------------------------- | -------- | ----------- |
| `id`            | [Credential.ID](api.md#schema-Credential.ID)       | Required |             |
| `integrationID` | [Integration.ID](api.md#schema-Integration.ID)     | Required |             |
| `label`         | string                                             | Required |             |
| `active`        | boolean                                            | Required |             |
| `value`         | [Credential.Value](api.md#schema-Credential.Value) | Required |             |

</details>

<details>

<summary><code>Credential.External</code>object</summary>

| Field      | Type                                                       | Required | Description |
| ---------- | ---------------------------------------------------------- | -------- | ----------- |
| `type`     | "external"                                                 | Required |             |
| `methodID` | [Integration.MethodID](api.md#schema-Integration.MethodID) | Required |             |
| `metadata` | object                                                     | Optional |             |

</details>

<details>

<summary><code>Credential.ID</code>string</summary>

string

</details>

<details>

<summary><code>Credential.Key</code>object</summary>

| Field      | Type   | Required | Description |
| ---------- | ------ | -------- | ----------- |
| `type`     | "key"  | Required |             |
| `key`      | string | Required |             |
| `metadata` | object | Optional |             |

</details>

<details>

<summary><code>Credential.OAuth</code>object</summary>

| Field      | Type                                                       | Required | Description |
| ---------- | ---------------------------------------------------------- | -------- | ----------- |
| `type`     | "oauth"                                                    | Required |             |
| `methodID` | [Integration.MethodID](api.md#schema-Integration.MethodID) | Required |             |
| `refresh`  | string                                                     | Required |             |
| `access`   | string                                                     | Required |             |
| `expires`  | integer                                                    | Required |             |
| `metadata` | object                                                     | Optional |             |

</details>

<details>

<summary><code>Credential.Value</code>Credential.OAuth | Credential.Key | Credential.External</summary>

[Credential.OAuth](api.md#schema-Credential.OAuth) | [Credential.Key](api.md#schema-Credential.Key) | [Credential.External](api.md#schema-Credential.External)

</details>

<details>

<summary><code>EnvSecret.ID</code>string</summary>

string

</details>

<details>

<summary><code>EnvSecret.Name</code>string</summary>

POSIX-style uppercase environment variable name (e.g. ELEVENLABS\_API\_KEY).

string

</details>

<details>

<summary><code>EnvSecret.Scope</code>"global" | "project"</summary>

`"global" | "project"`

</details>

<details>

<summary><code>EnvSecret.SetInput</code>object</summary>

| Field       | Type                                             | Required | Description |
| ----------- | ------------------------------------------------ | -------- | ----------- |
| `name`      | [EnvSecret.Name](api.md#schema-EnvSecret.Name)   | Required |             |
| `value`     | string                                           | Required |             |
| `scope`     | [EnvSecret.Scope](api.md#schema-EnvSecret.Scope) | Required |             |
| `projectID` | [Project.ID](api.md#schema-Project.ID)           | Optional |             |

</details>

<details>

<summary><code>EnvSecret.Summary</code>object</summary>

| Field         | Type                                             | Required | Description |
| ------------- | ------------------------------------------------ | -------- | ----------- |
| `id`          | [EnvSecret.ID](api.md#schema-EnvSecret.ID)       | Required |             |
| `name`        | [EnvSecret.Name](api.md#schema-EnvSecret.Name)   | Required |             |
| `scope`       | [EnvSecret.Scope](api.md#schema-EnvSecret.Scope) | Required |             |
| `projectID`   | [Project.ID](api.md#schema-Project.ID)           | Optional |             |
| `timeCreated` | integer                                          | Required |             |
| `timeUpdated` | integer                                          | Required |             |

</details>

<details>

<summary><code>Event.ID</code>string</summary>

string

</details>

<details>

<summary><code>Event.Seq</code>integer</summary>

integer

</details>

<details>

<summary><code>Event.VersionEncoded_c3ea984aceae</code>2</summary>

`2`

</details>

<details>

<summary><code>Event.VersionEncoded_c77c5abcb68d</code>1</summary>

`1`

</details>

<details>

<summary><code>EventLog.Synced</code>object</summary>

Marker emitted once when a log read reaches its captured watermark. The reader holds every event committed at or below seq.

| Field         | Type                                 | Required | Description |
| ------------- | ------------------------------------ | -------- | ----------- |
| `type`        | "log.synced"                         | Required |             |
| `aggregateID` | string                               | Required |             |
| `seq`         | [Event.Seq](api.md#schema-Event.Seq) | Optional |             |

</details>

<details>

<summary><code>FileDiff.Info</code>object</summary>

| Field       | Type                               | Required | Description |
| ----------- | ---------------------------------- | -------- | ----------- |
| `file`      | string                             | Required |             |
| `patch`     | string                             | Required |             |
| `additions` | integer                            | Required |             |
| `deletions` | integer                            | Required |             |
| `status`    | "added" \| "deleted" \| "modified" | Required |             |
| `more`      | true                               | Optional |             |

</details>

<details>

<summary><code>FileNotFoundErrorEncoded</code>object</summary>

| Field     | Type                | Required | Description |
| --------- | ------------------- | -------- | ----------- |
| `_tag`    | "FileNotFoundError" | Required |             |
| `path`    | string              | Required |             |
| `message` | string              | Required |             |

</details>

<details>

<summary><code>FileSystem.Entry</code>object</summary>

| Field  | Type                                       | Required | Description |
| ------ | ------------------------------------------ | -------- | ----------- |
| `path` | [RelativePath](api.md#schema-RelativePath) | Required |             |
| `type` | "file" \| "directory"                      | Required |             |

</details>

<details>

<summary><code>FileSystem.Write</code>object</summary>

| Field  | Type                                       | Required | Description |
| ------ | ------------------------------------------ | -------- | ----------- |
| `path` | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |

</details>

<details>

<summary><code>ForbiddenErrorEncoded</code>object</summary>

| Field     | Type             | Required | Description |
| --------- | ---------------- | -------- | ----------- |
| `_tag`    | "ForbiddenError" | Required |             |
| `message` | string           | Required |             |

</details>

<details>

<summary><code>Form.Answer</code>object</summary>

object

</details>

<details>

<summary><code>Form.Answer_1</code>object</summary>

object

</details>

<details>

<summary><code>Form.BooleanField</code>object</summary>

| Field         | Type                                    | Required | Description |
| ------------- | --------------------------------------- | -------- | ----------- |
| `key`         | string                                  | Required |             |
| `title`       | string                                  | Optional |             |
| `description` | string                                  | Optional |             |
| `required`    | boolean                                 | Optional |             |
| `hidden`      | boolean                                 | Optional |             |
| `when`        | [Form.When](api.md#schema-Form.When)\[] | Optional |             |
| `type`        | "boolean"                               | Required |             |
| `default`     | boolean                                 | Optional |             |

</details>

<details>

<summary><code>Form.BooleanField_1</code>object</summary>

| Field         | Type                                         | Required | Description |
| ------------- | -------------------------------------------- | -------- | ----------- |
| `key`         | string                                       | Required |             |
| `title`       | string                                       | Optional |             |
| `description` | string                                       | Optional |             |
| `required`    | boolean                                      | Optional |             |
| `hidden`      | boolean                                      | Optional |             |
| `when`        | [Form.When\_1](api.md#schema-Form.When_1)\[] | Optional |             |
| `type`        | "boolean"                                    | Required |             |
| `default`     | boolean                                      | Optional |             |

</details>

<details>

<summary><code>Form.CreatePayload</code>object</summary>

| Field      | Type                                         | Required | Description |
| ---------- | -------------------------------------------- | -------- | ----------- |
| `id`       | [Form.ID](api.md#schema-Form.ID) \| null     | Optional |             |
| `title`    | string                                       | Required |             |
| `metadata` | [Form.Metadata](api.md#schema-Form.Metadata) | Optional |             |
| `fields`   | [Form.Fields](api.md#schema-Form.Fields)     | Required |             |

</details>

<details>

<summary><code>Form.Detail</code>object</summary>

| Field       | Type                                         | Required | Description |
| ----------- | -------------------------------------------- | -------- | ----------- |
| `id`        | [Form.ID](api.md#schema-Form.ID)             | Required |             |
| `sessionID` | string                                       | Required |             |
| `title`     | string                                       | Required |             |
| `metadata`  | [Form.Metadata](api.md#schema-Form.Metadata) | Optional |             |
| `fields`    | [Form.Fields](api.md#schema-Form.Fields)     | Required |             |
| `state`     | [Form.State](api.md#schema-Form.State)       | Required |             |

</details>

<details>

<summary><code>Form.ExternalField</code>object</summary>

| Field         | Type       | Required | Description |
| ------------- | ---------- | -------- | ----------- |
| `key`         | string     | Required |             |
| `type`        | "external" | Required |             |
| `url`         | string     | Required |             |
| `title`       | string     | Optional |             |
| `description` | string     | Optional |             |

</details>

<details>

<summary><code>Form.Field</code>Form.StringField | Form.NumberField | Form.IntegerField | Form.BooleanField | Form.MultiselectField | Form.ExternalField</summary>

[Form.StringField](api.md#schema-Form.StringField) | [Form.NumberField](api.md#schema-Form.NumberField) | [Form.IntegerField](api.md#schema-Form.IntegerField) | [Form.BooleanField](api.md#schema-Form.BooleanField) | [Form.MultiselectField](api.md#schema-Form.MultiselectField) | [Form.ExternalField](api.md#schema-Form.ExternalField)

</details>

<details>

<summary><code>Form.Field_1</code>Form.StringField_1 | Form.NumberField_1 | Form.IntegerField_1 | Form.BooleanField_1 | Form.MultiselectField_1 | Form.ExternalField</summary>

[Form.StringField\_1](api.md#schema-Form.StringField_1) | [Form.NumberField\_1](api.md#schema-Form.NumberField_1) | [Form.IntegerField\_1](api.md#schema-Form.IntegerField_1) | [Form.BooleanField\_1](api.md#schema-Form.BooleanField_1) | [Form.MultiselectField\_1](api.md#schema-Form.MultiselectField_1) | [Form.ExternalField](api.md#schema-Form.ExternalField)

</details>

<details>

<summary><code>Form.Fields</code>Form.Field[]</summary>

[Form.Field](api.md#schema-Form.Field)\[]

</details>

<details>

<summary><code>Form.Fields_1</code>Form.Field_1[]</summary>

[Form.Field\_1](api.md#schema-Form.Field_1)\[]

</details>

<details>

<summary><code>Form.ID</code>string</summary>

string

</details>

<details>

<summary><code>Form.Info</code>object</summary>

| Field       | Type                                         | Required | Description |
| ----------- | -------------------------------------------- | -------- | ----------- |
| `id`        | [Form.ID](api.md#schema-Form.ID)             | Required |             |
| `sessionID` | string                                       | Required |             |
| `title`     | string                                       | Required |             |
| `metadata`  | [Form.Metadata](api.md#schema-Form.Metadata) | Optional |             |
| `fields`    | [Form.Fields](api.md#schema-Form.Fields)     | Required |             |

</details>

<details>

<summary><code>Form.Info_1</code>object</summary>

| Field       | Type                                          | Required | Description |
| ----------- | --------------------------------------------- | -------- | ----------- |
| `id`        | [Form.ID](api.md#schema-Form.ID)              | Required |             |
| `sessionID` | string                                        | Required |             |
| `title`     | string                                        | Required |             |
| `metadata`  | [Form.Metadata](api.md#schema-Form.Metadata)  | Optional |             |
| `fields`    | [Form.Fields\_1](api.md#schema-Form.Fields_1) | Required |             |

</details>

<details>

<summary><code>Form.IntegerField</code>object</summary>

| Field         | Type                                         | Required | Description |
| ------------- | -------------------------------------------- | -------- | ----------- |
| `key`         | string                                       | Required |             |
| `title`       | string                                       | Optional |             |
| `description` | string                                       | Optional |             |
| `required`    | boolean                                      | Optional |             |
| `hidden`      | boolean                                      | Optional |             |
| `when`        | [Form.When](api.md#schema-Form.When)\[]      | Optional |             |
| `type`        | "integer"                                    | Required |             |
| `minimum`     | number \| "Infinity" \| "-Infinity" \| "NaN" | Optional |             |
| `maximum`     | number \| "Infinity" \| "-Infinity" \| "NaN" | Optional |             |
| `default`     | number \| "Infinity" \| "-Infinity" \| "NaN" | Optional |             |

</details>

<details>

<summary><code>Form.IntegerField_1</code>object</summary>

| Field         | Type                                         | Required | Description |
| ------------- | -------------------------------------------- | -------- | ----------- |
| `key`         | string                                       | Required |             |
| `title`       | string                                       | Optional |             |
| `description` | string                                       | Optional |             |
| `required`    | boolean                                      | Optional |             |
| `hidden`      | boolean                                      | Optional |             |
| `when`        | [Form.When\_1](api.md#schema-Form.When_1)\[] | Optional |             |
| `type`        | "integer"                                    | Required |             |
| `minimum`     | number \| "NaN" \| "Infinity" \| "-Infinity" | Optional |             |
| `maximum`     | number \| "NaN" \| "Infinity" \| "-Infinity" | Optional |             |
| `default`     | number \| "NaN" \| "Infinity" \| "-Infinity" | Optional |             |

</details>

<details>

<summary><code>Form.Metadata</code>object</summary>

object

</details>

<details>

<summary><code>Form.MultiselectField</code>object</summary>

| Field         | Type                                        | Required | Description |
| ------------- | ------------------------------------------- | -------- | ----------- |
| `key`         | string                                      | Required |             |
| `title`       | string                                      | Optional |             |
| `description` | string                                      | Optional |             |
| `required`    | boolean                                     | Optional |             |
| `hidden`      | boolean                                     | Optional |             |
| `when`        | [Form.When](api.md#schema-Form.When)\[]     | Optional |             |
| `type`        | "multiselect"                               | Required |             |
| `options`     | [Form.Option](api.md#schema-Form.Option)\[] | Required |             |
| `minItems`    | integer                                     | Optional |             |
| `maxItems`    | integer                                     | Optional |             |
| `custom`      | boolean                                     | Optional |             |
| `default`     | string\[]                                   | Optional |             |

</details>

<details>

<summary><code>Form.MultiselectField_1</code>object</summary>

| Field         | Type                                         | Required | Description |
| ------------- | -------------------------------------------- | -------- | ----------- |
| `key`         | string                                       | Required |             |
| `title`       | string                                       | Optional |             |
| `description` | string                                       | Optional |             |
| `required`    | boolean                                      | Optional |             |
| `hidden`      | boolean                                      | Optional |             |
| `when`        | [Form.When\_1](api.md#schema-Form.When_1)\[] | Optional |             |
| `type`        | "multiselect"                                | Required |             |
| `options`     | [Form.Option](api.md#schema-Form.Option)\[]  | Required |             |
| `minItems`    | integer                                      | Optional |             |
| `maxItems`    | integer                                      | Optional |             |
| `custom`      | boolean                                      | Optional |             |
| `default`     | string\[]                                    | Optional |             |

</details>

<details>

<summary><code>Form.NumberField</code>object</summary>

| Field         | Type                                         | Required | Description |
| ------------- | -------------------------------------------- | -------- | ----------- |
| `key`         | string                                       | Required |             |
| `title`       | string                                       | Optional |             |
| `description` | string                                       | Optional |             |
| `required`    | boolean                                      | Optional |             |
| `hidden`      | boolean                                      | Optional |             |
| `when`        | [Form.When](api.md#schema-Form.When)\[]      | Optional |             |
| `type`        | "number"                                     | Required |             |
| `minimum`     | number \| "Infinity" \| "-Infinity" \| "NaN" | Optional |             |
| `maximum`     | number \| "Infinity" \| "-Infinity" \| "NaN" | Optional |             |
| `default`     | number \| "Infinity" \| "-Infinity" \| "NaN" | Optional |             |

</details>

<details>

<summary><code>Form.NumberField_1</code>object</summary>

| Field         | Type                                         | Required | Description |
| ------------- | -------------------------------------------- | -------- | ----------- |
| `key`         | string                                       | Required |             |
| `title`       | string                                       | Optional |             |
| `description` | string                                       | Optional |             |
| `required`    | boolean                                      | Optional |             |
| `hidden`      | boolean                                      | Optional |             |
| `when`        | [Form.When\_1](api.md#schema-Form.When_1)\[] | Optional |             |
| `type`        | "number"                                     | Required |             |
| `minimum`     | number \| "NaN" \| "Infinity" \| "-Infinity" | Optional |             |
| `maximum`     | number \| "NaN" \| "Infinity" \| "-Infinity" | Optional |             |
| `default`     | number \| "NaN" \| "Infinity" \| "-Infinity" | Optional |             |

</details>

<details>

<summary><code>Form.Option</code>object</summary>

| Field         | Type   | Required | Description |
| ------------- | ------ | -------- | ----------- |
| `value`       | string | Required |             |
| `label`       | string | Required |             |
| `description` | string | Optional |             |

</details>

<details>

<summary><code>Form.Reply</code>object</summary>

| Field    | Type                                     | Required | Description |
| -------- | ---------------------------------------- | -------- | ----------- |
| `answer` | [Form.Answer](api.md#schema-Form.Answer) | Required |             |

</details>

<details>

<summary><code>Form.State</code>object | object | object</summary>

object | object | object

</details>

<details>

<summary><code>Form.StringField</code>object</summary>

| Field         | Type                                        | Required | Description |
| ------------- | ------------------------------------------- | -------- | ----------- |
| `key`         | string                                      | Required |             |
| `title`       | string                                      | Optional |             |
| `description` | string                                      | Optional |             |
| `required`    | boolean                                     | Optional |             |
| `hidden`      | boolean                                     | Optional |             |
| `when`        | [Form.When](api.md#schema-Form.When)\[]     | Optional |             |
| `type`        | "string"                                    | Required |             |
| `format`      | "email" \| "uri" \| "date" \| "date-time"   | Optional |             |
| `minLength`   | integer                                     | Optional |             |
| `maxLength`   | integer                                     | Optional |             |
| `pattern`     | string                                      | Optional |             |
| `placeholder` | string                                      | Optional |             |
| `default`     | string                                      | Optional |             |
| `options`     | [Form.Option](api.md#schema-Form.Option)\[] | Optional |             |
| `custom`      | boolean                                     | Optional |             |

</details>

<details>

<summary><code>Form.StringField_1</code>object</summary>

| Field         | Type                                         | Required | Description |
| ------------- | -------------------------------------------- | -------- | ----------- |
| `key`         | string                                       | Required |             |
| `title`       | string                                       | Optional |             |
| `description` | string                                       | Optional |             |
| `required`    | boolean                                      | Optional |             |
| `hidden`      | boolean                                      | Optional |             |
| `when`        | [Form.When\_1](api.md#schema-Form.When_1)\[] | Optional |             |
| `type`        | "string"                                     | Required |             |
| `format`      | "email" \| "uri" \| "date" \| "date-time"    | Optional |             |
| `minLength`   | integer                                      | Optional |             |
| `maxLength`   | integer                                      | Optional |             |
| `pattern`     | string                                       | Optional |             |
| `placeholder` | string                                       | Optional |             |
| `default`     | string                                       | Optional |             |
| `options`     | [Form.Option](api.md#schema-Form.Option)\[]  | Optional |             |
| `custom`      | boolean                                      | Optional |             |

</details>

<details>

<summary><code>Form.Value</code>string | number | "Infinity" | "-Infinity" | "NaN" | boolean | string[]</summary>

string | number | "Infinity" | "-Infinity" | "NaN" | boolean | string\[]

</details>

<details>

<summary><code>Form.Value_1</code>string | number | "NaN" | "Infinity" | "-Infinity" | boolean | string[]</summary>

string | number | "NaN" | "Infinity" | "-Infinity" | boolean | string\[]

</details>

<details>

<summary><code>Form.When</code>object</summary>

| Field   | Type                                                              | Required | Description |
| ------- | ----------------------------------------------------------------- | -------- | ----------- |
| `key`   | string                                                            | Required |             |
| `op`    | "eq" \| "neq"                                                     | Required |             |
| `value` | string \| number \| "Infinity" \| "-Infinity" \| "NaN" \| boolean | Required |             |

</details>

<details>

<summary><code>Form.When_1</code>object</summary>

| Field   | Type                                                              | Required | Description |
| ------- | ----------------------------------------------------------------- | -------- | ----------- |
| `key`   | string                                                            | Required |             |
| `op`    | "eq" \| "neq"                                                     | Required |             |
| `value` | string \| number \| "NaN" \| "Infinity" \| "-Infinity" \| boolean | Required |             |

</details>

<details>

<summary><code>FormAlreadySettledErrorEncoded</code>object</summary>

| Field     | Type                      | Required | Description |
| --------- | ------------------------- | -------- | ----------- |
| `_tag`    | "FormAlreadySettledError" | Required |             |
| `id`      | string                    | Required |             |
| `message` | string                    | Required |             |

</details>

<details>

<summary><code>FormInvalidAnswerErrorEncoded</code>object</summary>

| Field     | Type                     | Required | Description |
| --------- | ------------------------ | -------- | ----------- |
| `_tag`    | "FormInvalidAnswerError" | Required |             |
| `id`      | string                   | Required |             |
| `message` | string                   | Required |             |

</details>

<details>

<summary><code>FormNotFoundErrorEncoded</code>object</summary>

| Field     | Type                | Required | Description |
| --------- | ------------------- | -------- | ----------- |
| `_tag`    | "FormNotFoundError" | Required |             |
| `id`      | string              | Required |             |
| `message` | string              | Required |             |

</details>

<details>

<summary><code>Generate.ChoiceAnswer</code>object</summary>

| Field           | Type                                                       | Required | Description |
| --------------- | ---------------------------------------------------------- | -------- | ----------- |
| `type`          | "choice"                                                   | Required |             |
| `name`          | string                                                     | Required |             |
| `choice`        | [Generate.ChoiceValue](api.md#schema-Generate.ChoiceValue) | Required |             |
| `probabilities` | object\[]                                                  | Required |             |
| `confidence`    | number                                                     | Required |             |

</details>

<details>

<summary><code>Generate.ChoiceQuestion</code>object</summary>

Pick one value from a fixed set

| Field          | Type      | Required | Description                                              |
| -------------- | --------- | -------- | -------------------------------------------------------- |
| `type`         | "choice"  | Required |                                                          |
| `name`         | string    | Required | Unique within the request; echoed on the matching answer |
| `instructions` | string    | Required |                                                          |
| `choices`      | object\[] | Required |                                                          |

</details>

<details>

<summary><code>Generate.ChoiceValue</code>string | boolean</summary>

Choice values are typed: true and "true" are different values

string | boolean

</details>

<details>

<summary><code>Generate.DecisionAnswer</code>Generate.PredicateAnswer | Generate.ChoiceAnswer | Generate.ScoreAnswer | Generate.ErrorAnswer</summary>

[Generate.PredicateAnswer](api.md#schema-Generate.PredicateAnswer) | [Generate.ChoiceAnswer](api.md#schema-Generate.ChoiceAnswer) | [Generate.ScoreAnswer](api.md#schema-Generate.ScoreAnswer) | [Generate.ErrorAnswer](api.md#schema-Generate.ErrorAnswer)

</details>

<details>

<summary><code>Generate.DecisionFilePart</code>object</summary>

| Field  | Type                                         | Required | Description |
| ------ | -------------------------------------------- | -------- | ----------- |
| `type` | "file"                                       | Required |             |
| `data` | [Prompt.Base64](api.md#schema-Prompt.Base64) | Required |             |
| `mime` | string                                       | Required |             |
| `name` | string                                       | Optional |             |

</details>

<details>

<summary><code>Generate.DecisionJsonPart</code>object</summary>

| Field   | Type   | Required | Description |
| ------- | ------ | -------- | ----------- |
| `type`  | "json" | Required |             |
| `value` | object | Required |             |

</details>

<details>

<summary><code>Generate.DecisionPart</code>Generate.DecisionTextPart | Generate.DecisionJsonPart | Generate.DecisionFilePart</summary>

[Generate.DecisionTextPart](api.md#schema-Generate.DecisionTextPart) | [Generate.DecisionJsonPart](api.md#schema-Generate.DecisionJsonPart) | [Generate.DecisionFilePart](api.md#schema-Generate.DecisionFilePart)

</details>

<details>

<summary><code>Generate.DecisionQuestion</code>Generate.PredicateQuestion | Generate.ChoiceQuestion | Generate.ScoreQuestion</summary>

[Generate.PredicateQuestion](api.md#schema-Generate.PredicateQuestion) | [Generate.ChoiceQuestion](api.md#schema-Generate.ChoiceQuestion) | [Generate.ScoreQuestion](api.md#schema-Generate.ScoreQuestion)

</details>

<details>

<summary><code>Generate.DecisionRequest</code>object</summary>

| Field       | Type                                                                    | Required | Description                                                             |
| ----------- | ----------------------------------------------------------------------- | -------- | ----------------------------------------------------------------------- |
| `model`     | [Model.Ref](api.md#schema-Model.Ref)                                    | Required |                                                                         |
| `input`     | [Generate.DecisionPart](api.md#schema-Generate.DecisionPart)\[]         | Required | The evidence every question is asked about, in order                    |
| `questions` | [Generate.DecisionQuestion](api.md#schema-Generate.DecisionQuestion)\[] | Required | Question names must be unique; duplicates fail with InvalidRequestError |

</details>

<details>

<summary><code>Generate.DecisionResult</code>object</summary>

| Field     | Type                                                                | Required | Description                                |
| --------- | ------------------------------------------------------------------- | -------- | ------------------------------------------ |
| `answers` | [Generate.DecisionAnswer](api.md#schema-Generate.DecisionAnswer)\[] | Required | One answer per question, in question order |
| `cost`    | [Money.USD](api.md#schema-Money.USD)                                | Optional |                                            |
| `tokens`  | [Generate.Usage](api.md#schema-Generate.Usage)                      | Optional |                                            |
| `native`  | [Generate.Native](api.md#schema-Generate.Native)                    | Optional |                                            |

</details>

<details>

<summary><code>Generate.DecisionTextPart</code>object</summary>

| Field  | Type   | Required | Description |
| ------ | ------ | -------- | ----------- |
| `type` | "text" | Required |             |
| `text` | string | Required |             |

</details>

<details>

<summary><code>Generate.ErrorAnswer</code>object</summary>

This one question has no answer; the other answers still came back

| Field     | Type    | Required | Description                                         |
| --------- | ------- | -------- | --------------------------------------------------- |
| `type`    | "error" | Required |                                                     |
| `name`    | string  | Required |                                                     |
| `reason`  | string  | Required | Why the question has no answer, for example refusal |
| `message` | string  | Optional |                                                     |

</details>

<details>

<summary><code>Generate.File</code>object</summary>

| Field  | Type                                         | Required | Description |
| ------ | -------------------------------------------- | -------- | ----------- |
| `data` | [Prompt.Base64](api.md#schema-Prompt.Base64) | Required |             |
| `mime` | string                                       | Required |             |
| `name` | string                                       | Optional |             |

</details>

<details>

<summary><code>Generate.ImageAspect</code>string</summary>

Aspect ratio as width:height, for example 16:9

string

</details>

<details>

<summary><code>Generate.ImageFile</code>object</summary>

| Field  | Type                                         | Required | Description |
| ------ | -------------------------------------------- | -------- | ----------- |
| `data` | [Prompt.Base64](api.md#schema-Prompt.Base64) | Required |             |
| `mime` | string                                       | Required |             |
| `name` | string                                       | Optional |             |

</details>

<details>

<summary><code>Generate.ImageOutput</code>object</summary>

| Field  | Type                                         | Required | Description |
| ------ | -------------------------------------------- | -------- | ----------- |
| `type` | "image"                                      | Required |             |
| `data` | [Prompt.Base64](api.md#schema-Prompt.Base64) | Required |             |
| `mime` | string                                       | Required |             |
| `name` | string                                       | Optional |             |

</details>

<details>

<summary><code>Generate.ImageRequest</code>object</summary>

| Field        | Type                                                               | Required | Description |
| ------------ | ------------------------------------------------------------------ | -------- | ----------- |
| `model`      | [Model.Ref](api.md#schema-Model.Ref)                               | Required |             |
| `prompt`     | string                                                             | Required |             |
| `images`     | [Generate.File](api.md#schema-Generate.File)\[]                    | Optional |             |
| `n`          | integer                                                            | Optional |             |
| `aspect`     | [Generate.ImageAspect](api.md#schema-Generate.ImageAspect)         | Optional |             |
| `resolution` | [Generate.ImageResolution](api.md#schema-Generate.ImageResolution) | Optional |             |

</details>

<details>

<summary><code>Generate.ImageResolution</code>"1K" | "2K" | "4K" | string</summary>

Size tier such as 1K, 2K or 4K; 1K is about as many pixels as 1024x1024 at the requested aspect

"1K" | "2K" | "4K" | string

</details>

<details>

<summary><code>Generate.ImageResult</code>object</summary>

| Field      | Type                                                          | Required | Description |
| ---------- | ------------------------------------------------------------- | -------- | ----------- |
| `images`   | [Generate.ImageOutput](api.md#schema-Generate.ImageOutput)\[] | Required |             |
| `cost`     | [Money.USD](api.md#schema-Money.USD)                          | Optional |             |
| `tokens`   | [Generate.Usage](api.md#schema-Generate.Usage)                | Optional |             |
| `native`   | [Generate.Native](api.md#schema-Generate.Native)              | Optional |             |
| `warnings` | string\[]                                                     | Optional |             |

</details>

<details>

<summary><code>Generate.Native</code>object</summary>

Provider-specific data the shared fields do not cover

object

</details>

<details>

<summary><code>Generate.PredicateAnswer</code>object</summary>

| Field         | Type        | Required | Description |
| ------------- | ----------- | -------- | ----------- |
| `type`        | "predicate" | Required |             |
| `name`        | string      | Required |             |
| `probability` | number      | Required |             |

</details>

<details>

<summary><code>Generate.PredicateQuestion</code>object</summary>

The probability that a statement is true

| Field          | Type        | Required | Description                                              |
| -------------- | ----------- | -------- | -------------------------------------------------------- |
| `type`         | "predicate" | Required |                                                          |
| `name`         | string      | Required | Unique within the request; echoed on the matching answer |
| `instructions` | string      | Required |                                                          |
| `criteria`     | object      | Optional |                                                          |

</details>

<details>

<summary><code>Generate.ScoreAnswer</code>object</summary>

| Field           | Type      | Required | Description                                                     |
| --------------- | --------- | -------- | --------------------------------------------------------------- |
| `type`          | "score"   | Required |                                                                 |
| `name`          | string    | Required |                                                                 |
| `score`         | number    | Required | Probability-weighted level index, so it can fall between levels |
| `probabilities` | object\[] | Required |                                                                 |
| `confidence`    | number    | Required |                                                                 |

</details>

<details>

<summary><code>Generate.ScoreQuestion</code>object</summary>

Place the input on ordered levels, lowest first

| Field          | Type      | Required | Description                                              |
| -------------- | --------- | -------- | -------------------------------------------------------- |
| `type`         | "score"   | Required |                                                          |
| `name`         | string    | Required | Unique within the request; echoed on the matching answer |
| `instructions` | string    | Required |                                                          |
| `levels`       | object\[] | Required |                                                          |

</details>

<details>

<summary><code>Generate.SpeechRequest</code>object</summary>

| Field          | Type                                 | Required | Description                                                         |
| -------------- | ------------------------------------ | -------- | ------------------------------------------------------------------- |
| `model`        | [Model.Ref](api.md#schema-Model.Ref) | Required |                                                                     |
| `text`         | string                               | Required | Text to speak; expressive models read inline tags such as \[laughs] |
| `voice`        | string                               | Optional |                                                                     |
| `format`       | string                               | Optional |                                                                     |
| `speed`        | number                               | Optional |                                                                     |
| `language`     | string                               | Optional |                                                                     |
| `instructions` | string                               | Optional |                                                                     |

</details>

<details>

<summary><code>Generate.TranscriptionRequest</code>object</summary>

| Field        | Type                                                      | Required | Description |
| ------------ | --------------------------------------------------------- | -------- | ----------- |
| `model`      | [Model.Ref](api.md#schema-Model.Ref)                      | Required |             |
| `audio`      | [Generate.File](api.md#schema-Generate.File)              | Required |             |
| `images`     | [Generate.ImageFile](api.md#schema-Generate.ImageFile)\[] | Optional |             |
| `language`   | string                                                    | Optional |             |
| `prompt`     | string                                                    | Optional |             |
| `timestamps` | "segment" \| "word"                                       | Optional |             |

</details>

<details>

<summary><code>Generate.TranscriptionResult</code>object</summary>

| Field      | Type                                                                          | Required | Description |
| ---------- | ----------------------------------------------------------------------------- | -------- | ----------- |
| `text`     | string                                                                        | Required |             |
| `language` | string                                                                        | Optional |             |
| `duration` | number                                                                        | Optional |             |
| `segments` | [Generate.TranscriptionTiming](api.md#schema-Generate.TranscriptionTiming)\[] | Optional |             |
| `words`    | [Generate.TranscriptionTiming](api.md#schema-Generate.TranscriptionTiming)\[] | Optional |             |
| `cost`     | [Money.USD](api.md#schema-Money.USD)                                          | Optional |             |
| `tokens`   | [Generate.Usage](api.md#schema-Generate.Usage)                                | Optional |             |
| `native`   | [Generate.Native](api.md#schema-Generate.Native)                              | Optional |             |

</details>

<details>

<summary><code>Generate.TranscriptionTiming</code>object</summary>

| Field          | Type   | Required | Description |
| -------------- | ------ | -------- | ----------- |
| `text`         | string | Required |             |
| `startSeconds` | number | Required |             |
| `endSeconds`   | number | Required |             |

</details>

<details>

<summary><code>Generate.Usage</code>object</summary>

Token counts, when the provider reports them

| Field    | Type   | Required | Description |
| -------- | ------ | -------- | ----------- |
| `input`  | number | Optional |             |
| `output` | number | Optional |             |

</details>

<details>

<summary><code>Generate.VideoAspect</code>Generate.ImageAspect | "auto"</summary>

Aspect ratio as width:height, or auto to follow the start image

[Generate.ImageAspect](api.md#schema-Generate.ImageAspect) | "auto"

</details>

<details>

<summary><code>Generate.VideoCompleted</code>object</summary>

| Field    | Type                                               | Required | Description                                                                                 |
| -------- | -------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------- |
| `id`     | [Generate.VideoID](api.md#schema-Generate.VideoID) | Required |                                                                                             |
| `status` | "completed"                                        | Required |                                                                                             |
| `blobs`  | [Blob.Info](api.md#schema-Blob.Info)\[]            | Required | The finished videos, usually one. Read each with GET /api/experimental/blob/:blobID/content |

</details>

<details>

<summary><code>Generate.VideoError</code>object</summary>

| Field    | Type                                                                 | Required | Description |
| -------- | -------------------------------------------------------------------- | -------- | ----------- |
| `id`     | [Generate.VideoID](api.md#schema-Generate.VideoID)                   | Required |             |
| `status` | "error"                                                              | Required |             |
| `error`  | string                                                               | Required |             |
| `reason` | [Generate.VideoErrorReason](api.md#schema-Generate.VideoErrorReason) | Required |             |

</details>

<details>

<summary><code>Generate.VideoErrorReason</code>"failed" | "cancelled" | "expired" | "unknown"</summary>

failed: the provider failed the job. cancelled: the provider cancelled it. expired: the provider expired it. unknown: the provider gave no result in time

`"failed" | "cancelled" | "expired" | "unknown"`

</details>

<details>

<summary><code>Generate.VideoID</code>string</summary>

string

</details>

<details>

<summary><code>Generate.VideoJob</code>Generate.VideoRunning | Generate.VideoCompleted | Generate.VideoError</summary>

[Generate.VideoRunning](api.md#schema-Generate.VideoRunning) | [Generate.VideoCompleted](api.md#schema-Generate.VideoCompleted) | [Generate.VideoError](api.md#schema-Generate.VideoError)

</details>

<details>

<summary><code>Generate.VideoRequest</code>object</summary>

| Field        | Type                                                               | Required | Description |
| ------------ | ------------------------------------------------------------------ | -------- | ----------- |
| `model`      | [Model.Ref](api.md#schema-Model.Ref)                               | Required |             |
| `prompt`     | string                                                             | Required |             |
| `start`      | [Generate.ImageFile](api.md#schema-Generate.ImageFile)             | Optional |             |
| `end`        | [Generate.ImageFile](api.md#schema-Generate.ImageFile)             | Optional |             |
| `references` | [Generate.File](api.md#schema-Generate.File)\[]                    | Optional |             |
| `duration`   | integer                                                            | Optional |             |
| `aspect`     | [Generate.VideoAspect](api.md#schema-Generate.VideoAspect)         | Optional |             |
| `resolution` | [Generate.VideoResolution](api.md#schema-Generate.VideoResolution) | Optional |             |
| `sound`      | boolean                                                            | Optional |             |

</details>

<details>

<summary><code>Generate.VideoResolution</code>"480p" | "720p" | "1080p" | "4k" | string</summary>

"480p" | "720p" | "1080p" | "4k" | string

</details>

<details>

<summary><code>Generate.VideoRunning</code>object</summary>

| Field    | Type                                               | Required | Description |
| -------- | -------------------------------------------------- | -------- | ----------- |
| `id`     | [Generate.VideoID](api.md#schema-Generate.VideoID) | Required |             |
| `status` | "running"                                          | Required |             |

</details>

<details>

<summary><code>GenerateDecisionsResponse</code>object</summary>

| Field  | Type                                                             | Required | Description |
| ------ | ---------------------------------------------------------------- | -------- | ----------- |
| `data` | [Generate.DecisionResult](api.md#schema-Generate.DecisionResult) | Required |             |

</details>

<details>

<summary><code>GenerateImageResponse</code>object</summary>

| Field  | Type                                                       | Required | Description |
| ------ | ---------------------------------------------------------- | -------- | ----------- |
| `data` | [Generate.ImageResult](api.md#schema-Generate.ImageResult) | Required |             |

</details>

<details>

<summary><code>GenerateTextResponse</code>object</summary>

| Field  | Type   | Required | Description |
| ------ | ------ | -------- | ----------- |
| `data` | object | Required |             |

</details>

<details>

<summary><code>GenerateTranscriptionResponse</code>object</summary>

| Field  | Type                                                                       | Required | Description |
| ------ | -------------------------------------------------------------------------- | -------- | ----------- |
| `data` | [Generate.TranscriptionResult](api.md#schema-Generate.TranscriptionResult) | Required |             |

</details>

<details>

<summary><code>GenerateVideoCreateResponse</code>object</summary>

| Field  | Type                                                         | Required | Description |
| ------ | ------------------------------------------------------------ | -------- | ----------- |
| `data` | [Generate.VideoRunning](api.md#schema-Generate.VideoRunning) | Required |             |

</details>

<details>

<summary><code>GenerateVideoGetResponse</code>object</summary>

| Field  | Type                                                 | Required | Description |
| ------ | ---------------------------------------------------- | -------- | ----------- |
| `data` | [Generate.VideoJob](api.md#schema-Generate.VideoJob) | Required |             |

</details>

<details>

<summary><code>Instruction.Hash</code>string</summary>

string

</details>

<details>

<summary><code>Instruction.Key</code>string</summary>

string

</details>

<details>

<summary><code>InstructionEntry.Info</code>object</summary>

| Field   | Type                                                       | Required | Description                                       |
| ------- | ---------------------------------------------------------- | -------- | ------------------------------------------------- |
| `key`   | [InstructionEntry.Key](api.md#schema-InstructionEntry.Key) | Required |                                                   |
| `value` | object                                                     | Required | JSON value attached to the session's instructions |

</details>

<details>

<summary><code>InstructionEntry.Key</code>string</summary>

Instruction entry key (lowercase alphanumerics plus . \_ -)

string

</details>

<details>

<summary><code>InstructionEntry.Snapshot</code>object[]</summary>

object\[]

</details>

<details>

<summary><code>InstructionEntryValueTooLargeErrorEncoded</code>object</summary>

| Field         | Type                                 | Required | Description |
| ------------- | ------------------------------------ | -------- | ----------- |
| `_tag`        | "InstructionEntryValueTooLargeError" | Required |             |
| `actualBytes` | integer                              | Required |             |
| `maxBytes`    | integer                              | Required |             |
| `message`     | string                               | Required |             |

</details>

<details>

<summary><code>Integration.AttemptEncoded</code>object</summary>

| Field          | Type                                                         | Required | Description |
| -------------- | ------------------------------------------------------------ | -------- | ----------- |
| `attemptID`    | [Integration.AttemptID](api.md#schema-Integration.AttemptID) | Required |             |
| `url`          | string                                                       | Required |             |
| `instructions` | string                                                       | Required |             |
| `mode`         | "auto" \| "code"                                             | Required |             |
| `paste`        | true                                                         | Optional |             |
| `notice`       | string                                                       | Optional |             |
| `time`         | object                                                       | Required |             |

</details>

<details>

<summary><code>Integration.AttemptID</code>string</summary>

string

</details>

<details>

<summary><code>Integration.AttemptStatus</code>object | object | object | object</summary>

object | object | object | object

</details>

<details>

<summary><code>Integration.CommandAttempt</code>object</summary>

| Field       | Type                                                         | Required | Description |
| ----------- | ------------------------------------------------------------ | -------- | ----------- |
| `attemptID` | [Integration.AttemptID](api.md#schema-Integration.AttemptID) | Required |             |
| `time`      | object                                                       | Required |             |

</details>

<details>

<summary><code>Integration.CommandAttemptStatus</code>object | object | object | object</summary>

object | object | object | object

</details>

<details>

<summary><code>Integration.CommandMethod</code>object</summary>

| Field     | Type                                                       | Required | Description |
| --------- | ---------------------------------------------------------- | -------- | ----------- |
| `id`      | [Integration.MethodID](api.md#schema-Integration.MethodID) | Required |             |
| `type`    | "command"                                                  | Required |             |
| `label`   | string                                                     | Required |             |
| `command` | string\[]                                                  | Required |             |

</details>

<details>

<summary><code>Integration.EnvMethod</code>object</summary>

| Field   | Type      | Required | Description |
| ------- | --------- | -------- | ----------- |
| `type`  | "env"     | Required |             |
| `names` | string\[] | Required |             |

</details>

<details>

<summary><code>Integration.ExternalMethod</code>object</summary>

| Field   | Type                                                       | Required | Description |
| ------- | ---------------------------------------------------------- | -------- | ----------- |
| `id`    | [Integration.MethodID](api.md#schema-Integration.MethodID) | Required |             |
| `type`  | "external"                                                 | Required |             |
| `label` | string                                                     | Required |             |
| `form`  | [Form.Fields](api.md#schema-Form.Fields)                   | Optional |             |

</details>

<details>

<summary><code>Integration.ID</code>string</summary>

string

</details>

<details>

<summary><code>Integration.Info</code>object</summary>

| Field          | Type                                                      | Required | Description |
| -------------- | --------------------------------------------------------- | -------- | ----------- |
| `id`           | [Integration.ID](api.md#schema-Integration.ID)            | Required |             |
| `name`         | string                                                    | Required |             |
| `metadata`     | object                                                    | Optional |             |
| `methods`      | [Integration.Method](api.md#schema-Integration.Method)\[] | Required |             |
| `connections`  | [Connection.Info](api.md#schema-Connection.Info)\[]       | Required |             |
| `experimental` | object                                                    | Optional |             |

</details>

<details>

<summary><code>Integration.KeyMethod</code>object</summary>

| Field   | Type                                     | Required | Description |
| ------- | ---------------------------------------- | -------- | ----------- |
| `type`  | "key"                                    | Required |             |
| `label` | string                                   | Optional |             |
| `form`  | [Form.Fields](api.md#schema-Form.Fields) | Optional |             |

</details>

<details>

<summary><code>Integration.Method</code>Integration.OAuthMethod | Integration.CommandMethod | Integration.KeyMethod | Integration.ExternalMethod | Integration.EnvMethod</summary>

[Integration.OAuthMethod](api.md#schema-Integration.OAuthMethod) | [Integration.CommandMethod](api.md#schema-Integration.CommandMethod) | [Integration.KeyMethod](api.md#schema-Integration.KeyMethod) | [Integration.ExternalMethod](api.md#schema-Integration.ExternalMethod) | [Integration.EnvMethod](api.md#schema-Integration.EnvMethod)

</details>

<details>

<summary><code>Integration.MethodID</code>string</summary>

string

</details>

<details>

<summary><code>Integration.OAuthMethod</code>object</summary>

| Field   | Type                                                       | Required | Description |
| ------- | ---------------------------------------------------------- | -------- | ----------- |
| `id`    | [Integration.MethodID](api.md#schema-Integration.MethodID) | Required |             |
| `type`  | "oauth"                                                    | Required |             |
| `label` | string                                                     | Required |             |
| `form`  | [Form.Fields](api.md#schema-Form.Fields)                   | Optional |             |

</details>

<details>

<summary><code>IntegrationAttemptNotFoundErrorEncoded</code>object</summary>

| Field           | Type                              | Required | Description |
| --------------- | --------------------------------- | -------- | ----------- |
| `_tag`          | "IntegrationAttemptNotFoundError" | Required |             |
| `integrationID` | string                            | Required |             |
| `attemptID`     | string                            | Required |             |
| `message`       | string                            | Required |             |

</details>

<details>

<summary><code>IntegrationMethodNotFoundErrorEncoded</code>object</summary>

| Field           | Type                             | Required | Description |
| --------------- | -------------------------------- | -------- | ----------- |
| `_tag`          | "IntegrationMethodNotFoundError" | Required |             |
| `integrationID` | string                           | Required |             |
| `methodID`      | string                           | Required |             |
| `message`       | string                           | Required |             |

</details>

<details>

<summary><code>IntegrationNotFoundErrorEncoded</code>object</summary>

| Field           | Type                       | Required | Description |
| --------------- | -------------------------- | -------- | ----------- |
| `_tag`          | "IntegrationNotFoundError" | Required |             |
| `integrationID` | string                     | Required |             |
| `message`       | string                     | Required |             |

</details>

<details>

<summary><code>InvalidCursorErrorEncoded</code>object</summary>

| Field     | Type                 | Required | Description |
| --------- | -------------------- | -------- | ----------- |
| `_tag`    | "InvalidCursorError" | Required |             |
| `message` | string               | Required |             |

</details>

<details>

<summary><code>InvalidRequestErrorEncoded</code>object</summary>

| Field     | Type                  | Required | Description |
| --------- | --------------------- | -------- | ----------- |
| `_tag`    | "InvalidRequestError" | Required |             |
| `message` | string                | Required |             |
| `kind`    | string \| null        | Optional |             |
| `field`   | string \| null        | Optional |             |

</details>

<details>

<summary><code>Job.CodeMode</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `kind`      | "codemode"                                 | Required |             |
| `id`        | string                                     | Required |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)     | Required |             |
| `status`    | [Job.Status](api.md#schema-Job.Status)     | Required |             |
| `title`     | string                                     | Optional |             |
| `time`      | [Job.Time](api.md#schema-Job.Time)         | Required |             |
| `progress`  | [Job.Progress](api.md#schema-Job.Progress) | Optional |             |

</details>

<details>

<summary><code>Job.Image</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `kind`      | "image"                                    | Required |             |
| `id`        | string                                     | Required |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)     | Required |             |
| `status`    | [Job.Status](api.md#schema-Job.Status)     | Required |             |
| `title`     | string                                     | Optional |             |
| `time`      | [Job.Time](api.md#schema-Job.Time)         | Required |             |
| `progress`  | [Job.Progress](api.md#schema-Job.Progress) | Optional |             |
| `path`      | string                                     | Required |             |
| `model`     | string                                     | Required |             |

</details>

<details>

<summary><code>Job.Info</code>Job.Shell | Job.Subagent | Job.Image | Job.Video | Job.CodeMode</summary>

[Job.Shell](api.md#schema-Job.Shell) | [Job.Subagent](api.md#schema-Job.Subagent) | [Job.Image](api.md#schema-Job.Image) | [Job.Video](api.md#schema-Job.Video) | [Job.CodeMode](api.md#schema-Job.CodeMode)

</details>

<details>

<summary><code>Job.Kind</code>"shell" | "subagent" | "image" | "video" | "codemode"</summary>

`"shell" | "subagent" | "image" | "video" | "codemode"`

</details>

<details>

<summary><code>Job.Progress</code>object</summary>

| Field        | Type      | Required | Description                                                                                        |
| ------------ | --------- | -------- | -------------------------------------------------------------------------------------------------- |
| `progress`   | number    | Optional | Completed units of work (0..1 fraction when total is omitted, or progress/total when total is set) |
| `total`      | number    | Optional | Total units of work, matching MCP progress notifications when known                                |
| `message`    | string    | Optional | Human-readable status label for the current step                                                   |
| `phase`      | string    | Optional | Coarse phase identifier such as rendering, refining, or finalizing                                 |
| `etaSeconds` | number    | Optional | Estimated seconds remaining until completion                                                       |
| `previews`   | string\[] | Optional | Preview URLs or URIs produced while the job is running                                             |

</details>

<details>

<summary><code>Job.Shell</code>object</summary>

| Field        | Type                                       | Required | Description |
| ------------ | ------------------------------------------ | -------- | ----------- |
| `kind`       | "shell"                                    | Required |             |
| `id`         | string                                     | Required |             |
| `sessionID`  | [Session.ID](api.md#schema-Session.ID)     | Required |             |
| `status`     | [Job.Status](api.md#schema-Job.Status)     | Required |             |
| `title`      | string                                     | Optional |             |
| `time`       | [Job.Time](api.md#schema-Job.Time)         | Required |             |
| `progress`   | [Job.Progress](api.md#schema-Job.Progress) | Optional |             |
| `shellID`    | string                                     | Required |             |
| `command`    | string                                     | Required |             |
| `persistent` | boolean                                    | Optional |             |

</details>

<details>

<summary><code>Job.Status</code>"running" | "completed" | "error" | "cancelled"</summary>

`"running" | "completed" | "error" | "cancelled"`

</details>

<details>

<summary><code>Job.Subagent</code>object</summary>

| Field            | Type                                       | Required | Description |
| ---------------- | ------------------------------------------ | -------- | ----------- |
| `kind`           | "subagent"                                 | Required |             |
| `id`             | string                                     | Required |             |
| `sessionID`      | [Session.ID](api.md#schema-Session.ID)     | Required |             |
| `status`         | [Job.Status](api.md#schema-Job.Status)     | Required |             |
| `title`          | string                                     | Optional |             |
| `time`           | [Job.Time](api.md#schema-Job.Time)         | Required |             |
| `progress`       | [Job.Progress](api.md#schema-Job.Progress) | Optional |             |
| `childSessionID` | [Session.ID](api.md#schema-Session.ID)     | Required |             |
| `agent`          | string                                     | Required |             |
| `description`    | string                                     | Required |             |

</details>

<details>

<summary><code>Job.Time</code>object</summary>

| Field       | Type   | Required | Description                                     |
| ----------- | ------ | -------- | ----------------------------------------------- |
| `started`   | number | Required | Start time in milliseconds since the Unix epoch |
| `completed` | number | Optional |                                                 |

</details>

<details>

<summary><code>Job.Video</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `kind`      | "video"                                    | Required |             |
| `id`        | string                                     | Required |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)     | Required |             |
| `status`    | [Job.Status](api.md#schema-Job.Status)     | Required |             |
| `title`     | string                                     | Optional |             |
| `time`      | [Job.Time](api.md#schema-Job.Time)         | Required |             |
| `progress`  | [Job.Progress](api.md#schema-Job.Progress) | Optional |             |
| `path`      | string                                     | Required |             |

</details>

<details>

<summary><code>Location.PublicInfo</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `directory` | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |
| `project`   | object                                     | Required |             |

</details>

<details>

<summary><code>Location.PublicRef</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `directory` | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |

</details>

<details>

<summary><code>Location.Ref</code>object</summary>

| Field         | Type                                       | Required | Description |
| ------------- | ------------------------------------------ | -------- | ----------- |
| `directory`   | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |
| `workspaceID` | [Workspace.ID](api.md#schema-Workspace.ID) | Optional |             |

</details>

<details>

<summary><code>LocationNotFoundErrorEncoded</code>object</summary>

| Field      | Type                                                   | Required | Description |
| ---------- | ------------------------------------------------------ | -------- | ----------- |
| `_tag`     | "LocationNotFoundError"                                | Required |             |
| `location` | [Location.PublicRef](api.md#schema-Location.PublicRef) | Required |             |
| `message`  | string                                                 | Required |             |

</details>

<details>

<summary><code>Machine.AddPayload</code>object</summary>

| Field     | Type                                            | Required | Description |
| --------- | ----------------------------------------------- | -------- | ----------- |
| `name`    | string                                          | Required |             |
| `reach`   | [Machine.Reach](api.md#schema-Machine.Reach)\[] | Required |             |
| `replace` | boolean \| null                                 | Optional |             |

</details>

<details>

<summary><code>Machine.FileEntry</code>object</summary>

| Field  | Type                  | Required | Description                                                        |
| ------ | --------------------- | -------- | ------------------------------------------------------------------ |
| `path` | string                | Required | The entry's machine path; Windows drive paths use forward slashes. |
| `type` | "file" \| "directory" | Required |                                                                    |

</details>

<details>

<summary><code>Machine.FileTicket</code>object</summary>

| Field     | Type            | Required | Description                                                                       |
| --------- | --------------- | -------- | --------------------------------------------------------------------------------- |
| `url`     | string          | Required | The server-relative read URL, carrying the ticket when the server has a password. |
| `expires` | integer \| null | Optional | When the ticket expires, in milliseconds.                                         |

</details>

<details>

<summary><code>Machine.Info</code>object</summary>

| Field    | Type                                           | Required | Description |
| -------- | ---------------------------------------------- | -------- | ----------- |
| `id`     | string                                         | Required |             |
| `status` | [Machine.Status](api.md#schema-Machine.Status) | Required |             |

</details>

<details>

<summary><code>Machine.Invite</code>object</summary>

| Field     | Type                                                      | Required | Description |
| --------- | --------------------------------------------------------- | -------- | ----------- |
| `name`    | string                                                    | Required |             |
| `join`    | string                                                    | Required |             |
| `expires` | integer                                                   | Required |             |
| `reach`   | [Machine.Reach](api.md#schema-Machine.Reach) \| object\[] | Required |             |

</details>

<details>

<summary><code>Machine.Reach</code>object</summary>

| Field  | Type   | Required | Description |
| ------ | ------ | -------- | ----------- |
| `type` | "url"  | Required |             |
| `url`  | string | Required |             |

</details>

<details>

<summary><code>Machine.Refusal</code>object | object</summary>

object | object

</details>

<details>

<summary><code>Machine.Status</code>object | object | object | object</summary>

object | object | object | object

</details>

<details>

<summary><code>Machine.Transport</code>object | object</summary>

object | object

</details>

<details>

<summary><code>Machine.UpdateMode</code>"drain" | "force"</summary>

`"drain" | "force"`

</details>

<details>

<summary><code>Machine.UpdatePayload</code>object</summary>

| Field     | Type                                                   | Required | Description |
| --------- | ------------------------------------------------------ | -------- | ----------- |
| `version` | string                                                 | Optional |             |
| `mode`    | [Machine.UpdateMode](api.md#schema-Machine.UpdateMode) | Optional |             |

</details>

<details>

<summary><code>Machine.UpdateResult</code>object</summary>

| Field              | Type                                                     | Required | Description |
| ------------------ | -------------------------------------------------------- | -------- | ----------- |
| `machine`          | string                                                   | Required |             |
| `version`          | [Machine.Version](api.md#schema-Machine.Version)         | Required |             |
| `state`            | [Machine.UpdateState](api.md#schema-Machine.UpdateState) | Required |             |
| `runningProcesses` | integer                                                  | Optional |             |
| `activeForwards`   | integer                                                  | Optional |             |

</details>

<details>

<summary><code>Machine.UpdateState</code>"downloading" | "draining" | "restarting" | "up-to-date"</summary>

`"downloading" | "draining" | "restarting" | "up-to-date"`

</details>

<details>

<summary><code>Machine.Version</code>string</summary>

string

</details>

<details>

<summary><code>MachineNotFoundErrorEncoded</code>object</summary>

| Field     | Type                   | Required | Description |
| --------- | ---------------------- | -------- | ----------- |
| `_tag`    | "MachineNotFoundError" | Required |             |
| `machine` | string                 | Required |             |
| `message` | string                 | Required |             |

</details>

<details>

<summary><code>Mcp.AppCallResult</code>object</summary>

| Field               | Type      | Required | Description |
| ------------------- | --------- | -------- | ----------- |
| `isError`           | boolean   | Required |             |
| `content`           | object\[] | Required |             |
| `structuredContent` | object    | Optional |             |
| `_meta`             | object    | Optional |             |

</details>

<details>

<summary><code>Mcp.LocalConfigEncoded</code>object</summary>

| Field         | Type                                       | Required | Description |
| ------------- | ------------------------------------------ | -------- | ----------- |
| `type`        | "local"                                    | Required |             |
| `command`     | string\[]                                  | Required |             |
| `cwd`         | string                                     | Optional |             |
| `environment` | object                                     | Optional |             |
| `disabled`    | boolean                                    | Optional |             |
| `codemode`    | boolean                                    | Optional |             |
| `timeout`     | object                                     | Optional |             |
| `protocol`    | [Mcp.Protocol](api.md#schema-Mcp.Protocol) | Optional |             |
| `pool`        | boolean                                    | Optional |             |

</details>

<details>

<summary><code>Mcp.OAuthConfigEncoded</code>object</summary>

| Field                      | Type    | Required | Description |
| -------------------------- | ------- | -------- | ----------- |
| `client_id`                | string  | Optional |             |
| `client_secret`            | string  | Optional |             |
| `scope`                    | string  | Optional |             |
| `callback_port`            | integer | Optional |             |
| `redirect_uri`             | string  | Optional |             |
| `auth_server_metadata_url` | string  | Optional |             |

</details>

<details>

<summary><code>Mcp.Protocol</code>"legacy" | "auto" | "2026-07-28"</summary>

MCP protocol negotiation. "auto" (default) probes for the 2026-07-28 revision and falls back to legacy when the server does not support it. "legacy" opens with the initialize handshake and speaks protocol revisions up to 2025-11-25. "2026-07-28" requires that revision and fails otherwise.

`"legacy" | "auto" | "2026-07-28"`

</details>

<details>

<summary><code>Mcp.RemoteConfigEncoded</code>object</summary>

| Field      | Type                                                                    | Required | Description |
| ---------- | ----------------------------------------------------------------------- | -------- | ----------- |
| `type`     | "remote"                                                                | Required |             |
| `url`      | string                                                                  | Required |             |
| `headers`  | object                                                                  | Optional |             |
| `oauth`    | [Mcp.OAuthConfigEncoded](api.md#schema-Mcp.OAuthConfigEncoded) \| false | Optional |             |
| `identity` | string                                                                  | Optional |             |
| `disabled` | boolean                                                                 | Optional |             |
| `codemode` | boolean                                                                 | Optional |             |
| `timeout`  | object                                                                  | Optional |             |
| `protocol` | [Mcp.Protocol](api.md#schema-Mcp.Protocol)                              | Optional |             |
| `pool`     | boolean                                                                 | Optional |             |

</details>

<details>

<summary><code>Mcp.Resource</code>object</summary>

| Field         | Type   | Required | Description |
| ------------- | ------ | -------- | ----------- |
| `server`      | string | Required |             |
| `name`        | string | Required |             |
| `uri`         | string | Required |             |
| `description` | string | Optional |             |
| `mimeType`    | string | Optional |             |

</details>

<details>

<summary><code>Mcp.ResourceCatalog</code>object</summary>

| Field       | Type                                                          | Required | Description |
| ----------- | ------------------------------------------------------------- | -------- | ----------- |
| `resources` | [Mcp.Resource](api.md#schema-Mcp.Resource)\[]                 | Required |             |
| `templates` | [Mcp.ResourceTemplate](api.md#schema-Mcp.ResourceTemplate)\[] | Required |             |

</details>

<details>

<summary><code>Mcp.ResourceContent</code>object</summary>

| Field      | Type                                                                | Required | Description |
| ---------- | ------------------------------------------------------------------- | -------- | ----------- |
| `server`   | string                                                              | Required |             |
| `uri`      | string                                                              | Required |             |
| `contents` | [Mcp.ResourceContentPart](api.md#schema-Mcp.ResourceContentPart)\[] | Required |             |

</details>

<details>

<summary><code>Mcp.ResourceContentPart</code>object | object</summary>

object | object

</details>

<details>

<summary><code>Mcp.ResourceTemplate</code>object</summary>

| Field         | Type   | Required | Description |
| ------------- | ------ | -------- | ----------- |
| `server`      | string | Required |             |
| `name`        | string | Required |             |
| `uriTemplate` | string | Required |             |
| `description` | string | Optional |             |
| `mimeType`    | string | Optional |             |

</details>

<details>

<summary><code>Mcp.Server</code>object</summary>

| Field           | Type                                                                                                                                                                                                                                                                                                   | Required | Description |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- | ----------- |
| `name`          | string                                                                                                                                                                                                                                                                                                 | Required |             |
| `status`        | [Mcp.Status.Connected](api.md#schema-Mcp.Status.Connected) \| [Mcp.Status.Pending](api.md#schema-Mcp.Status.Pending) \| [Mcp.Status.Disabled](api.md#schema-Mcp.Status.Disabled) \| [Mcp.Status.Failed](api.md#schema-Mcp.Status.Failed) \| [Mcp.Status.NeedsAuth](api.md#schema-Mcp.Status.NeedsAuth) | Required |             |
| `title`         | string                                                                                                                                                                                                                                                                                                 | Optional |             |
| `integrationID` | [Integration.ID](api.md#schema-Integration.ID)                                                                                                                                                                                                                                                         | Optional |             |

</details>

<details>

<summary><code>Mcp.Status.Connected</code>object</summary>

| Field    | Type        | Required | Description |
| -------- | ----------- | -------- | ----------- |
| `status` | "connected" | Required |             |

</details>

<details>

<summary><code>Mcp.Status.Disabled</code>object</summary>

| Field    | Type       | Required | Description |
| -------- | ---------- | -------- | ----------- |
| `status` | "disabled" | Required |             |

</details>

<details>

<summary><code>Mcp.Status.Failed</code>object</summary>

| Field    | Type     | Required | Description |
| -------- | -------- | -------- | ----------- |
| `status` | "failed" | Required |             |
| `error`  | string   | Required |             |

</details>

<details>

<summary><code>Mcp.Status.NeedsAuth</code>object</summary>

| Field    | Type          | Required | Description |
| -------- | ------------- | -------- | ----------- |
| `status` | "needs\_auth" | Required |             |
| `error`  | string        | Required |             |

</details>

<details>

<summary><code>Mcp.Status.Pending</code>object</summary>

| Field    | Type      | Required | Description |
| -------- | --------- | -------- | ----------- |
| `status` | "pending" | Required |             |

</details>

<details>

<summary><code>McpServerNotFoundErrorEncoded</code>object</summary>

| Field     | Type                     | Required | Description |
| --------- | ------------------------ | -------- | ----------- |
| `_tag`    | "McpServerNotFoundError" | Required |             |
| `server`  | string                   | Required |             |
| `message` | string                   | Required |             |

</details>

<details>

<summary><code>MediaHash</code>string</summary>

string

</details>

<details>

<summary><code>MessageNotFoundErrorEncoded</code>object</summary>

| Field       | Type                   | Required | Description |
| ----------- | ---------------------- | -------- | ----------- |
| `_tag`      | "MessageNotFoundError" | Required |             |
| `sessionID` | string                 | Required |             |
| `messageID` | string                 | Required |             |
| `message`   | string                 | Required |             |

</details>

<details>

<summary><code>Model.CacheFormat</code>"anthropic" | "alibaba"</summary>

`"anthropic" | "alibaba"`

</details>

<details>

<summary><code>Model.Capabilities</code>object</summary>

| Field         | Type                                                        | Required | Description |
| ------------- | ----------------------------------------------------------- | -------- | ----------- |
| `tools`       | boolean                                                     | Required |             |
| `freeform`    | [Tool.FreeformFormat](api.md#schema-Tool.FreeformFormat)\[] | Optional |             |
| `input`       | string\[]                                                   | Required |             |
| `output`      | string\[]                                                   | Required |             |
| `temperature` | boolean                                                     | Optional |             |

</details>

<details>

<summary><code>Model.Compatibility</code>object</summary>

| Field                          | Type                                                       | Required | Description |
| ------------------------------ | ---------------------------------------------------------- | -------- | ----------- |
| `reasoningField`               | [Model.ReasoningField](api.md#schema-Model.ReasoningField) | Optional |             |
| `requireReasoning`             | boolean                                                    | Optional |             |
| `maxTokensField`               | [Model.MaxTokensField](api.md#schema-Model.MaxTokensField) | Optional |             |
| `requireFinishReason`          | boolean                                                    | Optional |             |
| `requireAssistantAfterTool`    | boolean                                                    | Optional |             |
| `supportsPromptCacheKey`       | boolean                                                    | Optional |             |
| `streamUsage`                  | boolean                                                    | Optional |             |
| `cacheFormat`                  | [Model.CacheFormat](api.md#schema-Model.CacheFormat)       | Optional |             |
| `requireSignature`             | boolean                                                    | Optional |             |
| `supportsThinkingBlockBinding` | boolean                                                    | Optional |             |
| `supportsEffortUpdates`        | boolean                                                    | Optional |             |
| `supportsSystemUpdates`        | boolean                                                    | Optional |             |
| `mediaInput`                   | [Model.MediaInput](api.md#schema-Model.MediaInput)         | Optional |             |

</details>

<details>

<summary><code>Model.Cost</code>object</summary>

| Field    | Type                                                                 | Required | Description |
| -------- | -------------------------------------------------------------------- | -------- | ----------- |
| `tier`   | object                                                               | Optional |             |
| `input`  | [Money.USDPerMillionTokens](api.md#schema-Money.USDPerMillionTokens) | Required |             |
| `output` | [Money.USDPerMillionTokens](api.md#schema-Money.USDPerMillionTokens) | Required |             |
| `cache`  | object                                                               | Required |             |

</details>

<details>

<summary><code>Model.Info</code>object</summary>

| Field           | Type                                                     | Required | Description |
| --------------- | -------------------------------------------------------- | -------- | ----------- |
| `id`            | string                                                   | Required |             |
| `modelID`       | string                                                   | Required |             |
| `providerID`    | [Provider.ID](api.md#schema-Provider.ID)                 | Required |             |
| `canonical`     | [Provider.ID](api.md#schema-Provider.ID)                 | Optional |             |
| `type`          | [Model.Type](api.md#schema-Model.Type)                   | Optional |             |
| `family`        | string                                                   | Optional |             |
| `name`          | string                                                   | Required |             |
| `compatibility` | [Model.Compatibility](api.md#schema-Model.Compatibility) | Optional |             |
| `package`       | string                                                   | Optional |             |
| `realtime`      | [Model.Realtime](api.md#schema-Model.Realtime)           | Optional |             |
| `settings`      | [Model.Settings](api.md#schema-Model.Settings)           | Optional |             |
| `headers`       | object                                                   | Optional |             |
| `body`          | object                                                   | Optional |             |
| `capabilities`  | [Model.Capabilities](api.md#schema-Model.Capabilities)   | Required |             |
| `variants`      | [Model.Variant](api.md#schema-Model.Variant)\[]          | Required |             |
| `experimental`  | object                                                   | Optional |             |
| `time`          | object                                                   | Required |             |
| `cost`          | [Model.Cost](api.md#schema-Model.Cost)\[]                | Required |             |
| `status`        | "alpha" \| "beta" \| "deprecated" \| "active"            | Required |             |
| `enabled`       | boolean                                                  | Required |             |
| `limit`         | object                                                   | Required |             |

</details>

<details>

<summary><code>Model.MaxTokensField</code>"max_completion_tokens" | "max_tokens"</summary>

`"max_completion_tokens" | "max_tokens"`

</details>

<details>

<summary><code>Model.MediaInput</code>"assets" | "state" | "root"</summary>

`"assets" | "state" | "root"`

</details>

<details>

<summary><code>Model.Promotion</code>object</summary>

| Field    | Type   | Required | Description |
| -------- | ------ | -------- | ----------- |
| `factor` | number | Required |             |
| `until`  | string | Required |             |

</details>

<details>

<summary><code>Model.Realtime</code>object</summary>

| Field        | Type                                                   | Required | Description |
| ------------ | ------------------------------------------------------ | -------- | ----------- |
| `protocol`   | string                                                 | Required |             |
| `transports` | "webrtc" \| "websocket"\[]                             | Optional |             |
| `auth`       | [Model.RealtimeAuth](api.md#schema-Model.RealtimeAuth) | Optional |             |

</details>

<details>

<summary><code>Model.RealtimeAuth</code>"ephemeral" | "none" | "direct"</summary>

`"ephemeral" | "none" | "direct"`

</details>

<details>

<summary><code>Model.ReasoningField</code>"reasoning" | "reasoning_content" | "reasoning_text" | string</summary>

"reasoning" | "reasoning\_content" | "reasoning\_text" | string

</details>

<details>

<summary><code>Model.Ref</code>object</summary>

| Field        | Type                                     | Required | Description |
| ------------ | ---------------------------------------- | -------- | ----------- |
| `id`         | string                                   | Required |             |
| `providerID` | [Provider.ID](api.md#schema-Provider.ID) | Required |             |
| `variant`    | string                                   | Optional |             |

</details>

<details>

<summary><code>Model.Settings</code>object</summary>

| Field        | Type                                                     | Required | Description |
| ------------ | -------------------------------------------------------- | -------- | ----------- |
| `compaction` | [Provider.Compaction](api.md#schema-Provider.Compaction) | Optional |             |
| `cache`      | [Provider.Cache](api.md#schema-Provider.Cache)           | Optional |             |
| `encoding`   | [Provider.Encoding](api.md#schema-Provider.Encoding)     | Optional |             |

</details>

<details>

<summary><code>Model.Speed</code>object</summary>

| Field    | Type    | Required | Description |
| -------- | ------- | -------- | ----------- |
| `base`   | string  | Required |             |
| `id`     | string  | Required |             |
| `faster` | boolean | Required |             |

</details>

<details>

<summary><code>Model.Type</code>"chat" | "decision" | "image" | "video" | "realtime" | "embedding" | "transcription" | "speech" | string</summary>

"chat" | "decision" | "image" | "video" | "realtime" | "embedding" | "transcription" | "speech" | string

</details>

<details>

<summary><code>Model.Variant</code>object</summary>

| Field      | Type                                                         | Required | Description |
| ---------- | ------------------------------------------------------------ | -------- | ----------- |
| `id`       | string                                                       | Required |             |
| `settings` | [Model.VariantSettings](api.md#schema-Model.VariantSettings) | Optional |             |
| `headers`  | object                                                       | Optional |             |
| `body`     | object                                                       | Optional |             |

</details>

<details>

<summary><code>Model.VariantSettings</code>object</summary>

| Field        | Type                                                     | Required | Description |
| ------------ | -------------------------------------------------------- | -------- | ----------- |
| `compaction` | [Provider.Compaction](api.md#schema-Provider.Compaction) | Optional |             |
| `encoding`   | [Provider.Encoding](api.md#schema-Provider.Encoding)     | Optional |             |

</details>

<details>

<summary><code>ModelNotFoundErrorEncoded</code>object</summary>

| Field        | Type                 | Required | Description |
| ------------ | -------------------- | -------- | ----------- |
| `_tag`       | "ModelNotFoundError" | Required |             |
| `providerID` | string               | Required |             |
| `modelID`    | string               | Required |             |
| `message`    | string               | Required |             |

</details>

<details>

<summary><code>Money.USD</code>number</summary>

number

</details>

<details>

<summary><code>Money.USDPerMillionTokens</code>number</summary>

number

</details>

<details>

<summary><code>PairingCode</code>object</summary>

| Field        | Type    | Required | Description |
| ------------ | ------- | -------- | ----------- |
| `code`       | string  | Required |             |
| `expires_in` | integer | Required |             |

</details>

<details>

<summary><code>PairingSession</code>object</summary>

| Field   | Type   | Required | Description |
| ------- | ------ | -------- | ----------- |
| `token` | string | Required |             |

</details>

<details>

<summary><code>Permission.Effect</code>"allow" | "deny" | "ask"</summary>

`"allow" | "deny" | "ask"`

</details>

<details>

<summary><code>Permission.ID</code>string</summary>

string

</details>

<details>

<summary><code>Permission.Reply</code>"once" | "always" | "reject"</summary>

`"once" | "always" | "reject"`

</details>

<details>

<summary><code>Permission.Request</code>object</summary>

| Field       | Type                                                 | Required | Description |
| ----------- | ---------------------------------------------------- | -------- | ----------- |
| `id`        | [Permission.ID](api.md#schema-Permission.ID)         | Required |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)               | Required |             |
| `action`    | string                                               | Required |             |
| `resources` | string\[]                                            | Required |             |
| `save`      | string\[]                                            | Optional |             |
| `metadata`  | object                                               | Optional |             |
| `source`    | [Permission.Source](api.md#schema-Permission.Source) | Optional |             |
| `message`   | string                                               | Optional |             |

</details>

<details>

<summary><code>Permission.Rule</code>object</summary>

| Field      | Type                                                 | Required | Description |
| ---------- | ---------------------------------------------------- | -------- | ----------- |
| `action`   | string                                               | Required |             |
| `resource` | string                                               | Required |             |
| `effect`   | [Permission.Effect](api.md#schema-Permission.Effect) | Required |             |

</details>

<details>

<summary><code>Permission.Ruleset</code>Permission.Rule[]</summary>

[Permission.Rule](api.md#schema-Permission.Rule)\[]

</details>

<details>

<summary><code>Permission.Source</code>object</summary>

object

</details>

<details>

<summary><code>PermissionNotFoundErrorEncoded</code>object</summary>

| Field       | Type                      | Required | Description |
| ----------- | ------------------------- | -------- | ----------- |
| `_tag`      | "PermissionNotFoundError" | Required |             |
| `requestID` | string                    | Required |             |
| `message`   | string                    | Required |             |

</details>

<details>

<summary><code>PermissionSaved.ID</code>string</summary>

string

</details>

<details>

<summary><code>PermissionSaved.Info</code>object</summary>

| Field       | Type                                                   | Required | Description |
| ----------- | ------------------------------------------------------ | -------- | ----------- |
| `id`        | [PermissionSaved.ID](api.md#schema-PermissionSaved.ID) | Required |             |
| `projectID` | [Project.ID](api.md#schema-Project.ID)                 | Required |             |
| `action`    | string                                                 | Required |             |
| `resource`  | string                                                 | Required |             |
| `time`      | object                                                 | Required |             |

</details>

<details>

<summary><code>PermissionSavedNotFoundErrorEncoded</code>object</summary>

| Field     | Type                           | Required | Description |
| --------- | ------------------------------ | -------- | ----------- |
| `_tag`    | "PermissionSavedNotFoundError" | Required |             |
| `id`      | string                         | Required |             |
| `message` | string                         | Required |             |

</details>

<details>

<summary><code>PersistentPty.CreateInput</code>object</summary>

| Field     | Type      | Required | Description |
| --------- | --------- | -------- | ----------- |
| `command` | string    | Optional |             |
| `args`    | string\[] | Required |             |
| `cwd`     | string    | Optional |             |
| `title`   | string    | Required |             |
| `env`     | object    | Required |             |
| `size`    | object    | Optional |             |

</details>

<details>

<summary><code>PersistentPty.Handoff</code>object</summary>

| Field        | Type                                         | Required | Description |
| ------------ | -------------------------------------------- | -------- | ----------- |
| `directory`  | string                                       | Required |             |
| `instanceID` | string                                       | Required |             |
| `ticket`     | string                                       | Required |             |
| `expiresAt`  | number \| "Infinity" \| "-Infinity" \| "NaN" | Required |             |

</details>

<details>

<summary><code>PersistentPty.Info</code>object</summary>

| Field               | Type                                   | Required | Description |
| ------------------- | -------------------------------------- | -------- | ----------- |
| `id`                | [Pty.ID](api.md#schema-Pty.ID)         | Required |             |
| `title`             | string                                 | Required |             |
| `command`           | string                                 | Required |             |
| `args`              | string\[]                              | Required |             |
| `cwd`               | string                                 | Required |             |
| `status`            | "running" \| "exited"                  | Required |             |
| `pid`               | integer                                | Required |             |
| `exitCode`          | integer                                | Optional |             |
| `sessionID`         | [Session.ID](api.md#schema-Session.ID) | Required |             |
| `userTitle`         | string \| null                         | Required |             |
| `foregroundProcess` | string \| null                         | Required |             |
| `size`              | object                                 | Required |             |
| `output`            | object                                 | Required |             |

</details>

<details>

<summary><code>PersistentPty.ReadResult</code>object</summary>

| Field               | Type                           | Required | Description |
| ------------------- | ------------------------------ | -------- | ----------- |
| `ptyID`             | [Pty.ID](api.md#schema-Pty.ID) | Required |             |
| `title`             | string                         | Required |             |
| `cwd`               | string                         | Required |             |
| `foregroundProcess` | string \| null                 | Required |             |
| `screen`            | object                         | Required |             |

</details>

<details>

<summary><code>PersistentPty.Snapshot</code>object</summary>

| Field        | Type                                                   | Required | Description |
| ------------ | ------------------------------------------------------ | -------- | ----------- |
| `info`       | [PersistentPty.Info](api.md#schema-PersistentPty.Info) | Required |             |
| `text`       | string                                                 | Required |             |
| `checkpoint` | string\<byte>                                          | Required |             |
| `cursor`     | object                                                 | Required |             |

</details>

<details>

<summary><code>PersistentPty.UpdateInput</code>object</summary>

| Field          | Type           | Required | Description |
| -------------- | -------------- | -------- | ----------- |
| `attachmentID` | string         | Optional |             |
| `size`         | object         | Optional |             |
| `title`        | string \| null | Optional |             |

</details>

<details>

<summary><code>Plugin.Features</code>object</summary>

| Field    | Type | Required | Description |
| -------- | ---- | -------- | ----------- |
| `server` | true | Optional |             |
| `tui`    | true | Optional |             |
| `rpc`    | true | Optional |             |
| `gui`    | true | Optional |             |

</details>

<details>

<summary><code>Plugin.GuiBundle</code>object</summary>

| Field       | Type   | Required | Description |
| ----------- | ------ | -------- | ----------- |
| `directory` | string | Required |             |
| `manifest`  | string | Required |             |
| `revision`  | string | Required |             |
| `options`   | object | Required |             |

</details>

<details>

<summary><code>Plugin.ID</code>string</summary>

string

</details>

<details>

<summary><code>Plugin.Info</code>object</summary>

| Field      | Type                                             | Required | Description |
| ---------- | ------------------------------------------------ | -------- | ----------- |
| `id`       | [Plugin.ID](api.md#schema-Plugin.ID)             | Optional |             |
| `source`   | [Plugin.Source](api.md#schema-Plugin.Source)     | Required |             |
| `features` | [Plugin.Features](api.md#schema-Plugin.Features) | Required |             |
| `state`    | [Plugin.State](api.md#schema-Plugin.State)       | Required |             |

</details>

<details>

<summary><code>Plugin.Source</code>object | object | object | object</summary>

object | object | object | object

</details>

<details>

<summary><code>Plugin.State</code>object | object</summary>

object | object

</details>

<details>

<summary><code>PluginNotFoundErrorEncoded</code>object</summary>

| Field      | Type                  | Required | Description |
| ---------- | --------------------- | -------- | ----------- |
| `_tag`     | "PluginNotFoundError" | Required |             |
| `pluginID` | string                | Required |             |
| `message`  | string                | Required |             |

</details>

<details>

<summary><code>Project</code>object</summary>

| Field       | Type                                               | Required | Description |
| ----------- | -------------------------------------------------- | -------- | ----------- |
| `id`        | [Project.ID](api.md#schema-Project.ID)             | Required |             |
| `canonical` | [AbsolutePath](api.md#schema-AbsolutePath)         | Required |             |
| `vcs`       | [Project.Vcs](api.md#schema-Project.Vcs)           | Optional |             |
| `name`      | string                                             | Optional |             |
| `icon`      | [Project.Icon](api.md#schema-Project.Icon)         | Optional |             |
| `commands`  | [Project.Commands](api.md#schema-Project.Commands) | Optional |             |
| `time`      | [Project.Time](api.md#schema-Project.Time)         | Required |             |
| `sandboxes` | string\[]                                          | Required |             |

</details>

<details>

<summary><code>Project.Commands</code>object</summary>

| Field   | Type   | Required | Description                                                    |
| ------- | ------ | -------- | -------------------------------------------------------------- |
| `start` | string | Optional | Startup script to run when creating a new workspace (worktree) |

</details>

<details>

<summary><code>Project.ID</code>string</summary>

string

</details>

<details>

<summary><code>Project.Icon</code>object</summary>

| Field      | Type   | Required | Description |
| ---------- | ------ | -------- | ----------- |
| `url`      | string | Optional |             |
| `override` | string | Optional |             |
| `color`    | string | Optional |             |

</details>

<details>

<summary><code>Project.Time</code>object</summary>

| Field      | Type    | Required | Description |
| ---------- | ------- | -------- | ----------- |
| `created`  | integer | Required |             |
| `updated`  | integer | Required |             |
| `active`   | integer | Required |             |
| `archived` | integer | Optional |             |

</details>

<details>

<summary><code>Project.Vcs</code>string</summary>

string

</details>

<details>

<summary><code>ProjectNotFoundErrorEncoded</code>object</summary>

| Field       | Type                   | Required | Description |
| ----------- | ---------------------- | -------- | ----------- |
| `_tag`      | "ProjectNotFoundError" | Required |             |
| `projectID` | string                 | Required |             |
| `message`   | string                 | Required |             |

</details>

<details>

<summary><code>Prompt.AgentAttachment</code>object</summary>

An agent @-mentioned in the prompt, such as @explore, to suggest the model use it. Only the @name in text reaches the model; this records which agent it names and doesn't change the session's own agent.

| Field     | Type                                           | Required | Description |
| --------- | ---------------------------------------------- | -------- | ----------- |
| `name`    | string                                         | Required |             |
| `mention` | [Prompt.Mention](api.md#schema-Prompt.Mention) | Optional |             |

</details>

<details>

<summary><code>Prompt.Base64</code>string</summary>

string

</details>

<details>

<summary><code>Prompt.FileAttachment</code>object</summary>

| Field         | Type                                                 | Required | Description |
| ------------- | ---------------------------------------------------- | -------- | ----------- |
| `data`        | [Prompt.Base64](api.md#schema-Prompt.Base64)         | Required |             |
| `mime`        | string                                               | Required |             |
| `source`      | [Prompt.FileSource](api.md#schema-Prompt.FileSource) | Required |             |
| `name`        | string                                               | Optional |             |
| `description` | string                                               | Optional |             |
| `mention`     | [Prompt.Mention](api.md#schema-Prompt.Mention)       | Optional |             |

</details>

<details>

<summary><code>Prompt.FileSource</code>object | object</summary>

object | object

</details>

<details>

<summary><code>Prompt.Mention</code>object</summary>

| Field   | Type   | Required | Description |
| ------- | ------ | -------- | ----------- |
| `start` | number | Required |             |
| `end`   | number | Required |             |
| `text`  | string | Required |             |

</details>

<details>

<summary><code>Prompt.SkillAttachment</code>object</summary>

| Field     | Type                                           | Required | Description |
| --------- | ---------------------------------------------- | -------- | ----------- |
| `id`      | [Skill.ID](api.md#schema-Skill.ID)             | Required |             |
| `name`    | [Skill.Name](api.md#schema-Skill.Name)         | Required |             |
| `text`    | string                                         | Optional |             |
| `mention` | [Prompt.Mention](api.md#schema-Prompt.Mention) | Optional |             |

</details>

<details>

<summary><code>PromptInput.FileAttachment</code>object</summary>

| Field         | Type                                                 | Required | Description                                                                                                                                             |
| ------------- | ---------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `uri`         | string                                               | Required | A file: URL on the server (a file, a directory, or ?start=N\&end=M for lines of a text file), a data: URL, or a media: ref from a message. Up to 20 MB. |
| `source`      | [Prompt.FileSource](api.md#schema-Prompt.FileSource) | Optional |                                                                                                                                                         |
| `name`        | string                                               | Optional |                                                                                                                                                         |
| `description` | string                                               | Optional |                                                                                                                                                         |
| `mention`     | [Prompt.Mention](api.md#schema-Prompt.Mention)       | Optional |                                                                                                                                                         |

</details>

<details>

<summary><code>PromptInput.SkillAttachment</code>object</summary>

| Field     | Type                                           | Required | Description |
| --------- | ---------------------------------------------- | -------- | ----------- |
| `id`      | [Skill.ID](api.md#schema-Skill.ID)             | Required |             |
| `mention` | [Prompt.Mention](api.md#schema-Prompt.Mention) | Optional |             |

</details>

<details>

<summary><code>Provider.Cache</code>object</summary>

| Field     | Type                                                         | Required | Description |
| --------- | ------------------------------------------------------------ | -------- | ----------- |
| `ttl`     | [Provider.CacheTTL](api.md#schema-Provider.CacheTTL)         | Optional |             |
| `warming` | [Provider.CacheWarming](api.md#schema-Provider.CacheWarming) | Optional |             |

</details>

<details>

<summary><code>Provider.CacheTTL</code>string</summary>

string

</details>

<details>

<summary><code>Provider.CacheWarming</code>boolean | object</summary>

boolean | object

</details>

<details>

<summary><code>Provider.Compaction</code>object | object</summary>

object | object

</details>

<details>

<summary><code>Provider.Compatibility</code>object</summary>

| Field                       | Type                                                       | Required | Description |
| --------------------------- | ---------------------------------------------------------- | -------- | ----------- |
| `reasoningField`            | [Model.ReasoningField](api.md#schema-Model.ReasoningField) | Optional |             |
| `requireReasoning`          | boolean                                                    | Optional |             |
| `maxTokensField`            | [Model.MaxTokensField](api.md#schema-Model.MaxTokensField) | Optional |             |
| `requireFinishReason`       | boolean                                                    | Optional |             |
| `requireAssistantAfterTool` | boolean                                                    | Optional |             |
| `supportsPromptCacheKey`    | boolean                                                    | Optional |             |
| `streamUsage`               | boolean                                                    | Optional |             |
| `cacheFormat`               | [Model.CacheFormat](api.md#schema-Model.CacheFormat)       | Optional |             |
| `requireSignature`          | boolean                                                    | Optional |             |
| `mediaInput`                | [Model.MediaInput](api.md#schema-Model.MediaInput)         | Optional |             |

</details>

<details>

<summary><code>Provider.Encoding</code>"zstd" | "gzip" | "none"</summary>

`"zstd" | "gzip" | "none"`

</details>

<details>

<summary><code>Provider.ID</code>string</summary>

string

</details>

<details>

<summary><code>Provider.Info</code>object</summary>

| Field           | Type                                                           | Required | Description |
| --------------- | -------------------------------------------------------------- | -------- | ----------- |
| `id`            | [Provider.ID](api.md#schema-Provider.ID)                       | Required |             |
| `canonical`     | [Provider.ID](api.md#schema-Provider.ID)                       | Optional |             |
| `integrationID` | [Integration.ID](api.md#schema-Integration.ID)                 | Optional |             |
| `name`          | string                                                         | Required |             |
| `activation`    | "auto" \| "enabled" \| "disabled"                              | Required |             |
| `package`       | string                                                         | Required |             |
| `compatibility` | [Provider.Compatibility](api.md#schema-Provider.Compatibility) | Optional |             |
| `settings`      | [Provider.Settings](api.md#schema-Provider.Settings)           | Optional |             |
| `headers`       | object                                                         | Optional |             |
| `body`          | object                                                         | Optional |             |
| `experimental`  | object                                                         | Optional |             |

</details>

<details>

<summary><code>Provider.Request</code>object</summary>

| Field      | Type                                                 | Required | Description |
| ---------- | ---------------------------------------------------- | -------- | ----------- |
| `settings` | [Provider.Settings](api.md#schema-Provider.Settings) | Required |             |
| `headers`  | object                                               | Required |             |
| `body`     | object                                               | Required |             |

</details>

<details>

<summary><code>Provider.Settings</code>object</summary>

| Field           | Type                                                     | Required | Description |
| --------------- | -------------------------------------------------------- | -------- | ----------- |
| `timeout`       | number \| false                                          | Optional |             |
| `headerTimeout` | number \| false                                          | Optional |             |
| `chunkTimeout`  | number \| false                                          | Optional |             |
| `compaction`    | [Provider.Compaction](api.md#schema-Provider.Compaction) | Optional |             |
| `cache`         | [Provider.Cache](api.md#schema-Provider.Cache)           | Optional |             |
| `transport`     | [Provider.Transport](api.md#schema-Provider.Transport)   | Optional |             |
| `encoding`      | [Provider.Encoding](api.md#schema-Provider.Encoding)     | Optional |             |
| `tls`           | [Provider.Tls](api.md#schema-Provider.Tls)               | Optional |             |

</details>

<details>

<summary><code>Provider.Tls</code>object</summary>

| Field        | Type   | Required | Description                                                    |
| ------------ | ------ | -------- | -------------------------------------------------------------- |
| `cert`       | string | Required | PEM client certificate, usually \`{file:/path/to/client.pem}\` |
| `key`        | string | Required | PEM private key, usually \`{file:/path/to/client.key}\`        |
| `passphrase` | string | Optional |                                                                |

</details>

<details>

<summary><code>Provider.Transport</code>"http" | "websocket"</summary>

`"http" | "websocket"`

</details>

<details>

<summary><code>ProviderNotFoundErrorEncoded</code>object</summary>

| Field        | Type                    | Required | Description |
| ------------ | ----------------------- | -------- | ----------- |
| `_tag`       | "ProviderNotFoundError" | Required |             |
| `providerID` | string                  | Required |             |
| `message`    | string                  | Required |             |

</details>

<details>

<summary><code>ProviderRequestErrorEncoded</code>object</summary>

| Field          | Type                                                                                                       | Required | Description |
| -------------- | ---------------------------------------------------------------------------------------------------------- | -------- | ----------- |
| `_tag`         | "ProviderRequestError"                                                                                     | Required |             |
| `providerID`   | string                                                                                                     | Required |             |
| `reason`       | "authentication" \| "rate\_limit" \| "content\_filter" \| "invalid\_request" \| "overloaded" \| "provider" | Required |             |
| `message`      | string                                                                                                     | Required |             |
| `status`       | integer \| null                                                                                            | Optional |             |
| `retryAfterMs` | integer \| null                                                                                            | Optional |             |

</details>

<details>

<summary><code>Pty</code>object</summary>

| Field      | Type                           | Required | Description |
| ---------- | ------------------------------ | -------- | ----------- |
| `id`       | [Pty.ID](api.md#schema-Pty.ID) | Required |             |
| `title`    | string                         | Required |             |
| `command`  | string                         | Required |             |
| `args`     | string\[]                      | Required |             |
| `cwd`      | string                         | Required |             |
| `status`   | "running" \| "exited"          | Required |             |
| `pid`      | integer                        | Required |             |
| `exitCode` | integer                        | Optional |             |

</details>

<details>

<summary><code>Pty.ID</code>string</summary>

string

</details>

<details>

<summary><code>PtyFeatureUnsupportedErrorEncoded</code>object</summary>

| Field     | Type                         | Required | Description |
| --------- | ---------------------------- | -------- | ----------- |
| `_tag`    | "PtyFeatureUnsupportedError" | Required |             |
| `feature` | string                       | Required |             |
| `message` | string                       | Required |             |

</details>

<details>

<summary><code>PtyNotFoundErrorEncoded</code>object</summary>

| Field     | Type               | Required | Description |
| --------- | ------------------ | -------- | ----------- |
| `_tag`    | "PtyNotFoundError" | Required |             |
| `ptyID`   | string             | Required |             |
| `message` | string             | Required |             |

</details>

<details>

<summary><code>PtyTicket.ConnectToken</code>object</summary>

| Field        | Type    | Required | Description |
| ------------ | ------- | -------- | ----------- |
| `ticket`     | string  | Required |             |
| `expires_in` | integer | Required |             |

</details>

<details>

<summary><code>Push.Bell</code>object</summary>

| Field   | Type                                   | Required | Description                       |
| ------- | -------------------------------------- | -------- | --------------------------------- |
| `level` | [Push.Level](api.md#schema-Push.Level) | Required |                                   |
| `until` | integer                                | Optional | Milliseconds since the Unix epoch |

</details>

<details>

<summary><code>Push.Device</code>object</summary>

| Field       | Type                                                     | Required | Description                       |
| ----------- | -------------------------------------------------------- | -------- | --------------------------------- |
| `id`        | [Push.DeviceID](api.md#schema-Push.DeviceID)             | Required |                                   |
| `name`      | string                                                   | Required |                                   |
| `platform`  | [Push.Platform](api.md#schema-Push.Platform)             | Required |                                   |
| `expiresAt` | integer                                                  | Required | Milliseconds since the Unix epoch |
| `settings`  | [Push.DeviceSettings](api.md#schema-Push.DeviceSettings) | Required |                                   |
| `paused`    | boolean                                                  | Required |                                   |
| `sessions`  | object                                                   | Required |                                   |
| `time`      | object                                                   | Required |                                   |

</details>

<details>

<summary><code>Push.DeviceID</code>string</summary>

A lowercase canonical UUID chosen by the phone

string

</details>

<details>

<summary><code>Push.DevicePatch</code>object</summary>

| Field      | Type                                                     | Required | Description |
| ---------- | -------------------------------------------------------- | -------- | ----------- |
| `paused`   | boolean                                                  | Optional |             |
| `settings` | [Push.DeviceSettings](api.md#schema-Push.DeviceSettings) | Optional |             |

</details>

<details>

<summary><code>Push.DeviceSettings</code>object</summary>

| Field     | Type                                   | Required | Description |
| --------- | -------------------------------------- | -------- | ----------- |
| `default` | [Push.Level](api.md#schema-Push.Level) | Required |             |

</details>

<details>

<summary><code>Push.Info</code>object</summary>

| Field      | Type                                         | Required | Description |
| ---------- | -------------------------------------------- | -------- | ----------- |
| `settings` | [Push.Settings](api.md#schema-Push.Settings) | Required |             |
| `devices`  | [Push.Device](api.md#schema-Push.Device)\[]  | Required |             |
| `sessions` | object                                       | Required |             |

</details>

<details>

<summary><code>Push.Level</code>"all" | "attention" | "none"</summary>

`"all" | "attention" | "none"`

</details>

<details>

<summary><code>Push.Platform</code>"android" | "ios"</summary>

`"android" | "ios"`

</details>

<details>

<summary><code>Push.Register</code>object</summary>

| Field         | Type                                                     | Required | Description                       |
| ------------- | -------------------------------------------------------- | -------- | --------------------------------- |
| `callbackURL` | string                                                   | Required |                                   |
| `expiresAt`   | integer                                                  | Required | Milliseconds since the Unix epoch |
| `publicKey`   | string                                                   | Required |                                   |
| `platform`    | [Push.Platform](api.md#schema-Push.Platform)             | Required |                                   |
| `name`        | string                                                   | Required |                                   |
| `settings`    | [Push.DeviceSettings](api.md#schema-Push.DeviceSettings) | Optional |                                   |

</details>

<details>

<summary><code>Push.Registered</code>object</summary>

| Field       | Type   | Required | Description |
| ----------- | ------ | -------- | ----------- |
| `publicKey` | string | Required |             |

</details>

<details>

<summary><code>Push.Settings</code>object</summary>

| Field    | Type    | Required | Description                       |
| -------- | ------- | -------- | --------------------------------- |
| `paused` | boolean | Required |                                   |
| `until`  | integer | Optional | Milliseconds since the Unix epoch |

</details>

<details>

<summary><code>PushDeviceNotFoundErrorEncoded</code>object</summary>

| Field      | Type                      | Required | Description |
| ---------- | ------------------------- | -------- | ----------- |
| `_tag`     | "PushDeviceNotFoundError" | Required |             |
| `deviceID` | string                    | Required |             |
| `message`  | string                    | Required |             |

</details>

<details>

<summary><code>Reference.GitSource</code>object</summary>

| Field        | Type   | Required | Description |
| ------------ | ------ | -------- | ----------- |
| `type`       | "git"  | Required |             |
| `repository` | string | Required |             |
| `branch`     | string | Optional |             |

</details>

<details>

<summary><code>Reference.Info</code>object</summary>

| Field         | Type                                               | Required | Description |
| ------------- | -------------------------------------------------- | -------- | ----------- |
| `name`        | string                                             | Required |             |
| `path`        | [AbsolutePath](api.md#schema-AbsolutePath)         | Required |             |
| `description` | string                                             | Optional |             |
| `hidden`      | boolean                                            | Optional |             |
| `source`      | [Reference.Source](api.md#schema-Reference.Source) | Required |             |

</details>

<details>

<summary><code>Reference.LocalSource</code>object</summary>

| Field  | Type                                       | Required | Description |
| ------ | ------------------------------------------ | -------- | ----------- |
| `type` | "local"                                    | Required |             |
| `path` | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |

</details>

<details>

<summary><code>Reference.Source</code>Reference.LocalSource | Reference.GitSource</summary>

[Reference.LocalSource](api.md#schema-Reference.LocalSource) | [Reference.GitSource](api.md#schema-Reference.GitSource)

</details>

<details>

<summary><code>RelativePath</code>string</summary>

string

</details>

<details>

<summary><code>Rpc.Input</code>object</summary>

| Field   | Type   | Required | Description |
| ------- | ------ | -------- | ----------- |
| `input` | object | Optional |             |

</details>

<details>

<summary><code>Rpc.Output</code>object</summary>

| Field    | Type   | Required | Description |
| -------- | ------ | -------- | ----------- |
| `output` | object | Optional |             |

</details>

<details>

<summary><code>RpcErrorEncoded</code>object</summary>

| Field     | Type           | Required | Description |
| --------- | -------------- | -------- | ----------- |
| `_tag`    | "RpcError"     | Required |             |
| `type`    | string         | Required |             |
| `message` | string         | Required |             |
| `data`    | object \| null | Optional |             |

</details>

<details>

<summary><code>RpcInternalErrorEncoded</code>object</summary>

| Field     | Type                                    | Required | Description |
| --------- | --------------------------------------- | -------- | ----------- |
| `_tag`    | "RpcInternalError"                      | Required |             |
| `type`    | "rpc.internal" \| "rpc.invalid\_output" | Required |             |
| `message` | string                                  | Required |             |
| `data`    | object \| null                          | Optional |             |

</details>

<details>

<summary><code>ServerInfo</code>object</summary>

| Field          | Type           | Required | Description |
| -------------- | -------------- | -------- | ----------- |
| `version`      | string         | Required |             |
| `pid`          | integer        | Required |             |
| `hostname`     | string \| null | Optional |             |
| `urls`         | string\[]      | Required |             |
| `paths`        | object         | Required |             |
| `capabilities` | object \| null | Optional |             |

</details>

<details>

<summary><code>ServiceUnavailableErrorEncoded</code>object</summary>

| Field     | Type                      | Required | Description |
| --------- | ------------------------- | -------- | ----------- |
| `_tag`    | "ServiceUnavailableError" | Required |             |
| `message` | string                    | Required |             |
| `service` | string \| null            | Optional |             |

</details>

<details>

<summary><code>Session.Event.Durable</code>session.created | session.agent.selected | session.model.selected | session.moved | session.renamed | session.metadata.updated | session.permissions | session.viewed | session.archived | session.unarchived | session.deleted | session.forked | session.inbox.delivered | session.inbox.enqueued | session.inbox.cancelled | session.inbox.delivery.changed | session.execution.started | session.execution.succeeded | session.execution.failed | session.execution.interrupted | session.instructions.updated | session.synthetic | session.skill.activated | session.shell.started | session.shell.ended | session.step.started | session.step.first-token | session.step.streamed | session.step.ended | session.step.failed | session.text.started | session.text.ended | session.reasoning.started | session.reasoning.ended | session.tool.input.started | session.tool.input.ended | session.tool.called | session.tool.durable | session.tool.success | session.tool.failed | session.retry.scheduled | session.compaction.started | session.compaction.ended | session.compaction.failed | session.revert.staged | session.revert.cleared | session.revert.committed | session.usage.recorded | session.message.content.updated</summary>

[session.created](api.md#schema-session.created) | [session.agent.selected](api.md#schema-session.agent.selected) | [session.model.selected](api.md#schema-session.model.selected) | [session.moved](api.md#schema-session.moved) | [session.renamed](api.md#schema-session.renamed) | [session.metadata.updated](api.md#schema-session.metadata.updated) | [session.permissions](api.md#schema-session.permissions) | [session.viewed](api.md#schema-session.viewed) | [session.archived](api.md#schema-session.archived) | [session.unarchived](api.md#schema-session.unarchived) | [session.deleted](api.md#schema-session.deleted) | [session.forked](api.md#schema-session.forked) | [session.inbox.delivered](api.md#schema-session.inbox.delivered) | [session.inbox.enqueued](api.md#schema-session.inbox.enqueued) | [session.inbox.cancelled](api.md#schema-session.inbox.cancelled) | [session.inbox.delivery.changed](api.md#schema-session.inbox.delivery.changed) | [session.execution.started](api.md#schema-session.execution.started) | [session.execution.succeeded](api.md#schema-session.execution.succeeded) | [session.execution.failed](api.md#schema-session.execution.failed) | [session.execution.interrupted](api.md#schema-session.execution.interrupted) | [session.instructions.updated](api.md#schema-session.instructions.updated) | [session.synthetic](api.md#schema-session.synthetic) | [session.skill.activated](api.md#schema-session.skill.activated) | [session.shell.started](api.md#schema-session.shell.started) | [session.shell.ended](api.md#schema-session.shell.ended) | [session.step.started](api.md#schema-session.step.started) | [session.step.first-token](api.md#schema-session.step.first-token) | [session.step.streamed](api.md#schema-session.step.streamed) | [session.step.ended](api.md#schema-session.step.ended) | [session.step.failed](api.md#schema-session.step.failed) | [session.text.started](api.md#schema-session.text.started) | [session.text.ended](api.md#schema-session.text.ended) | [session.reasoning.started](api.md#schema-session.reasoning.started) | [session.reasoning.ended](api.md#schema-session.reasoning.ended) | [session.tool.input.started](api.md#schema-session.tool.input.started) | [session.tool.input.ended](api.md#schema-session.tool.input.ended) | [session.tool.called](api.md#schema-session.tool.called) | [session.tool.durable](api.md#schema-session.tool.durable) | [session.tool.success](api.md#schema-session.tool.success) | [session.tool.failed](api.md#schema-session.tool.failed) | [session.retry.scheduled](api.md#schema-session.retry.scheduled) | [session.compaction.started](api.md#schema-session.compaction.started) | [session.compaction.ended](api.md#schema-session.compaction.ended) | [session.compaction.failed](api.md#schema-session.compaction.failed) | [session.revert.staged](api.md#schema-session.revert.staged) | [session.revert.cleared](api.md#schema-session.revert.cleared) | [session.revert.committed](api.md#schema-session.revert.committed) | [session.usage.recorded](api.md#schema-session.usage.recorded) | [session.message.content.updated](api.md#schema-session.message.content.updated)

</details>

<details>

<summary><code>Session.ForkBoundary</code>object | object</summary>

object | object

</details>

<details>

<summary><code>Session.ID</code>string</summary>

string

</details>

<details>

<summary><code>Session.Inbox.Compaction</code>object</summary>

| Field       | Type                                                                             | Required | Description |
| ----------- | -------------------------------------------------------------------------------- | -------- | ----------- |
| `id`        | [Session.Message.ID](api.md#schema-Session.Message.ID)                           | Required |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)                                           | Required |             |
| `time`      | object                                                                           | Required |             |
| `type`      | "compaction"                                                                     | Required |             |
| `payload`   | [Session.Inbox.CompactionPayload](api.md#schema-Session.Inbox.CompactionPayload) | Required |             |
| `delivery`  | [Session.Inbox.Delivery](api.md#schema-Session.Inbox.Delivery)                   | Required |             |

</details>

<details>

<summary><code>Session.Inbox.CompactionPayload</code>object</summary>

object

</details>

<details>

<summary><code>Session.Inbox.Delivery</code>"steer" | "queue"</summary>

steer delivers before the agent's next model call, even mid-work. queue waits until the agent finishes its current work, then delivers one queued item at a time. Sending defaults to steer.

`"steer" | "queue"`

</details>

<details>

<summary><code>Session.Inbox.Info</code>Session.Inbox.User | Session.Inbox.Synthetic | Session.Inbox.Compaction | Session.Inbox.Move</summary>

[Session.Inbox.User](api.md#schema-Session.Inbox.User) | [Session.Inbox.Synthetic](api.md#schema-Session.Inbox.Synthetic) | [Session.Inbox.Compaction](api.md#schema-Session.Inbox.Compaction) | [Session.Inbox.Move](api.md#schema-Session.Inbox.Move)

</details>

<details>

<summary><code>Session.Inbox.Item</code>object | object | object | object</summary>

object | object | object | object

</details>

<details>

<summary><code>Session.Inbox.Move</code>object</summary>

| Field       | Type                                                                 | Required | Description |
| ----------- | -------------------------------------------------------------------- | -------- | ----------- |
| `id`        | [Session.Message.ID](api.md#schema-Session.Message.ID)               | Required |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)                               | Required |             |
| `time`      | object                                                               | Required |             |
| `type`      | "move"                                                               | Required |             |
| `delivery`  | [Session.Inbox.Delivery](api.md#schema-Session.Inbox.Delivery)       | Required |             |
| `payload`   | [Session.Inbox.MovePayload](api.md#schema-Session.Inbox.MovePayload) | Required |             |

</details>

<details>

<summary><code>Session.Inbox.MovePayload</code>object</summary>

| Field       | Type                                                   | Required | Description |
| ----------- | ------------------------------------------------------ | -------- | ----------- |
| `projectID` | [Project.ID](api.md#schema-Project.ID)                 | Required |             |
| `subpath`   | [RelativePath](api.md#schema-RelativePath)             | Optional |             |
| `location`  | [Location.PublicRef](api.md#schema-Location.PublicRef) | Required |             |

</details>

<details>

<summary><code>Session.Inbox.MovePayload_1</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `location`  | [Location.Ref](api.md#schema-Location.Ref) | Required |             |
| `projectID` | [Project.ID](api.md#schema-Project.ID)     | Required |             |
| `subpath`   | [RelativePath](api.md#schema-RelativePath) | Optional |             |

</details>

<details>

<summary><code>Session.Inbox.Synthetic</code>object</summary>

| Field       | Type                                                                           | Required | Description |
| ----------- | ------------------------------------------------------------------------------ | -------- | ----------- |
| `id`        | [Session.Message.ID](api.md#schema-Session.Message.ID)                         | Required |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)                                         | Required |             |
| `time`      | object                                                                         | Required |             |
| `type`      | "synthetic"                                                                    | Required |             |
| `payload`   | [Session.Inbox.SyntheticPayload](api.md#schema-Session.Inbox.SyntheticPayload) | Required |             |
| `delivery`  | [Session.Inbox.Delivery](api.md#schema-Session.Inbox.Delivery)                 | Required |             |

</details>

<details>

<summary><code>Session.Inbox.SyntheticPayload</code>object</summary>

| Field         | Type   | Required | Description |
| ------------- | ------ | -------- | ----------- |
| `text`        | string | Required |             |
| `description` | string | Optional |             |
| `metadata`    | object | Optional |             |

</details>

<details>

<summary><code>Session.Inbox.User</code>object</summary>

| Field       | Type                                                                 | Required | Description |
| ----------- | -------------------------------------------------------------------- | -------- | ----------- |
| `id`        | [Session.Message.ID](api.md#schema-Session.Message.ID)               | Required |             |
| `sessionID` | [Session.ID](api.md#schema-Session.ID)                               | Required |             |
| `time`      | object                                                               | Required |             |
| `type`      | "user"                                                               | Required |             |
| `payload`   | [Session.Inbox.UserPayload](api.md#schema-Session.Inbox.UserPayload) | Required |             |
| `delivery`  | [Session.Inbox.Delivery](api.md#schema-Session.Inbox.Delivery)       | Required |             |

</details>

<details>

<summary><code>Session.Inbox.UserPayload</code>object</summary>

| Field      | Type                                                              | Required | Description |
| ---------- | ----------------------------------------------------------------- | -------- | ----------- |
| `text`     | string                                                            | Required |             |
| `files`    | [Prompt.FileAttachment](api.md#schema-Prompt.FileAttachment)\[]   | Optional |             |
| `agents`   | [Prompt.AgentAttachment](api.md#schema-Prompt.AgentAttachment)\[] | Optional |             |
| `skills`   | [Prompt.SkillAttachment](api.md#schema-Prompt.SkillAttachment)\[] | Optional |             |
| `metadata` | object                                                            | Optional |             |

</details>

<details>

<summary><code>Session.Info</code>object</summary>

| Field         | Type                                                   | Required | Description |
| ------------- | ------------------------------------------------------ | -------- | ----------- |
| `id`          | [Session.ID](api.md#schema-Session.ID)                 | Required |             |
| `parentID`    | [Session.ID](api.md#schema-Session.ID)                 | Optional |             |
| `fork`        | object                                                 | Optional |             |
| `projectID`   | [Project.ID](api.md#schema-Project.ID)                 | Required |             |
| `agent`       | [Agent.ID](api.md#schema-Agent.ID)                     | Optional |             |
| `model`       | [Model.Ref](api.md#schema-Model.Ref)                   | Optional |             |
| `cost`        | [Money.USD](api.md#schema-Money.USD)                   | Required |             |
| `tokens`      | [TokenUsage.Info](api.md#schema-TokenUsage.Info)       | Required |             |
| `outcome`     | "succeeded" \| "failed" \| "interrupted"               | Optional |             |
| `time`        | object                                                 | Required |             |
| `title`       | string                                                 | Optional |             |
| `subpath`     | [RelativePath](api.md#schema-RelativePath)             | Optional |             |
| `metadata`    | [Session.Metadata](api.md#schema-Session.Metadata)     | Optional |             |
| `permissions` | [Permission.Ruleset](api.md#schema-Permission.Ruleset) | Optional |             |
| `revert`      | [Session.Revert](api.md#schema-Session.Revert)         | Optional |             |
| `location`    | [Location.PublicRef](api.md#schema-Location.PublicRef) | Required |             |

</details>

<details>

<summary><code>Session.Message.AgentSelected</code>object</summary>

| Field      | Type                                                   | Required | Description |
| ---------- | ------------------------------------------------------ | -------- | ----------- |
| `id`       | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `metadata` | object                                                 | Optional |             |
| `time`     | object                                                 | Required |             |
| `type`     | "agent-switched"                                       | Required |             |
| `agent`    | [Agent.ID](api.md#schema-Agent.ID)                     | Required |             |
| `previous` | [Agent.ID](api.md#schema-Agent.ID)                     | Optional |             |

</details>

<details>

<summary><code>Session.Message.Assistant</code>object</summary>

| Field          | Type                                                                                                                                                                                                                                                            | Required | Description |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ----------- |
| `id`           | [Session.Message.ID](api.md#schema-Session.Message.ID)                                                                                                                                                                                                          | Required |             |
| `metadata`     | object                                                                                                                                                                                                                                                          | Optional |             |
| `time`         | object                                                                                                                                                                                                                                                          | Required |             |
| `type`         | "assistant"                                                                                                                                                                                                                                                     | Required |             |
| `agent`        | [Agent.ID](api.md#schema-Agent.ID)                                                                                                                                                                                                                              | Required |             |
| `model`        | [Model.Ref](api.md#schema-Model.Ref)                                                                                                                                                                                                                            | Required |             |
| `credentialID` | [Credential.ID](api.md#schema-Credential.ID)                                                                                                                                                                                                                    | Optional |             |
| `content`      | [Session.Message.Assistant.Text](api.md#schema-Session.Message.Assistant.Text) \| [Session.Message.Assistant.Reasoning](api.md#schema-Session.Message.Assistant.Reasoning) \| [Session.Message.Assistant.Tool](api.md#schema-Session.Message.Assistant.Tool)\[] | Required |             |
| `snapshot`     | object                                                                                                                                                                                                                                                          | Optional |             |
| `finish`       | "stop" \| "length" \| "tool-calls" \| "content-filter" \| "error" \| "unknown"                                                                                                                                                                                  | Optional |             |
| `rawFinish`    | string                                                                                                                                                                                                                                                          | Optional |             |
| `native`       | [Session.Message.Native](api.md#schema-Session.Message.Native)                                                                                                                                                                                                  | Optional |             |
| `cost`         | [Money.USD](api.md#schema-Money.USD)                                                                                                                                                                                                                            | Optional |             |
| `tokens`       | [TokenUsage.Info](api.md#schema-TokenUsage.Info)                                                                                                                                                                                                                | Optional |             |
| `error`        | [Session.StructuredError](api.md#schema-Session.StructuredError)                                                                                                                                                                                                | Optional |             |
| `retry`        | [Session.Message.Assistant.Retry](api.md#schema-Session.Message.Assistant.Retry)                                                                                                                                                                                | Optional |             |

</details>

<details>

<summary><code>Session.Message.Assistant.Reasoning</code>object</summary>

| Field    | Type                                                           | Required | Description |
| -------- | -------------------------------------------------------------- | -------- | ----------- |
| `type`   | "reasoning"                                                    | Required |             |
| `text`   | string                                                         | Required |             |
| `native` | [Session.Message.Native](api.md#schema-Session.Message.Native) | Optional |             |
| `time`   | object                                                         | Optional |             |

</details>

<details>

<summary><code>Session.Message.Assistant.Retry</code>object</summary>

| Field     | Type                                                             | Required | Description |
| --------- | ---------------------------------------------------------------- | -------- | ----------- |
| `attempt` | integer                                                          | Required |             |
| `at`      | number                                                           | Required |             |
| `error`   | [Session.StructuredError](api.md#schema-Session.StructuredError) | Required |             |

</details>

<details>

<summary><code>Session.Message.Assistant.Text</code>object</summary>

| Field    | Type                                                           | Required | Description |
| -------- | -------------------------------------------------------------- | -------- | ----------- |
| `type`   | "text"                                                         | Required |             |
| `text`   | string                                                         | Required |             |
| `native` | [Session.Message.Native](api.md#schema-Session.Message.Native) | Optional |             |

</details>

<details>

<summary><code>Session.Message.Assistant.Tool</code>object</summary>

| Field      | Type                                                                                                                                                                                                                                                                                                                                                             | Required | Description |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ----------- |
| `type`     | "tool"                                                                                                                                                                                                                                                                                                                                                           | Required |             |
| `id`       | string                                                                                                                                                                                                                                                                                                                                                           | Required |             |
| `name`     | string                                                                                                                                                                                                                                                                                                                                                           | Required |             |
| `executed` | boolean                                                                                                                                                                                                                                                                                                                                                          | Optional |             |
| `native`   | [Session.Message.Native](api.md#schema-Session.Message.Native)                                                                                                                                                                                                                                                                                                   | Optional |             |
| `state`    | [Session.Message.ToolState.Streaming](api.md#schema-Session.Message.ToolState.Streaming) \| [Session.Message.ToolState.Running](api.md#schema-Session.Message.ToolState.Running) \| [Session.Message.ToolState.Completed](api.md#schema-Session.Message.ToolState.Completed) \| [Session.Message.ToolState.Error](api.md#schema-Session.Message.ToolState.Error) | Required |             |
| `time`     | object                                                                                                                                                                                                                                                                                                                                                           | Required |             |

</details>

<details>

<summary><code>Session.Message.AssistantContent.Encoded</code>Session.Message.Assistant.Text | Session.Message.Assistant.Reasoning | Session.Message.Assistant.Tool</summary>

[Session.Message.Assistant.Text](api.md#schema-Session.Message.Assistant.Text) | [Session.Message.Assistant.Reasoning](api.md#schema-Session.Message.Assistant.Reasoning) | [Session.Message.Assistant.Tool](api.md#schema-Session.Message.Assistant.Tool)

</details>

<details>

<summary><code>Session.Message.Compaction</code>Session.Message.Compaction.Running | Session.Message.Compaction.Completed | Session.Message.Compaction.Failed</summary>

[Session.Message.Compaction.Running](api.md#schema-Session.Message.Compaction.Running) | [Session.Message.Compaction.Completed](api.md#schema-Session.Message.Compaction.Completed) | [Session.Message.Compaction.Failed](api.md#schema-Session.Message.Compaction.Failed)

</details>

<details>

<summary><code>Session.Message.Compaction.Completed</code>object</summary>

| Field          | Type                                                           | Required | Description |
| -------------- | -------------------------------------------------------------- | -------- | ----------- |
| `type`         | "compaction"                                                   | Required |             |
| `id`           | [Session.Message.ID](api.md#schema-Session.Message.ID)         | Required |             |
| `metadata`     | object                                                         | Optional |             |
| `time`         | object                                                         | Required |             |
| `status`       | "completed"                                                    | Required |             |
| `reason`       | "auto" \| "manual"                                             | Required |             |
| `model`        | [Model.Ref](api.md#schema-Model.Ref)                           | Optional |             |
| `credentialID` | [Credential.ID](api.md#schema-Credential.ID)                   | Optional |             |
| `native`       | [Session.Message.Native](api.md#schema-Session.Message.Native) | Optional |             |
| `summary`      | string                                                         | Required |             |
| `cost`         | [Money.USD](api.md#schema-Money.USD)                           | Optional |             |
| `tokens`       | [TokenUsage.Info](api.md#schema-TokenUsage.Info)               | Optional |             |

</details>

<details>

<summary><code>Session.Message.Compaction.Failed</code>object</summary>

| Field      | Type                                                             | Required | Description |
| ---------- | ---------------------------------------------------------------- | -------- | ----------- |
| `type`     | "compaction"                                                     | Required |             |
| `id`       | [Session.Message.ID](api.md#schema-Session.Message.ID)           | Required |             |
| `metadata` | object                                                           | Optional |             |
| `time`     | object                                                           | Required |             |
| `status`   | "failed"                                                         | Required |             |
| `reason`   | "auto" \| "manual"                                               | Required |             |
| `error`    | [Session.StructuredError](api.md#schema-Session.StructuredError) | Required |             |
| `cost`     | [Money.USD](api.md#schema-Money.USD)                             | Optional |             |
| `tokens`   | [TokenUsage.Info](api.md#schema-TokenUsage.Info)                 | Optional |             |

</details>

<details>

<summary><code>Session.Message.Compaction.Running</code>object</summary>

| Field      | Type                                                   | Required | Description |
| ---------- | ------------------------------------------------------ | -------- | ----------- |
| `type`     | "compaction"                                           | Required |             |
| `id`       | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `metadata` | object                                                 | Optional |             |
| `time`     | object                                                 | Required |             |
| `status`   | "running"                                              | Required |             |
| `reason`   | "auto" \| "manual"                                     | Required |             |
| `summary`  | string                                                 | Required |             |

</details>

<details>

<summary><code>Session.Message.ID</code>string</summary>

string

</details>

<details>

<summary><code>Session.Message.Idle</code>object</summary>

| Field      | Type                                                             | Required | Description |
| ---------- | ---------------------------------------------------------------- | -------- | ----------- |
| `id`       | [Session.Message.ID](api.md#schema-Session.Message.ID)           | Required |             |
| `metadata` | object                                                           | Optional |             |
| `time`     | object                                                           | Required |             |
| `type`     | "idle"                                                           | Required |             |
| `outcome`  | "succeeded" \| "failed" \| "interrupted"                         | Required |             |
| `error`    | [Session.StructuredError](api.md#schema-Session.StructuredError) | Optional |             |

</details>

<details>

<summary><code>Session.Message.Info</code>Session.Message.AgentSelected | Session.Message.ModelSelected | Session.Message.LocationSwitched | Session.Message.User | Session.Message.Synthetic | Session.Message.System | Session.Message.Skill | Session.Message.Shell | Session.Message.Assistant | Session.Message.Compaction | Session.Message.Idle</summary>

[Session.Message.AgentSelected](api.md#schema-Session.Message.AgentSelected) | [Session.Message.ModelSelected](api.md#schema-Session.Message.ModelSelected) | [Session.Message.LocationSwitched](api.md#schema-Session.Message.LocationSwitched) | [Session.Message.User](api.md#schema-Session.Message.User) | [Session.Message.Synthetic](api.md#schema-Session.Message.Synthetic) | [Session.Message.System](api.md#schema-Session.Message.System) | [Session.Message.Skill](api.md#schema-Session.Message.Skill) | [Session.Message.Shell](api.md#schema-Session.Message.Shell) | [Session.Message.Assistant](api.md#schema-Session.Message.Assistant) | [Session.Message.Compaction](api.md#schema-Session.Message.Compaction) | [Session.Message.Idle](api.md#schema-Session.Message.Idle)

</details>

<details>

<summary><code>Session.Message.LocationSwitched</code>object</summary>

| Field       | Type                                                   | Required | Description |
| ----------- | ------------------------------------------------------ | -------- | ----------- |
| `id`        | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `metadata`  | object                                                 | Optional |             |
| `time`      | object                                                 | Required |             |
| `type`      | "location-switched"                                    | Required |             |
| `projectID` | [Project.ID](api.md#schema-Project.ID)                 | Optional |             |
| `subpath`   | [RelativePath](api.md#schema-RelativePath)             | Optional |             |
| `location`  | [Location.PublicRef](api.md#schema-Location.PublicRef) | Required |             |
| `previous`  | object \| null                                         | Optional |             |

</details>

<details>

<summary><code>Session.Message.ModelSelected</code>object</summary>

| Field      | Type                                                   | Required | Description |
| ---------- | ------------------------------------------------------ | -------- | ----------- |
| `id`       | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `metadata` | object                                                 | Optional |             |
| `time`     | object                                                 | Required |             |
| `type`     | "model-switched"                                       | Required |             |
| `model`    | [Model.Ref](api.md#schema-Model.Ref)                   | Required |             |
| `previous` | [Model.Ref](api.md#schema-Model.Ref)                   | Optional |             |

</details>

<details>

<summary><code>Session.Message.Native</code>object</summary>

object

</details>

<details>

<summary><code>Session.Message.Shell</code>object</summary>

| Field      | Type                                                   | Required | Description |
| ---------- | ------------------------------------------------------ | -------- | ----------- |
| `id`       | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `metadata` | object                                                 | Optional |             |
| `time`     | object                                                 | Required |             |
| `type`     | "shell"                                                | Required |             |
| `shellID`  | [Shell.ID](api.md#schema-Shell.ID)                     | Required |             |
| `command`  | string                                                 | Required |             |
| `status`   | "running" \| "exited" \| "timeout" \| "killed"         | Required |             |
| `exit`     | number \| "Infinity" \| "-Infinity" \| "NaN"           | Optional |             |
| `output`   | object                                                 | Optional |             |

</details>

<details>

<summary><code>Session.Message.Skill</code>object</summary>

| Field      | Type                                                   | Required | Description |
| ---------- | ------------------------------------------------------ | -------- | ----------- |
| `id`       | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `metadata` | object                                                 | Optional |             |
| `time`     | object                                                 | Required |             |
| `type`     | "skill"                                                | Required |             |
| `skill`    | [Skill.ID](api.md#schema-Skill.ID)                     | Required |             |
| `name`     | [Skill.Name](api.md#schema-Skill.Name)                 | Required |             |
| `text`     | string                                                 | Required |             |

</details>

<details>

<summary><code>Session.Message.Synthetic</code>object</summary>

| Field         | Type                                                   | Required | Description |
| ------------- | ------------------------------------------------------ | -------- | ----------- |
| `id`          | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `metadata`    | object                                                 | Optional |             |
| `time`        | object                                                 | Required |             |
| `text`        | string                                                 | Required |             |
| `description` | string                                                 | Optional |             |
| `type`        | "synthetic"                                            | Required |             |

</details>

<details>

<summary><code>Session.Message.System</code>object</summary>

| Field         | Type                                                   | Required | Description |
| ------------- | ------------------------------------------------------ | -------- | ----------- |
| `id`          | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `metadata`    | object                                                 | Optional |             |
| `time`        | object                                                 | Required |             |
| `type`        | "system"                                               | Required |             |
| `text`        | string                                                 | Required |             |
| `description` | string                                                 | Optional |             |

</details>

<details>

<summary><code>Session.Message.ToolState.Completed</code>object</summary>

| Field      | Type                                          | Required | Description |
| ---------- | --------------------------------------------- | -------- | ----------- |
| `status`   | "completed"                                   | Required |             |
| `input`    | object                                        | Required |             |
| `content`  | [Tool.Content](api.md#schema-Tool.Content)\[] | Required |             |
| `metadata` | object                                        | Optional |             |

</details>

<details>

<summary><code>Session.Message.ToolState.Error</code>object</summary>

| Field      | Type                                                             | Required | Description |
| ---------- | ---------------------------------------------------------------- | -------- | ----------- |
| `status`   | "error"                                                          | Required |             |
| `input`    | object                                                           | Required |             |
| `error`    | [Session.StructuredError](api.md#schema-Session.StructuredError) | Required |             |
| `content`  | [Tool.Content](api.md#schema-Tool.Content)\[]                    | Optional |             |
| `metadata` | object                                                           | Optional |             |

</details>

<details>

<summary><code>Session.Message.ToolState.Running</code>object</summary>

| Field      | Type      | Required | Description |
| ---------- | --------- | -------- | ----------- |
| `status`   | "running" | Required |             |
| `input`    | object    | Required |             |
| `metadata` | object    | Required |             |
| `data`     | object    | Optional |             |

</details>

<details>

<summary><code>Session.Message.ToolState.Streaming</code>object</summary>

| Field    | Type        | Required | Description |
| -------- | ----------- | -------- | ----------- |
| `status` | "streaming" | Required |             |
| `input`  | string      | Required |             |

</details>

<details>

<summary><code>Session.Message.User</code>object</summary>

| Field      | Type                                                              | Required | Description |
| ---------- | ----------------------------------------------------------------- | -------- | ----------- |
| `id`       | [Session.Message.ID](api.md#schema-Session.Message.ID)            | Required |             |
| `metadata` | object                                                            | Optional |             |
| `time`     | object                                                            | Required |             |
| `text`     | string                                                            | Required |             |
| `files`    | [Prompt.FileAttachment](api.md#schema-Prompt.FileAttachment)\[]   | Optional |             |
| `agents`   | [Prompt.AgentAttachment](api.md#schema-Prompt.AgentAttachment)\[] | Optional |             |
| `skills`   | [Prompt.SkillAttachment](api.md#schema-Prompt.SkillAttachment)\[] | Optional |             |
| `type`     | "user"                                                            | Required |             |

</details>

<details>

<summary><code>Session.Metadata</code>object</summary>

object

</details>

<details>

<summary><code>Session.Revert</code>object</summary>

| Field       | Type                                                   | Required | Description |
| ----------- | ------------------------------------------------------ | -------- | ----------- |
| `messageID` | [Session.Message.ID](api.md#schema-Session.Message.ID) | Required |             |
| `partID`    | string                                                 | Optional |             |
| `snapshot`  | [Snapshot.ID](api.md#schema-Snapshot.ID)               | Optional |             |
| `files`     | [FileDiff.Info](api.md#schema-FileDiff.Info)\[]        | Optional |             |

</details>

<details>

<summary><code>Session.StructuredError</code>object</summary>

| Field          | Type    | Required | Description |
| -------------- | ------- | -------- | ----------- |
| `type`         | string  | Required |             |
| `message`      | string  | Required |             |
| `status`       | integer | Optional |             |
| `response`     | object  | Optional |             |
| `retryAfterMs` | integer | Optional |             |

</details>

<details>

<summary><code>SessionActive</code>object</summary>

| Field  | Type      | Required | Description |
| ------ | --------- | -------- | ----------- |
| `type` | "running" | Required |             |

</details>

<details>

<summary><code>SessionAsset.Counts</code>object</summary>

| Field      | Type   | Required | Description |
| ---------- | ------ | -------- | ----------- |
| `image`    | number | Required |             |
| `video`    | number | Required |             |
| `audio`    | number | Required |             |
| `document` | number | Required |             |

</details>

<details>

<summary><code>SessionAsset.Info</code>object</summary>

| Field           | Type                                                     | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                      |
| --------------- | -------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`            | string                                                   | Required | Stable for the same message and slot: \<messageID>:file:\<index>, \<messageID>:attachment:\<index>, \<messageID>:tool:\<callID>:\<index>, \<messageID>:read:\<callID>, \<messageID>:generated:\<index>, \<messageID>:text:\<part>:\<index> (counted from 0 among the reply's text parts and the files each names) or \<messageID>:written:\<callID>. Nested read and written slots append :\<index> for the call within execute. |
| `sessionID`     | [Session.ID](api.md#schema-Session.ID)                   | Required |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `messageID`     | [Session.Message.ID](api.md#schema-Session.Message.ID)   | Required |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `callID`        | string                                                   | Optional | The tool call that produced it.                                                                                                                                                                                                                                                                                                                                                                                                  |
| `source`        | [SessionAsset.Source](api.md#schema-SessionAsset.Source) | Required |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `type`          | [SessionAsset.Type](api.md#schema-SessionAsset.Type)     | Required |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `mime`          | string                                                   | Required |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `name`          | string                                                   | Optional |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `key`           | string                                                   | Required | The same for every appearance of one file: file:\<environmentID>:\<path> for a file on disk, sha256:\<hex> for bytes with no file behind them.                                                                                                                                                                                                                                                                                   |
| `blobID`        | [Blob.ID](api.md#schema-Blob.ID) & object                | Optional |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `path`          | string                                                   | Optional | The file's absolute path in its environment. When both are set, the file is current and blobID holds the bytes as they were shown.                                                                                                                                                                                                                                                                                               |
| `environmentID` | string                                                   | Optional | Where path is: local for the server's own disk, or a workspace or paired machine ID.                                                                                                                                                                                                                                                                                                                                             |
| `bytes`         | number                                                   | Optional |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `size`          | [Blob.Size](api.md#schema-Blob.Size)                     | Optional |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `durationMs`    | number                                                   | Optional |                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `text`          | string                                                   | Optional | How a reply named the file, as written, so a client can place it under the text that names it.                                                                                                                                                                                                                                                                                                                                   |
| `time`          | [SessionAsset.Time](api.md#schema-SessionAsset.Time)     | Required |                                                                                                                                                                                                                                                                                                                                                                                                                                  |

</details>

<details>

<summary><code>SessionAsset.ListCursor</code>string</summary>

Opaque pagination cursor returned as cursor.next in the previous response.

string

</details>

<details>

<summary><code>SessionAsset.ListResponse</code>object</summary>

| Field    | Type                                                             | Required | Description |
| -------- | ---------------------------------------------------------------- | -------- | ----------- |
| `data`   | [SessionAsset.Info](api.md#schema-SessionAsset.Info)\[]          | Required |             |
| `cursor` | object                                                           | Required |             |
| `counts` | [SessionAsset.Counts](api.md#schema-SessionAsset.Counts) \| null | Optional |             |

</details>

<details>

<summary><code>SessionAsset.Order</code>"asc" | "desc"</summary>

`"asc" | "desc"`

</details>

<details>

<summary><code>SessionAsset.Source</code>"user" | "tool" | "generated" | "reply" | "written"</summary>

Where it came from: a user attachment (inline, or sent as a path), a tool's output (a file it returned, or a document the read tool read), an image or video generation, a file a finished reply names, or a file the write tool wrote.

`"user" | "tool" | "generated" | "reply" | "written"`

</details>

<details>

<summary><code>SessionAsset.Time</code>object</summary>

| Field     | Type   | Required | Description                                 |
| --------- | ------ | -------- | ------------------------------------------- |
| `created` | number | Required | When the message that shows it was created. |
| `updated` | number | Required | When the index last changed this row.       |

</details>

<details>

<summary><code>SessionAsset.Type</code>"image" | "video" | "audio" | "document"</summary>

document is a PDF, office, iWork, OpenDocument, EPUB, RTF or ZIP file. Text files, as Markdown, plain text and code, are not assets.

`"image" | "video" | "audio" | "document"`

</details>

<details>

<summary><code>SessionBusyErrorEncoded</code>object</summary>

| Field       | Type               | Required | Description |
| ----------- | ------------------ | -------- | ----------- |
| `_tag`      | "SessionBusyError" | Required |             |
| `sessionID` | string             | Required |             |
| `message`   | string             | Required |             |

</details>

<details>

<summary><code>SessionContextUsage.Bucket</code>object</summary>

| Field    | Type                                                                              | Required | Description |
| -------- | --------------------------------------------------------------------------------- | -------- | ----------- |
| `id`     | [SessionContextUsage.BucketID](api.md#schema-SessionContextUsage.BucketID)        | Required |             |
| `tokens` | integer                                                                           | Required |             |
| `count`  | integer                                                                           | Required |             |
| `items`  | [SessionContextUsage.BucketItem](api.md#schema-SessionContextUsage.BucketItem)\[] | Required |             |
| `inTok`  | integer                                                                           | Optional |             |
| `outTok` | integer                                                                           | Optional |             |

</details>

<details>

<summary><code>SessionContextUsage.BucketID</code>"codemode" | "files" | "shell" | "agents" | "media" | "compaction" | "notices" | "skills" | "agents_global" | "agents_local" | "mcp" | "cm_catalog" | "baseline" | "reasoning" | "chat"</summary>

`"codemode" | "files" | "shell" | "agents" | "media" | "compaction" | "notices" | "skills" | "agents_global" | "agents_local" | "mcp" | "cm_catalog" | "baseline" | "reasoning" | "chat"`

</details>

<details>

<summary><code>SessionContextUsage.BucketItem</code>object</summary>

| Field    | Type                                                                     | Required | Description |
| -------- | ------------------------------------------------------------------------ | -------- | ----------- |
| `id`     | string                                                                   | Required |             |
| `label`  | string                                                                   | Required |             |
| `tokens` | integer                                                                  | Required |             |
| `chars`  | integer                                                                  | Required |             |
| `ref`    | [SessionContextUsage.ItemRef](api.md#schema-SessionContextUsage.ItemRef) | Optional |             |
| `inTok`  | integer                                                                  | Optional |             |
| `outTok` | integer                                                                  | Optional |             |

</details>

<details>

<summary><code>SessionContextUsage.Cache</code>object</summary>

| Field     | Type                                                                             | Required | Description |
| --------- | -------------------------------------------------------------------------------- | -------- | ----------- |
| `last`    | [SessionContextUsage.CacheTokens](api.md#schema-SessionContextUsage.CacheTokens) | Required |             |
| `session` | [SessionContextUsage.CacheTokens](api.md#schema-SessionContextUsage.CacheTokens) | Required |             |
| `misses`  | integer                                                                          | Required |             |

</details>

<details>

<summary><code>SessionContextUsage.CacheTokens</code>object</summary>

| Field        | Type    | Required | Description |
| ------------ | ------- | -------- | ----------- |
| `input`      | integer | Required |             |
| `cacheRead`  | integer | Required |             |
| `cacheWrite` | integer | Required |             |

</details>

<details>

<summary><code>SessionContextUsage.Info</code>object</summary>

| Field             | Type                                                                      | Required | Description |
| ----------------- | ------------------------------------------------------------------------- | -------- | ----------- |
| `sessionID`       | [Session.ID](api.md#schema-Session.ID)                                    | Required |             |
| `throughSeq`      | integer                                                                   | Required |             |
| `compacted`       | boolean                                                                   | Required |             |
| `compactionCount` | integer                                                                   | Required |             |
| `estimatedTotal`  | integer                                                                   | Required |             |
| `window`          | [SessionContextUsage.Window](api.md#schema-SessionContextUsage.Window)    | Required |             |
| `cache`           | [SessionContextUsage.Cache](api.md#schema-SessionContextUsage.Cache)      | Required |             |
| `media`           | [SessionContextUsage.Media](api.md#schema-SessionContextUsage.Media)      | Required |             |
| `prompt`          | [SessionContextUsage.Prompt](api.md#schema-SessionContextUsage.Prompt)    | Required |             |
| `buckets`         | [SessionContextUsage.Bucket](api.md#schema-SessionContextUsage.Bucket)\[] | Required |             |
| `steps`           | [SessionContextUsage.Step](api.md#schema-SessionContextUsage.Step)\[]     | Required |             |

</details>

<details>

<summary><code>SessionContextUsage.ItemRef</code>object</summary>

| Field       | Type                                                                             | Required | Description |
| ----------- | -------------------------------------------------------------------------------- | -------- | ----------- |
| `kind`      | [SessionContextUsage.ItemRefKind](api.md#schema-SessionContextUsage.ItemRefKind) | Required |             |
| `source`    | string                                                                           | Optional |             |
| `messageID` | [Session.Message.ID](api.md#schema-Session.Message.ID)                           | Optional |             |
| `partID`    | string                                                                           | Optional |             |
| `index`     | integer                                                                          | Optional |             |
| `name`      | string                                                                           | Optional |             |
| `toolName`  | string                                                                           | Optional |             |

</details>

<details>

<summary><code>SessionContextUsage.ItemRefKind</code>"system" | "tools" | "instruction" | "message" | "part" | "compaction"</summary>

`"system" | "tools" | "instruction" | "message" | "part" | "compaction"`

</details>

<details>

<summary><code>SessionContextUsage.Media</code>object</summary>

| Field   | Type                                                                          | Required | Description |
| ------- | ----------------------------------------------------------------------------- | -------- | ----------- |
| `count` | integer                                                                       | Required |             |
| `bytes` | integer                                                                       | Required |             |
| `dims`  | [SessionContextUsage.MediaDim](api.md#schema-SessionContextUsage.MediaDim)\[] | Optional |             |

</details>

<details>

<summary><code>SessionContextUsage.MediaDim</code>object</summary>

| Field    | Type    | Required | Description |
| -------- | ------- | -------- | ----------- |
| `width`  | integer | Required |             |
| `height` | integer | Required |             |
| `mime`   | string  | Required |             |

</details>

<details>

<summary><code>SessionContextUsage.Prompt</code>object</summary>

| Field    | Type                                                                               | Required | Description |
| -------- | ---------------------------------------------------------------------------------- | -------- | ----------- |
| `source` | [SessionContextUsage.PromptSource](api.md#schema-SessionContextUsage.PromptSource) | Required |             |
| `system` | [SessionContextUsage.PromptPart](api.md#schema-SessionContextUsage.PromptPart)\[]  | Required |             |
| `tools`  | [SessionContextUsage.PromptPart](api.md#schema-SessionContextUsage.PromptPart)\[]  | Required |             |

</details>

<details>

<summary><code>SessionContextUsage.PromptPart</code>object</summary>

| Field    | Type    | Required | Description |
| -------- | ------- | -------- | ----------- |
| `label`  | string  | Required |             |
| `source` | string  | Required |             |
| `chars`  | integer | Required |             |
| `tokens` | integer | Required |             |
| `text`   | string  | Optional |             |

</details>

<details>

<summary><code>SessionContextUsage.PromptSource</code>"live" | "estimated"</summary>

`"live" | "estimated"`

</details>

<details>

<summary><code>SessionContextUsage.RawInfo</code>object</summary>

| Field            | Type                                                                               | Required | Description |
| ---------------- | ---------------------------------------------------------------------------------- | -------- | ----------- |
| `sessionID`      | [Session.ID](api.md#schema-Session.ID)                                             | Required |             |
| `throughSeq`     | integer                                                                            | Required |             |
| `source`         | [SessionContextUsage.PromptSource](api.md#schema-SessionContextUsage.PromptSource) | Required |             |
| `model`          | [Model.Ref](api.md#schema-Model.Ref)                                               | Optional |             |
| `measuredPrompt` | integer                                                                            | Required |             |
| `parts`          | [SessionContextUsage.RawPart](api.md#schema-SessionContextUsage.RawPart)\[]        | Required |             |

</details>

<details>

<summary><code>SessionContextUsage.RawPart</code>object</summary>

| Field          | Type                                                                       | Required | Description |
| -------------- | -------------------------------------------------------------------------- | -------- | ----------- |
| `index`        | integer                                                                    | Required |             |
| `slot`         | [SessionContextUsage.RawSlot](api.md#schema-SessionContextUsage.RawSlot)   | Required |             |
| `wire`         | string                                                                     | Required |             |
| `role`         | [SessionContextUsage.RawRole](api.md#schema-SessionContextUsage.RawRole)   | Required |             |
| `category`     | [SessionContextUsage.BucketID](api.md#schema-SessionContextUsage.BucketID) | Required |             |
| `title`        | string                                                                     | Required |             |
| `chars`        | integer                                                                    | Required |             |
| `tokens`       | integer                                                                    | Required |             |
| `offsetTokens` | integer                                                                    | Required |             |
| `meta`         | string                                                                     | Optional |             |
| `ref`          | [SessionContextUsage.ItemRef](api.md#schema-SessionContextUsage.ItemRef)   | Optional |             |
| `text`         | string                                                                     | Optional |             |

</details>

<details>

<summary><code>SessionContextUsage.RawRole</code>"system" | "tools" | "user" | "assistant" | "tool"</summary>

`"system" | "tools" | "user" | "assistant" | "tool"`

</details>

<details>

<summary><code>SessionContextUsage.RawSlot</code>"system" | "tools" | "messages"</summary>

`"system" | "tools" | "messages"`

</details>

<details>

<summary><code>SessionContextUsage.Step</code>object</summary>

| Field        | Type                                                                       | Required | Description |
| ------------ | -------------------------------------------------------------------------- | -------- | ----------- |
| `seq`        | integer                                                                    | Required |             |
| `messageID`  | [Session.Message.ID](api.md#schema-Session.Message.ID)                     | Required |             |
| `prompt`     | integer                                                                    | Required |             |
| `input`      | integer                                                                    | Required |             |
| `output`     | integer                                                                    | Required |             |
| `reasoning`  | integer                                                                    | Required |             |
| `cacheRead`  | integer                                                                    | Required |             |
| `cacheWrite` | integer                                                                    | Required |             |
| `delta`      | integer                                                                    | Required |             |
| `primary`    | [SessionContextUsage.BucketID](api.md#schema-SessionContextUsage.BucketID) | Optional |             |
| `label`      | string                                                                     | Required |             |

</details>

<details>

<summary><code>SessionContextUsage.Window</code>object</summary>

| Field               | Type                                 | Required | Description |
| ------------------- | ------------------------------------ | -------- | ----------- |
| `measured`          | integer                              | Required |             |
| `limit`             | integer                              | Required |             |
| `compactionTrigger` | integer                              | Optional |             |
| `reserve`           | integer                              | Optional |             |
| `lastOutput`        | integer                              | Required |             |
| `lastReasoning`     | integer                              | Required |             |
| `model`             | [Model.Ref](api.md#schema-Model.Ref) | Optional |             |

</details>

<details>

<summary><code>SessionGenerateResponse</code>object</summary>

| Field  | Type   | Required | Description |
| ------ | ------ | -------- | ----------- |
| `data` | object | Required |             |

</details>

<details>

<summary><code>SessionInterruptResponse</code>object</summary>

| Field         | Type    | Required | Description                                                                 |
| ------------- | ------- | -------- | --------------------------------------------------------------------------- |
| `interrupted` | boolean | Required | Whether an active execution owned by this OpenCode process was interrupted. |

</details>

<details>

<summary><code>SessionLogItem</code>Session.Event.Durable | EventLog.Synced</summary>

[Session.Event.Durable](api.md#schema-Session.Event.Durable) | [EventLog.Synced](api.md#schema-EventLog.Synced)

</details>

<details>

<summary><code>SessionLogItemEncoded</code>string</summary>

string

</details>

<details>

<summary><code>SessionMessagesResponse</code>object</summary>

| Field    | Type                                                          | Required | Description |
| -------- | ------------------------------------------------------------- | -------- | ----------- |
| `data`   | [Session.Message.Info](api.md#schema-Session.Message.Info)\[] | Required |             |
| `cursor` | object                                                        | Required |             |

</details>

<details>

<summary><code>SessionNotFoundErrorEncoded</code>object</summary>

| Field       | Type                   | Required | Description |
| ----------- | ---------------------- | -------- | ----------- |
| `_tag`      | "SessionNotFoundError" | Required |             |
| `sessionID` | string                 | Required |             |
| `message`   | string                 | Required |             |

</details>

<details>

<summary><code>SessionStats.Activity</code>object</summary>

| Field   | Type    | Required | Description |
| ------- | ------- | -------- | ----------- |
| `date`  | string  | Required |             |
| `steps` | integer | Required |             |

</details>

<details>

<summary><code>SessionStats.Info</code>object</summary>

| Field        | Type                                                                | Required | Description |
| ------------ | ------------------------------------------------------------------- | -------- | ----------- |
| `range`      | object                                                              | Required |             |
| `sessions`   | integer                                                             | Required |             |
| `subagents`  | integer                                                             | Required |             |
| `prompts`    | integer                                                             | Required |             |
| `steps`      | integer                                                             | Required |             |
| `tokens`     | [TokenUsage.Info](api.md#schema-TokenUsage.Info)                    | Required |             |
| `cost`       | [Money.USD](api.md#schema-Money.USD)                                | Required |             |
| `tools`      | [SessionStats.Tools](api.md#schema-SessionStats.Tools)              | Required |             |
| `activeDays` | integer                                                             | Required |             |
| `streak`     | integer                                                             | Required |             |
| `activity`   | [SessionStats.Activity](api.md#schema-SessionStats.Activity)\[]     | Required |             |
| `models`     | [SessionStats.ModelUsage](api.md#schema-SessionStats.ModelUsage)\[] | Required |             |

</details>

<details>

<summary><code>SessionStats.ModelUsage</code>object</summary>

| Field    | Type                                             | Required | Description |
| -------- | ------------------------------------------------ | -------- | ----------- |
| `model`  | [Model.Ref](api.md#schema-Model.Ref)             | Required |             |
| `steps`  | integer                                          | Required |             |
| `tokens` | [TokenUsage.Info](api.md#schema-TokenUsage.Info) | Required |             |
| `cost`   | [Money.USD](api.md#schema-Money.USD)             | Required |             |

</details>

<details>

<summary><code>SessionStats.ToolTotals</code>object</summary>

| Field        | Type    | Required | Description |
| ------------ | ------- | -------- | ----------- |
| `calls`      | integer | Required |             |
| `succeeded`  | integer | Required |             |
| `failed`     | integer | Required |             |
| `unfinished` | integer | Required |             |

</details>

<details>

<summary><code>SessionStats.ToolUsage</code>object</summary>

| Field         | Type    | Required | Description |
| ------------- | ------- | -------- | ----------- |
| `name`        | string  | Required |             |
| `calls`       | integer | Required |             |
| `succeeded`   | integer | Required |             |
| `failed`      | integer | Required |             |
| `unfinished`  | integer | Required |             |
| `durationP50` | number  | Optional |             |

</details>

<details>

<summary><code>SessionStats.Tools</code>object | object | object</summary>

object | object | object

</details>

<details>

<summary><code>SessionStatus</code>object | object | object</summary>

object | object | object

</details>

<details>

<summary><code>SessionStatusUpdated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.status"                           | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>SessionTransfer.Data</code>object</summary>

| Field      | Type                                                          | Required | Description |
| ---------- | ------------------------------------------------------------- | -------- | ----------- |
| `info`     | [Session.Info](api.md#schema-Session.Info)                    | Required |             |
| `messages` | [Session.Message.Info](api.md#schema-Session.Message.Info)\[] | Required |             |

</details>

<details>

<summary><code>SessionsCursor</code>string</summary>

Opaque pagination cursor returned as cursor.previous or cursor.next in the previous response.

string

</details>

<details>

<summary><code>SessionsResponse</code>object</summary>

| Field    | Type                                          | Required | Description |
| -------- | --------------------------------------------- | -------- | ----------- |
| `data`   | [Session.Info](api.md#schema-Session.Info)\[] | Required |             |
| `cursor` | object                                        | Required |             |

</details>

<details>

<summary><code>Shell.ID</code>string</summary>

string

</details>

<details>

<summary><code>Shell.Info</code>object</summary>

| Field      | Type                                           | Required | Description |
| ---------- | ---------------------------------------------- | -------- | ----------- |
| `id`       | [Shell.ID](api.md#schema-Shell.ID)             | Required |             |
| `status`   | "running" \| "exited" \| "timeout" \| "killed" | Required |             |
| `command`  | string                                         | Required |             |
| `cwd`      | string                                         | Required |             |
| `shell`    | string                                         | Required |             |
| `file`     | string                                         | Required |             |
| `pid`      | integer                                        | Optional |             |
| `exit`     | number                                         | Optional |             |
| `signal`   | string                                         | Optional |             |
| `metadata` | object                                         | Required |             |
| `time`     | object                                         | Required |             |

</details>

<details>

<summary><code>ShellNotFoundErrorEncoded</code>object</summary>

| Field     | Type                 | Required | Description |
| --------- | -------------------- | -------- | ----------- |
| `_tag`    | "ShellNotFoundError" | Required |             |
| `id`      | string               | Required |             |
| `message` | string               | Required |             |

</details>

<details>

<summary><code>Skill.ID</code>string</summary>

string

</details>

<details>

<summary><code>Skill.Info</code>object</summary>

| Field         | Type                                       | Required | Description                                                                            |
| ------------- | ------------------------------------------ | -------- | -------------------------------------------------------------------------------------- |
| `id`          | [Skill.ID](api.md#schema-Skill.ID)         | Required |                                                                                        |
| `name`        | [Skill.Name](api.md#schema-Skill.Name)     | Required |                                                                                        |
| `description` | string                                     | Optional |                                                                                        |
| `autoinvoke`  | boolean                                    | Optional |                                                                                        |
| `path`        | [AbsolutePath](api.md#schema-AbsolutePath) | Required |                                                                                        |
| `content`     | string                                     | Required | The SKILL.md body. Empty for a skill whose body loads on demand, such as an MCP skill. |

</details>

<details>

<summary><code>Skill.Name</code>string</summary>

string

</details>

<details>

<summary><code>SkillLoadErrorEncoded</code>object</summary>

| Field     | Type                               | Required | Description |
| --------- | ---------------------------------- | -------- | ----------- |
| `_tag`    | "SkillLoadError"                   | Required |             |
| `skill`   | [Skill.ID](api.md#schema-Skill.ID) | Required |             |
| `message` | string                             | Required |             |

</details>

<details>

<summary><code>SkillNotFoundErrorEncoded</code>object</summary>

| Field     | Type                               | Required | Description |
| --------- | ---------------------------------- | -------- | ----------- |
| `_tag`    | "SkillNotFoundError"               | Required |             |
| `skill`   | [Skill.ID](api.md#schema-Skill.ID) | Required |             |
| `message` | string                             | Required |             |

</details>

<details>

<summary><code>Snapshot.ID</code>string</summary>

string

</details>

<details>

<summary><code>Space.Change</code>object</summary>

| Field   | Type                                             | Required | Description |
| ------- | ------------------------------------------------ | -------- | ----------- |
| `space` | [Space.Name](api.md#schema-Space.Name)           | Required |             |
| `key`   | [Space.Key](api.md#schema-Space.Key)             | Required |             |
| `value` | [Space.Value](api.md#schema-Space.Value) \| null | Required |             |

</details>

<details>

<summary><code>Space.Cursor</code>string</summary>

Covers this write and every change of the space before it.

string

</details>

<details>

<summary><code>Space.Cursor_1</code>string</summary>

string

</details>

<details>

<summary><code>Space.Cursor_2</code>string</summary>

Covers every change up to this page; save it to subscribe or sync from.

string

</details>

<details>

<summary><code>Space.Delta</code>object</summary>

| Field      | Type                                            | Required | Description |
| ---------- | ----------------------------------------------- | -------- | ----------- |
| `type`     | "delta"                                         | Required |             |
| `space`    | [Space.Name](api.md#schema-Space.Name)          | Required |             |
| `epoch`    | [Space.Epoch](api.md#schema-Space.Epoch)        | Required |             |
| `revision` | [Space.Revision](api.md#schema-Space.Revision)  | Required |             |
| `entries`  | [Space.Entry](api.md#schema-Space.Entry)\[]     | Required |             |
| `cursor`   | [Space.Cursor\_2](api.md#schema-Space.Cursor_2) | Required |             |
| `next`     | [Space.Cursor\_1](api.md#schema-Space.Cursor_1) | Optional |             |
| `deleted`  | [Space.Key](api.md#schema-Space.Key)\[]         | Required |             |

</details>

<details>

<summary><code>Space.Entry</code>object</summary>

| Field   | Type                                     | Required | Description |
| ------- | ---------------------------------------- | -------- | ----------- |
| `key`   | [Space.Key](api.md#schema-Space.Key)     | Required |             |
| `value` | [Space.Value](api.md#schema-Space.Value) | Required |             |

</details>

<details>

<summary><code>Space.Epoch</code>string</summary>

string

</details>

<details>

<summary><code>Space.Key</code>string</summary>

string

</details>

<details>

<summary><code>Space.Name</code>string</summary>

Client-chosen namespace: 1-128 letters, digits, '.', '\_' or '-'.

string

</details>

<details>

<summary><code>Space.Page</code>Space.Snapshot | Space.Delta</summary>

[Space.Snapshot](api.md#schema-Space.Snapshot) | [Space.Delta](api.md#schema-Space.Delta)

</details>

<details>

<summary><code>Space.Revision</code>integer</summary>

integer

</details>

<details>

<summary><code>Space.Snapshot</code>object</summary>

| Field      | Type                                            | Required | Description |
| ---------- | ----------------------------------------------- | -------- | ----------- |
| `type`     | "snapshot"                                      | Required |             |
| `space`    | [Space.Name](api.md#schema-Space.Name)          | Required |             |
| `epoch`    | [Space.Epoch](api.md#schema-Space.Epoch)        | Required |             |
| `revision` | [Space.Revision](api.md#schema-Space.Revision)  | Required |             |
| `entries`  | [Space.Entry](api.md#schema-Space.Entry)\[]     | Required |             |
| `cursor`   | [Space.Cursor\_2](api.md#schema-Space.Cursor_2) | Required |             |
| `next`     | [Space.Cursor\_1](api.md#schema-Space.Cursor_1) | Optional |             |

</details>

<details>

<summary><code>Space.Value</code>string</summary>

string

</details>

<details>

<summary><code>TokenUsage.Info</code>object</summary>

| Field       | Type   | Required | Description |
| ----------- | ------ | -------- | ----------- |
| `input`     | number | Required |             |
| `output`    | number | Required |             |
| `reasoning` | number | Required |             |
| `cache`     | object | Required |             |

</details>

<details>

<summary><code>Tool.Content</code>Tool.TextContent | Tool.FileContent</summary>

[Tool.TextContent](api.md#schema-Tool.TextContent) | [Tool.FileContent](api.md#schema-Tool.FileContent)

</details>

<details>

<summary><code>Tool.FileContent</code>object</summary>

| Field  | Type           | Required | Description |
| ------ | -------------- | -------- | ----------- |
| `type` | "file"         | Required |             |
| `uri`  | string         | Required |             |
| `mime` | string         | Required |             |
| `name` | string \| null | Optional |             |

</details>

<details>

<summary><code>Tool.FreeformFormat</code>"text" | "regex" | "lark"</summary>

`"text" | "regex" | "lark"`

</details>

<details>

<summary><code>Tool.TextContent</code>object</summary>

| Field  | Type   | Required | Description |
| ------ | ------ | -------- | ----------- |
| `type` | "text" | Required |             |
| `text` | string | Required |             |

</details>

<details>

<summary><code>UnauthorizedErrorEncoded</code>object</summary>

| Field     | Type                | Required | Description |
| --------- | ------------------- | -------- | ----------- |
| `_tag`    | "UnauthorizedError" | Required |             |
| `message` | string              | Required |             |

</details>

<details>

<summary><code>UnknownErrorEncoded</code>object</summary>

| Field     | Type           | Required | Description |
| --------- | -------------- | -------- | ----------- |
| `_tag`    | "UnknownError" | Required |             |
| `message` | string         | Required |             |
| `ref`     | string \| null | Optional |             |

</details>

<details>

<summary><code>UnsupportedModelErrorEncoded</code>object</summary>

| Field        | Type                    | Required | Description |
| ------------ | ----------------------- | -------- | ----------- |
| `_tag`       | "UnsupportedModelError" | Required |             |
| `providerID` | string                  | Required |             |
| `modelID`    | string                  | Required |             |
| `capability` | string                  | Required |             |
| `message`    | string                  | Required |             |

</details>

<details>

<summary><code>UsageLimits.Budget</code>object</summary>

| Field               | Type                                                                 | Required | Description                       |
| ------------------- | -------------------------------------------------------------------- | -------- | --------------------------------- |
| `id`                | string                                                               | Required |                                   |
| `limit`             | [Money.USD](api.md#schema-Money.USD)                                 | Required |                                   |
| `spent`             | [Money.USD](api.md#schema-Money.USD)                                 | Required |                                   |
| `scope`             | "each" \| "combined"                                                 | Required |                                   |
| `per`               | "set" \| "model"                                                     | Required |                                   |
| `coverage`          | "all" \| "models"                                                    | Required |                                   |
| `models`            | [UsageLimits.BudgetModel](api.md#schema-UsageLimits.BudgetModel)\[]  | Required |                                   |
| `vendors`           | string\[]                                                            | Required |                                   |
| `inputPriceAtLeast` | [Money.USDPerMillionTokens](api.md#schema-Money.USDPerMillionTokens) | Optional |                                   |
| `picked`            | boolean                                                              | Required |                                   |
| `shared`            | boolean                                                              | Required |                                   |
| `resetsAt`          | number                                                               | Required | Milliseconds since the Unix epoch |

</details>

<details>

<summary><code>UsageLimits.BudgetModel</code>object</summary>

| Field        | Type                                     | Required | Description |
| ------------ | ---------------------------------------- | -------- | ----------- |
| `providerID` | [Provider.ID](api.md#schema-Provider.ID) | Required |             |
| `modelID`    | string                                   | Required |             |
| `name`       | string                                   | Required |             |
| `spent`      | [Money.USD](api.md#schema-Money.USD)     | Optional |             |

</details>

<details>

<summary><code>UsageLimits.Go</code>object</summary>

| Field     | Type                                                 | Required | Description |
| --------- | ---------------------------------------------------- | -------- | ----------- |
| `rolling` | [UsageLimits.Meter](api.md#schema-UsageLimits.Meter) | Required |             |
| `weekly`  | [UsageLimits.Meter](api.md#schema-UsageLimits.Meter) | Required |             |
| `monthly` | [UsageLimits.Meter](api.md#schema-UsageLimits.Meter) | Required |             |

</details>

<details>

<summary><code>UsageLimits.Info</code>object</summary>

| Field       | Type                                                      | Required | Description |
| ----------- | --------------------------------------------------------- | -------- | ----------- |
| `workspace` | object                                                    | Required |             |
| `go`        | [UsageLimits.Go](api.md#schema-UsageLimits.Go)            | Optional |             |
| `budgets`   | [UsageLimits.Budget](api.md#schema-UsageLimits.Budget)\[] | Required |             |

</details>

<details>

<summary><code>UsageLimits.Meter</code>object</summary>

| Field      | Type    | Required | Description                       |
| ---------- | ------- | -------- | --------------------------------- |
| `percent`  | number  | Required |                                   |
| `limited`  | boolean | Required |                                   |
| `resetsAt` | number  | Required | Milliseconds since the Unix epoch |

</details>

<details>

<summary><code>V2Event</code>location.shutdown | models-dev.refreshed | credential.updated | credential.switched | integration.updated | provider.updated | model.updated | agent.updated | session.created | session.agent.selected | session.model.selected | session.moved | session.renamed | session.metadata.updated | session.permissions | session.viewed | session.archived | session.unarchived | session.usage.updated | session.deleted | session.forked | session.inbox.delivered | session.inbox.enqueued | session.inbox.cancelled | session.inbox.delivery.changed | session.execution.started | session.execution.succeeded | session.execution.failed | session.execution.interrupted | session.instructions.updated | session.synthetic | session.skill.activated | session.shell.started | session.shell.ended | session.step.started | session.step.first-token | session.step.streamed | session.step.ended | session.step.failed | session.text.started | session.text.delta | session.text.ended | session.reasoning.started | session.reasoning.delta | session.reasoning.ended | session.tool.input.started | session.tool.input.delta | session.tool.input.ended | session.tool.called | session.tool.durable | session.tool.progress | session.tool.success | session.tool.failed | session.retry.scheduled | session.compaction.started | session.compaction.delta | session.compaction.ended | session.compaction.failed | session.revert.staged | session.revert.cleared | session.revert.committed | filesystem.changed | reference.updated | permission.asked | permission.replied | plugin.updated | project.updated | worktree.updated | worktree.resolved | command.updated | config.updated | skill.updated | pty.created | pty.updated | pty.exited | pty.deleted | persistent-pty.added | persistent-pty.removed | persistent-pty.updated | shell.created | shell.exited | shell.deleted | experimental.job.updated | form.created | form.replied | form.cancelled | websearch.updated | experimental.push.updated | artifact.updated | session.asset.added | session.asset.updated | session.asset.removed | env_secret.updated | SessionStatusUpdated | session.idle | tui.prompt.append | tui.command.execute | tui.toast.show | tui.session.select | installation.updated | installation.update-available | vcs.branch.updated | mcp.status.changed | mcp.resources.changed | experimental.mcp.event | experimental.space.resync | experimental.space.updated | experimental.space.deleted | V2Event.rpc | V2Event.server.connected</summary>

[location.shutdown](api.md#schema-location.shutdown) | [models-dev.refreshed](api.md#schema-models-dev.refreshed) | [credential.updated](api.md#schema-credential.updated) | [credential.switched](api.md#schema-credential.switched) | [integration.updated](api.md#schema-integration.updated) | [provider.updated](api.md#schema-provider.updated) | [model.updated](api.md#schema-model.updated) | [agent.updated](api.md#schema-agent.updated) | [session.created](api.md#schema-session.created) | [session.agent.selected](api.md#schema-session.agent.selected) | [session.model.selected](api.md#schema-session.model.selected) | [session.moved](api.md#schema-session.moved) | [session.renamed](api.md#schema-session.renamed) | [session.metadata.updated](api.md#schema-session.metadata.updated) | [session.permissions](api.md#schema-session.permissions) | [session.viewed](api.md#schema-session.viewed) | [session.archived](api.md#schema-session.archived) | [session.unarchived](api.md#schema-session.unarchived) | [session.usage.updated](api.md#schema-session.usage.updated) | [session.deleted](api.md#schema-session.deleted) | [session.forked](api.md#schema-session.forked) | [session.inbox.delivered](api.md#schema-session.inbox.delivered) | [session.inbox.enqueued](api.md#schema-session.inbox.enqueued) | [session.inbox.cancelled](api.md#schema-session.inbox.cancelled) | [session.inbox.delivery.changed](api.md#schema-session.inbox.delivery.changed) | [session.execution.started](api.md#schema-session.execution.started) | [session.execution.succeeded](api.md#schema-session.execution.succeeded) | [session.execution.failed](api.md#schema-session.execution.failed) | [session.execution.interrupted](api.md#schema-session.execution.interrupted) | [session.instructions.updated](api.md#schema-session.instructions.updated) | [session.synthetic](api.md#schema-session.synthetic) | [session.skill.activated](api.md#schema-session.skill.activated) | [session.shell.started](api.md#schema-session.shell.started) | [session.shell.ended](api.md#schema-session.shell.ended) | [session.step.started](api.md#schema-session.step.started) | [session.step.first-token](api.md#schema-session.step.first-token) | [session.step.streamed](api.md#schema-session.step.streamed) | [session.step.ended](api.md#schema-session.step.ended) | [session.step.failed](api.md#schema-session.step.failed) | [session.text.started](api.md#schema-session.text.started) | [session.text.delta](api.md#schema-session.text.delta) | [session.text.ended](api.md#schema-session.text.ended) | [session.reasoning.started](api.md#schema-session.reasoning.started) | [session.reasoning.delta](api.md#schema-session.reasoning.delta) | [session.reasoning.ended](api.md#schema-session.reasoning.ended) | [session.tool.input.started](api.md#schema-session.tool.input.started) | [session.tool.input.delta](api.md#schema-session.tool.input.delta) | [session.tool.input.ended](api.md#schema-session.tool.input.ended) | [session.tool.called](api.md#schema-session.tool.called) | [session.tool.durable](api.md#schema-session.tool.durable) | [session.tool.progress](api.md#schema-session.tool.progress) | [session.tool.success](api.md#schema-session.tool.success) | [session.tool.failed](api.md#schema-session.tool.failed) | [session.retry.scheduled](api.md#schema-session.retry.scheduled) | [session.compaction.started](api.md#schema-session.compaction.started) | [session.compaction.delta](api.md#schema-session.compaction.delta) | [session.compaction.ended](api.md#schema-session.compaction.ended) | [session.compaction.failed](api.md#schema-session.compaction.failed) | [session.revert.staged](api.md#schema-session.revert.staged) | [session.revert.cleared](api.md#schema-session.revert.cleared) | [session.revert.committed](api.md#schema-session.revert.committed) | [filesystem.changed](api.md#schema-filesystem.changed) | [reference.updated](api.md#schema-reference.updated) | [permission.asked](api.md#schema-permission.asked) | [permission.replied](api.md#schema-permission.replied) | [plugin.updated](api.md#schema-plugin.updated) | [project.updated](api.md#schema-project.updated) | [worktree.updated](api.md#schema-worktree.updated) | [worktree.resolved](api.md#schema-worktree.resolved) | [command.updated](api.md#schema-command.updated) | [config.updated](api.md#schema-config.updated) | [skill.updated](api.md#schema-skill.updated) | [pty.created](api.md#schema-pty.created) | [pty.updated](api.md#schema-pty.updated) | [pty.exited](api.md#schema-pty.exited) | [pty.deleted](api.md#schema-pty.deleted) | [persistent-pty.added](api.md#schema-persistent-pty.added) | [persistent-pty.removed](api.md#schema-persistent-pty.removed) | [persistent-pty.updated](api.md#schema-persistent-pty.updated) | [shell.created](api.md#schema-shell.created) | [shell.exited](api.md#schema-shell.exited) | [shell.deleted](api.md#schema-shell.deleted) | [experimental.job.updated](api.md#schema-experimental.job.updated) | [form.created](api.md#schema-form.created) | [form.replied](api.md#schema-form.replied) | [form.cancelled](api.md#schema-form.cancelled) | [websearch.updated](api.md#schema-websearch.updated) | [experimental.push.updated](api.md#schema-experimental.push.updated) | [artifact.updated](api.md#schema-artifact.updated) | [session.asset.added](api.md#schema-session.asset.added) | [session.asset.updated](api.md#schema-session.asset.updated) | [session.asset.removed](api.md#schema-session.asset.removed) | [env\_secret.updated](api.md#schema-env_secret.updated) | [SessionStatusUpdated](api.md#schema-SessionStatusUpdated) | [session.idle](api.md#schema-session.idle) | [tui.prompt.append](api.md#schema-tui.prompt.append) | [tui.command.execute](api.md#schema-tui.command.execute) | [tui.toast.show](api.md#schema-tui.toast.show) | [tui.session.select](api.md#schema-tui.session.select) | [installation.updated](api.md#schema-installation.updated) | [installation.update-available](api.md#schema-installation.update-available) | [vcs.branch.updated](api.md#schema-vcs.branch.updated) | [mcp.status.changed](api.md#schema-mcp.status.changed) | [mcp.resources.changed](api.md#schema-mcp.resources.changed) | [experimental.mcp.event](api.md#schema-experimental.mcp.event) | [experimental.space.resync](api.md#schema-experimental.space.resync) | [experimental.space.updated](api.md#schema-experimental.space.updated) | [experimental.space.deleted](api.md#schema-experimental.space.deleted) | [V2Event.rpc](api.md#schema-V2Event.rpc) | [V2Event.server.connected](api.md#schema-V2Event.server.connected)

</details>

<details>

<summary><code>V2Event.rpc</code>object</summary>

| Field      | Type                                                   | Required | Description |
| ---------- | ------------------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)                     | Required |             |
| `created`  | number                                                 | Required |             |
| `metadata` | object \| null                                         | Optional |             |
| `type`     | string                                                 | Required |             |
| `location` | [Location.PublicRef](api.md#schema-Location.PublicRef) | Required |             |
| `data`     | object                                                 | Required |             |

</details>

<details>

<summary><code>V2Event.server.connected</code>object</summary>

| Field      | Type                                                           | Required | Description |
| ---------- | -------------------------------------------------------------- | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)                             | Required |             |
| `metadata` | object \| null                                                 | Optional |             |
| `location` | [Location.PublicRef](api.md#schema-Location.PublicRef) \| null | Optional |             |
| `type`     | "server.connected"                                             | Required |             |
| `data`     | object                                                         | Required |             |

</details>

<details>

<summary><code>V2EventEncoded</code>string</summary>

string

</details>

<details>

<summary><code>Vcs.Base</code>object</summary>

| Field    | Type                  | Required | Description |
| -------- | --------------------- | -------- | ----------- |
| `name`   | string                | Required |             |
| `ref`    | string                | Required |             |
| `source` | "reflog" \| "default" | Required |             |

</details>

<details>

<summary><code>Vcs.Branch</code>object</summary>

| Field     | Type   | Required | Description |
| --------- | ------ | -------- | ----------- |
| `current` | string | Optional |             |
| `default` | string | Optional |             |

</details>

<details>

<summary><code>Vcs.BranchList</code>string[]</summary>

string\[]

</details>

<details>

<summary><code>Vcs.FileStatus</code>object</summary>

| Field       | Type                               | Required | Description |
| ----------- | ---------------------------------- | -------- | ----------- |
| `file`      | string                             | Required |             |
| `additions` | integer                            | Required |             |
| `deletions` | integer                            | Required |             |
| `status`    | "added" \| "deleted" \| "modified" | Required |             |

</details>

<details>

<summary><code>Vcs.Info</code>object</summary>

| Field      | Type                                   | Required | Description |
| ---------- | -------------------------------------- | -------- | ----------- |
| `provider` | string                                 | Optional |             |
| `branch`   | [Vcs.Branch](api.md#schema-Vcs.Branch) | Required |             |

</details>

<details>

<summary><code>Vcs.Mode</code>"working" | "branch" | "committed"</summary>

`"working" | "branch" | "committed"`

</details>

<details>

<summary><code>Vcs.Untracked</code>"files" | "folders"</summary>

`"files" | "folders"`

</details>

<details>

<summary><code>VcsInitNotSupportedErrorEncoded</code>object</summary>

| Field        | Type                       | Required | Description |
| ------------ | -------------------------- | -------- | ----------- |
| `_tag`       | "VcsInitNotSupportedError" | Required |             |
| `providerID` | string                     | Required |             |
| `message`    | string                     | Required |             |

</details>

<details>

<summary><code>VideoNotFoundErrorEncoded</code>object</summary>

| Field     | Type                 | Required | Description |
| --------- | -------------------- | -------- | ----------- |
| `_tag`    | "VideoNotFoundError" | Required |             |
| `videoID` | string               | Required |             |
| `message` | string               | Required |             |

</details>

<details>

<summary><code>VoiceModel</code>object</summary>

| Field        | Type                                                      | Required | Description |
| ------------ | --------------------------------------------------------- | -------- | ----------- |
| `model`      | string                                                    | Required |             |
| `name`       | string                                                    | Required |             |
| `engine`     | string                                                    | Required |             |
| `provider`   | string                                                    | Required |             |
| `transports` | [VoiceTransportType](api.md#schema-VoiceTransportType)\[] | Required |             |
| `available`  | boolean                                                   | Required |             |

</details>

<details>

<summary><code>VoiceModelsResponse</code>object</summary>

| Field  | Type   | Required | Description |
| ------ | ------ | -------- | ----------- |
| `data` | object | Required |             |

</details>

<details>

<summary><code>VoiceSessionResponse</code>object</summary>

| Field  | Type   | Required | Description |
| ------ | ------ | -------- | ----------- |
| `data` | object | Required |             |

</details>

<details>

<summary><code>VoiceTransport</code>VoiceWebRTCTransport | VoiceWebSocketTransport</summary>

[VoiceWebRTCTransport](api.md#schema-VoiceWebRTCTransport) | [VoiceWebSocketTransport](api.md#schema-VoiceWebSocketTransport)

</details>

<details>

<summary><code>VoiceTransportInput</code>VoiceWebRTCTransportInput | VoiceWebSocketTransportInput</summary>

[VoiceWebRTCTransportInput](api.md#schema-VoiceWebRTCTransportInput) | [VoiceWebSocketTransportInput](api.md#schema-VoiceWebSocketTransportInput)

</details>

<details>

<summary><code>VoiceTransportType</code>"webrtc" | "websocket"</summary>

`"webrtc" | "websocket"`

</details>

<details>

<summary><code>VoiceWebRTCTransport</code>object</summary>

| Field  | Type     | Required | Description |
| ------ | -------- | -------- | ----------- |
| `type` | "webrtc" | Required |             |
| `sdp`  | string   | Required |             |

</details>

<details>

<summary><code>VoiceWebRTCTransportInput</code>object</summary>

| Field  | Type                                                 | Required | Description |
| ------ | ---------------------------------------------------- | -------- | ----------- |
| `type` | "webrtc"                                             | Required |             |
| `sdp`  | string                                               | Required |             |
| `dcid` | number \| "Infinity" \| "-Infinity" \| "NaN" \| null | Optional |             |

</details>

<details>

<summary><code>VoiceWebSocketTransport</code>object</summary>

| Field       | Type                                         | Required | Description |
| ----------- | -------------------------------------------- | -------- | ----------- |
| `type`      | "websocket"                                  | Required |             |
| `url`       | string                                       | Required |             |
| `token`     | string                                       | Required |             |
| `expiresAt` | number \| "Infinity" \| "-Infinity" \| "NaN" | Required |             |

</details>

<details>

<summary><code>VoiceWebSocketTransportInput</code>object</summary>

| Field  | Type        | Required | Description |
| ------ | ----------- | -------- | ----------- |
| `type` | "websocket" | Required |             |

</details>

<details>

<summary><code>WebSearch.ID</code>string</summary>

string

</details>

<details>

<summary><code>WebSearch.Provider</code>object</summary>

| Field  | Type                                       | Required | Description |
| ------ | ------------------------------------------ | -------- | ----------- |
| `id`   | [WebSearch.ID](api.md#schema-WebSearch.ID) | Required |             |
| `name` | string                                     | Required |             |

</details>

<details>

<summary><code>WebSearch.ResponseEncoded</code>object</summary>

| Field        | Type                                                  | Required | Description |
| ------------ | ----------------------------------------------------- | -------- | ----------- |
| `providerID` | [WebSearch.ID](api.md#schema-WebSearch.ID)            | Required |             |
| `results`    | [WebSearch.Result](api.md#schema-WebSearch.Result)\[] | Required |             |

</details>

<details>

<summary><code>WebSearch.Result</code>object</summary>

| Field     | Type   | Required | Description |
| --------- | ------ | -------- | ----------- |
| `url`     | string | Required |             |
| `title`   | string | Optional |             |
| `content` | string | Optional |             |
| `time`    | object | Required |             |

</details>

<details>

<summary><code>Workspace.ID</code>string</summary>

string

</details>

<details>

<summary><code>Worktree.CreateInput</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `projectID` | [Project.ID](api.md#schema-Project.ID)     | Required |             |
| `from`      | [AbsolutePath](api.md#schema-AbsolutePath) | Optional |             |
| `branch`    | string                                     | Optional |             |
| `directory` | [AbsolutePath](api.md#schema-AbsolutePath) | Optional |             |
| `name`      | string                                     | Optional |             |

</details>

<details>

<summary><code>Worktree.Directory</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `directory` | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |
| `strategy`  | string                                     | Optional |             |

</details>

<details>

<summary><code>Worktree.Info</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `directory` | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |

</details>

<details>

<summary><code>Worktree.List</code>Worktree.Directory[]</summary>

[Worktree.Directory](api.md#schema-Worktree.Directory)\[]

</details>

<details>

<summary><code>Worktree.RemoveInput</code>object</summary>

| Field       | Type                                       | Required | Description |
| ----------- | ------------------------------------------ | -------- | ----------- |
| `projectID` | [Project.ID](api.md#schema-Project.ID)     | Required |             |
| `directory` | [AbsolutePath](api.md#schema-AbsolutePath) | Required |             |
| `force`     | boolean                                    | Required |             |

</details>

<details>

<summary><code>WorktreeErrorEncoded</code>object</summary>

| Field  | Type            | Required | Description |
| ------ | --------------- | -------- | ----------- |
| `_tag` | "WorktreeError" | Required |             |
| `name` | "WorktreeError" | Required |             |
| `data` | object          | Required |             |

</details>

<details>

<summary><code>agent.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "agent.updated"                            | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>artifact.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "artifact.updated"                         | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>command.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "command.updated"                          | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>config.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "config.updated"                           | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>credential.switched</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "credential.switched"                      | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>credential.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "credential.updated"                       | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>env_secret.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "env\_secret.updated"                      | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>experimental.job.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "experimental.job.updated"                 | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>experimental.mcp.event</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "experimental.mcp.event"                   | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>experimental.push.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "experimental.push.updated"                | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>experimental.space.deleted</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "experimental.space.deleted"               | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>experimental.space.resync</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "experimental.space.resync"                | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>experimental.space.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "experimental.space.updated"               | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>filesystem.changed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "filesystem.changed"                       | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>form.cancelled</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "form.cancelled"                           | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>form.created</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "form.created"                             | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>form.replied</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "form.replied"                             | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>installation.update-available</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "installation.update-available"            | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>installation.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "installation.updated"                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>integration.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "integration.updated"                      | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>location.shutdown</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "location.shutdown"                        | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>mcp.resources.changed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "mcp.resources.changed"                    | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>mcp.status.changed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "mcp.status.changed"                       | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>model.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "model.updated"                            | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>models-dev.refreshed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "models-dev.refreshed"                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>permission.asked</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "permission.asked"                         | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>permission.replied</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "permission.replied"                       | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>persistent-pty.added</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "persistent-pty.added"                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>persistent-pty.removed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "persistent-pty.removed"                   | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>persistent-pty.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "persistent-pty.updated"                   | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>plugin.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "plugin.updated"                           | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>project.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "project.updated"                          | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>provider.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "provider.updated"                         | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>pty.created</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "pty.created"                              | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>pty.deleted</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "pty.deleted"                              | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>pty.exited</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "pty.exited"                               | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>pty.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "pty.updated"                              | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>reference.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "reference.updated"                        | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.agent.selected</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.agent.selected"                   | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.archived</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.archived"                         | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.asset.added</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.asset.added"                      | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.asset.removed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.asset.removed"                    | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.asset.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.asset.updated"                    | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.compaction.delta</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.compaction.delta"                 | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.compaction.ended</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.compaction.ended"                 | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.compaction.failed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.compaction.failed"                | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.compaction.started</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.compaction.started"               | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.created</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.created"                          | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.deleted</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.deleted"                          | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.execution.failed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.execution.failed"                 | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.execution.interrupted</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.execution.interrupted"            | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.execution.started</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.execution.started"                | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.execution.succeeded</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.execution.succeeded"              | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.forked</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.forked"                           | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.idle</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.idle"                             | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.inbox.cancelled</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.inbox.cancelled"                  | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.inbox.delivered</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.inbox.delivered"                  | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.inbox.delivery.changed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.inbox.delivery.changed"           | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.inbox.enqueued</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.inbox.enqueued"                   | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.instructions.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.instructions.updated"             | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.message.content.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.message.content.updated"          | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.metadata.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.metadata.updated"                 | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.model.selected</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.model.selected"                   | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.moved</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.moved"                            | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.permissions</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.permissions"                      | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.reasoning.delta</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.reasoning.delta"                  | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.reasoning.ended</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.reasoning.ended"                  | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.reasoning.started</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.reasoning.started"                | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.renamed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.renamed"                          | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.retry.scheduled</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.retry.scheduled"                  | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.revert.cleared</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.revert.cleared"                   | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.revert.committed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.revert.committed"                 | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.revert.staged</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.revert.staged"                    | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.shell.ended</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.shell.ended"                      | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.shell.started</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.shell.started"                    | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.skill.activated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.skill.activated"                  | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.step.ended</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.step.ended"                       | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.step.failed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.step.failed"                      | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.step.first-token</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.step.first-token"                 | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.step.started</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.step.started"                     | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.step.streamed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.step.streamed"                    | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.synthetic</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.synthetic"                        | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.text.delta</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.text.delta"                       | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.text.ended</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.text.ended"                       | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.text.started</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.text.started"                     | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.tool.called</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.tool.called"                      | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.tool.durable</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.tool.durable"                     | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.tool.failed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.tool.failed"                      | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.tool.input.delta</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.tool.input.delta"                 | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.tool.input.ended</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.tool.input.ended"                 | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.tool.input.started</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.tool.input.started"               | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.tool.progress</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.tool.progress"                    | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.tool.success</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.tool.success"                     | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.unarchived</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.unarchived"                       | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.usage.recorded</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.usage.recorded"                   | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.usage.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.usage.updated"                    | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>session.viewed</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "session.viewed"                           | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>shell.created</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "shell.created"                            | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>shell.deleted</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "shell.deleted"                            | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>shell.exited</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "shell.exited"                             | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>skill.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "skill.updated"                            | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>tui.command.execute</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "tui.command.execute"                      | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>tui.prompt.append</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "tui.prompt.append"                        | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>tui.session.select</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "tui.session.select"                       | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>tui.toast.show</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "tui.toast.show"                           | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>vcs.branch.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "vcs.branch.updated"                       | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>websearch.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "websearch.updated"                        | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>worktree.resolved</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "worktree.resolved"                        | Required |             |
| `durable`  | object                                     | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>

<details>

<summary><code>worktree.updated</code>object</summary>

| Field      | Type                                       | Required | Description |
| ---------- | ------------------------------------------ | -------- | ----------- |
| `id`       | [Event.ID](api.md#schema-Event.ID)         | Required |             |
| `created`  | number                                     | Required |             |
| `metadata` | object                                     | Optional |             |
| `type`     | "worktree.updated"                         | Required |             |
| `location` | [Location.Ref](api.md#schema-Location.Ref) | Optional |             |
| `data`     | object                                     | Required |             |

</details>
