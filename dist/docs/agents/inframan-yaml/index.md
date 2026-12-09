# Agents in inframan.yaml

Every field of an agent's block in inframan.yaml: instructions, model, tools, knowledge, triggers, approvals, outputs, budgets and limits, with defaults and what's refused.

[Read on the web](https://getinframan.online/docs/agents/inframan-yaml/)

An agent is a service with `type: agent` and an `agent:` block. Only its instructions are required. Everything else has a default that depends on `agent.run`, the agent's mode.

This page covers the `agent:` block and the service fields an agent can use. For the rest of the file, see the [inframan.yaml reference](https://getinframan.online/docs/deploy/inframan-yaml/).

[![An agent's Settings: the agent as its release resolved it, written as inframan.yaml with every default](https://getinframan.online/assets/docs/agent-settings.webp)](https://getinframan.online/assets/docs/agent-settings.webp)An agent's Settings: the agent as its release resolved it, written as inframan.yaml with every default

## An always-on agent


    version: v1
    application: shop
    services:
      assistant:
        type: agent
        agent:
          instructions: agents/assistant/AGENT.md
          run: always
          model: sonnet
          effort: low
          tools: [read, grep, glob]
          knowledge:
            - path: docs
              url: https://shop.example.com/docs
            - path: CHANGELOG.md
          inframan: none
          egress: []
          budget:
            conversation: "$0.50"
            day: "$10"
            month: "$150"
          limits:
            per_visitor: "20/10m"
            message_chars: 4000
            messages: 30
            concurrency: 8
        domains:
          - domain: shop.example.com
            path_prefix: /api/ask
            path_rewrite: /
        scaling:
          type: "off"
          min_replicas: 1


## An on-demand agent


    version: v1
    application: shop
    services:
      triage:
        type: agent
        agent:
          instructions: agents/triage/AGENT.md
          run: on_demand
          model: opus
          on:
            - event: release_failed
            - event: push
              branch: main
              phrase: "[triage]"
            - schedule: "0 6 * * 1-5"
              timezone: Europe/Paris
            - webhook: {}
          tools: [read, grep, glob, edit, write, bash, todo]
          repository: true
          inframan: read
          egress: [api.tracker.example.com]
          approve: [bash, open_pull_request]
          outputs:
            - slack: slack-triage-webhook
          budget:
            run: "$2"
            day: "$20"
            month: "$200"
          limits:
            concurrency: 1
            compact_at: 96000
          timeout_minutes: 30
          max_turns: 60
        secrets:
          TRACKER_TOKEN: tracker-token


## The agent block

### Instructions and model

**instructions · string**

The file that holds the agent's instructions, by its path from the repository root, such as `agents/docs/AGENT.md`. It's read at the release's commit and must be text, at most 64 KiB. Write the path plainly: no leading `/`, and nothing that leaves the repository.

An agent sets `instructions` or `prompt`, exactly one.

**prompt · string**

The instructions written in the file itself, at most 16 KiB. It's how an agent with no repository gets its instructions: an agent deployment's, or an images deployment's agent.

**run · string**

  * `always`: kept running at an address, for people to talk to. See [Always-on agents](https://getinframan.online/docs/agents/always-on/).
  * `on_demand`: started by a trigger or a person, one run at a time. See [Runs and triggers](https://getinframan.online/docs/agents/runs-and-triggers/).



**model · string**

The model the agent calls, and the [model connection](https://getinframan.online/docs/agents/connect-a-model/#ways-to-connect) it is called through, written `<connection>/<model>`: `openai/gpt-5`, `gemini/gemini-3.8-flash`, `vertex/opus`, `bedrock/global.anthropic.claude-opus-5-5`, `local/qwen3-32b`, `team-b/sonnet`. The model is its ID as the provider writes it. The agent can call only what it names: an alias allows the models of its family, a full ID that model alone. Whatever the model, the agent has the same tools, approvals, triggers, budgets and transcripts.

One of Anthropic's models may be written alone: an alias, `opus`, `sonnet`, `haiku` or `fable`, or a full model ID beginning `claude-`. It's called through the default connection where that serves Anthropic's models. Any other model names its connection. Unset, the agent gets the default connection's default model, which is `opus` for an Anthropic connection unless it names another.

The model needs a price, Inframan's list price or the connection's own, or the release is refused. See [Prices](https://getinframan.online/docs/agents/connect-a-model/#prices).

**effort · string**

`low`, `medium`, `high`, `xhigh` or `max`. Unset, the runtime uses its own default.

**timeout_minutes · integer**

How long one run may take, or one message's answer of an always-on agent. From 1 to 60.

**max_turns · integer**

How many turns one run, or one message's answer, may take. From 1 to 500.

### Tools and reach

**tools · list of strings**

The tools the agent may use. Unset, it gets its mode's defaults. An empty list, `[]`, gives it none. A name can't be listed twice.

Name| Lets the agent| Default on demand| Default always on| Always on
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

See [Tools and approvals](https://getinframan.online/docs/agents/tools-and-approvals/#built-in-tools).

**inframan · string**

The agent's access to Inframan's own tools: `none`, `read` or `write`. An on-demand agent defaults to `read`, an always-on agent to `none`. An always-on agent can't have `write`. See [Inframan's tools](https://getinframan.online/docs/agents/tools-and-approvals/#inframans-tools).

**egress · list of strings**

The hosts outside the cluster the agent may connect to, besides its model and Inframan. None by default, and at most 50.

An entry is a host name in lower case, such as `api.example.com`, or `*.example.com` for the names under `example.com`. It can end in `:443` or `:80` to allow that port alone. Without one, both are allowed. No other port can be reached.

Refused: an IP address, a URL with a scheme or a path, a bare `*`, a cloud's metadata server, and names inside the cluster such as `*.svc.cluster.local`. See [Hosts an agent may reach](https://getinframan.online/docs/agents/tools-and-approvals/#hosts-an-agent-may-reach).

**mcp · list**

The MCP servers of your own services the agent may call, through its gateway, at most ten. Each entry:

  * `name`: the server's name, which its tools are called by (`<name>_<tool>`). 1 to 20 lower-case letters and digits, beginning with a letter; not `inframan` or `platform`.
  * `target`: `service/<application>/<service>`, a web service or a TCP server of an application in the agent's namespace, or `chart/<application>/<EXPOSE>`, an http expose of a chart deployment.
  * `path`: its endpoint, `/mcp` unless said.
  * `tools`: the tools it's given, at most 100. Leave it out for every tool the server lists, on an on-demand agent only.
  * `approve`: the tools that wait for a person, on an on-demand agent only.
  * `secret`: the name of an infrastructure secret, sent to the server as a bearer token, or in `secret_header`.
  * `timeout_seconds`: the most one call may take, 1 to 1800, 300 unless said.




    agent:
      mcp:
        - name: crm
          target: service/shop/crm-api
          tools: [search_customers, get_order, refund_order]
          approve: [refund_order]
          secret: CRM_MCP_TOKEN


See [Your services' MCP servers](https://getinframan.online/docs/agents/tools-and-approvals/#your-services-mcp-servers).

### Knowledge

**knowledge · list**

Files the agent can read and search, at most 50 entries. See [Knowledge](https://getinframan.online/docs/agents/always-on/#knowledge).

properties

**path · string**

A file or a folder of the repository, by its path from the root. A folder stands for every file under it, and `.` for the whole repository. A path can't be listed twice, and can't be under `.inframan`, which Inframan keeps for the knowledge's index.

**url · string**

Where the entry's files are published, beginning `https://`. The agent links a file it used at this address plus the file's path under the entry, without a Markdown or HTML extension.

**content · string**

The content of one file, written in `inframan.yaml` itself and placed at `path`. For a short file, or a deployment with no repository. The path must name a file, not a folder.

In all, an agent's knowledge is at most 1,000 files and 8 MiB. Each file must be text (UTF-8) of at most 768 KiB, and inline `content` adds up to at most 256 KiB.

### Budgets and limits

**budget · object**

What the agent may spend on model calls, at each model's [price](https://getinframan.online/docs/agents/connect-a-model/#prices). Each amount is in dollars: a dollar sign, digits and at most two decimals, such as `"$1.25"`, from `"$0.01"` to `"$10,000"`. See [Budgets](https://getinframan.online/docs/agents/security-and-budgets/#budgets).

properties

**conversation · string**

Always on only. The most one conversation may cost.

**run · string**

On demand only. The most one run may cost.

**day · string**

The most the agent may cost in one day, counted in UTC.

**month · string**

The most the agent may cost in one month, counted in UTC.

Where several are set, `conversation` or `run` can't be more than `day`, and `day` can't be more than `month`. An amount that isn't set is no cap.

**limits · object** properties

**per_visitor · string**

Always on only. How many messages one visitor may send in a window, written `<messages>/<window>`, with the window in minutes or hours from `1m` to `24h`: `"10/10m"`, `"20/1h"`.

**message_chars · integer**

Always on only. The longest message a visitor may send, in characters. Up to 100,000.

**messages · integer**

Always on only. How many messages one conversation may hold. Up to 1,000.

**concurrency · integer**

Up to 64.

  * Always on: how many messages one replica answers at once. The default is 8.
  * On demand: how many runs of the agent run at once. The default is 1, and the rest wait their turn.



**compact_at · integer**

How large a run's or a conversation's context may grow, in tokens, before it's compacted: what came before is summarized and the agent goes on from the summary. From 40,000 to 200,000. Raise it for an agent that reads the same files again and again, such as one that builds an app: below it, the agent compacts away files it then reads again, and each read is written to the model's cache again, which costs more than reading what's cached. It's still kept 20,000 tokens under the price tier of a model that charges more for long prompts, and raised for an agent whose every call carries more (Inframan's tools). Only Inframan's built-in runtime reads it.

### On-demand agents only

An always-on agent that sets any of these is refused, `repository: false` aside.

**on · list**

What starts a run, besides a person. At most 10 triggers, each exactly one of the following. The key is read bare or quoted, as `on:` or `'on':`. See [Triggers](https://getinframan.online/docs/agents/runs-and-triggers/#triggers).

properties

**event · string**

`release_failed`, `release_succeeded`, `push`, `pull_request_merged`, `actor_escalated` or `new_vulnerabilities`.

**branch · string**

With `push` and `pull_request_merged` only: a glob, such as `main` or `release/*`, the branch must match.

**phrase · string**

With `push` and `pull_request_merged` only: text, such as `"[docs-keeper]"`, that must be in the pushed head commit's message, or the merged pull request's title or merge commit message, for the trigger to start a run. Matched anywhere, in any case. 3 to 64 printable characters, the spaces around it trimmed. Two agents of the file can't share one, and a release is refused when another agent of the instance holds it. See [A phrase that asks for the agent](https://getinframan.online/docs/agents/runs-and-triggers/#a-phrase-that-asks-for-the-agent).

**schedule · string**

A five-field cron expression: minute, hour, day of month, month, day of week, such as `"0 6 * * 1"`. No seconds field.

**timezone · string**

With `schedule` only: an IANA time zone, such as `Europe/Paris` or `Asia/Kolkata`.

**webhook · object**

Written `webhook: {}`. Gives the agent a URL that starts a run when something posts to it. An agent has at most one.

**repository · boolean**

Whether a run's workspace holds the deployment's repository, at the commit the trigger is about. A run with the repository can open a pull request from what it changes. An agent deployment has no repository: `repository: true` is refused there, and its runs' workspace starts empty.

**cache · boolean**

Whether the agent's runs that clone the repository have the agent's cache disk (10 GiB). `cache: false` gives them none: each run clones the repository afresh and starts its package caches empty, and the disk an earlier run made is deleted as the next run starts. Turn it off for an agent that keeps its tools and packages in its workspace, where the disk holds little but takes storage. Refused with `repository: false`, where a run clones nothing. See [The agent's cache](https://getinframan.online/docs/agents/runs-and-triggers/#the-agents-cache).

**approve · list of strings**

Tools that wait for a person before each call: any of the agent's own `tools`, and `open_pull_request`. A name can't be listed twice, and `open_pull_request` is refused with `repository: false`, where a run has no pull request to open. See [Approvals](https://getinframan.online/docs/agents/tools-and-approvals/#approvals).

**outputs · list**

Where a run's messages are sent. At most 5, each `slack: <secret>` or `webhook: <secret>`, where the secret is the **name** of an infrastructure secret that holds the URL. A URL written here is refused. See [Outputs](https://getinframan.online/docs/agents/runs-and-triggers/#outputs).

## Service fields an agent uses

An agent is a service, so it takes some of a service's own fields, beside `agent:`.

Field| Always on| On demand
---|---|---
`domain`, `domains`, `path_prefix`, `path_rewrite`, `auto_domain`| As for a web service. With none, the agent is reachable only inside the cluster.| Refused. An on-demand agent has no address.
`network`| As for a web service. Its health checks default to the agent's own `/healthz`.| Refused.
`port`| Leave it out. An always-on agent serves on 8080.| Refused.
`scaling`| `type: "off"` with `min_replicas` of 0, 1 or 2. The default is 1, and 0 stops the agent.| Refused. Use `agent.limits.concurrency`.
`resources`| Yes.| Yes.
`env`, `secrets`, `connections`| Yes.| Yes. A run's commands can read them.
`node_pool`| As for any service.| As for any service.
`rollout`, `security`, `storage`, `peers`| Refused.| Refused.
`start_command`| Refused, unless the agent runs [an image of your own](https://getinframan.online/docs/agents/inframan-yaml/#an-image-of-your-own).| The same.

Where you set no `resources`, an agent on Inframan's agent runtime gets memory to fit its work:

| Memory request| Memory limit
---|---|---
Always on| `640Mi`| `768Mi` plus `32Mi` for each message it answers at once: `1024Mi` at the default `concurrency` of 8
On demand| `768Mi`| `2048Mi`

An always-on agent with one replica is replaced in place at a release. With two, the new version starts beside the old one.

## Environment overrides

An agent's block can differ by environment, under `environments.<tag>.service.agent`, like any other [environment override](https://getinframan.online/docs/deploy/inframan-yaml/#environment-overrides).


    services:
      assistant:
        type: agent
        agent:
          instructions: agents/assistant/AGENT.md
          run: always
          model: opus
          budget: {conversation: "$0.50", day: "$10", month: "$150"}
        auto_domain: true
        environments:
          nonprod:
            service:
              agent:
                model: haiku
                budget: {day: "$2", month: "$20"}


  * A field the environment sets wins.
  * A list, such as `tools`, `knowledge`, `egress`, `on`, `approve` or `outputs`, replaces the service's list.
  * `budget` and `limits` merge field by field. In the example, non-production keeps the conversation's `"$0.50"`.
  * Setting `prompt` in an environment replaces the service's `instructions`, and the other way round.
  * A service that is an agent is an agent in every environment.



## An agent deployment's manifest

An agent deployment holds one agent, named after the deployment, in a manifest Inframan keeps. It has no repository, so its manifest gives the agent everything inline, and leaves out what only a repository has:

  * Its instructions are `prompt:`, and its knowledge entries give their `content`.
  * It has no `push` or `pull_request_merged` trigger, no `repository: true`, and no `open_pull_request` under `approve`. Each is refused when the manifest is saved.




    version: v1
    application: weekly-report
    services:
      weekly-report:
        type: agent
        agent:
          run: on_demand
          prompt: |
            Read last week's releases and incidents of the instance, and write a
            short report: what shipped, what failed, and what to look at first.
          on:
            - schedule: "0 8 * * 1"
              timezone: Europe/Paris
          repository: false
          inframan: read
          outputs:
            - slack: slack-reports-webhook
          budget: {run: "$1", month: "$10"}


Edit it in the agent's **Settings** : each version you save is released. See [Agent deployments](https://getinframan.online/docs/deploy/deployments/#agent-deployments).

## What a release checks

Besides the file itself, a release of an agent is refused, before anything is built, with:

Code| When
---|---
`AGENTS_NOT_INSTALLED`| The infrastructure has no ready Agents app. See [Connect a model](https://getinframan.online/docs/agents/connect-a-model/).
`AGENTS_NOT_CONNECTED`| The infrastructure has no model connection.
`AGENT_MODEL_CONNECTION`| The file's `model` names a connection the infrastructure doesn't have. The refusal lists the ones it has.
`MODEL_PRICE_UNKNOWN`| Nothing prices the model: neither Inframan's list prices nor the connection's own. Give the connection a price for it. See [Prices](https://getinframan.online/docs/agents/connect-a-model/#prices).
`AGENT_FILES`| The instructions or a knowledge path isn't in the repository at the release's commit, a folder holds no file, a file isn't text, or the knowledge is past its limits.
`AGENT_MCP_TARGET`| An `mcp` server's `target` can't be called: a service the file doesn't declare, one that is no web service or TCP server, an application in another namespace or not on the infrastructure, or a chart expose that isn't plain HTTP or has no install ready.
`AGENT_MCP_SECRET`| An `mcp` server's `secret` names no secret of the infrastructure.
`AGENT_TRIGGER_PHRASE_TAKEN`| A trigger's `phrase` is held by another agent of the instance, in any application. The refusal names the agent and its application. Choose another phrase, or remove it from that agent and release it first.

## An image of your own

An agent that names no image runs Inframan's agent runtime, and nothing is built for it. To run another harness, give the service `path` and `build`, or `image`, as for any service. It's then built or pulled, and scanned, like any service, and it gets the same pod, address or triggers, budgets, egress list and records.

  * Its `tools`, `effort` and `max_turns` are its own harness's to apply.
  * It calls its model at the address in `INFRAMAN_AGENT_MODEL_URL`: the agent gateway's path for the connection its release chose. The API follows it, in the format in `INFRAMAN_AGENT_MODEL_FORMAT`: `anthropic` (`/v1/messages`), `openai` (`/v1/responses`, `/v1/chat/completions`), `gemini` (`/v1beta/models/<model>:generateContent`), or a cloud's own, `vertex` or `bedrock`. `INFRAMAN_AGENT_MODEL` is the model's ID. It sends the token in `/var/run/secrets/inframan/agent/token` as its bearer token, and holds no other credential. It calls the servers its `mcp` names at `$INFRAMAN_AGENT_GATEWAY/mcp/servers/<name>`, with the same token.
  * Always on, it must serve the [conversation API](https://getinframan.online/docs/agents/always-on/#the-conversation-api) on port 8080.
  * On demand, it reads what started the run from `/var/run/inframan/run/run.json`, with the trigger's body beside it in the file named `payload`, and finds the repository in `/workspace`. As it ends it can leave `{"status", "summary", "error"}` as JSON in `/var/run/inframan/result.json`. It must exit with 0 for a run that succeeded, and with anything else for one that didn't.
