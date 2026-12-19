# Releases

<details>

<summary>On this page</summary>



</details>

Coder releases are cut directly from the `main` branch of the <a href="https://github.com/coder/coder" target="_blank">coder/coder repo</a>. For a full list of releases, you can visit <a href="https://github.com/coder/coder/releases" target="_blank">coder/coder's Releases</a>. Alternatively, if you just want the latest CLI, you can visit the <a href="https://coder.com/downloads" target="_blank">Coder Downloads page</a>.

This page explains details about our release versioning scheme, schedules, terminology, and support periods.

We recommend enterprise customers test the compatibility of new releases with their infrastructure on a staging environment before upgrading a production deployment.

## Release versioning <a href="#release-versioning" id="release-versioning"></a>

Coder releases follow a semantic versioning scheme. Each release takes the format `vX.Y.Z`:

* `X` is the major version. The current major version of Coder is `2`.
* `Y` is the minor version. The docs will also refer to the minor version as the combined `vX.Y`.
* `Z` is the specific release, also referred to as the hotfix or patch release for a given minor version.

The Coder Team handles releasing minor versions differently from releasing patches. This section includes details on each.

### Minor versions <a href="#minor-versions" id="minor-versions"></a>

Generally, the Coder Team publishes new minor versions on the first Tuesday of every month. The release of a new minor version is always patch release `0` (for example, `vX.Y.0`). The date of a `.0` release for a given minor version is the same as a minor version's _release date_.

#### January releases <a href="#january-releases" id="january-releases"></a>

Minor versions on the first Tuesday of January are **not** guaranteed to occur, due to limited availability of the Coder Team during the December holiday season. However, an ad-hoc release might still occur. Do not rely on the availability of a January minor release. If needed, reach out to Coder Support or your account team directly to determine if one will be occurring closer to the release date.

### Patch releases <a href="#patch-releases" id="patch-releases"></a>

The Coder Team ships bug fixes and security patches between minor releases as patch releases, such as `v2.38.5`. Patch releases don't follow a fixed schedule. That being said, each minor version, on average, has a new patch release about once a week.

A patch release becomes unsupported when a newer patch release on the same minor version is published. This means that you should apply the latest patch release to your Coder deployment to get the latest bug fixes and security patches. The Coder Support Team may ask you during troubleshooting to apply the latest patch release as a troubleshooting step.

To request a patch release for an issue that affects your deployment, [contact Coder support](../support/) with your Coder version, the impact, and any deadline. To test a fix before it's released, use the `preview` image described in [Release schedule](releases.md#release-schedule).

Fixes are backported to the release branches that are eligible for them:

| Release channel          | Backported fixes                        |
| ------------------------ | --------------------------------------- |
| Mainline                 | Bug fixes and security patches          |
| Stable                   | Bug fixes and security patches          |
| Security Support         | Security patches and CVE fixes          |
| Extended Support Release | Critical bug fixes and security patches |

The Coder Team decides which releases receive a bug fix based on its severity and how likely users on each release are to encounter the bug. A fix might ship only in mainline and stable, in which case the supported path for older releases is to upgrade to a supported release.

Fixes that require a database schema change aren't backported. They ship in the next minor release.

## Release channels <a href="#release-channels" id="release-channels"></a>

Coder ships in four primary release channels:

* **Mainline**
* **Stable**
* **Security Support**
* **Extended Support Release**

