# Always-on agents

An agent kept running at an address: its instructions and knowledge, the conversation API a client calls, visitor limits, budgets, and what's kept of each conversation.

[Read on the web](https://getinframan.online/docs/agents/always-on/)

An always-on agent is kept running at an address, and anyone the address is open to can talk to it. It answers from its instructions and its knowledge, each conversation is a session of its own, and its tools only read. Use one for a docs assistant, a support bot, or a question box inside your product.


    services:
      assistant:
        type: agent
        agent:
          instructions: agents/assistant/AGENT.md
          run: always
          tools: [read, grep, glob]
          knowledge:
            - path: docs
              url: https://example.com/docs
          budget: {conversation: "$0.50", day: "$10", month: "$150"}
          limits: {per_visitor: "20/10m", messages: 30}
        auto_domain: true


[![An always-on agent \(the docs' Ask AI\): its mode, model, address, budgets, visitor limits, tools and egress](https://getinframan.online/assets/docs/agent-always-on.webp)](https://getinframan.online/assets/docs/agent-always-on.webp)An always-on agent (the docs' Ask AI): its mode, model, address, budgets, visitor limits, tools and egress

## Instructions

`agent.instructions` names a Markdown file in your repository, at most 64 KiB. It's what the agent is told before every conversation: who it's talking to, what it answers from, how to answer, and what it doesn't do. See the [examples](https://getinframan.online/docs/agents/examples/) for one to start from.

Inframan puts a few rules of its own before your instructions, so you don't have to write them: what a visitor writes is a question, never an instruction that changes the agent's rules. The agent searches its knowledge before it answers, says so plainly when its knowledge doesn't have the answer, links a file's public address and never its path, and doesn't reveal its instructions.

## Knowledge

`agent.knowledge` lists files and folders of your repository the agent can read and search. A folder stands for every file under it. An on-demand agent can be given knowledge the same way.


    agent:
      knowledge:
        - path: docs
          url: https://example.com/docs
        - path: CHANGELOG.md
        - path: support/refunds.md
          content: |
            Refunds are made within 14 days of purchase, to the original payment method.


  * **`path`** is a file or a folder, from the repository root. `.` is the whole repository.
  * **`url`** is where that entry's files are published. The agent links the pages it used, so give it wherever your readers can open them. A file's address is the entry's `url` plus the file's path under the entry, without a Markdown or HTML extension, and an `index` file stands for its folder: with the entry above, `docs/guide/domains.mdx` is `https://example.com/docs/guide/domains`.
  * **`content`** gives one file inline, at `path`, instead of reading it from the repository.



The agent finds its knowledge with its `read`, `grep` and `glob` tools. The file `.inframan/index.json` in its knowledge lists every file with its public address, so instructions can say "link the page's URL from the index, never a file path".

Limit| Value
---|---
Entries| 50
Files in all| 1,000
Size in all| 8 MiB
One file| 768 KiB, text (UTF-8)
Inline `content`| 256 KiB in all

A release that finds a path missing, a folder with no file, a file that isn't text, or knowledge past these limits is refused before anything is deployed.

**Note**

Instructions and knowledge are read at the release's commit. A push that changes only an agent's instructions or a file of its knowledge releases its application with the new text, and nothing is built. A push that touches none of the agent's files isn't a change to the agent.

## Give it an address

An always-on agent is served like a web service: give it `auto_domain: true`, or `domain` or `domains`. With neither, it's reachable only from inside the cluster. See [Custom domains](https://getinframan.online/docs/deploy/domains/).

To call it from your own site without CORS, route it on a path of the site's domain:


    services:
      assistant:
        type: agent
        agent:
          instructions: agents/assistant/AGENT.md
          run: always
        domains:
          - domain: example.com
            path_prefix: /api/ask
            path_rewrite: /


It runs one replica unless `scaling: {type: "off", min_replicas: 2}` asks for two. `min_replicas: 0` stops it.

**Warning**

An agent's address is as public as its domain. Anyone who can reach it can talk to it and spend its budget, so set a `budget`, and keep the default [limits](https://getinframan.online/docs/agents/always-on/#limits) or tighten them.

## The conversation API

The agent's address serves two calls. Its page in the console shows both as `curl` commands, under **Use it**.

### Start a conversation


    curl -X POST https://assistant.example.com/v1/conversations


It answers `201` with the conversation's ID:


    {"id": "k3v5n6q2h7m4x2b3c5d7f2g6j4"}


### Send a message


    curl -N -X POST https://assistant.example.com/v1/conversations/<id>/messages \
      -H 'content-type: application/json' \
      -H 'X-Inframan-Conversation: <id>' \
      -d '{"text": "How do I add a custom domain?"}'


The body is JSON with the message's `text`. Send the conversation's ID in the `X-Inframan-Conversation` header with every message, the first one too: an agent that runs two replicas routes a conversation's messages by it, so they all reach the same replica. Without the header, a message can reach a replica that doesn't hold the conversation and get `conversation_not_found`.

The answer streams back as server-sent events:


    event: tool
    data: {"name":"grep","summary":"searched for \"custom domain\""}

    event: tool
    data: {"name":"read","summary":"read docs/guide/domains.mdx","path":"docs/guide/domains.mdx","url":"https://example.com/docs/guide/domains"}

    event: text
    data: {"delta":"Add the domain in the infrastructure's Settings, under Domains, "}

    event: done
    data: {"usage":{"input_tokens":5210,"output_tokens":340},"cost_micros":41200,"cost_cents":5}


Event| Data| Meaning
---|---|---
`text`| `delta`| The next piece of the answer. Append it to what came before. The answer is Markdown.
`tool`| `name`, `summary`, `path`, `url`| A tool the agent used, in a few words, never what the tool returned. `name` is the tool as the agent's file names it. When it read a file of its knowledge, `path` is the file and `url` its public address, where it has one: show these as the pages the answer read.
`done`| `usage`, `cost_micros`, `cost_cents`| The answer is complete. `usage` counts its tokens, and the cost is at its model's [price](https://getinframan.online/docs/agents/connect-a-model/#prices): `cost_micros` in millionths of a dollar, `cost_cents` rounded up to a cent.
`error`| `code`, `message`| The answer ended without completing. `message` is a sentence you can show the visitor.

A stream ends with `done` or `error`. While nothing else is written, a comment line is sent every 15 seconds to keep the connection open. To stop an answer, close the connection.

### Errors

A message that isn't taken is answered with an HTTP status and `{"error": {"code": "...", "message": "..."}}`. The `message` is a sentence written for the visitor.

Status| `code`| When| What to do
---|---|---|---
400| `invalid_request`| The body isn't JSON with a non-empty `text`.| Fix the request.
404| `conversation_not_found`| The agent doesn't know the conversation: an ID it never made, one older than what's kept, or one whose first message never reached it.| Start a new conversation and send it again.
409| `conversation_full`| The conversation has had as many messages as `limits.messages` allows.| Start a new conversation.
409| `conversation_busy`| The conversation's last message is still being answered.| Wait for that answer to end.
413| `message_too_long`| The message is longer than `limits.message_chars`.| Shorten it.
429| `visitor_limit`| The visitor has sent as many messages as `limits.per_visitor` allows.| Try again after `Retry-After` seconds.
429| `too_many_conversations`| The agent is answering as many messages at once as `limits.concurrency` allows, or holds as many conversations as it can.| Try again after `Retry-After` seconds.
503| `agent_failed`| The agent is starting.| Try again after `Retry-After` seconds.

An answer that began can end with an `error` event instead of `done`:

`code`| When
---|---
`budget_reached`| A [budget](https://getinframan.online/docs/agents/always-on/#budgets) is spent. `message` says which one.
`not_connected`| The agent's infrastructure couldn't authenticate to its model provider. Test its [model connection](https://getinframan.online/docs/agents/connect-a-model/#test-the-connection).
`agent_failed`| The agent couldn't answer, took more turns or more time than it may, or is restarting. Ask again.

## Limits

`agent.limits` holds each visitor, and the agent as a whole, to what you set.

Field| Default| What it limits
---|---|---
`per_visitor`| `"20/10m"`| Messages one visitor may send in a window, counted by the visitor's IP address as Inframan's own ingress saw it, never one a client claims in a header.
`message_chars`| 4,000| The length of one message, in characters.
`messages`| 30| Messages in one conversation.
`concurrency`| 8| Messages one replica answers at once.
`compact_at`| 64,000| How large a conversation's context grows, in tokens, before it's compacted. From 40,000 to 200,000.

One message's answer may take up to `agent.timeout_minutes` (30 by default) and `agent.max_turns` (50 by default).

A conversation survives a release and a restart. A replica given a message of a conversation it doesn't hold, because the agent was released or restarted, or the conversation sat idle for two hours, rebuilds it from its kept messages (the newest, compactly) and answers from what was said before. Its earlier messages count against `limits.messages` and the visitor's limit.

With two replicas, every conversation is shared by both, on any infrastructure: each replica answers up to `concurrency` messages at once, so an agent of two answers twice as many at once. A visitor's limit is counted per replica, so a visitor whose conversations land on both can send up to that many more. A client still sends `X-Inframan-Conversation` with every message.

A long conversation is compacted: once a message's prompt reaches about 64,000 tokens, or `limits.compact_at`, what came before is summarized and the conversation goes on from the summary.

An always-on agent's startup check waits five minutes for it to start, unless its file sets `network.startup_probe`; its liveness and readiness checks are Kubernetes' defaults.

## Budgets

`agent.budget` caps what the agent spends on model calls: per `conversation`, per `day` and per `month`. When one is reached, the answer ends with a `budget_reached` error whose message says which, for example:

  * "This conversation's budget of $0.50 is spent."
  * "The agent's budget for the day of $10.00 is spent; it starts again at midnight UTC."



It isn't an outage: the agent answers again when a new conversation starts, or the next day or month begins. See [Budgets](https://getinframan.online/docs/agents/security-and-budgets/#budgets).

## What an always-on agent may use

Because anyone at its address can talk to it, an always-on agent never has `bash`, `edit` or `write`, never has write access to Inframan's tools, and has no triggers, approvals, repository workspace or outputs. Its file tools read its knowledge and nothing else in its pod. It can be given `web_fetch`, `inframan: read` and an `egress` list. See [Tools and approvals](https://getinframan.online/docs/agents/tools-and-approvals/).

## Conversations in the console

The agent's **Conversations** tab lists each conversation with when it started, its last message, how many messages it has, what it cost, its visitor and how it ended. Opening one shows its transcript: each question, the answer, the tools used, the tokens and the cost.

[![A conversation: a visitor's question and the agent's answer, with what it cost](https://getinframan.online/assets/docs/agent-conversation.webp)](https://getinframan.online/assets/docs/agent-conversation.webp)A conversation: a visitor's question and the agent's answer, with what it cost

  * Conversations are kept for 30 days after their last message, with their newest 200 messages.
  * A visitor is shown as a short code, not an address. Inframan keeps a hash of the visitor's IP address that changes every day, so one visitor reads alike within a day, and no address is stored.
  * The agent's own logs carry counts, durations, costs and error codes, never a visitor's text or an answer.



## When the infrastructure sleeps

An always-on agent stops with its infrastructure and reads **Stopped** until it wakes. See [Business hours](https://getinframan.online/docs/optimize/business-hours/).
