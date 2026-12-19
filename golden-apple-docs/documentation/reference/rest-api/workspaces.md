# Workspaces

* [Get users available for workspace creation](/broken/pages/0958cf955de093aa53a55af8752e79f3ef9755c0): `GET /api/v2/organizations/{organization}/members/{user}/workspaces/available-users`
* [Get workspace metadata by user and workspace name](/broken/pages/8463d3a05eaf015b261dac204cc2cf2847fca4b3): `GET /api/v2/users/{user}/workspace/{workspacename}`
* [Create user workspace](/broken/pages/dba61ef2683c654bdc8a08d5036697d00f69029e): `POST /api/v2/users/{user}/workspaces`
* [List workspaces](/broken/pages/28fdefc2199400189c60963f879fc16d932588de): `GET /api/v2/workspaces`
* [Get workspace metadata by ID](/broken/pages/d898b7cae4a1334e33b2e05b5c5c3bbcc2c1b5bc): `GET /api/v2/workspaces/{workspace}`
* [Update workspace metadata by ID](/broken/pages/0fff7973e0cdf074b01957ca67af4a9ea6cffa15): `PATCH /api/v2/workspaces/{workspace}`
* [Get workspace ACLs](/broken/pages/365e4f2de59f2bcb89e16d36e2c230a4e2bdadc2): `GET /api/v2/workspaces/{workspace}/acl`
* [Completely clears the workspace's user and group ACLs.](/broken/pages/d9292ef7f1cc9c1d761388744768d05c91f261f3): `DELETE /api/v2/workspaces/{workspace}/acl`
* [Update workspace ACL](/broken/pages/b7ca8ca8c6275280dfb7750a2010d82766fc4c89): `PATCH /api/v2/workspaces/{workspace}/acl`
* [Workspace Agent Connection Watch](/broken/pages/9244ed3c56a1ee77095203aadbe5614afccc0f96): `GET /api/v2/workspaces/{workspace}/agent-connection-watch`
* [Update workspace autostart schedule by ID](/broken/pages/08baca123e41d059cea65f9d7e7cc9b4801e019d): `PUT /api/v2/workspaces/{workspace}/autostart`
* [Update workspace automatic updates by ID](/broken/pages/e6ec642193964ddeb29d434529da028d6caa773f): `PUT /api/v2/workspaces/{workspace}/autoupdates`
* [Update workspace dormancy status by id.](/broken/pages/84d6cecdce8e58780f02599c1b033881e8c053c4): `PUT /api/v2/workspaces/{workspace}/dormant`
* [Extend workspace deadline by ID](/broken/pages/6ca105ccda0bdfd434a52be08551874e08d181b6): `PUT /api/v2/workspaces/{workspace}/extend`
* [Favorite workspace by ID.](/broken/pages/6d329a098b6362ed50a9a2032cc8dc19e12a09e4): `PUT /api/v2/workspaces/{workspace}/favorite`
* [Unfavorite workspace by ID.](/broken/pages/41187ae783d6532cd91fcf21ef4e74255ecce16c): `DELETE /api/v2/workspaces/{workspace}/favorite`
* [Resolve workspace autostart by id.](/broken/pages/9586de7925f8fe6e684e4dd0b77bd6c1e2f914f0): `GET /api/v2/workspaces/{workspace}/resolve-autostart`
* [Get workspace timings by ID](/broken/pages/8b327dfcdb33962b7eddac2496b729701b0067b9): `GET /api/v2/workspaces/{workspace}/timings`
* [Update workspace TTL by ID](/broken/pages/5831d617ee0c5da6c4267d87ad97fbd8754dc391): `PUT /api/v2/workspaces/{workspace}/ttl`
* [Post Workspace Usage by ID](/broken/pages/04d14ffb3e4e355f1f83db2cb8e1eab6451946ce): `POST /api/v2/workspaces/{workspace}/usage`
* [Watch workspace by ID via WebSockets](/broken/pages/044b18f2bd7d3ca5946b136e46d5326540177cad): `GET /api/v2/workspaces/{workspace}/watch-ws`
* [Create user workspace by organization](/broken/pages/0e678c1b98e9e79f0efa8199611ba6974125988a): `POST /api/v2/organizations/{organization}/members/{user}/workspaces`
* [Watch workspace by ID](/broken/pages/c03cd8140127e4ae9c26cb17e3ff6ba7fd01dcfe): `GET /api/v2/workspaces/{workspace}/watch`
