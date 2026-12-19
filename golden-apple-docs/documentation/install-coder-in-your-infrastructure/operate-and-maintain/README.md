# Operate and maintain

Day-two operations cover the work that keeps a deployment healthy after it's installed: upgrades, provisioning capacity, and eventual removal.

## What this phase covers

* [External provisioners](external-provisioners.md) to isolate workspace builds from the control plane and to add build capacity.
* [Upgrading](upgrade.md), including [upgrade best practices](/broken/pages/b7ef484df3e751e5a1ea937ffbe6985631c914c9) and the Extended Support Release upgrade paths.
* [Disaster recovery](/broken/pages/8ccd22e67cf6c0c0b158cdff94cd8f366fa1baae), for database backups, restore tests, and outage planning.
* [Uninstall](uninstall.md), for decommissioning a deployment and removing the resources it created.

## What lives elsewhere

Ongoing administration isn't part of this section. Authentication, user and group management, templates, networking, monitoring, and security are covered in [Administration](../../administration/). Revisit [Plan your deployment](../plan-your-deployment/) when your user count outgrows the size you originally chose, and [Validate your deployment](../validate-your-deployment.md) after any change large enough to alter the load profile.
