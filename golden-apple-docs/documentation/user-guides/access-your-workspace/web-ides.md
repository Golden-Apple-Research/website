# Web IDEs

By default, Coder workspaces allow connections via:

* Web terminal
* [SSH](./#ssh)

It's common to also connect via web IDEs for uses cases like zero trust networks, data science, contractors, and infrequent code contributors.

![Row of IDEs](<../../.gitbook/assets/ide row.png>)

In Coder, web IDEs are defined as [coder\_app](https://registry.terraform.io/providers/coder/coder/latest/docs/resources/app) resources in the template. With our generic model, any web application can be used as a Coder application. For example:

To learn more about configuring IDEs in templates, see our docs on [template administration](../../templates/).

![External URLs](<../../.gitbook/assets/external apps.png>)

## code-server

[`code-server`](https://github.com/coder/code-server) is our supported method of running VS Code in the web browser. You can read more in our [documentation for code-server](/broken/pages/49f18c59426fae99561197b558b858a961182189).

![code-server in a workspace](<../../.gitbook/assets/code server ide.png>)

## VS Code Web

We also support Microsoft's official product for using VS Code in the browser. A template administrator can add it by following the [Extending Templates](../../templates/extend-templates/web-ides-in-templates.md#vs-code-web) guide.

![VS Code Web in Coder](https://coder.com/docs/images/vscode-web.gif)

## Jupyter Notebook

Jupyter Notebook is a web-based interactive computing platform. A template administrator can add it by following the [Extending Templates](../../templates/extend-templates/web-ides-in-templates.md#jupyter-notebook) guide.

![Jupyter Notebook in Coder](<../../.gitbook/assets/jupyter notebook.png>)

## JupyterLab

In addition to Jupyter Notebook, you can use Jupyter lab in your workspace. A template administrator can add it by following the [Extending Templates](../../templates/extend-templates/web-ides-in-templates.md#jupyterlab) guide.

![JupyterLab in Coder](../../.gitbook/assets/jupyter.png)

## RStudio

RStudio is a popular IDE for R programming language. A template administrator can add it to your workspace by following the [Extending Templates](../../templates/extend-templates/web-ides-in-templates.md#rstudio) guide.

![RStudio in Coder](https://coder.com/docs/images/rstudio-port-forward.png)

## Airflow

Apache Airflow is an open-source workflow management platform for data engineering pipelines. A template administrator can add it by following the [Extending Templates](../../templates/extend-templates/web-ides-in-templates.md#airflow) guide.

![Airflow in Coder](https://coder.com/docs/images/airflow-port-forward.png)

## SSH Fallback

If you prefer to run web IDEs in localhost, you can port forward using [SSH](./#ssh) or the Coder CLI `port-forward` sub-command. Some web IDEs might not support URL base path adjustment so port forwarding is the only approach.
