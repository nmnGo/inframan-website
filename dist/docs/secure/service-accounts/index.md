# Service accounts

Let a program sign in to Inframan as itself: a member with a Google service account and a role, and no key stored anywhere.

[Read on the web](https://getinframan.online/docs/secure/service-accounts/)

A service account is a member of your organization that is a program, not a person. It has a role on one instance, like a person, and signs in with a **Google service account** you control: the program asks Google for an ID token, and Inframan exchanges it for a short-lived Inframan token. There is no Inframan key to store, leak or rotate.

Use one for anything that calls Inframan's API on its own: a platform you build on Inframan, a scheduled job, a deployment script in your own CI. The [Go SDK](https://getinframan.online/docs/get-started/sdk/) signs in as one in a line.

**Note**

Service accounts are for instances whose members you manage on **Settings** → **Members** in the console. Where your control plane runs in your own Google Cloud project and people are managed in the Inframan dashboard, they aren't available yet.

## How it signs in

  1. The program gets an ID token for its Google service account, with the audience `inframan:<instance ID>`. On Google Cloud the metadata server gives one to a workload that runs as the account; elsewhere, `gcloud` gives one to someone allowed to act as it.
  2. It sends the ID token to the instance. Inframan checks it against Google's keys, and that it was issued for this instance to a service account you verified.
  3. Inframan answers with an access token for that instance, good for 15 minutes. The program sends it as `Authorization: Bearer <token>`, and exchanges a new ID token when it runs out.



## Add a service account

Service accounts are listed on **Settings** → **Members** , beside people. To add one, give it:

  * **Email** : the Google service account's, `<name>@<project>.iam.gserviceaccount.com`. The account doesn't have to exist yet. A person's email is refused.
  * **Name** and, optionally, a **Description** : what it is for.
  * The **instance** it may use, and its **role** there: Admin, Developer or Viewer, as in [Sign-in and roles](https://getinframan.online/docs/secure/sign-in-and-roles/#roles).



Inframan shows the commands that prove you control the account. Run them in Cloud Shell, or anywhere `gcloud` is signed in to the account's project:

**Make the service account**

Skip this if it exists already.


    gcloud iam service-accounts create NAME --project=PROJECT --display-name="My platform"


**Let yourself act as it**

This lets you ask Google for an ID token in the account's name, for the next step.


    gcloud iam service-accounts add-iam-policy-binding EMAIL --project=PROJECT \
      --member="user:$(gcloud config get-value account)" \
      --role=roles/iam.serviceAccountTokenCreator


**Verify**

This gets an ID token for the account, for an audience that carries a one-time challenge, and sends it to Inframan:


    gcloud auth print-identity-token --impersonate-service-account=EMAIL \
      --audiences="inframan:INSTANCE:verify:CHALLENGE" --include-email \
      | curl -fsS -X POST -H 'Content-Type: text/plain' --data-binary @- VERIFY_URL


Inframan checks the token, notes the account's unique ID, and marks the service account **verified**. The commands Inframan shows have `EMAIL`, `PROJECT`, `INSTANCE`, `CHALLENGE` and `VERIFY_URL` filled in.

**Let your workload sign in as it**

A workload signs in as the account by running as it. On GKE, let the workload's Kubernetes service account act as it:


    gcloud iam service-accounts add-iam-policy-binding EMAIL --project=PROJECT \
      --member="serviceAccount:PROJECT.svc.id.goog[NAMESPACE/KSA]" \
      --role=roles/iam.workloadIdentityUser


For a service that runs on Inframan, turn on its [workload identity](https://getinframan.online/docs/secure/workload-identity/), and use the Google service account it shows as this service account's email.

A challenge is good for one hour, and once. If it expires before you verify, make a new one from the service account's row and run the Verify step again.

When verifying fails, the answer says why:

Answer| Why
---|---
`invalid_token`| The ID token isn't one Google issued for this account and audience, or it has expired. The answer says which check failed.
`challenge_not_found`| The challenge has expired or has been used. Make a new one.
`subject_mismatch`| The service account was verified before as a different Google account of the same email: one that was deleted and made again. Add a new service account for it.

## Sign in from a program

With the [Go SDK](https://getinframan.online/docs/get-started/sdk/#sign-in-as-a-service-account), a program that runs as the account signs in with one line, and the SDK keeps the token fresh.

Without it, exchange an ID token for the audience `inframan:<instance ID>`:


    ID_TOKEN=$(gcloud auth print-identity-token --impersonate-service-account=EMAIL \
      --audiences="inframan:INSTANCE" --include-email)
    curl -fsS -X POST https://<your console>/api/v1/auth/service-accounts/token \
      -H 'Content-Type: application/json' \
      -d "{\"id_token\": \"$ID_TOKEN\", \"instance_id\": \"INSTANCE\"}"



    {"access_token": "…", "token_type": "Bearer", "expires_in": 900, "instance_id": "…"}


`instance_id` may be left out where the console serves one instance. A token lasts 15 minutes and has no refresh token: exchange a new ID token when it runs out, or when the API answers `401`. An account may exchange 30 tokens a minute; past that, the answer is `429` with `Retry-After`.

Answer| Why
---|---
`403 not_verified`| The service account hasn't been verified yet.
`403 disabled`| It has been disabled.
`403 no_instance_access`| It has no role on this instance.

## What it may call

A service account calls the same operations an [AI assistant](https://getinframan.online/docs/secure/ai-assistants/) can, through the API, within its role: reading and changing applications, releases, agents, logs and metrics, as its role allows. It may also read who it is, at `GET /api/v1/auth/me`. Every other route answers `403` with the code `service_account_scope`, including everything only a person may do in the console: deleting data that can't be recovered, managing members, connecting cloud accounts.

An Admin can grant it more, one capability at a time, without a bigger role: an [extra permission](https://getinframan.online/docs/secure/sign-in-and-roles/#extra-permissions). A platform that adds its customers' domains and keeps their keys as infrastructure secrets, say, is granted `add_domain`, `retry_domain`, `delete_domain`, `create_infra_secret` and `delete_infra_secret`, and may then call those five through the API, even the ones only people may call otherwise. What can never be granted, such as destroying an infrastructure or managing members, stays refused.

[Activity](https://getinframan.online/docs/monitor/releases-and-activity/) names the service account's email as who acted, and each service account shows when it last signed in.

## Change, disable or remove

From its row on **Settings** → **Members** :

  * **Change its role** on an instance. It applies within seconds.
  * **Disable** it. Every call it makes is refused within seconds, and it can't sign in again until it's enabled.
  * **Remove** it. Its memberships, its record and every token it holds go at once. The Google service account itself stays in your project: delete it there if nothing else uses it.



Org admins manage every service account. An instance's Admins manage those with a role on that instance.

## The API

Service accounts are managed in the console, or through these routes, signed in as an Admin:

Route| Does
---|---
`GET /api/v1/orgs/:orgId/service-accounts`| Lists them.
`POST /api/v1/orgs/:orgId/service-accounts`| Adds one: `{email, display_name, description, instance_id, role}`. Answers it and its commands.
`POST /api/v1/orgs/:orgId/service-accounts/:id/ceremony`| Makes a new challenge, and its commands.
`PATCH /api/v1/orgs/:orgId/service-accounts/:id`| Changes its role on an instance, or disables it: `{instance_id, role, disabled}`.
`DELETE /api/v1/orgs/:orgId/service-accounts/:id`| Removes it.
`POST /api/v1/auth/service-accounts/verify`| Verifies it, with an ID token for its challenge. No sign-in needed.
`POST /api/v1/auth/service-accounts/token`| Exchanges an ID token for an access token. No sign-in needed.
