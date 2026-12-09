# Sign-in and roles

How people sign in, what each role can do, and how to invite, change and remove members.

[Read on the web](https://getinframan.online/docs/secure/sign-in-and-roles/)

## Signing in

You sign in to Inframan with your **Google** account. Access is by invitation: an Admin invites your email address, and you get access the first time you sign in with it. If you sign in without an invitation, you'll see **You don't have access yet** , and an Admin needs to invite you.

Multi-factor authentication comes from your Google account. To require it for your team, enforce 2-Step Verification in Google Workspace.

In the browser, your session lasts until it's been idle for 12 hours, and at most 7 days. The session cookie is `HttpOnly` and `Secure`, so page scripts can't read it.

## Roles

Every person has one of three roles on an instance:

Role| In short
---|---
**Admin**|  Everything, including managing members.
**Developer**|  Deploys and changes applications; no infrastructure or members.
**Viewer**|  Sees everything, changes nothing.

In detail:

Action| Admin| Developer| Viewer
---|---|---|---
View applications, infrastructure, metrics, logs and traces| Yes| Yes| Yes
Create, change and deploy applications and services| Yes| Yes|
Set environment variables, env groups and secret groups| Yes| Yes|
Turn on [workload identity](https://getinframan.online/docs/secure/workload-identity/) for a service| Yes| Yes|
Manage pipelines, restart, change traffic and roll back| Yes| Yes|
Delete an application| Yes| |
Connect cloud accounts, provision and destroy infrastructure| Yes| |
Install and remove add-ons and change platform apps| Yes| |
Manage domains and infrastructure secrets| Yes| |
Open a [kubectl tunnel](https://getinframan.online/docs/provision/cluster-access/)| Yes| |
Export an infrastructure's environment, secrets included| Yes| |
Invite and manage members| Yes| |

Viewers see secret names, never their values. An Admin's export of an infrastructure's environment contains every value in plain text, secrets included, so treat the exported file as a secret.

## Invite people

**Open members**

Go to **Settings** → **Members** and click **Invite people**.

[![Settings, Members with Invite people boxed](https://getinframan.online/assets/docs/steps/secure-sign-in-and-roles-1.webp)](https://getinframan.online/assets/docs/steps/secure-sign-in-and-roles-1.webp)Settings, Members with Invite people boxed

**Choose access**

Enter their **Email** , then the **Role**. If your organization has several instances, choose what they get **Access to** : one instance, or **The whole org** , which makes them an Org admin.

[![The Invite people dialog with dana@example.com as the Email and Developer as the Role, boxed](https://getinframan.online/assets/docs/steps/secure-sign-in-and-roles-2.webp)](https://getinframan.online/assets/docs/steps/secure-sign-in-and-roles-2.webp)The Invite people dialog with dana@example.com as the Email and Developer as the Role, boxed

**Send**

They get access the first time they sign in with that email. Inframan doesn't send an email, so tell them where to sign in. An invitation lasts 30 days. Cancel it from **Pending invites**.

[![The filled Invite people dialog with Send invite boxed](https://getinframan.online/assets/docs/steps/secure-sign-in-and-roles-3.webp)](https://getinframan.online/assets/docs/steps/secure-sign-in-and-roles-3.webp)The filled Invite people dialog with Send invite boxed

## Change or remove access

On **Settings** → **Members** , click **Edit** to change someone's role, or **Remove** to take their access away.

  * A role change applies on that person's next request, within seconds.
  * Removing someone signs them out everywhere at once: their browser sessions, CLI sessions and AI assistant connections all stop working.



To keep an organization from locking itself out, nobody can change their own organization role, and the last Admin can't be removed.

## Extra permissions

An Admin can let one member do one more thing without changing their role: an **extra permission** is a capability granted to a member by name, such as `add_domain` or `create_infra_secret`. The member may call that capability even where their role lacks the permission it needs, and nothing else changes: granting `add_domain` to a Developer lets them add a domain, not do everything else Admins may do with domains.

On **Settings** → **Members** , click **Extra permissions** on a person's row or a service account's card, search for a capability by its name or what it does, and **Add** it. A grant can expire at the end of a day you choose, in UTC. Each grant shows who granted it and when; **Remove** takes it off. A change applies within seconds. Your own extra permissions are listed, read only, on **Settings** → **Account**.

  * A grant is for one instance, the one you're looking at. A member removed from the instance or the organization loses their grants with their role.
  * A person's grant reaches the console and the CLI. Their [AI assistant](https://getinframan.online/docs/secure/ai-assistants/) still can't call a capability that only people may call, whatever they were granted.
  * A [service account](https://getinframan.online/docs/secure/service-accounts/#what-it-may-call) granted a capability may call it through the API, even one only people may call otherwise.
  * Every change made through an extra permission is in the activity feed as the member's, saying it was through an extra permission and who granted it.



Some capabilities can never be granted: setting extra permissions itself, the license, updating the instance's Inframan release, the console's own domains, and everything that destroys what can't be brought back — destroying an infrastructure, deleting an application and its history, deleting data on purpose, and the like. Members and their roles aren't capabilities at all, so no extra permission reaches them.

From the API, `list_member_grants` lists them (everyone's for an Admin, your own for anyone else), and `set_member_grants` adds and removes them: `{member_id, add, remove, expires_at}`, a person's ID as **Settings** → **Members** gives it (where people are managed in the Inframan dashboard, their user ID, with their `member_email`). Only an Admin may set them, from the console or the CLI, never an AI assistant or a service account. A request naming a capability that can't be granted is refused whole, naming it.

## Organizations with several instances

When your organization has more than one instance, each person has an **Org role** and, if they're not an Org admin, a role per instance:

  * **Org admin:** Admin on every instance, and can manage members across the organization.
  * **Member:** a role on each instance they're given, or **No access**.



An instance's Admin can manage people on that instance, but can't grant organization roles.

If your control plane runs in your own Google Cloud project

People and roles are managed in the Inframan dashboard instead:

  * **Settings** → **Members** for organization roles: Owner, Admin and Member. Owners and Admins are Admins on every instance.
  * **Settings** → **Permissions** for each person's role on each instance: Admin, Developer or Viewer.



Someone who signs in with your company's email domain can ask to join your organization, and an Admin approves the request. A role change on an instance applies within seconds. Removing someone from the organization takes effect within 15 minutes, when their current token expires.
