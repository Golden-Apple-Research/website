---
description: >-
  Write a handler function, build a worker image, create an endpoint, and send
  your first request. See Runpod Serverless setup and usage details.
---

# Quickstart

{% hint style="success" %}
For an even faster start, clone or download the <a href="https://github.com/runpod-workers/worker-basic" target="_blank">worker-basic</a> repository for a pre-configured template for building and deploying Serverless workers. After cloning the repository, skip to [step 6 of this tutorial](quickstart.md#step-6%3A-build-and-push-your-docker-image) to deploy and test the endpoint.
{% endhint %}

## Requirements <a href="#requirements" id="requirements"></a>

* You’ve [created a Runpod account](https://docs.runpod.io/accounts-billing/manage-accounts).
* You’ve installed <a href="https://www.python.org/downloads/" target="_blank">Python 3.11 or higher</a> and <a href="https://docs.docker.com/get-started/get-docker/" target="_blank">Docker</a> on your local machine and configured them for your command line.

## Step 1: Create project files <a href="#step-1-create-project-files" id="step-1-create-project-files"></a>

Create a new directory with empty files for your project:

```
mkdir serverless-quickstart && cd serverless-quickstart
touch handler.py Dockerfile requirements.txt test_input.json
```

## Step 2: Install the Serverless SDK <a href="#step-2-install-the-serverless-sdk" id="step-2-install-the-serverless-sdk"></a>

Create a virtual environment and install the Serverless SDK

```
python3 -m venv .venv
source .venv/bin/activate
pip install runpod
```

## Step 3: Create a handler function <a href="#step-3-create-a-handler-function" id="step-3-create-a-handler-function"></a>

Add the following code to `handler.py`:

{% code title="handler.py" %}
```
import runpod
import time  

def handler(event):
#   This function processes incoming requests to your Serverless endpoint.
#
#    Args:
#        event (dict): Contains the input data and request metadata
#       
#    Returns:
#       Any: The result to be returned to the client
    
    # Extract input data
    print(f"Worker Start")
    input = event['input']
    
    prompt = input.get('prompt')  
    seconds = input.get('seconds', 0)  

    print(f"Received prompt: {prompt}")
    print(f"Sleeping for {seconds} seconds...")
    
    # You can replace this sleep call with your own Python code
    time.sleep(seconds)  
    
    return prompt 

# Start the Serverless function when the script is run
if __name__ == '__main__':
    runpod.serverless.start({'handler': handler })
```
{% endcode %}

This is a bare-bones handler that processes a JSON object and outputs a `prompt` string contained in the `input` object.

{% hint style="success" %}
You can replace the `time.sleep(seconds)` call with your own Python code for generating images, text, or running any AI/ML workload.
{% endhint %}

## Step 4: Create a test input file <a href="#step-4-create-a-test-input-file" id="step-4-create-a-test-input-file"></a>

Add the following code to `test_input.json` to properly test your handler locally:

{% code title="test_input.json" %}
```
{
    "input": {
        "prompt": "Hey there!"
    }
}
```
{% endcode %}

## Step 5: Test your handler function locally <a href="#step-5-test-your-handler-function-locally" id="step-5-test-your-handler-function-locally"></a>

Run your handler function using your local terminal:

```
python handler.py
```

You should see output similar to this:

```
--- Starting Serverless Worker |  Version 1.7.9 ---
INFO   | Using test_input.json as job input.
DEBUG  | Retrieved local job: {'input': {'prompt': 'Hey there!'}, 'id': 'local_test'}
INFO   | local_test | Started.
Worker Start
Received prompt: Hey there!
Sleeping for 0 seconds...
DEBUG  | local_test | Handler output: Hey there!
DEBUG  | local_test | run_job return: {'output': 'Hey there!'}
INFO   | Job local_test completed successfully.
INFO   | Job result: {'output': 'Hey there!'}
INFO   | Local testing complete, exiting.
```

## Step 6: Create a Dockerfile <a href="#step-6-create-a-dockerfile" id="step-6-create-a-dockerfile"></a>

Add the following content to `Dockerfile`:

{% hint style="success" %}
New to Dockerfiles? Learn the fundamentals with our [introduction to containers](https://docs.runpod.io/tutorials/introduction/containers) tutorial series.
{% endhint %}

{% code title="Dockerfile" %}
```
FROM python:3.11-slim

WORKDIR /

# Install dependencies
RUN pip install --no-cache-dir runpod

# Copy your handler file
COPY handler.py /

# Start the container
CMD ["python3", "-u", "handler.py"]
```
{% endcode %}

## Step 7: Build and push your worker image <a href="#step-7-build-and-push-your-worker-image" id="step-7-build-and-push-your-worker-image"></a>

{% hint style="success" %}
Instead of building and pushing your image via Docker Hub, you can also [deploy your worker from a GitHub repository](deploy-workers-from-github.md).
{% endhint %}

Before you can deploy your worker on Runpod Serverless, you need to push it to Docker Hub: 1

Build your Docker image

Build your Docker image, specifying the platform for Runpod deployment, replacing `[YOUR_USERNAME]` with your Docker username:

```
docker build --platform linux/amd64 --tag [YOUR_USERNAME]/serverless-test .
```

2

Push the image to your container registry

```
docker push [YOUR_USERNAME]/serverless-test:latest
```

## Step 8: Deploy your worker using the Runpod console <a href="#step-8-deploy-your-worker-using-the-runpod-console" id="step-8-deploy-your-worker-using-the-runpod-console"></a>

To deploy your worker to a Serverless endpoint:

1. Go to the <a href="https://www.console.runpod.io/serverless" target="_blank">Serverless section</a> of the Runpod console.
2. Click **New Endpoint**.
3. Click **Import from Docker Registry**
4. In the **Container Image** field, enter your Docker image URL: `docker.io/yourusername/serverless-test:latest`.
5. Click **Next** to proceed to endpoint configuration.
6. Configure your endpoint settings:
   * (Optional) Enter a custom name for your endpoint, or use the randomly generated name.
   * Make sure the **Endpoint Type** is set to **Queue**.
   * Under **GPU Configuration**, check the box for **16 GB** GPUs.
   * Leave the rest of the settings at their defaults.
7. Click **Deploy Endpoint**.

The system will redirect you to a dedicated detail page for your new endpoint.

## Step 9: Test your endpoint <a href="#step-9-test-your-endpoint" id="step-9-test-your-endpoint"></a>

To test your endpoint, click the **Requests** tab in the endpoint detail page:  On the left you should see the default test request:

```
{
    "input": {
        "prompt": "Hello World"
    }
}
```

Leave the default input as is and click **Run**. The system will take a few minutes to initialize your workers. When the workers finish processing your request, you should see output on the right side of the page similar to this:

```
{
    "delayTime": 15088,
    "executionTime": 60,
    "id": "04f01223-4aa2-40df-bdab-37e5caa43cbe-u1",
    "output": "Hello World",
    "status": "COMPLETED",
    "workerId": "uhbbfre73gqjwh"
}
```

{% hint style="success" %}
Congratulations! You’ve successfully deployed and tested your first Serverless endpoint.
{% endhint %}

## Next steps <a href="#next-steps" id="next-steps"></a>

## Handler functions <a href="#r_diimndq6lkn4t9" id="r_diimndq6lkn4t9"></a>

Create more advanced handler functions.

## Create a Dockerfile <a href="#r_liimndq6lkn4t9" id="r_liimndq6lkn4t9"></a>

Add AI/ML models and other dependencies to your worker.

## Send requests <a href="#r_tiimndq6lkn4t9" id="r_tiimndq6lkn4t9"></a>

Learn how to structure and send requests to your endpoint.

## Manage endpoints <a href="#r_15iimndq6lkn4t9" id="r_15iimndq6lkn4t9"></a>

Configure and manage your Serverless endpoints.Last modified on December 3, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/quickstart.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/quickstart" target="_blank">Raise issue</a>
