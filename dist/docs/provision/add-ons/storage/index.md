# Storage

Create a Cloud Storage or S3 bucket in your account, and give individual services access to it without keys.

[Read on the web](https://getinframan.online/docs/provision/add-ons/storage/)

The Storage add-on creates a bucket in your own cloud account: a **Cloud Storage** bucket on Google Cloud or an **S3** bucket on AWS. Services get access to it through their own cloud identity, one service at a time, with no access keys.

[![The Storage app: each bucket an instance, ready to connect to a service](https://getinframan.online/assets/docs/storage.webp)](https://getinframan.online/assets/docs/storage.webp)The Storage app: each bucket an instance, ready to connect to a service

## How access works

Inframan creates the bucket, but it can't grant anyone access to it. Granting a bucket to a service's identity is outside the permissions you give Inframan, deliberately. Instead, Inframan generates the commands and you run them with your own credentials, then Inframan verifies the result.

Access is per service and per bucket: two services that write to one bucket need two grants.

Diagram notation


    flowchart LR
      A[Turn on workload identity for the service] --> B[Run the bucket grant]
      B --> C[Verify]
      C --> D[Connect in inframan.yaml]
      D --> E[Deploy]


## Give a service access

**Create the bucket**

On the infrastructure's **Apps** tab, select **Add app** and choose **Storage** , pick the **Infrastructure** and give it an **Instance name** , for example `uploads`.

[![The create Storage instance form with Infrastructure and Instance name, filled in as uploads, boxed](https://getinframan.online/assets/docs/steps/addons-storage-1.webp)](https://getinframan.online/assets/docs/steps/addons-storage-1.webp)The create Storage instance form with Infrastructure and Instance name, filled in as uploads, boxed

**Give the service an identity**

The bucket is granted to the service's own cloud identity, so the service needs one first. Open the service's **Settings** , select **Identity** and turn on workload identity. See [Workload identity](https://getinframan.online/docs/secure/workload-identity/).

[![A service's settings with Identity and Enable Workload Identity boxed](https://getinframan.online/assets/docs/steps/addons-storage-2.webp)](https://getinframan.online/assets/docs/steps/addons-storage-2.webp)A service's settings with Identity and Enable Workload Identity boxed

**Grant the bucket**

Open the service's **Variables** tab and connect it to the bucket. Inframan shows the commands that grant it access:

  * **Google Cloud:** two `gcloud` commands, run in Cloud Shell.
  * **AWS:** one `aws iam put-role-policy` command naming the bucket, run in AWS CloudShell.



Run them, then verify.

[![A service's Variables tab adding the connection UPLOADS_BUCKET, with its target storage/attachments and the grant on the bucket, here already verified, boxed](https://getinframan.online/assets/docs/steps/addons-storage-3.webp)](https://getinframan.online/assets/docs/steps/addons-storage-3.webp)A service's Variables tab adding the connection UPLOADS_BUCKET, with its target storage/attachments and the grant on the bucket, here already verified, boxed

**Connect it in inframan.yaml**


     services:
      api:
        port: 8080
        connections:
          UPLOADS_BUCKET: storage/uploads


`UPLOADS_BUCKET` receives the bucket's name. Your code uses the cloud provider's SDK as usual, and the SDK picks up the service's identity by itself.

**Note**

A connection to a bucket, and any release that uses one, is refused until that service's grant is verified. The bucket's **Access** tab lists every service that has been granted, with its status.
