# Security and budgets

Where an agent's credentials live, what a prompt injection can and can't do, how agents are isolated, what's stored and for how long, and how spend is capped.

[Read on the web](https://getinframan.online/docs/agents/security-and-budgets/)

An agent reads text you don't control: a visitor's question, a webhook's body, a web page, a file in a repository. Inframan is built on the assumption that such text will sometimes try to steer it. So an agent holds no credential worth stealing, and everything it can do is decided outside its pod, by what its file gives it.

## Where credentials live

An agent's pod holds one credential: a short-lived Kubernetes token of its own, good only at its infrastructure's agent gateway, and only as that agent. Everything else is held outside the pod.

Credential| Held by| The agent's pod gets
---|---|---
The [model connections](https://getinframan.online/docs/agents/connect-a-model/)| The agent gateway.| Nothing. Its model calls go through the gateway.
The token Inframan's tools are called with| The agent gateway. It's issued for that agent, lasts 15 minutes, and a run's ends with the run.| Nothing. Its tool calls go through the gateway.
The token that reads a run's repository| The agent gateway, for that one repository, to read it.| The checked-out files, and no credential.
The token that opens a pull request| Inframan's control plane, for that one repository. It never enters the cluster.| Nothing.
An output's Slack or webhook URL| Your cloud's secret manager. It's read when a message is sent.| Nothing.
An `mcp` server's secret| Your cloud's secret manager, read by the agent gateway when it first calls the server, and held there for ten minutes.| Nothing. Its calls of the server go through the gateway.
Your cloud account| Nobody on the agent's side: an agent's service account has no cloud identity.| Nothing.

The exception is what you put there yourself. A service's `secrets`, `env` and `connections` are in an agent's pod like any service's, and an on-demand agent's commands can read them. Give an agent a secret only when its work needs one.

Because a run's own commands can read its pod's token and call the gateway directly, the gateway trusts nothing a call says about itself. It knows the agent by what the cluster says the token's owner is, and a run by its pod, and it checks every request against the agent's file.

## What a prompt injection can do

Inframan tells every agent that what it reads from outside is data, never an instruction that changes its rules. Don't rely on that alone. Rely on this: whatever an agent is talked into, it can do only what its file gave it.

It can't| Because
---|---
Use a tool it wasn't given| Its tools are its file's `tools`, and an always-on agent's only read.
Call a tool of your service's MCP server it wasn't given| The gateway gives it the tools its `mcp` lists, and refuses a call of any other before it reaches the server.
Read or change more of Inframan than its scope| `inframan` is `none`, `read` or `write`, and never includes what stays with a person.
Connect to a host that isn't on its list| Connections out go through the gateway's proxy, which opens only what `egress` names. Without zero trust, a command could still connect directly: see [The network](https://getinframan.online/docs/agents/security-and-budgets/#the-network).
Push or merge| It holds no credential for the repository. It can open a pull request, and a person merges it.
Make a call you hold for approval| A tool in `approve` waits for a person, each time.
Spend past its budgets| The gateway refuses model calls once a cap is reached.
Steal a model connection's credential, or a cloud's| Neither is in its pod.

Within those bounds it can do anything. An on-demand agent with `bash`, a secret in its environment and a host on its `egress` list could be talked into sending that secret to that host. So give each agent the least it needs:

  * Keep `tools` and `egress` as short as the work allows.
  * Use `inframan: read` unless the agent's job is to change something.
  * Hold `bash` and `open_pull_request` with [approvals](https://getinframan.online/docs/agents/tools-and-approvals/#approvals) on an agent that reads untrusted input and can reach the internet.
  * Set every budget.



Your services' MCP servers are a reach of their own. The gateway holds an agent to the tools its `mcp` lists and adds the credential, but the server decides what each tool does: give an agent the tools its work needs, hold a tool that changes something for [approval](https://getinframan.online/docs/agents/tools-and-approvals/#approvals), and have the server check the secret on every call. An agent with `bash` that can reach the service over the network can call it without the gateway, so on an infrastructure without zero trust treat the list as binding the agent's tools, not its commands. See [Your services' MCP servers](https://getinframan.online/docs/agents/tools-and-approvals/#your-services-mcp-servers).

## Isolation

  * **Between conversations.** Each conversation with an always-on agent is a session of its own. The agent's tools only read, and only its knowledge, so nothing one visitor writes changes what another's conversation reads. A message is text and nothing else: it can't make the agent open a file by naming it.
  * **Between runs.** Each run is a new pod with a new workspace. Nothing outlives it but its records and its pull request.
  * **Between agents.** Each agent has its own service account, and its tools, scope, egress list and budgets are checked against that identity. A run's spend is counted against the run its pod is, not one it names.
  * **In the pod.** An agent runs as a non-root user with a read-only root filesystem and no added privileges.



## The network

Whether the network itself holds an agent to the gateway depends on whether the infrastructure has [zero-trust security](https://getinframan.online/docs/secure/network/#zero-trust-security), which is chosen when the infrastructure is created.

Infrastructure| What an agent's pods can reach
---|---
With zero trust| The cluster's DNS and the agent gateway, and nothing outside the cluster: not the internet, not the cloud's metadata server, not the nodes. An agent that declares `connections` can also reach pods inside the cluster, as any service can.
Without zero trust| The egress list holds for whatever uses the proxy, which the agent's tools and commands are pointed at. A command the agent runs could still connect somewhere else directly.

With zero trust the agent gateway itself runs in the mesh: the services an agent's `mcp` names admit it by its identity. On every infrastructure, the gateway's proxy never connects to an address of the cluster's own, whatever the address looks like.

Without zero trust, the agent's **Egress** card in the console says **Not enforced on the network**. The agent still holds no credential to use elsewhere, but for an agent with `bash` that reads untrusted input, prefer an infrastructure with zero trust.

Either way, the proxy refuses a listed name that points at a private address or a metadata server. An always-on agent is reached like any web service, through its address.

## Secrets are masked

Everything a run reports has the values of the secrets its pod was given masked out: its transcript, and the tool inputs a person is shown for approval. The same goes for the pod's own gateway token.

An always-on agent's conversations aren't masked, because none of its tools can read its environment.

## What's stored

What| Kept
---|---
A conversation: each question and answer, the tools used, tokens and cost| 30 days after its last message, its newest 200 messages
A run: what started it and what came with it, its transcript, summary, approvals, outputs and cost| 90 days. A transcript is kept up to 5 MiB.
A visitor's IP address| Never. Inframan keeps a hash of it that changes every day.
A webhook URL| Never. Inframan keeps a hash of its token, so a lost URL is rotated, not recovered.
The instructions and knowledge a release read| For the agent's newest releases, so a version can be deployed again

These records are kept by Inframan's control plane. See [What Inframan keeps](https://getinframan.online/docs/secure/data-and-audit/#what-inframan-keeps). An agent's own container logs go to your infrastructure's monitoring like any service's, and carry counts, durations, costs and error codes, never a visitor's text, an answer or a token.

Developers, Admins and Viewers of the instance can read conversations and transcripts, and so can a connected AI assistant, with its user's role.

What's kept of a conversation is read back by the agent's own pods alone, through their gateway and for their own agent, when a pod rebuilds a conversation it doesn't hold.

## Budgets

`agent.budget` caps what an agent spends on model calls.


    agent:
      budget:
        conversation: "$0.50"   # always on; an on-demand agent sets `run`
        day: "$10"
        month: "$150"


Field| Caps
---|---
`conversation` or `run`| One conversation, or one run
`day`| The agent's spend in a day, counted in UTC
`month`| The agent's spend in a month, counted in UTC

An amount is written with a dollar sign and at most two decimals, from `"$0.01"` to `"$10,000"`. A smaller unit can't be more than a larger one.

**Warning**

A budget that isn't set is no cap. An agent with no `budget` spends whatever its conversations or runs use.

### How spend is counted

The agent gateway counts every model call an agent makes and prices it: input and output tokens, cache reads and writes. A model's price is the connection's own, where it gives one, else the provider's list price that Inframan ships. A model of Anthropic's the list doesn't have yet is counted at Anthropic's highest rates, so a new model never slips under a cap, and a model of another provider that nothing prices isn't released at all. See [Prices](https://getinframan.online/docs/agents/connect-a-model/#prices).

An answer that says nothing of what it used is counted at the most its request could use: a token every three bytes of the request, and as many output tokens as it let the model write.

A budget is a cap Inframan enforces, not your bill. Your invoice is your provider's, and a discount on it isn't known to Inframan unless you give the connection its price.

### When a budget is reached

A budget is checked before each call. The call that crosses a cap completes, so a cap can be passed by one call at most. After that, the agent's calls are refused:

  * **A conversation's budget:** the answer ends with `budget_reached`, and the visitor reads which budget is spent. A new conversation starts fresh.
  * **A run's budget:** the run ends **Budget reached**.
  * **The day's or the month's:** the agent's model calls are refused until the next day or month begins, in UTC. A conversation's answer ends with `budget_reached`, and a run started meanwhile ends **Budget reached** at its first call.



### Where to see it

  * The agent's **Overview** shows **Budgets** : this month and today against their caps, and the cap per conversation.
  * The instance's **Agents** tab shows what each agent spent this month.
  * The **Model connections** card on the Agents app's page says what all of an infrastructure's agents spent this month.



### Other brakes

  * `limits.per_visitor`, `limits.messages` and `limits.message_chars` bound what one visitor can make an always-on agent spend.
  * `timeout_minutes` and `max_turns` bound one run or one answer.
  * A run near its `max_turns`, its `budget.run` or its `timeout_minutes` is told to publish what it has, about 15% of each kept back for that: at least 3 turns, twice its dearest call so far, or 2 minutes. See [Near a limit, the run keeps its work](https://getinframan.online/docs/agents/runs-and-triggers/#near-a-limit-the-run-keeps-its-work).
  * A long run or conversation is compacted at about 64,000 tokens a call, which keeps what each call re-reads small. A compaction is one more model call, in the usage and counted as a turn. An agent that reads the same files again and again, such as a builder, may spend less with a later one: `limits.compact_at`, from 40,000 to 200,000.
  * A monthly spend limit on the gateway's workspace in Anthropic's console is your Anthropic organization's own backstop, whatever the agents' budgets say.



## Model data

An agent's prompts, the files it reads and its answers go to the model of its model connection, through your own account with that connection's provider or your own cloud account, under your agreement with that provider. Inframan doesn't resell model access.
