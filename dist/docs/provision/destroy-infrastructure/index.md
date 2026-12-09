# Destroy an infrastructure

Remove an infrastructure and everything Inframan created for it, and clean up the identities it hands back.

[Read on the web](https://getinframan.online/docs/provision/destroy-infrastructure/)

Destroying an infrastructure removes everything Inframan created for it, in the right order: your deployments, add-ons and platform apps first, then every volume, then the cluster, the network and the Terraform state. Anything Inframan isn't allowed to delete is handed back to you as a script, so nothing is left running or billing without you knowing.

**Warning**

This deletes every volume on the infrastructure, including the data in its PostgreSQL and Redis add-ons and the disks its deployments kept when a service was deleted. It can't be undone. Export anything you want to keep first. The backups a deleted PostgreSQL kept are handed back to you instead, below.

## Before you begin

  * The **Admin** role. Destroying is only possible in the console. A connected AI assistant can't do it.
  * The infrastructure must have finished provisioning. You can't destroy one that's still provisioning or already being destroyed. Add-on installs that are still running are stopped first.



## Destroy it

**Open the danger zone**

Open the infrastructure's **Settings** and select **Danger zone**.

[![The infrastructure's Settings tab and its Danger zone section boxed, with Destroy this infrastructure and its Destroy button](https://getinframan.online/assets/docs/steps/provision-destroy-infrastructure-1.webp)](https://getinframan.online/assets/docs/steps/provision-destroy-infrastructure-1.webp)The infrastructure's Settings tab and its Danger zone section boxed, with Destroy this infrastructure and its Destroy button

**Confirm**

Click **Destroy** , type the infrastructure's name, and click **Destroy infrastructure**.

[![The Destroy this infrastructure dialog with the name Prod typed in the confirm field and Destroy infrastructure boxed](https://getinframan.online/assets/docs/steps/provision-destroy-infrastructure-2.webp)](https://getinframan.online/assets/docs/steps/provision-destroy-infrastructure-2.webp)The Destroy this infrastructure dialog with the name Prod typed in the confirm field and Destroy infrastructure boxed

**Wait for the teardown**

The infrastructure shows **Destroying** while the teardown runs. On AWS it usually takes about 8 minutes. On Google Cloud it takes longer, mostly waiting for GKE to delete the cluster.

**Delete what's handed back**

If the infrastructure turns **Action required** , follow the next section. Otherwise it disappears from the list when it's done.

## What gets deleted

**Google Cloud**

In this order:

  1. Your deployments on the infrastructure.
  2. Add-ons, such as PostgreSQL and Redis.
  3. Platform apps, with the gateway last.
  4. Every persistent volume and its disk. Deleting a GKE cluster doesn't delete its disks, so Inframan releases them first.
  5. The monitoring certificate authority kept in Secret Manager.
  6. The GKE cluster.
  7. The network.
  8. The bucket that held the infrastructure's Terraform state.



**AWS**

The teardown works from the outside in. It sweeps the account for everything the infrastructure created, such as EC2 instances, EBS disks, load balancers and Elastic IPs, and then deletes the EKS cluster and the VPC.

**Note**

CloudWatch log groups that EKS created aren't deleted.

## When the infrastructure needs action

Some identities were created by a setup script you ran, such as the roles from the infrastructure's one-time setup. Inframan doesn't have the rights to delete those, by design. When any are left, the infrastructure turns **Action required** and shows a script that deletes them:

  * **Google Cloud:** service accounts named with the infrastructure's short ID.
  * **AWS:** roles named `inframan-<infra8>-*`.



Data kept on purpose is listed apart, each with where it is and the commands that delete it: the backups and password a deleted PostgreSQL kept (see [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/#kept-data)), and Grafana's data. Run those once you no longer need the data.

Run the script in Cloud Shell or AWS CloudShell, then click **Continue**. Inframan removes the infrastructure's record.

The cloud account's own identities, the ones from [Connect a cloud account](https://getinframan.online/docs/provision/cloud-accounts/), stay in place. They're shared by every infrastructure in that account.

## If the teardown fails

The infrastructure turns **Deletion failed** and shows the step that failed. Fix the cause if it's on your side, such as a resource you added to the network by hand, then click **Resume deletion** to run the teardown again.
