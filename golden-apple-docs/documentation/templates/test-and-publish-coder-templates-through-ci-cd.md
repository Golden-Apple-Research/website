# Test and publish Coder templates through CI/CD

<details open>

<summary>On this page</summary>



</details>

<a href="https://github.com/matifali" target="_blank">Muhammad Atif Ali </a>November 15, 2024

***

## Overview <a href="#overview" id="overview"></a>

This guide demonstrates how to test and publish Coder templates in a Continuous Integration (CI) pipeline using the <a href="https://github.com/coder/setup-coder" target="_blank">coder/setup-action</a>. This workflow makes sure your templates are validated, tested, and promoted seamlessly.

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

* Install and configure Coder CLI in your environment.
* Install Terraform CLI in your CI environment.
* Create a [headless user](../administration/users/headless-authentication.md) with the [user roles and permissions](../administration/users/groups-and-roles.md#roles) to manage templates and run workspaces.

## Create the headless user <a href="#create-the-headless-user" id="create-the-headless-user"></a>

{% hint style="warning" %}
Creating users with `--login-type none` is deprecated. For <a href="https://coder.com/pricing" target="_blank">Premium</a> deployments, use [service accounts](../administration/users/headless-authentication.md) instead. For open source software (OSS) deployments, use a regular account with password, GitHub, or OpenID Connect (OIDC) authentication.
{% endhint %}

For Premium deployments, create a service account:

```
coder users create \
  --username machine-user \
  --service-account

coder tokens create --user machine-user --lifetime 8760h
# Copy the token and store it in a secret in your CI environment with the name `CODER_SESSION_TOKEN`
```

For OSS deployments, create a regular user:

```
coder users create \
  --username machine-user \
  --email machine-user@example.com \
  --login-type password

coder tokens create --user machine-user --lifetime 8760h
# Copy the token and store it in a secret in your CI environment with the name `CODER_SESSION_TOKEN`
```

## Example GitHub Action Workflow <a href="#example-github-action-workflow" id="example-github-action-workflow"></a>

This example workflow tests and publishes a template using GitHub Actions.

The workflow:

1. Validates the Terraform template.
2. Pushes the template to Coder without activating it.
3. Tests the template by creating a workspace.
4. Promotes the template version to active upon successful workspace creation.

### Workflow File <a href="#workflow-file" id="workflow-file"></a>

Save the following workflow file as `.github/workflows/publish-template.yaml` in your repository:

```
name: Test and Publish Coder Template

on:
  push:
    branches:
      - main
  workflow_dispatch:

jobs:
  test-and-publish:
    runs-on: ubuntu-latest
    env:
      TEMPLATE_NAME: "my-template"
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Terraform
        uses: hashicorp/setup-terraform@v2
        with:
          terraform_version: latest

      - name: Set up Coder CLI
        uses: coder/setup-action@v1
        with:
          access_url: "https://coder.example.com"
          coder_session_token: ${{ secrets.CODER_SESSION_TOKEN }}

      - name: Validate Terraform template
        run: terraform init -backend=false && terraform validate

      - name: Get short commit SHA to use as template version name
        id: name
        run: echo "version_name=$(git rev-parse --short HEAD)" >> "$GITHUB_OUTPUT"

      - name: Get latest commit title to use as template version description
        id: message
        run:
          echo "pr_title=$(git log --format=%s -n 1 ${{ github.sha }})" >>
          $GITHUB_OUTPUT

      - name: Push template to Coder
        run: |
          coder templates push $TEMPLATE_NAME --activate=false --name ${{ steps.name.outputs.version_name }} --message "${{ steps.message.outputs.pr_title }}" --yes

      - name: Create a test workspace and run some example commands
        run: |
          coder create -t $TEMPLATE_NAME --template-version ${{ steps.name.outputs.version_name }} test-${{ steps.name.outputs.version_name }} --yes
          # run some example commands
          coder ssh test-${{ steps.name.outputs.version_name }} -- make build

      - name: Delete the test workspace
        if: always()
        run: coder delete test-${{ steps.name.outputs.version_name }} --yes

      - name: Promote template version
        if: success()
        run: |
          coder template version promote --template=$TEMPLATE_NAME --template-version=${{ steps.name.outputs.version_name }}
```

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/testing-templates.md" target="_blank">Edit on GitHub</a>
