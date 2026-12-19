# Troubleshoot templates

<details>

<summary>On this page</summary>



</details>

Occasionally, you might run into scenarios where a workspace is created, but the agent is either not connected or the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script-1" target="_blank">startup script</a> has failed or timed out.

## Agent connection issues <a href="#agent-connection-issues" id="agent-connection-issues"></a>

If the agent is not connected, it means the agent or <a href="https://github.com/coder/coder/blob/release/2.40/provisionersdk/scripts" target="_blank">init script</a> has failed on the resource.

```
$ coder ssh myworkspace
⢄⡱ Waiting for connection from [agent]...
```

While troubleshooting steps vary by resource, here are some general best practices:

* Make sure the resource has `curl` installed (alternatively, `wget` or `busybox`)
* Make sure the resource can `curl` your Coder [access URL](../administration/configure-control-plane-access/#access-url)
* Manually connect to the resource and check the agent logs (for example, `kubectl exec`, `docker exec` or AWS console)
  * The Coder agent logs are typically stored in `/tmp/coder-agent.log`
  * The Coder agent startup script logs are typically stored in `/tmp/coder-startup-script.log`
  * The Coder agent shutdown script logs are typically stored in `/tmp/coder-shutdown-script.log`
* This can also happen if the websockets are not being forwarded correctly when running Coder behind a reverse proxy. [Read our reverse-proxy docs](../administration/configure-control-plane-access/#tls--reverse-proxy)

## Startup script issues <a href="#startup-script-issues" id="startup-script-issues"></a>

Depending on the contents of the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script-1" target="_blank">startup script</a>, and whether or not the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script_behavior-1" target="_blank">startup script behavior</a> is set to blocking or non-blocking, you might notice issues related to the startup script. In this section we will cover common scenarios and how to resolve them.

### Unable to access workspace, startup script is still running <a href="#unable-to-access-workspace-startup-script-is-still-running" id="unable-to-access-workspace-startup-script-is-still-running"></a>

If you're trying to access your workspace and are unable to because the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script-1" target="_blank">startup script</a> is still running, it means the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script_behavior-1" target="_blank">startup script behavior</a> option is set to blocking or you have enabled the `--wait=yes` option (for example, `coder ssh` or `coder config-ssh`). In such an event, you can always access the workspace by using the web terminal, or via SSH using the `--wait=no` option. If the startup script is running longer than it should, or never completing, you can try to [debug the startup script](troubleshoot-templates.md#debug-the-startup-script) to resolve the issue. Alternatively, you can try to force the startup script to exit by terminating processes started by it or terminating the startup script itself (on Linux, `ps` and `kill` are useful tools).

For tips on how to write a startup script that doesn't run forever, see the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script-1" target="_blank">`startup_script`</a> section. For more ways to override the startup script behavior, see the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script_behavior-1" target="_blank">`startup_script_behavior`</a> section.

Template authors can also set the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script_behavior-1" target="_blank">startup script behavior</a> option to non-blocking, which will allow users to access the workspace while the startup script is still running. Note that the workspace must be updated after changing this option.

### Your workspace may be incomplete <a href="#your-workspace-may-be-incomplete" id="your-workspace-may-be-incomplete"></a>

If you see a warning that your workspace may be incomplete, it means you should be aware that programs, files, or settings might be missing from your workspace. This can happen if the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script-1" target="_blank">startup script</a> is still running or has exited with a non-zero status (see [startup script error](troubleshoot-templates.md#startup-script-exited-with-an-error)). No action is necessary, but you might want to [start a new shell session](troubleshoot-templates.md#session-was-started-before-the-startup-script-finished) after it has completed or check the [startup script logs](troubleshoot-templates.md#debug-the-startup-script) to see if there are any issues.

### Session was started before the startup script finished <a href="#session-was-started-before-the-startup-script-finished" id="session-was-started-before-the-startup-script-finished"></a>

The web terminal might show this message if it was started before the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script-1" target="_blank">startup script</a> finished, but the startup script has since finished. This message can safely be dismissed, however, be aware that your preferred shell or dotfiles might not yet be activated for this shell session. You can either start a new session or source your dotfiles manually. Note that starting a new session means that commands running in the terminal will be terminated and you might lose unsaved work.

Examples for activating your preferred shell or sourcing your dotfiles:

* `exec zsh -l`
* `source ~/.bashrc`

### Startup script exited with an error <a href="#startup-script-exited-with-an-error" id="startup-script-exited-with-an-error"></a>

When the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script-1" target="_blank">startup script</a> exits with an error, it means the last command run by the script failed. When `set -e` is used, this means that any failing command will immediately exit the script and the remaining commands will not be executed. This also means that [your workspace may be incomplete](troubleshoot-templates.md#your-workspace-may-be-incomplete). If you see this error, you can check the [startup script logs](troubleshoot-templates.md#debug-the-startup-script) to figure out what the issue is.

Common causes for startup script errors:

* A missing command or file
* A command that fails due to missing permissions
* Network issues (for example, unable to reach a server)

### Debug the startup script <a href="#debug-the-startup-script" id="debug-the-startup-script"></a>

The simplest way to debug the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script-1" target="_blank">startup script</a> is to open the workspace in the Coder dashboard and select "Show startup log" (if not already visible). This will show all the output from the script. Another option is to view the log file inside the workspace (usually `/tmp/coder-startup-script.log`). If the logs don't indicate what's going on or going wrong, you can increase verbosity by adding `set -x` to the top of the startup script (note that this will show all commands run and might output sensitive information). Alternatively, you can add `echo` statements to show what's going on.

Here's a short example of an informative startup script:

```
echo "Running startup script..."
echo "Run: long-running-command"
/path/to/long-running-command
status=$?
echo "Done: long-running-command, exit status: ${status}"
if [ $status -ne 0 ]; then
  echo "Startup script failed, exiting..."
  exit $status
fi
```

{% hint style="info" %}
We don't use `set -x` here because we're manually echoing the commands. This protects against sensitive information being shown in the log.
{% endhint %}

This script tells us what command is being run and what the exit status is. If the exit status is non-zero, it means the command failed and we exit the script. Since we are manually checking the exit status here, we don't need `set -e` at the top of the script to exit on error.

{% hint style="info" %}
If you aren't seeing any logs, check that the `dir` directive points to a valid directory in the file system.
{% endhint %}

## Slow workspace startup times <a href="#slow-workspace-startup-times" id="slow-workspace-startup-times"></a>

If your workspaces are taking longer to start than expected, or longer than desired, you can diagnose which steps have the highest impact in the workspace build timings UI (available in v2.17 and beyond). Admins can can programmatically pull startup times for individual workspace builds using our [build timings API endpoint](/broken/pages/5e9a9fdfd2861ff676d07940a8c35cc9466128be#get-workspace-build-timings-by-id).

See our [guide on optimizing workspace build times](../user-guides/speed-up-your-coder-templates-and-workspaces.md) to optimize your templates based on this data.

<img src="../.gitbook/assets/workspace build timings ui.png" alt="Workspace build timings UI" height="1108" width="1330">

## Cannot connect to the Docker daemon <a href="#cannot-connect-to-the-docker-daemon" id="cannot-connect-to-the-docker-daemon"></a>

If a Docker-based template fails to provision with an error like `Cannot connect to the Docker daemon at unix:///var/run/docker.sock`, the Coder host cannot reach the Docker socket. Confirm that Docker is installed and running on the host. If you run Docker through rootless Docker, <a href="https://colima.run/" target="_blank">Colima</a>, Podman, or a similar tool, the daemon might expose its socket at a non-default path, so set `DOCKER_HOST` to point at it. Refer to [Cannot connect to the Docker daemon](../install-coder-in-your-infrastructure/install-the-control-plane/install-coder-via-docker.md#cannot-connect-to-the-docker-daemon) for the full steps.

## Docker Workspaces on Raspberry Pi OS <a href="#docker-workspaces-on-raspberry-pi-os" id="docker-workspaces-on-raspberry-pi-os"></a>

### Unable to query ContainerMemory <a href="#unable-to-query-containermemory" id="unable-to-query-containermemory"></a>

When you query `ContainerMemory` and encounter the error:

```
open /sys/fs/cgroup/memory.max: no such file or directory
```

This error mostly affects Raspberry Pi OS, but might also affect older Debian-based systems as well.

### Add cgroup\_memory and cgroup\_enable to cmdline.txt:

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/troubleshooting.md" target="_blank">Edit on GitHub</a>
