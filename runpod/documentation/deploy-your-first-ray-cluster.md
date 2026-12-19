---
description: >-
  Deploy a Ray Cluster on Runpod, run a Ray job across GPUs on multiple nodes,
  and watch GPU usage for every node in the Ray dashboard.
---

# Deploy your first Ray Cluster

{% hint style="info" %}
Ray Clusters are in beta. Features and behavior may change before general availability.
{% endhint %}

This tutorial shows you how to deploy a [Ray Cluster](ray-clusters.md) and run your first Ray job across GPUs on multiple nodes. The Ray cluster image starts Ray on every node for you, so you don’t install Ray or run any startup scripts.

## What you’ll learn <a href="#what-youll-learn" id="what-youll-learn"></a>

In this tutorial, you’ll learn how to:

* Create a Ray Cluster with the Ray Cluster template.
* Check that every node has joined the Ray cluster.
* Run a Ray job that uses every GPU in the cluster.
* Monitor GPU usage for each node in the Ray dashboard.

## Requirements <a href="#requirements" id="requirements"></a>

* A Runpod account with enough credits for a multi-node cluster.

## Step 1: Create a Ray Cluster <a href="#step-1-create-a-ray-cluster" id="step-1-create-a-ray-cluster"></a>

1. Open the <a href="https://console.runpod.io/instant-clusters" target="_blank">Instant Clusters page</a> and click **Create Cluster**.
2. Select **Ray** as the cluster type.
3. Name your cluster, set **Pod Count** to **2**, and select a GPU type with **2** GPUs per Pod.
4. Optionally, select a [network volume](https://docs.runpod.io/storage/network-volumes) to share data across nodes.
5. Select the **Ray Cluster** template if it isn’t already selected. The console lists Ray-compatible templates first, with a **Ray compatible** badge.
6. Click **Deploy Cluster**.

Runpod deploys one Pod per node. The Pod with rank `0` is the Ray head node, and the other Pod is a worker.

{% hint style="success" %}
To create the cluster from code instead, see [create a Ray Cluster with the REST API](ray-clusters.md#create-a-ray-cluster-with-the-rest-api).
{% endhint %}

## Step 2: Check that the cluster is ready <a href="#step-2-check-that-the-cluster-is-ready" id="step-2-check-that-the-cluster-is-ready"></a>

Each Pod starts Ray as soon as its container starts. The worker waits for the head node, then joins.

1. On the Instant Clusters page, expand your cluster and select the head Pod (rank `0`).
2. Click **Connect**, then open a **Web Terminal**.
3.  Check the state of the Ray cluster:

    ```
    ray status
    ```

    When both nodes have joined, the output lists 2 active nodes and 4 GPUs:

    ```
    ======== Autoscaler status: 2026-12-08 19:09:17.405084 ========
    Node status
    ---------------------------------------------------------------
    Active:
     1 node_e0a24b252f0df493c5957525bf0dd212e64698d444f63fd717052f07
     1 node_e4b9d958de32b57c48a14f8ec168ae8fdbd148a3f22fa6f57b296e11
    Pending:
     (no pending nodes)
    Recent failures:
     (no failures)

    Resources
    ---------------------------------------------------------------
    Total Usage:
     0.0/60.0 CPU
     0.0/4.0 GPU
     0B/77.62GiB memory
     0B/33.27GiB object_store_memory

    From request_resources:
     (none)
    Pending Demands:
     (no resource demands)
    ```

    Node IDs, CPU count, and memory depend on the GPU type you selected.

## Step 3: Run a Ray job across every GPU <a href="#step-3-run-a-ray-job-across-every-gpu" id="step-3-run-a-ray-job-across-every-gpu"></a>

In the head node’s terminal, create a folder for the job and move into it:

```
mkdir -p /workspace/job && cd /workspace/job
```

In that folder, create a file named `gpu_job.py`:

```
import ray
import torch

ray.init()

@ray.remote(num_gpus=1)
def matmul(size=8192, iterations=200):
    # Multiply large random matrices to keep this GPU busy.
    x = torch.randn(size, size, device="cuda")
    for _ in range(iterations):
        x = torch.tanh(x @ x)
    torch.cuda.synchronize()
    return ray.util.get_node_ip_address(), torch.cuda.get_device_name(0)

# Start one task for every GPU in the cluster.
gpu_count = int(ray.cluster_resources().get("GPU", 0))
results = ray.get([matmul.remote() for _ in range(gpu_count)])

for node_ip, gpu_name in results:
    print(f"Task finished on {node_ip} using {gpu_name}")
```

This script asks Ray how many GPUs the cluster has, then starts one task per GPU. Each task reserves one GPU (`num_gpus=1`), so Ray spreads the tasks across both nodes. When every task finishes, the script prints the node and GPU each one ran on. Submit the script as a Ray job from the `/workspace/job` folder:

```
ray job submit --working-dir /workspace/job -- python gpu_job.py
```

`ray job submit` hashes every file in the working directory before it uploads them, so keep the job in its own small folder. A large folder, such as `/workspace` on a network volume that already holds data, can make the submit very slow. Ray uploads the folder, starts the job, and streams its logs until it finishes. The end of the output lists one line per GPU, with two different node addresses:

```
Task finished on 10.67.0.2 using NVIDIA GeForce RTX 4090
Task finished on 10.67.0.2 using NVIDIA GeForce RTX 4090
Task finished on 10.67.0.3 using NVIDIA GeForce RTX 4090
Task finished on 10.67.0.3 using NVIDIA GeForce RTX 4090

------------------------------------------
Job 'raysubmit_vAHh4CHFUVjepbdM' succeeded
------------------------------------------
```

The addresses, GPU name, and job ID depend on your cluster.

## Step 4: Monitor the cluster <a href="#step-4-monitor-the-cluster" id="step-4-monitor-the-cluster"></a>

1. In the cluster’s status bar, above the head node’s card, click the Ray dashboard link. The console signs you in with the head node’s token.
2. Open the **Jobs** tab to see the job you submitted.
3. Open the **Cluster** tab to see live CPU, GPU, memory, and disk usage for each node.
4. Open the **Metrics** tab to see historical charts for every node.

Run the job again while the **Metrics** tab is open to watch GPU usage rise on both nodes. Charts can lag by a minute or more. See [open the Ray dashboard](ray-clusters.md#open-the-ray-dashboard) for token details and troubleshooting.

## Step 5: Clean up <a href="#step-5-clean-up" id="step-5-clean-up"></a>

When you’re done, return to the <a href="https://console.runpod.io/instant-clusters" target="_blank">Instant Clusters page</a> and delete your cluster. A running cluster continues to incur charges.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Learn how Ray Clusters work](ray-clusters.md), including environment variables and reserved ports.
* [Add dependencies to your jobs](ray-clusters.md#run-ray-jobs) with runtime environments or a virtual environment on a network volume.
* [Build a custom image](ray-clusters.md#build-a-custom-image) from the supported Ray cluster image.

Last modified on December 9, 2026<a href="https://github.com/runpod/docs/edit/main/instant-clusters/ray-quickstart.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/instant-clusters/ray-quickstart" target="_blank">Raise issue</a>
