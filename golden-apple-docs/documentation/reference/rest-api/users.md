# Users

* [Get users](/broken/pages/9a5906d520d4a518954763e1c0faf6b353b85b93): `GET /api/v2/users`
* [Create new user](/broken/pages/180ad6a87d1c94cd5cf0e6d78dd6a5421489292f): `POST /api/v2/users`
* [Get authentication methods](/broken/pages/d12d867e9c2e64dff5724fa542f68b964c3e52fd): `GET /api/v2/users/authmethods`
* [Check initial user created](/broken/pages/b139c84e1dc30e793acf01cef51bfd7dc92813bb): `GET /api/v2/users/first`
* [Create initial user](/broken/pages/5d8bfb43d2f6dd9c69483dc575a40f60d5444776): `POST /api/v2/users/first`
* [Log out user](/broken/pages/7f7a6fa2fad5d4ef7835f05e8a3cf3c9f24aada5): `POST /api/v2/users/logout`
* [OAuth 2.0 GitHub Callback](/broken/pages/355d25b1c07b8e33cc6b100c688fb53f318accaf): `GET /api/v2/users/oauth2/github/callback`
* [Get Github device auth.](/broken/pages/0d16db92f8e85b3a883fe939b52043f8dd1454a7): `GET /api/v2/users/oauth2/github/device`
* [Get OIDC claims for the authenticated user](/broken/pages/2f6cdf6b51c3043357366a92411eb4ca93143d0a): `GET /api/v2/users/oidc-claims`
* [OpenID Connect Callback](/broken/pages/0526b508f9e98df1291356ce8fb3995626d3bb82): `GET /api/v2/users/oidc/callback`
* [Get user by name](/broken/pages/bc60ed6ba3417078ef93210c5817345538a8e372): `GET /api/v2/users/{user}`
* [Delete user](/broken/pages/b4553a6fd7fa789887342fcc8c9d0fea22996169): `DELETE /api/v2/users/{user}`
* [Get user appearance settings](/broken/pages/ebfc824a2eccb103e82f52f643d83a132965e8ff): `GET /api/v2/users/{user}/appearance`
* [Update user appearance settings](/broken/pages/dddef73960f562816d34bf74ffa3f636d4eee736): `PUT /api/v2/users/{user}/appearance`
* [Get user Git SSH key](/broken/pages/814eef04b505317d83f30f006b8b5b0b0193bf9a): `GET /api/v2/users/{user}/gitsshkey`
* [Regenerate user SSH key](/broken/pages/00165df55fd2c1a0e4c2940d7bdcc04101029e54): `PUT /api/v2/users/{user}/gitsshkey`
* [Create new session key](/broken/pages/b1d1ec3c54397abc33ea672c1becd15dc65b4eb1): `POST /api/v2/users/{user}/keys`
* [Get user tokens](/broken/pages/299f21124340cafe52f4e663636954fa9ff53315): `GET /api/v2/users/{user}/keys/tokens`
* [Create token API key](/broken/pages/37817305282466230211aba2917b51a6c0d8907f): `POST /api/v2/users/{user}/keys/tokens`
* [Get API key by token name](/broken/pages/2f3d3e31644797229016111352205ca8bda1fbe1): `GET /api/v2/users/{user}/keys/tokens/{keyname}`
* [Get API key by ID](/broken/pages/bb2e361a26c8d7afd5e7ec2989fdf2962cd87417): `GET /api/v2/users/{user}/keys/{keyid}`
* [Delete API key](/broken/pages/6a657053241eb85ab864d21d5d3bec05e57a5757): `DELETE /api/v2/users/{user}/keys/{keyid}`
* [Expire API key](/broken/pages/8e0cfa18c9082cb74e9857c11fd8302873106297): `PUT /api/v2/users/{user}/keys/{keyid}/expire`
* [Get user login type](/broken/pages/f0bb8250027d4c72fd82f8922c4f9c2d17bac538): `GET /api/v2/users/{user}/login-type`
* [Get organizations by user](/broken/pages/9a0a8021220f1df50376c4ab8c3818bbe1d41f4c): `GET /api/v2/users/{user}/organizations`
* [Get organization by user and organization name](/broken/pages/a5cb9b2576c9b76b94bfd9de831f85306d87e6c0): `GET /api/v2/users/{user}/organizations/{organizationname}`
* [Update user password](/broken/pages/f928f21e8069aa0e9105094b278c81e886994e77): `PUT /api/v2/users/{user}/password`
* [Get user preference settings](/broken/pages/f8b392eabf2be6a71eab0cdca2e83b90a75ab39a): `GET /api/v2/users/{user}/preferences`
* [Update user preference settings](/broken/pages/bfe3cf55867571d45bb166a7368fdae5e509ffd0): `PUT /api/v2/users/{user}/preferences`
* [Update user profile](/broken/pages/3fb63f34e869d3f87f70fbfdaf6ac330e68f4a68): `PUT /api/v2/users/{user}/profile`
* [Get user roles](/broken/pages/d07926161b94d275b9cbf459005bda5da9d567ba): `GET /api/v2/users/{user}/roles`
* [Assign role to user](/broken/pages/46c2a30a8788237c7a8f04ef558f5ec367ebb2d1): `PUT /api/v2/users/{user}/roles`
* [Activate user account](/broken/pages/2b5897dc80df116cc80d42170028976419accde4): `PUT /api/v2/users/{user}/status/activate`
* [Suspend user account](/broken/pages/5d3fa7360b2d597dcaae66df054ff3bb1b7029b9): `PUT /api/v2/users/{user}/status/suspend`
