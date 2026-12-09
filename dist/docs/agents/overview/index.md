# Agents

Run AI agents in your own cluster, as a deployment of their own or beside your services. An agent's instructions, knowledge, tools and budgets are a few lines of inframan.yaml.

[Read on the web](https://getinframan.online/docs/agents/overview/)

An **agent** is a service whose `type` is `agent`. Inframan runs it in your own cluster, on its own agent runtime, with the model, instructions, knowledge and tools its `agent:` block gives it. The model can be any of the infrastructure's [model connections](https://getinframan.online/docs/agents/connect-a-model/): Anthropic, OpenAI, Azure OpenAI, Google's Gemini API, Vertex AI, Amazon Bedrock, or any endpoint that speaks OpenAI's API. There's no image to build and no API key to put in a pod.

An agent runs in one of two places:

  * **A deployment of its own.** An agent deployment holds one agent and nothing else. You make it with **Deploy** → **Agent** in the console, Inframan keeps its manifest, and each version you save is released. See [Agent deployments](https://getinframan.online/docs/deploy/deployments/#agent-deployments).
  * **Beside your services** , as a service of your repository's `inframan.yaml`, or of an images deployment's manifest. It's released with the deployment's other services, and you change it the same way: edit the file and push. An agent that reads your code, or opens pull requests, lives here.




    services:
      docs:
        type: agent
        agent:
          instructions: agents/docs/AGENT.md
          run: always
          tools: [read, grep, glob]
          knowledge:
            - path: docs
              url: https://example.com/docs
          budget: {conversation: "$0.50", day: "$10", month: "$150"}
        auto_domain: true


## Two ways to run

`agent.run` decides how an agent runs.

`run`| What it is| Runs| Read more
---|---|---|---
`always`| An agent people talk to. It's kept running at an address and answers from its instructions and knowledge. Each conversation is its own session.| One or two replicas, all the time| [Always-on agents](https://getinframan.online/docs/agents/always-on/)
`on_demand` (default)| An agent that does a piece of work. A person, a schedule, a webhook or an event such as a failed release starts a **run**.| One pod per run, and none between runs| [Runs and triggers](https://getinframan.online/docs/agents/runs-and-triggers/)

An always-on agent can be reached by anyone its address is open to, so its tools only read. An on-demand agent can also edit files, run commands and open pull requests.

## What you give an agent

You give it| With| What it's for
---|---|---
Instructions| `instructions`, a file of your repository, or `prompt`| What the agent is told before every conversation or run.
Knowledge| `knowledge`| Files and folders of your repository it can read and search, with the public address of each for links in answers.
Tools| `tools`| What it may do: read and search, and for an on-demand agent edit files and run commands.
Inframan's tools| `inframan`| Read your deployments, releases, logs and metrics, or act on them as a Developer could.
Your services' MCP servers| `mcp`| The tools of an MCP server one of your services serves, called through the gateway, which adds the server's credential.
Hosts on the internet| `egress`| The only hosts outside the cluster it may connect to.
Your repository| `repository`| A run's workspace holds the deployment's repository, and the run can open a pull request from what it changes. It can never merge.
Approvals| `approve`| Tools that wait for a person to approve each call.
Budgets| `budget`| What it may spend on model calls per conversation or run, per day and per month.

Every field is in the [reference](https://getinframan.online/docs/agents/inframan-yaml/). What the tools can and can't do is in [Tools and approvals](https://getinframan.online/docs/agents/tools-and-approvals/).

## Set up your first agent

**Install the Agents app**

On the infrastructure's **Apps** tab, select **Add app** , then **Agents** , and install it. It runs the **agent gateway** , the one place in the cluster that holds your model connections. An infrastructure has at most one. Only an Admin can install it, from the console.

[![The infrastructure's Apps with the Agents app boxed, here already installed](https://getinframan.online/assets/docs/steps/agents-overview-1.webp)](https://getinframan.online/assets/docs/steps/agents-overview-1.webp)The infrastructure's Apps with the Agents app boxed, here already installed

**Connect a model**

On the Agents app's page, set a **model connection** : workload identity federation with your Anthropic organization, a provider's API key kept as an infrastructure secret, or your own cloud account through Vertex AI or Amazon Bedrock. Then click **Test** on it. An infrastructure can keep several, and an agent's file can name one. See [Connect a model](https://getinframan.online/docs/agents/connect-a-model/).

[![The Agents app's Model connections card with Add a connection and the connection's Test button boxed](https://getinframan.online/assets/docs/steps/agents-overview-2.webp)](https://getinframan.online/assets/docs/steps/agents-overview-2.webp)The Agents app's Model connections card with Add a connection and the connection's Test button boxed

**Deploy it**

**As a deployment of its own:** go to **Deployments** , click **Deploy** , and on **New deployment** choose **Agent**. Give it a name and the infrastructure, start from **Docs Q &A** or a **Blank agent** , and give it its instructions, its model, how it runs, **Always on** or **On demand** , whether an always-on agent has **A public address** , and its budget. **Create and release** releases the agent and opens its page.

**Beside your services:** add a Markdown file to the repository, for example `agents/docs/AGENT.md`, that says who the agent is talking to or working for, what it should do, and what it must never do. See the [examples](https://getinframan.online/docs/agents/examples/). Then add a service with `type: agent` to `inframan.yaml`, with an `agent:` block that names the instructions, and push. To start from a working agent instead, click **Add service** on the deployment's page and choose **Agent**. See [Start from a template](https://getinframan.online/docs/agents/examples/#start-from-a-template).

[![A deployment's Overview with Add service boxed](https://getinframan.online/assets/docs/steps/agents-overview-4.webp)](https://getinframan.online/assets/docs/steps/agents-overview-4.webp)A deployment's Overview with Add service boxed

Give an always-on agent an address with `auto_domain` or `domains`, and an on-demand agent its triggers under `on:`. The release reads the instructions and the knowledge, and deploys the agent. Unless it names an image of its own, nothing is built for it.

A release is refused with `AGENTS_NOT_INSTALLED` when the infrastructure has no ready Agents app, and with `AGENTS_NOT_CONNECTED` when it has no model connection.

**Use it**

Talk to an always-on agent at its address, or click **Run now** on an on-demand agent's page.

[![An on-demand agent's page with Run now boxed](https://getinframan.online/assets/docs/steps/agents-overview-6.webp)](https://getinframan.online/assets/docs/steps/agents-overview-6.webp)An on-demand agent's page with Run now boxed

## In the console

The instance's **Agents** tab lists every agent of the instance with its deployment, its status, what it spent this month against its cap, and its conversations or runs. **Deployments** lists agent deployments beside the other kinds.

[![Agents: each agent with where it's deployed, its status, what it spent this month against its budget, and its activity](https://getinframan.online/assets/docs/agents.webp)](https://getinframan.online/assets/docs/agents.webp)Agents: each agent with where it's deployed, its status, what it spent this month against its budget, and its activity

An agent of a deployment's file has its page under its deployment in the header. An agent deployment's page is the deployment's own, one level of the header: opening the deployment opens its agent. Either page has an **Overview** tab, a **Conversations** or a **Runs** tab by its mode, and a **Settings** tab, and an agent deployment's has **Releases** and **Logs** too:

  * **Overview** shows what the agent was released with: its mode and model, its address or its triggers, its budgets with what's spent, its tools, its MCP servers with where each is called now, its egress list, its knowledge and its instructions. An on-demand agent's page also has **Run now** , and its Overview has its webhook.
  * **Conversations** , for an always-on agent, lists each conversation with its messages and cost, and opens its transcript.
  * **Runs** , for an on-demand agent, lists each run with what started it, its status, its duration, its pull request and its cost. A run opens to a page of its own, with its transcript, the tool calls that wait for approval, and **Stop**.
  * **Settings** shows the agent as its serving release resolved it for this infrastructure, written as its block of `inframan.yaml` with every default written out. For an agent of a repository's file it's read-only: **Edit in inframan.yaml** opens the file, which is where the agent is changed. An agent deployment's **Settings** edits its manifest, with its earlier versions, which you can read and copy into the latest, and **Save and release** releases each version you save.
  * **Releases** and **Logs** , on an agent deployment's page, are its releases' runs and its pods' logs.



**Releases, logs and environment** on the page of an agent of a deployment's file opens it as a service of its deployment. An agent deployment's page links to no other deployment: its **Settings** carries its own **Deactivate** and **Delete forever** , which asks for its name, and an inactive one offers **Reactivate**.

### Status

Status| Meaning
---|---
**Ready**|  An always-on agent is answering. An on-demand agent can run.
**Running**|  A run of an on-demand agent is under way, or waits for its turn.
**Waiting for approval**|  A run stopped at a tool call that waits for a person. Open the run to approve or deny it.
**Last run failed**|  An on-demand agent's newest run failed, timed out or reached its budget.
**Not released**|  Its first release hasn't served yet.
**Not connected**|  Its infrastructure has no model connection, or the Agents app isn't installed and ready there.
**Stopped**|  It runs no replica, or its infrastructure is asleep.
**Failing**|  Its newest release failed and none has served.

## With an AI assistant

A connected [AI assistant](https://getinframan.online/docs/get-started/ai-assistants/) can list agents, read an agent's settings, conversations and runs with their transcripts, start and stop runs, write an agent out from a template, create an agent deployment (`create_agent_deployment`), and test a model connection. `list_agents` and `get_agent` say `standalone: true` for an agent deployment's agent. It can't install the Agents app, set or remove a model connection, make a webhook URL, or approve a tool call. Those stay with a person in the console.

## Not available yet

  * **Web search.** An agent has no search tool. Give it `web_fetch` and the hosts it may read. See [Built-in tools](https://getinframan.online/docs/agents/tools-and-approvals/#built-in-tools).



## Read next

**[Connect a model](https://getinframan.online/docs/agents/connect-a-model/)**

Install the Agents app and connect it to a model provider or your own cloud account, with no key in any pod.

**[inframan.yaml reference](https://getinframan.online/docs/agents/inframan-yaml/)**

Every field of the `agent:` block, with its default and its limits.

**[Always-on agents](https://getinframan.online/docs/agents/always-on/)**

Instructions, knowledge, the conversation API, limits and what's kept.

**[Runs and triggers](https://getinframan.online/docs/agents/runs-and-triggers/)**

Schedules, webhooks and events, the workspace, outputs, and how a run ends.

**[Tools and approvals](https://getinframan.online/docs/agents/tools-and-approvals/)**

What an agent may use, pull requests, approvals and the hosts it may reach.

**[Security and budgets](https://getinframan.online/docs/agents/security-and-budgets/)**

Where credentials live, what's stored, and how spend is capped.

**[Examples](https://getinframan.online/docs/agents/examples/)**

A docs assistant, an incident analyser and an issue-to-pull-request agent to copy.
