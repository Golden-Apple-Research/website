---
description: >-
  Deploy and configure an unmanaged Runpod Cluster with Slurm to schedule
  distributed workloads across multiple GPU nodes.
---

# Deploy Slurm on a Cluster (unmanaged)

{% hint style="success" %}
This guide is for advanced users who want to configure and manage their own Slurm deployment on Instant Clusters. If you’re looking for a pre-configured solution, see [Slurm Clusters](slurm-clusters.md).
{% endhint %}

This tutorial shows how to configure Runpod Instant Clusters with to manage and schedule distributed workloads across multiple nodes.

## Requirements <a href="#requirements" id="requirements"></a>

* You’ve created a <a href="https://www.console.runpod.io/home" target="_blank">Runpod account</a> and funded it with sufficient credits.
* You have basic familiarity with Linux command line.
* You’re comfortable working with [Pods](https://docs.runpod.io/pods/overview) and understand the basics of <a href="https://slurm.schedmd.com/" target="_blank">Slurm</a>.

## Step 1: Deploy an Instant Cluster <a href="#step-1-deploy-an-instant-cluster" id="step-1-deploy-an-instant-cluster"></a>

1. Open the <a href="https://www.console.runpod.io/cluster" target="_blank">Instant Clusters page</a> on the Runpod web interface.
2. Click **Create Cluster**.
3. Use the UI to name and configure your cluster. For this walkthrough, keep **Pod Count** at **2** and select the option for **16x H100 SXM** GPUs. Keep the **Pod Template** at its default setting (Runpod PyTorch).
4. Click **Deploy Cluster**. You should be redirected to the Instant Clusters page after a few seconds.

## Step 2: Clone demo and install Slurm on each Pod <a href="#step-2-clone-demo-and-install-slurm-on-each-pod" id="step-2-clone-demo-and-install-slurm-on-each-pod"></a>

To connect to a Pod:

1. On the Instant Clusters page, click on the cluster you created to expand the list of Pods.
2. Click on a Pod, for example `CLUSTERNAME-pod-0`, to expand the Pod.

**On each Pod:**

1. Click **Connect**, then click **Web Terminal**.
2.  In the terminal that opens, run this command to clone the Slurm demo files into the Pod’s main directory:

    ```
    git clone https://github.com/pandyamarut/slurm_example.git && cd slurm_example
    ```
3.  Run this command to install Slurm:

    ```
    apt update && apt install -y slurm-wlm slurm-client munge
    ```

## Step 3: Overview of Slurm demo scripts <a href="#step-3-overview-of-slurm-demo-scripts" id="step-3-overview-of-slurm-demo-scripts"></a>

The repository contains several essential scripts for setting up Slurm. Let’s examine what each script does:

* `create_gres_conf.sh`: Generates the Slurm Generic Resource (GRES) configuration file that defines GPU resources for each node.
* `create_slurm_conf.sh`: Creates the main Slurm configuration file with cluster settings, node definitions, and partition setup.
* `install.sh`: The primary installation script that sets up MUNGE authentication, configures Slurm, and prepares the environment.
* `test_batch.sh`: A sample Slurm job script for testing cluster functionality.

## Step 4: Install Slurm on each Pod <a href="#step-4-install-slurm-on-each-pod" id="step-4-install-slurm-on-each-pod"></a>

Now run the installation script **on each Pod**, replacing `[MUNGE_SECRET_KEY]` with any secure random string (like a password). The secret key is used for authentication between nodes, and must be identical across all Pods in your cluster.

```
./install.sh "[MUNGE_SECRET_KEY]" node-0 node-1 10.65.0.2 10.65.0.3
```

This script automates the complex process of configuring a two-node Slurm cluster with GPU support, handling everything from system dependencies to authentication and resource configuration. It implements the necessary setup for both the primary (i.e. master/control) and secondary (i.e compute/worker) nodes.

## Step 5: Start Slurm services <a href="#step-5-start-slurm-services" id="step-5-start-slurm-services"></a>

{% hint style="success" %}
If you’re not sure which Pod is the primary node, run the command `echo $HOSTNAME` on the web terminal of each Pod and look for `node-0`.
{% endhint %}

1.  **On the primary node** (`node-0`), run both Slurm services:

    ```
    slurmctld -D
    ```
2.  Use the web interface to open a second terminal **on the primary node** and run:

    ```
    slurmd -D
    ```
3.  **On the secondary node** (`node-1`), run:

    ```
    slurmd -D
    ```

After running these commands, you should see output indicating that the services have started successfully. The `-D` flag keeps the services running in the foreground, so each command needs its own terminal.

## Step 6: Test your Slurm Cluster <a href="#step-6-test-your-slurm-cluster" id="step-6-test-your-slurm-cluster"></a>

1.  Run this command **on the primary node** (`node-0`) to check the status of your nodes:

    ```
    sinfo
    ```

    You should see output showing both nodes in your cluster, with a state of “idle” if everything is working correctly.
2.  Run this command to test GPU availability across both nodes:

    ```
    srun --nodes=2 --gres=gpu:1 nvidia-smi -L
    ```

    This command should list all GPUs across both nodes.

## Step 7: Submit the Slurm job script <a href="#step-7-submit-the-slurm-job-script" id="step-7-submit-the-slurm-job-script"></a>

Run the following command **on the primary node** (`node-0`) to submit the test job script and confirm that your cluster is working properly:

```
sbatch test_batch.sh
```

Check the output file created by the test (`test_simple_[JOBID].out`) and look for the hostnames of both nodes. This confirms that the job ran successfully across the cluster.

## Step 8: Clean up <a href="#step-8-clean-up" id="step-8-clean-up"></a>

If you no longer need your cluster, make sure you return to the <a href="https://www.console.runpod.io/cluster" target="_blank">Instant Clusters page</a> and delete your cluster to avoid incurring extra charges.

{% hint style="success" %}
You can monitor your cluster usage and spending using the **Billing Explorer** at the bottom of the <a href="https://www.console.runpod.io/user/billing" target="_blank">Billing page</a> section under the **Cluster** tab.
{% endhint %}

## Next steps <a href="#next-steps" id="next-steps"></a>

Now that you’ve successfully deployed and tested a Slurm cluster on Runpod, you can:

* **Adapt your own distributed workloads** to run using Slurm job scripts.
* **Scale your cluster** by adjusting the number of Pods to handle larger models or datasets.
* **Try different frameworks** like [Axolotl](deploy-an-instant-cluster-with-axolotl.md) for fine-tuning large language models.
* **Optimize performance** by experimenting with different distributed training strategies.

Last modified on September 3, 2026<a href="https://github.com/runpod/docs/edit/main/instant-clusters/slurm.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/instant-clusters/slurm" target="_blank">Raise issue</a>
