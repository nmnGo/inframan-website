# Tools and approvals

What an agent may use: its built-in tools, Inframan's tools, your services' MCP servers, pull requests, messages, the tool calls that wait for a person, and the hosts it may reach.

[Read on the web](https://getinframan.online/docs/agents/tools-and-approvals/)

An agent can do only what its file gives it. Everything beyond calling its model goes through the infrastructure's agent gateway, which checks each request against the agent's file: which tools it has, which of your services' MCP servers it may call, which tools wait for a person, how far it reaches into Inframan, and which hosts it may connect to.

## Built-in tools

`agent.tools` lists the tools the agent may use, by these names:

Name| Lets the agent| On demand, by default| Always on, by default| Always on
---|---|---|---|---
`read`| Read a file| Yes| Yes| Allowed
`grep`| Search the contents of files| Yes| Yes| Allowed
`glob`| Find files by name| Yes| Yes| Allowed
`edit`| Change a file| Yes| | Refused
`write`| Create or overwrite a file| Yes| | Refused
`bash`| Run shell commands| Yes| | Refused
`web_fetch`| Fetch a web page| | | Allowed
`todo`| Keep a task list for its own work| Yes| | Allowed
`subagents`| Hand part of its work to a subagent| | | Allowed

Leave `tools` out for the mode's defaults, or write `tools: []` for none. A name outside this table is refused when the file is read.

What the tools can touch depends on the mode:

  * **Always on.** The file tools read the agent's [knowledge](https://getinframan.online/docs/agents/always-on/#knowledge) and nothing else in its pod. An always-on agent never has `edit`, `write` or `bash`, because anyone at its address can talk to it.
  * **On demand.** The file tools read the agent's knowledge, what the run was given and the run's workspace. `edit` and `write` change files in the workspace alone. `bash` runs commands in the run's pod, as an unprivileged user, with the service's own `env`, `secrets` and `connections` in its environment.



A call outside these bounds isn't made, and the run's transcript says so.

A symbolic link in the repository that points outside the workspace is taken out of the run's workspace before the agent starts, so the file tools can't follow it, and the transcript names it. The repository isn't changed, and a pull request from the run leaves the link as it is. An agent whose `bash` runs without [approval](https://getinframan.online/docs/agents/tools-and-approvals/#approvals) keeps the repository's links, because its commands can read outside the workspace anyway.

Inframan's agent runtime carries `bash`, `git`, `curl`, `jq` and `ripgrep`, and no language toolchains, and its filesystem is read-only outside the workspace, the agent's home and `/tmp`. An agent that must build or test your code needs [an image of your own](https://getinframan.online/docs/agents/inframan-yaml/#an-image-of-your-own).

There's no web search tool. A file that lists `web_search` is refused when it's read. An agent that must read the web gets `web_fetch`, with the hosts it may read listed under [`egress`](https://getinframan.online/docs/agents/security-and-budgets/#the-network).

`edit` and `write` are given together: an agent with either can both change a file and create one. To hold one of them for [approval](https://getinframan.online/docs/agents/tools-and-approvals/#approvals), list it under `approve`, and only that one waits.

Tools of the runtime that schedule work for after the run, move the work somewhere else, or message people outside the run are never given to an agent, whatever its file says.

## Inframan's tools

`agent.inframan` gives the agent Inframan's own tools, the ones a connected [AI assistant](https://getinframan.online/docs/get-started/ai-assistants/) uses.

`inframan`| The agent can| Allowed for
---|---|---
`none`| Use none of them. The default for an always-on agent.| Both modes
`read`| Read the instance as a Viewer can: applications, releases, logs, metrics, runs and the rest. It changes nothing. The default for an on-demand agent.| Both modes
`write`| Also do what a Developer can do through those tools, such as restart an application or replay a release.| On-demand agents only

  * An agent never gets a tool that [always stays with a person](https://getinframan.online/docs/secure/ai-assistants/#what-always-stays-with-a-person), whatever its scope.
  * An agent can't start a run of any agent, and can't approve a tool call.
  * It acts under an identity of its own, named for the agent, and a deployment's **Activity** tab names it as who acted.



Give an agent `write` only when its instructions call for a change, and consider holding its risky tools with [approvals](https://getinframan.online/docs/agents/tools-and-approvals/#approvals).

## Your services' MCP servers

An agent can call the MCP server of a service of yours: a CRM's tools for a support agent, an internal API's for one that answers your team. `agent.mcp` names each server and what the agent may do with it. The agent gateway carries every call, so the agent's pod never reaches the service itself through these tools, and never holds its credential.


    services:
      crm-api:
        type: web
        port: 8080
      support:
        type: agent
        agent:
          prompt: Answer the customer's question about their order. Refund only what the order shows is owed.
          run: on_demand
          repository: false
          mcp:
            - name: crm
              target: service/shop/crm-api
              tools: [search_customers, get_order, refund_order]
              approve: [refund_order]
              secret: CRM_MCP_TOKEN


The agent's tools of a server are named `<name>_<tool>`: here `crm_search_customers`, `crm_get_order` and `crm_refund_order`. Its instructions are told which they are, and which wait for a person.

Field| What it is
---|---
`name`| The server's name in the agent's tools: 1 to 20 lower-case letters and digits, beginning with a letter. Not `inframan` or `platform`, and each name once.
`target`| The service the server is. `service/<application>/<service>`: a web service, or a TCP server (a worker that declares a `port`), of an application in the agent's own namespace, its own application included. `chart/<application>/<EXPOSE>`: an expose of a [chart deployment](https://getinframan.online/docs/deploy/deployments/#chart-deployments) that speaks plain HTTP.
`path`| The server's endpoint on the service. `/mcp` unless said.
`tools`| The server's tools the agent is given, by their names on the server, at most 100. Leave it out to give every tool the server lists, which only an on-demand agent may: an always-on agent must name them, because anyone it's published to can talk to it.
`approve`| The tools that wait for a person before each call, among those it's given. An on-demand agent's alone. See [Approvals](https://getinframan.online/docs/agents/tools-and-approvals/#approvals).
`secret`| The name of an [infrastructure secret](https://getinframan.online/docs/deploy/environment-variables/#secrets) whose value the gateway sends the server with each call, as `Authorization: Bearer <value>`. Never the value itself.
`secret_header`| The header the secret goes in instead, as its value alone, such as `X-Api-Key`.
`timeout_seconds`| The most one call may take, from 1 to 1800. 300 unless said. A call waiting for a person has its 30 minutes on top.

An agent names up to ten servers. An environment's `mcp` replaces the service's whole, and `mcp: []` gives the agent none there.

### What the gateway holds the agent to

  * **The tools listed, and no other.** The server's list of tools is cut to those the agent is given, at most 128, and a call of any other is refused without reaching the server.
  * **Tools, and nothing else of MCP.** The server's resources, prompts, sampling and elicitation aren't passed on. What the server says it can do is cut to its tools, and a request it sends the agent is dropped.
  * **One request a message.** A batch is refused, a request is 1 MiB at most, and an answer is cut at 16 MiB.
  * **Calls go at once.** An always-on agent's conversations call a server's tools at the same time. Only identical calls, the same tool with the same arguments, are started one at a time, milliseconds apart, so that each is named for its own conversation.
  * **The service you named.** The gateway works out where to call it each time it reads its configuration, every 30 seconds: a web service at the version it serves now, a TCP server at its stable address, a chart's expose at its Service. Whatever it's told, the gateway calls only plain HTTP to a Service of the cluster by its name, never one of the platform's namespaces, and for a `service/` target never outside the agent's own namespace. It follows no redirect and uses no proxy.
  * **The credential stays with the gateway.** The secret's value is read from your cloud's secret manager when the gateway first calls the server, kept by the gateway for ten minutes, and sent to the server alone: never to the agent's pod, and never in a log. The gateway sends the server no credential of the agent's.



A server that can't be called now, because its service has no release serving yet, is gone, or its chart application has no install ready, answers the agent with why, and the agent's **Overview** says it under the server.

The gateway tells the server which agent calls, in `X-Inframan-Agent` (`<application>/<service>`), and for a run in `X-Inframan-Run`. These are for your logs. They aren't a credential: anything in the cluster that reaches your service directly can send them too, so authorize calls with the secret.

### What a release checks

A release of the agent is refused if a server's target can't be called: a service the file doesn't declare, one of another kind (a job, a worker with no port, an agent, the agent itself), an application in another namespace, or a chart expose that isn't plain HTTP. That refusal is `AGENT_MCP_TARGET`. A `secret` the infrastructure doesn't hold is refused with `AGENT_MCP_SECRET`. The agent deploys after the services of its own application it names, as a [connection](https://getinframan.online/docs/deploy/connections/)'s target does.

A service an agent names can't be removed while it does: a release that drops it is refused with `SERVICE_STILL_CONNECTED`, and the Delete dialog says which agent names it. Release the agent without the server first, or delete them together.

### Good to know

  * **The list binds the agent's tools, not its commands.** An agent with `bash` and a network path to the service can call it directly, without the gateway. On an infrastructure with [zero-trust security](https://getinframan.online/docs/secure/network/#zero-trust-security), an agent's pods reach only the gateway unless it declares `connections`.
  * **On zero trust, the gateway is in the mesh.** Its pods carry a sidecar, and a service admits the gateway by its identity, as it admits the ingress gateway. A namespace's policy admits it from the next release of a web service with a domain there: a server in the agent's own application from the release that adds it to `mcp:`, one in a namespace whose policy comes from another application's service from that service's next release. Until then the service's sidecar refuses the call, and the agent is told so. A Knative web service and a TCP server whose policy names the cluster's address ranges take its calls already, and a chart's expose, whose namespace has no mesh, always does.
  * **A chart's own network policies apply.** A chart that refuses traffic from other namespaces refuses the gateway too.
  * **An image of your own** calls a server at `$INFRAMAN_AGENT_GATEWAY/mcp/servers/<name>`, with the pod's token as its bearer token, as it calls its model. A call of a tool that waits shows a person its input with nothing masked, and says so: only Inframan's runtime masks the pod's secrets.



## Pull requests

A run whose workspace holds the repository (`repository: true`, the default) can propose what it changed with the `open_pull_request` tool. It gives a title and a description, and Inframan does the rest:

  1. It takes every file in the workspace that differs from the commit the run started at: changed, added or deleted, whether or not the agent committed it. Files your `.gitignore` ignores are left out.
  2. It commits them to a branch of its own, `inframan/agent-<service>-<first 8 characters of the run's ID>`, made at the commit the run started at, so the pull request shows the run's change and nothing else.
  3. It opens a pull request against the branch the run started from, with a footer that names the agent and the run.



The tool answers with the pull request's number and address.

### Publishing in steps

A run can publish its work as it goes: step 1 as soon as it's done, then step 2 while someone reviews and merges step 1. Each later call of `open_pull_request` does one of these:

When the run's newest pull request is| The call
---|---
Still open| Adds a commit to it, with what changed since the last call, and gives it the new title and description.
Merged| Opens the next pull request, on `inframan/agent-<service>-<run>-2` (then `-3`, and so on), made at the base branch as it is now, so it holds what merged.
Closed without merging| Opens the next pull request the same way.

The next pull request carries what changed since the last call, and nothing of the earlier steps: a file step 1 added and step 2 deleted is deleted in step 2's pull request. When nothing changed since the last call, the call opens nothing and says so.

The answer says which happened, for example `Pull request #41 was merged, so this opened the next one, #42, with what changed since it: https://github.com/acme/shop/pull/42`.

**Note**

A pull request closed without merging is followed by one that carries only what changed since it: what it held isn't proposed again. And the next pull request writes its files onto the base branch as the run has them, without checking whether someone changed them there in the meantime. That's right for an agent that is the only one writing that code; where people change the same files, merge each pull request before the agent publishes the next, or have it publish once.

If the agent's file sets `open_pull_request` under `approve:`, a person approves each call, whichever of these it does.

Limit| Value
---|---
Files| Text files, and any other file (an image, a font, an icon) as its bytes. No symbolic links and no submodules.
Files changed| 200
Size in all| 2 MiB of text, and 20 MiB of other files
One file that is not text| 5 MiB
Title| 200 characters
Description| 32 KiB

A change past these limits isn't opened, and the agent is told why. A file that is not text needs the Agents app's gateway applied with the release that brought it; until then the agent is told the pull request carries text files alone.

### Unfinished work

`open_pull_request` takes `partial: true` for work that isn't finished, published so it isn't lost: the pull request is a GitHub draft titled `[Unfinished] …`, and a later run started with `resume_from` naming this run finishes it. A later call without `partial` marks it ready for review. A repository whose plan has no drafts gets a pull request marked by its title alone. A run near a limit is told to publish this way, and one that ends early publishes so by itself: see [Near a limit, the run keeps its work](https://getinframan.online/docs/agents/runs-and-triggers/#near-a-limit-the-run-keeps-its-work).

**Note**

An agent never merges. It holds no credential for the repository, so it can't push either: the pull request is opened by Inframan, through your GitHub connection, for a person to review. A push to an agent's branch releases nothing.

Every pull request of a run shows on the run's page, newest first, each with its state. The agent's runs show the newest in the **Pull request** column, with how many came before it, and each one opened is recorded on the deployment's **Activity** tab. Through the API, `get_agent_run` and `list_agent_runs` give a run's newest as `pull_request` and all of them as `pull_requests`.

[![A run's page with the pull request it opened boxed](https://getinframan.online/assets/docs/steps/agents-tools-and-approvals-1.webp)](https://getinframan.online/assets/docs/steps/agents-tools-and-approvals-1.webp)A run's page with the pull request it opened boxed

## Messages while it runs

An agent with `outputs` can send a message before its run ends, with the `post_message` tool: for what people should know now, such as "the failed release is a missing migration; I'm preparing a fix".

  * A message is text of at most 4 KiB.
  * A run can send ten.
  * It goes to the same [outputs](https://getinframan.online/docs/agents/runs-and-triggers/#outputs) the run's summary goes to, and shows on the run's page.



The run's summary is sent when it ends either way, so an agent doesn't need to post it.

## Approvals

`agent.approve` names tools that wait for a person. Every call of one stops the run until someone approves or denies it.


    agent:
      tools: [read, grep, glob, edit, write, bash]
      approve: [bash, open_pull_request]


`approve` can name any tool in the agent's `tools`, and `open_pull_request` where its runs hold the repository. A tool of one of [your services' MCP servers](https://getinframan.online/docs/agents/tools-and-approvals/#your-services-mcp-servers) waits when its server's own `approve` names it. Only an on-demand agent has either.

### What you see

A run with a waiting call reads **Waiting for approval** in the agent's runs and on the Agents page. On the run's page, each waiting call is a banner that says what the agent wants to do, with:

  * The tool, and what it was called with: the command for `bash`, and for any other tool the call's input, such as the file and its new text for `edit` and `write`. For a pull request, its title, how many files it changes, and the first twenty paths. A tool of an MCP server is named by the server and its tool, such as `crm · refund_order`.
  * When it was asked, and when it expires.
  * **Approve** and **Deny**.



Secrets the run's pod was given are masked in what you're shown, and a long input is cut at 8 KiB. A call to an MCP server whose arguments are cut says so, with their full size, because all of them are sent if you approve: deny a call when what matters may be past the cut.

### Approve or deny

  * **Approve** lets that one call go ahead.
  * **Deny** asks for an optional reason of up to 500 characters, which the agent is told. A denial is final for that call: the agent is told not to try the same thing another way, and the run goes on without it.
  * A call nobody answers in 30 minutes **expires** , which counts as a denial. So does a call still waiting when its run ends.
  * Up to five calls of one run wait at once.



Developers and Admins can approve and deny. A Viewer sees the waiting call without the buttons. An AI assistant can read a run's waiting calls but can't answer them, and neither can an agent.

Each request and each answer is recorded on the deployment's **Activity** tab, and the run's transcript says when a wait began and how it ended.

### Good to know

  * **The run's clock keeps running.** A waiting call doesn't pause `timeout_minutes`. For an agent that waits on people, raise it, up to 60.
  * **It shows in the console alone.** No [notification channel](https://getinframan.online/docs/monitor/notifications/) sends a waiting call, and the run's outputs hear of it only if the agent posts a message about it with `post_message`.
  * **Each tool is held on its own.** `approve: [edit]` doesn't hold `write`, and holding both doesn't hold `bash`, whose commands can write files too.
  * **Approval never widens what an agent may touch.** A waiting `edit` or `write` that names a file outside the run's workspace is refused without asking anyone.
  * **An approved command is approved whole,** with whatever it starts.
  * **An approval is for one call.** A pull request the agent opens again asks again, and so does a call of an MCP server's tool sent again with the same input: its approval is used the moment the call goes on.



## Hosts an agent may reach

Without `egress`, an agent reaches its model and Inframan, both through the agent gateway, and nothing else outside its cluster. `agent.egress` lists the other hosts it may connect to.


    agent:
      egress:
        - api.linear.app
        - "*.sentry.io"
        - hooks.example.com:443


An entry| Allows
---|---
`api.example.com`| That host, on ports 443 and 80.
`*.example.com`| Every name under `example.com`, but not `example.com` itself.
`api.example.com:443`| That host on that port alone. Only `:443` and `:80` can be written.

Up to 50 entries, in lower case. An IP address, a URL, a cloud's metadata server, and names inside the cluster or the machine, such as `*.svc.cluster.local` and `localhost`, are refused when the file is read. To reach another service or a database in the cluster, give the agent a [connection](https://getinframan.online/docs/deploy/connections/) instead.

### How it's enforced

Connections out of an agent's pod go through a proxy in the agent gateway, which opens a connection only to a host on the agent's list.

  * A connection anywhere else is refused with a sentence the tool or the command prints, for example: "example.org is not on this agent's egress list, so the connection was refused."
  * A listed name that points at a private address, inside the cluster or your network, is refused too.
  * A run's page counts the connections that were refused and names the hosts, up to twenty.
  * An agent holds up to 64 connections open at once, and an idle one is closed after ten minutes.



Whether the network itself also holds the agent to the list depends on the infrastructure. See [The network](https://getinframan.online/docs/agents/security-and-budgets/#the-network).

**Warning**

The proxy checks which host a connection is opened to. It doesn't look inside an encrypted connection. A host that fronts many sites, such as a CDN, can serve other names over the same connection, so list the specific API hosts an agent needs rather than shared ones.