Coder also occasionally ships release candidates (RCs), which are ad-hoc builds meant to validate in-development features. RCs are separate from the four primary channels and are described [below](releases.md#release-candidates).

The Coder Team launches each new minor version as mainline at release time and promotes it to stable after one month. The security support version receives patches only for security issues or Common Vulnerabilities and Exposures (CVEs).

### Mainline releases <a href="#mainline-releases" id="mainline-releases"></a>

The bleeding edge version of Coder. This is also whichever version has the latest `.0` release. Mainline releases:

* Are intended for customers with a staging environment.
* Gives earliest access to new features.
* Might include minor bugs.
* Will include all bug fixes and security patches.

### Stable releases <a href="#stable-releases" id="stable-releases"></a>

The minor version before the mainline version. If the mainline version is `Y`, then the stable version is `Y - 1`. Stable releases:

* Are the safest upgrade/installation path.
* Might not include the latest features.
* Will include all bug fixes and security patches.

### Security Support <a href="#security-support" id="security-support"></a>

The minor version before the stable version. If the mainline version is `Y`, then the security support version is `Y - 2`. Security releases:

* Might not include the latest features.
* Do not receive bug fixes except for in-product security vulnerabilities and CVEs.
* Are not recommended for new deployments.
* Will reach support end of life (EOL) after one month, unless it is an [Extended Support Release](releases.md#extended-support-release).

For more information on feature rollout, visit the [feature stages documentation](feature-stages.md).

### Extended Support Release <a href="#extended-support-release" id="extended-support-release"></a>

Two releases each year are designated as Extended Support Releases (ESRs). Each ESR is supported for 12 months from the date of its `.0` release. ESRs:

* Are designed for organizations that prioritize long-term stability.
* Receive only critical bug fixes and security patches.
* Are ideal for regulated environments or large deployments with strict upgrade cycles.

ESR versions will be updated with critical bug fixes and security patches that are available to paying customers. This extended support model provides predictable, long-term maintenance for organizations that require enhanced stability. Because ESR forgoes new features in favor of maintenance and stability, it is best suited for teams with strict upgrade constraints. The latest ESR version is <a href="https://github.com/coder/coder/releases/tag/v2.40.0" target="_blank">Coder 2.40</a>.

For more information, visit the <a href="https://coder.com/blog/esr" target="_blank">Coder ESR announcement</a> or the [2.34 to 2.40 ESR Upgrade Guide](/broken/pages/909909d7d8f11222ab0ede220e7c4152c7746d07).

### Release Candidates <a href="#release-candidates" id="release-candidates"></a>

Release Candidates (RCs) are ad-hoc builds that Coder releases to validate in-development features with select customers. Features introduced in a release candidate (RC) are not guaranteed to be included in a mainline or stable release. RCs:

* Are not guaranteed to be stable or free of bugs.
* Are not intended for production use.

With RCs, the Coder Team can create builds for customers and other users to try out new, under-development functionality without cutting a new minor version. Unlike mainline and stable releases, RCs do not follow a fixed schedule and carry no guarantees around stability or long-term support. They exist purely as a feedback mechanism: the Coder Team can ship targeted builds, gather real-world input, and iterate before committing changes to the standard release channels.

## Install stable <a href="#install-stable" id="install-stable"></a>

Download the latest stable or mainline release from the <a href="https://coder.com/downloads" target="_blank">Coder downloads page</a>. To install a specific version, use the <a href="https://github.com/coder/coder/releases" target="_blank">coder/coder releases page on GitHub</a>.

You can also use the `install.sh` script with the `--stable` flag to install the latest stable release:

```
curl -fsSL https://coder.com/install.sh | sh -s -- --stable
```

You can find best practices for installing Coder in the [Install](../install-coder-in-your-infrastructure/) section.

## Release schedule <a href="#release-schedule" id="release-schedule"></a>

| Release name                                                                           | Release Date       | Status                   | Latest Release                                                                              |
| -------------------------------------------------------------------------------------- | ------------------ | ------------------------ | ------------------------------------------------------------------------------------------- |
| <a href="https://github.com/coder/coder/releases/tag/v2.34.0" target="_blank">2.34</a> | June 02, 2026      | Extended Support Release | <a href="https://github.com/coder/coder/releases/tag/v2.34.24" target="_blank">v2.34.24</a> |
| <a href="https://github.com/coder/coder/releases/tag/v2.35.1" target="_blank">2.35</a> | July 07, 2026      | Not Supported            | <a href="https://github.com/coder/coder/releases/tag/v2.35.12" target="_blank">v2.35.12</a> |
| <a href="https://github.com/coder/coder/releases/tag/v2.36.0" target="_blank">2.36</a> | August 04, 2026    | Not Supported            | <a href="https://github.com/coder/coder/releases/tag/v2.36.12" target="_blank">v2.36.12</a> |
| <a href="https://github.com/coder/coder/releases/tag/v2.37.0" target="_blank">2.37</a> | September 01, 2026 | Not Supported            | <a href="https://github.com/coder/coder/releases/tag/v2.37.15" target="_blank">v2.37.15</a> |
| <a href="https://github.com/coder/coder/releases/tag/v2.38.0" target="_blank">2.38</a> | October 06, 2026   | Security Support         | <a href="https://github.com/coder/coder/releases/tag/v2.38.13" target="_blank">v2.38.13</a> |
| <a href="https://github.com/coder/coder/releases/tag/v2.39.0" target="_blank">2.39</a> | November 03, 2026  | Stable                   | <a href="https://github.com/coder/coder/releases/tag/v2.39.7" target="_blank">v2.39.7</a>   |
| <a href="https://github.com/coder/coder/releases/tag/v2.40.0" target="_blank">2.40</a> | December 01, 2026  | Mainline (ESR)           | <a href="https://github.com/coder/coder/releases/tag/v2.40.2" target="_blank">v2.40.2</a>   |
| 2.41                                                                                   |                    | Not Released             | N/A                                                                                         |

Release data from GitHub as of December 18, 2026.

{% hint style="success" %}
We publish a <a href="https://github.com/coder/coder/pkgs/container/coder-preview" target="_blank">`preview`</a> image `ghcr.io/coder/coder-preview` on each commit to the `main` branch. You can use this to test under-development features and bug fixes that have not yet been released to [`mainline`](releases.md#mainline-releases) or [`stable`](releases.md#stable-releases).

The `preview` image is not intended for production use.
{% endhint %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/reference/releases.md" target="_blank">Edit on GitHub</a>
