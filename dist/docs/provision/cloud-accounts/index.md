# Connect a cloud account

Give Inframan scoped, keyless access to a Google Cloud project or an AWS account by running one script.

[Read on the web](https://getinframan.online/docs/provision/cloud-accounts/)

A **cloud account** is a Google Cloud project or an AWS account that Inframan may provision into. You connect it once. Inframan generates a script for that account, you run it in your cloud's shell, and Inframan verifies the result before it lets anyone provision there.

The script creates the identities Inframan acts through. Nothing in it hands Inframan a key: on Google Cloud, Inframan impersonates a service account in your project, and on AWS it assumes a role that trusts only your instance. The [permissions reference](https://getinframan.online/docs/provision/permissions/) lists everything the script creates.

## Before you begin

  * You need the **Admin** role on your Inframan instance.



**Google Cloud**

  * A Google Cloud project with billing enabled.
  * Rights in that project to enable APIs, create service accounts and custom roles, and grant IAM roles. The **Owner** role covers all of these.



**AWS**

  * An AWS account, and its 12-digit account ID.
  * Rights in that account to create IAM roles and service-linked roles. **AdministratorAccess** covers this.
  * Access to AWS CloudShell in that account.



## Connect an account

**Open the cloud accounts page**

In the console, go to **Settings** → **Cloud accounts** and click **Add cloud account**.

If you have no cloud account yet, the **Infrastructures** tab offers **Add a cloud account** as well.

[![The Cloud accounts settings page with Add cloud account boxed](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-1.webp)](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-1.webp)The Cloud accounts settings page with Add cloud account boxed

**Describe the account**

Enter a **Name** you'll recognise, choose the **Cloud** (it's asked only where AWS is available, on Inframan's hosting), and enter the Google Cloud project ID or the 12-digit AWS account ID. Click **Continue**.

[![The Add a cloud account dialog with the name production and the project ID acme-prod-4821 filled in, and Continue boxed](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-2.webp)](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-2.webp)The Add a cloud account dialog with the name production and the project ID acme-prod-4821 filled in, and Continue boxed

**Run the setup script**

Inframan shows a script made for this account. Click **Copy script** , open **Cloud Shell** (Google Cloud) or **AWS CloudShell** from the link next to it, then paste and run the script.

To read what each command does before you run it, open **Show the steps**.

**Note**

The AWS script checks which account it's running in and stops if it isn't the account you entered.

[![The account's setup dialog with Copy script, the Cloud Shell link and Show the steps boxed](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-3.webp)](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-3.webp)The account's setup dialog with Copy script, the Cloud Shell link and Show the steps boxed

**Verify**

Click **Verify**. Inframan acts in your account exactly the way provisioning will, so a passed check means provisioning will be able to act there too. New IAM grants can take a minute or two to take effect, so Verify keeps trying for about two minutes before it gives up.

[![The account's setup dialog with Verify boxed, the account shown as verified beside it](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-4.webp)](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-4.webp)The account's setup dialog with Verify boxed, the account shown as verified beside it

When the account shows **verified** , you can [create an infrastructure](https://getinframan.online/docs/provision/create-infrastructure/) in it. Only verified accounts are offered when you create one.

## Account status

Status| What it means| What to do
---|---|---
**setup not run**|  The account is registered but the script hasn't been run.| Click **Finish setup** , run the script, then **Verify**.
**verifying…**|  Inframan is checking the account.| Wait. This takes up to about two minutes.
**setup incomplete**|  The check failed. Something in the script didn't apply.| Click **Finish setup** , run the script again, then **Verify**. The script is safe to re-run.
**verified**|  Inframan can act in the account.| Nothing. You can provision. **Setup** shows the script again.
**needs reconfiguring**|  The account was verified, but Inframan now uses permissions it doesn't grant, usually for a new feature.| Click **Reconfigure** : on Google Cloud it shows what the account already grants, what's missing and what each is for. Run the script again, then **Verify**. Everything already running keeps working, and only what needs a missing permission is refused until then.

## Remove an account

Click **Remove** on the account's row. Inframan refuses while any infrastructure still uses the account, so [destroy those infrastructures](https://getinframan.online/docs/provision/destroy-infrastructure/) first.

Removing an account only removes it from Inframan. The service account or role that the script created stays in your cloud, because you created it. Delete it there if you no longer need it.

To cut Inframan off from an account immediately, without going through the console, remove its access in your cloud. See [Revoking access](https://getinframan.online/docs/provision/permissions/#revoking-access).

## With an AI assistant

An assistant connected to Inframan can register a cloud account and fetch its setup script, but it can't run the script for you. You run it, then the assistant verifies the account. Renaming or removing a cloud account is only possible in the console. See [Connect an AI assistant](https://getinframan.online/docs/get-started/ai-assistants/).
