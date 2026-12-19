---
description: >-
  Troubleshoot 502 errors on Runpod Pods by checking GPU attachment, application
  status, port configuration, logs, and template requirements.
---

# 502 errors

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## 502 errors

> Troubleshoot 502 errors on Runpod Pods by checking GPU attachment, application status, port configuration, logs, and template requirements.

502 errors can occur when users attempt to access a program running on a specific port of a deployed Pod and the program isn't running or has encountered an error. This document provides guidance to help you troubleshoot this error.

#### Check your Pod's GPU

The first step to troubleshooting a 502 error is to check whether your Pod has a GPU attached.

1. **Access your Pod's settings**: Click on your Pod's settings in the user interface to access detailed information about your Pod.
2. **Verify GPU attachment**: Here, you should be able to see if your Pod has a GPU attached. If it does not, you will need to attach a GPU.

If a GPU is attached, you will see it under the Pods screen (e.g. 1 x A6000). If a GPU is not attached, this number will be 0. Runpod does allow you to spin up a Pod with 0 GPUs so that you can connect to it via a Terminal or CloudSync to access data. However, the options to connect to Runpod via the web interface will be nonfunctional, even if they are lit up.

![](<.gitbook/assets/1950025a fb4c0dd image a00848a71ff50d8ce10e5e7f35cc33ff.png>)

#### Check your Pod's logs

After confirming that your Pod has a GPU attached, the next step is to check your Pod's logs for any errors.

1. **Access your Pod's logs**: You can view the logs from the Pod's settings in the user interface.
2.

    ![](<.gitbook/assets/ef293f09 3500eba image dc2d7107a41028eb6ed2c97919c4e61c.png>)

    **Look for errors**: Browse through the logs to find any error messages that may provide clues about why you're experiencing a 502 error.

#### Verify additional steps for official templates

In some cases, for our official templates, the user interface does not work right away and may require additional steps to be performed by the user.

1. **Access the template's ReadMe**: Navigate to the template's page and open the ReadMe file.
2. **Follow additional steps**: The ReadMe file should provide instructions on any additional steps you need to perform to get the UI functioning properly. Make sure to follow these instructions closely.

Remember, each template may have unique requirements or steps for setup. It is always recommended to thoroughly review the documentation associated with each template.

If you continue to experience 502 errors after following these steps, please contact our support team. We're here to help ensure that your experience on our platform is as seamless as possible.
