# AI assistant access

How an AI assistant signs in to Inframan, what it's allowed to do, and the actions that always stay with a person.

[Read on the web](https://getinframan.online/docs/secure/ai-assistants/)

An AI assistant, such as Claude or Cursor, connects to Inframan as **you**. It signs in through your browser, gets a token for one instance, and every tool call it makes goes through the same role checks as the console. An assistant can never do more than the person who connected it.

**Note**

This page is about an assistant you connect to Inframan, which acts as you. A model running in your cluster, as a service of a deployment or a deployment of its own, is an [agent](https://getinframan.online/docs/agents/overview/), with its own [security model](https://getinframan.online/docs/agents/security-and-budgets/).

## How an assistant signs in

  1. The assistant calls Inframan's MCP server and is told it needs to sign in, and where.

[![The Connect AI dialog from the console's header with the MCP server's address boxed](https://getinframan.online/assets/docs/steps/secure-ai-assistants-1.webp)](https://getinframan.online/assets/docs/steps/secure-ai-assistants-1.webp)The Connect AI dialog from the console's header with the MCP server's address boxed
  2. Your browser opens. You sign in as usual and see a consent screen naming the assistant, the **Instance** it will act on, who you're **Signed in as** , and the role it's **Acting with**.

  3. When you approve, the assistant gets a token for that one instance. Access tokens last 15 minutes and are refreshed automatically, and a refresh token is replaced each time it's used. On a hosted console a refresh token lasts 30 days, and reusing an old one revokes the whole chain. If your control plane runs in your own Google Cloud project and people sign in through the Inframan dashboard, it lasts 24 hours.




To connect one, see [Connect an AI assistant](https://getinframan.online/docs/get-started/ai-assistants/).

## What an assistant can do

With your role's permissions, an assistant can:

  * Read everything you can, including metrics, logs and traces, by name.
  * Register and verify cloud accounts, provision infrastructures and retry them.
  * Create, update, deactivate, reactivate and restart deployments of every kind, an agent deployment included.
  * Open a deletion of a deployment's services, agents and app store items that keeps all their data, and cancel one.
  * Add domains, and create, update and link pipelines.
  * Create env groups, remove a variable from one, and install add-ons.
  * Stop and replay releases, change traffic and roll back.
  * Start an [investigation](https://getinframan.online/docs/monitor/investigations/) of a failure, when you ask it to, and read its report.
  * Read [vulnerabilities](https://getinframan.online/docs/secure/vulnerabilities/), rescan images, and open a pull request that fixes one.
  * Read the optimizer's and node placement's findings, apply them to the platform's components, and open a [right-sizing](https://getinframan.online/docs/optimize/right-sizing/) pull request for an application's services.
  * Start and stop an agent's runs, and read its runs and conversations.
  * Walk you through setting up identities, such as workload identity. You run the commands it gives you.

**Warning**

An assistant can create resources your cloud provider bills for, such as an infrastructure or an add-on. Keep your assistant's tool approval prompts switched on for Inframan.

## What always stays with a person

Some actions are never offered to an assistant, whatever your role. They're available only in the console or the CLI:

  * Destroying an infrastructure, or permanently deleting a deployment. An assistant can deactivate a deployment.
  * Deleting data: a disk, a PostgreSQL's backups and password, when its resource is deleted, and data that was kept. See [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/).
  * Deleting cloud accounts, domains, pipelines, env groups, a service's variables, infrastructure secrets or add-ons. An assistant can remove one variable from an env group.
  * Setting variable values, setting env group values, and creating infrastructure secrets.
  * Installing or reconfiguring platform apps, and changing node pools.
  * Setting an infrastructure's model connections, making an agent's webhook URL, and approving or denying an agent's tool call.
  * Setting up notification channels, and the investigator's model and budgets.
  * Putting an infrastructure to sleep straight away. An assistant can set its business hours.
  * Exporting an infrastructure's environment.
  * Opening a kubectl tunnel.
  * Connecting GitHub.



## Approvals

Inframan doesn't add an approval step of its own. Your assistant already asks you before each tool call, and a second prompt for the same decision would only get in the way. Permissions and tenant checks still run on Inframan's side for every call.

## Revoking access

  * Remove the Inframan connector from your assistant to disconnect it.
  * An Admin who removes you from the instance also cuts off every assistant you connected. See [Sign-in and roles](https://getinframan.online/docs/secure/sign-in-and-roles/#change-or-remove-access).
