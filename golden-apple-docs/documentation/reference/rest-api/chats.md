# Chats

Programmatic API for Coder Agents (the user-facing "Coder Agents" / "Chats" product). Use these endpoints to create, list, and manage AI coding agent sessions.

* [Connect to chat workspace desktop via WebSockets](/broken/pages/b2bd4654ab1dd3ce0a5608e6f2f9a1ea37af2f7d): `GET /api/experimental/chats/{chat}/stream/desktop`
* [List chats](/broken/pages/6ce21ac05405c1913deba34a3d2581c49601409a): `GET /api/v2/chats`
* [Create chat](/broken/pages/3963bf850d20525c57ea0a0c69b0a6430ccdd2ee): `POST /api/v2/chats`
* [List chats by workspace](/broken/pages/955a5380b4bf5a82fadf140e76548da15814d4b9): `GET /api/v2/chats/by-workspace`
* [Get chat advisor config](/broken/pages/d7f921d9d0885693ae74c42333801053b21b22d6): `GET /api/v2/chats/config/advisor`
* [Update chat advisor config](/broken/pages/4edbb4f4f3997067b603dcc64eed703b83523cac): `PUT /api/v2/chats/config/advisor`
* [Get chat auto archive days](/broken/pages/3a8e2112e4e5f82d2f73ee39e44f56c528d7e306): `GET /api/v2/chats/config/auto-archive-days`
* [Update chat auto archive days](/broken/pages/6b306ee22da08dd180bb9c409cb67f1aa2fb3e93): `PUT /api/v2/chats/config/auto-archive-days`
* [Get chat debug logging setting](/broken/pages/7b212e3966361024bbf660772036c3666ca95658): `GET /api/v2/chats/config/debug-logging`
* [Update chat debug logging setting](/broken/pages/410888510784b0e5790fad9f27d20e7874570e09): `PUT /api/v2/chats/config/debug-logging`
* [Get chat debug retention days](/broken/pages/6f0eda132d204f699c84e7cfb037f6a1df50b786): `GET /api/v2/chats/config/debug-retention-days`
* [Update chat debug retention days](/broken/pages/bf17d7d8f1dddf6f28943221c958543f78b1a77f): `PUT /api/v2/chats/config/debug-retention-days`
* [Get chat personal model override settings](/broken/pages/f2cc4f1bbb03777b2b16a06106a8b757dc75aff7): `GET /api/v2/chats/config/personal-model-overrides`
* [Update chat personal model override settings](/broken/pages/7c736b930213ecff7d96b3c20cf9e886ff5fd60b): `PUT /api/v2/chats/config/personal-model-overrides`
* [Get chat plan mode instructions](/broken/pages/38eef810d56d9e4de3b1f4aaefb62a7184baed47): `GET /api/v2/chats/config/plan-mode-instructions`
* [Update chat plan mode instructions](/broken/pages/bb030ab249d430e5c20168bceb9e61cb2e96e76a): `PUT /api/v2/chats/config/plan-mode-instructions`
* [Get chat system prompt](/broken/pages/5fa53836a62d5bd4f6298a9654bebe3664374c56): `GET /api/v2/chats/config/system-prompt`
* [Update chat system prompt](/broken/pages/92366103dbf9e1512bbe36a6f7dbaf6d0bbad0e9): `PUT /api/v2/chats/config/system-prompt`
* [Get user chat debug logging setting](/broken/pages/d17b4b219e59d6ff8d7a3e65efa6db5c004a3aae): `GET /api/v2/chats/config/user-debug-logging`
* [Update user chat debug logging setting](/broken/pages/978bf3182bb371dd9ce23aa97708327935040c56): `PUT /api/v2/chats/config/user-debug-logging`
* [Get user chat custom prompt](/broken/pages/983cd8e2298773d9b027d509e3bb80b5ef495273): `GET /api/v2/chats/config/user-prompt`
* [Update user chat custom prompt](/broken/pages/f08457e4284ad8af05eb768f1470917305b07f63): `PUT /api/v2/chats/config/user-prompt`
* [Get chat workspace time to live](/broken/pages/810c762480d2d5a193995b4e28cdc9fbdc5a65c3): `GET /api/v2/chats/config/workspace-ttl`
* [Update chat workspace time to live](/broken/pages/ee68e58f96231d312592ca0c6a8d521c732cd223): `PUT /api/v2/chats/config/workspace-ttl`
* [Upload chat file](/broken/pages/8c34975dca7917af1b23ab3026111cd49527a427): `POST /api/v2/chats/files`
* [Get chat file](/broken/pages/03604fcdc8ade9ca93f65484decf67302b0f51a1): `GET /api/v2/chats/files/{file}`
* [Watch chat events for a user via WebSockets](/broken/pages/b65dba6b20991e5fc6172f9a1fd43e755289e11d): `GET /api/v2/chats/watch`
* [Get chat by ID](/broken/pages/265e1413bf33b24e37485e83a7bbf224c3b1f89d): `GET /api/v2/chats/{chat}`
* [Update chat](/broken/pages/338ac7ce541ad36d04dc9b285912b023c297ec3a): `PATCH /api/v2/chats/{chat}`
* [List chat attachments](/broken/pages/ba20e28d817ebbdbe9cdaf7d196ad1dcfdc732d8): `GET /api/v2/chats/{chat}/attachments`
* [Refresh chat context](/broken/pages/7b176772d2c9de1485cf111ba87fae35d419ef32): `PUT /api/v2/chats/{chat}/context`
* [Get chat cost](/broken/pages/9183b691a9e265edcf249c9fb0123555ac4e2d35): `GET /api/v2/chats/{chat}/cost`
* [Get chat diff contents](/broken/pages/63311832cebb6bce31530d8cdebbdfdaf9a0f2df): `GET /api/v2/chats/{chat}/diff`
* [Interrupt chat](/broken/pages/0a58440609fc4178983d7988fbcb1861e14cf1ec): `POST /api/v2/chats/{chat}/interrupt`
* [List chat messages](/broken/pages/4083ad5d290f82b6777a0de8ca7799b9c8394af0): `GET /api/v2/chats/{chat}/messages`
* [Send chat message](/broken/pages/2a2431ae87e872f44ca9acf6507d5447adbfc8e6): `POST /api/v2/chats/{chat}/messages`
* [Edit chat message](/broken/pages/5f23427024d652bff11983afd11f7787050f35f2): `PATCH /api/v2/chats/{chat}/messages/{message}`
* [List chat user prompts](/broken/pages/1154bb0a5f4a5b4604206cdc8da9e03c49efd1b3): `GET /api/v2/chats/{chat}/prompts`
* [Delete chat queued message](/broken/pages/fb679ab10f1528c31823b8cec85f5275f4e16c91): `DELETE /api/v2/chats/{chat}/queue/{queuedMessage}`
* [Edit chat queued message](/broken/pages/64024ffc4d91da3018b25e18a57410db87bac289): `PATCH /api/v2/chats/{chat}/queue/{queuedMessage}`
* [Promote chat queued message](/broken/pages/1954171fe882bee68fb2109c1bb582d3dd13aa9d): `POST /api/v2/chats/{chat}/queue/{queuedMessage}/promote`
* [Reconcile invalid chat state](/broken/pages/748cb3d72f6a2cfe9618c1d5d9402d9d2737ad2d): `POST /api/v2/chats/{chat}/reconcile-invalid`
* [Stream chat events via WebSockets](/broken/pages/5ae4c41d0089ec1cf9befcc365a922acff1d5b11): `GET /api/v2/chats/{chat}/stream`
* [Watch chat workspace git state via WebSockets](/broken/pages/7cdae059c0d9cca02a3228e86bff74f36e22ccde): `GET /api/v2/chats/{chat}/stream/git`
* [Propose chat title](/broken/pages/54e73d848f3903ebc6dfb176d858a784ceb532f0): `POST /api/v2/chats/{chat}/title/propose`
* [Submit chat tool results](/broken/pages/9863620ac451339ba3ac4701031ccaf14994ceee): `POST /api/v2/chats/{chat}/tool-results`
* [Upload a file to a chat's workspace](/broken/pages/1b1164ff0d6c58c711079f5635c2028ddbe47ebd): `POST /api/v2/chats/{chat}/workspace-files`
* [Get organization chat system prompt](/broken/pages/c68ec5cb6bb955be600e02d9f4ed951a04ce7f84): `GET /api/v2/organizations/{organization}/chats/config/system-prompt`
* [Update organization chat system prompt](/broken/pages/e44ac567f97d278729b89877df21ebb995f6c0eb): `PUT /api/v2/organizations/{organization}/chats/config/system-prompt`
* [List AI models and provider descriptors in an organization](/broken/pages/963047cddab2c2cb96ae6819385853bb8840560e): `GET /api/v2/organizations/{organization}/chats/models`
* [Create an AI model in an organization](/broken/pages/3c3d22dfe15b9a8dd5c14695cca1b10a0cfaec10): `POST /api/v2/organizations/{organization}/chats/models`
* [List user AI provider key configurations](/broken/pages/b06ba3039cead4ec351b6bdb9c79fdc482686c3d): `GET /api/v2/users/{user}/ai-provider-keys`
* [Update user AI provider key](/broken/pages/d1c8473eb5c6a7bceaa9a4702be7e7485ec8a292): `PUT /api/v2/users/{user}/ai-provider-keys/{aiProvider}`
* [Delete user AI provider key](/broken/pages/f0fe9dcbf11e0aadcad4bbe4e35819f9f8ee6f7d): `DELETE /api/v2/users/{user}/ai-provider-keys/{aiProvider}`
