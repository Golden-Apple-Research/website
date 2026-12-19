# Agents

Workspace agent endpoints. These power the workspace agent daemon defined by the `coder_agent` Terraform resource. This API is NOT the Coder Agents Chats API. For programmatic access to AI Coder Agents, see the Chats API.

* [Get DERP map updates](/broken/pages/cc7c942a7d46280de28773716dfecaad5022c03e): `GET /api/v2/derp-map`
* [User-scoped tailnet RPC connection](/broken/pages/d76ceb5cf6ca57143ec816af9ac3dd61136362ec): `GET /api/v2/tailnet`
* [Authenticate agent on AWS instance](/broken/pages/3ca7d9af88730a2fb1a1edc6adb8759a97aee7a1): `POST /api/v2/workspaceagents/aws-instance-identity`
* [Authenticate agent on Azure instance](/broken/pages/fc5a96048e23ca5c6ee076f51f7818c7c59ef5fd): `POST /api/v2/workspaceagents/azure-instance-identity`
* [Authenticate agent on Google Cloud instance](/broken/pages/fc410d739e803a6909e762388907aa79e97c6e99): `POST /api/v2/workspaceagents/google-instance-identity`
* [Get workspace agent external auth](/broken/pages/2ee31f11b85cfd67916091af0ff1246dc7d3bfeb): `GET /api/v2/workspaceagents/me/external-auth`
* [Removed: Get workspace agent git auth](/broken/pages/113056d740c61ff1c6d3468ecc1db694bf745703): `GET /api/v2/workspaceagents/me/gitauth`
* [Get workspace agent Git SSH key](/broken/pages/71b90022282df1d1de459bb13cf98798291b997e): `GET /api/v2/workspaceagents/me/gitsshkey`
* [Post workspace agent log source](/broken/pages/beb2a238dd48a708380ac48e4ee0c4ca6f5f16a9): `POST /api/v2/workspaceagents/me/log-source`
* [Patch workspace agent logs](/broken/pages/c65fda394a95af4799f9cdb9ea99039ead41d445): `PATCH /api/v2/workspaceagents/me/logs`
* [Get workspace agent reinitialization](/broken/pages/21863dd35a6645bf01e5f31fd8c77b6b3e6d3e7b): `GET /api/v2/workspaceagents/me/reinit`
* [Get workspace agent by ID](/broken/pages/1fae303f9bf5bcf87e20af023ed9e165e187ad65): `GET /api/v2/workspaceagents/{workspaceagent}`
* [Get connection info for workspace agent](/broken/pages/b22d54666f6eb29852d1a13050c902fd01dc5d93): `GET /api/v2/workspaceagents/{workspaceagent}/connection`
* [Get running containers for workspace agent](/broken/pages/11bfea24c5e01ce63893d932be310f407df2b0dd): `GET /api/v2/workspaceagents/{workspaceagent}/containers`
* [Delete devcontainer for workspace agent](/broken/pages/ffeda2dd099e04b508ad217f9f7c4caddf750b30): `DELETE /api/v2/workspaceagents/{workspaceagent}/containers/devcontainers/{devcontainer}`
* [Recreate devcontainer for workspace agent](/broken/pages/b267b9bc8c1e361a3b78d2f95ef589e9d1997014): `POST /api/v2/workspaceagents/{workspaceagent}/containers/devcontainers/{devcontainer}/recreate`
* [Watch workspace agent for container updates.](/broken/pages/91ca3681e991bfd9e1728b3dd4bf96cb70632916): `GET /api/v2/workspaceagents/{workspaceagent}/containers/watch`
* [Coordinate workspace agent](/broken/pages/40d6f578c12a49a4fb748eeff49875671d3cb84e): `GET /api/v2/workspaceagents/{workspaceagent}/coordinate`
* [Get listening ports for workspace agent](/broken/pages/3d56b5b2e502c5c87901fdb0fe5b0a0d1c885748): `GET /api/v2/workspaceagents/{workspaceagent}/listening-ports`
* [Get logs by workspace agent](/broken/pages/9c32c3750608001c42d4b17e1f198640a59e7a91): `GET /api/v2/workspaceagents/{workspaceagent}/logs`
* [Open PTY to workspace agent](/broken/pages/a4247683c5992a1343c62a6282efdb4164976eec): `GET /api/v2/workspaceagents/{workspaceagent}/pty`
* [Removed: Get logs by workspace agent](/broken/pages/4f1bb4478edd3966a6de80ee4715e96179ee889c): `GET /api/v2/workspaceagents/{workspaceagent}/startup-logs`
* [Patch workspace agent app status](/broken/pages/7acc79d9118b45aebb76a03de07c49bb30ea014c): `PATCH /api/v2/workspaceagents/me/app-status`
