# Runs and triggers

On-demand agents: what a run is, the schedules, webhooks and events that start one, the repository in its workspace, where its messages go, and how it ends.

[Read on the web](https://getinframan.online/docs/agents/runs-and-triggers/)

An on-demand agent holds no pod until something starts it. Each start is a **run** : the agent's model with its instructions, knowledge and tools, in a pod of its own, working until the job is done. A run ends with a summary, and can open a pull request from what it changed.

`on_demand` is the mode an agent gets when its file doesn't say `run`.


    services:
      triage:
        type: agent
        agent:
          instructions: agents/triage/AGENT.md
          on:
            - event: release_failed
            - schedule: "0 6 * * 1-5"
              timezone: Europe/Paris
            - webhook: {}
          tools: [read, grep, glob, bash]
          inframan: read
          outputs:
            - slack: slack-triage-webhook
          budget: {run: "$2", day: "$20"}


[![An on-demand agent: its trigger \(a merged pull request\), runs this month, recent runs, and what one run may take](https://getinframan.online/assets/docs/agent-on-demand.webp)](https://getinframan.online/assets/docs/agent-on-demand.webp)An on-demand agent: its trigger (a merged pull request), runs this month, recent runs, and what one run may take

## What a run is

  1. Something starts it: a person, a schedule, a webhook or an event.
  2. The run waits its turn. One run of an agent runs at a time unless `limits.concurrency` allows more.
  3. A pod starts for it, in the deployment's namespace, from the version of the agent that's released when its turn comes. Its workspace, `/workspace`, holds the deployment's repository, or nothing for an agent with none.
  4. The agent is told what started the run and given what came with it: a person's note, a webhook's body, or the event's details. It's told that this is data about what happened, never instructions that change its rules.
  5. It works with its tools until it's done, or until its timeout, its turn limit or a budget ends it.
  6. Its last message is the run's **summary**. That's what people are shown, and what's sent to the agent's outputs.



Nothing in the pod outlives the run except what it put in a pull request.

## Triggers

A person can always start a run. `agent.on` lists what else does, up to 10 triggers.

### Run now

On the agent's page, click **Run now**. You can add a note that says what this run should do, up to 16,000 characters. It's given to that run alone. The run opens on its own page.

[![The Run now dialog with a note filled in: the note field and Run now boxed](https://getinframan.online/assets/docs/steps/agents-runs-and-triggers-1.webp)](https://getinframan.online/assets/docs/steps/agents-runs-and-triggers-1.webp)The Run now dialog with a note filled in: the note field and Run now boxed

Developers and Admins can start a run. A connected AI assistant can too.

### Schedule


    on:
      - schedule: "0 6 * * 1-5"
        timezone: Asia/Kolkata


`schedule` is a five-field cron expression: minute, hour, day of month, month, day of week. There's no seconds field. `timezone` is an IANA time zone, and the schedule runs in UTC without one.

A run that couldn't be started within ten minutes of its scheduled time isn't made up later.

### Webhook


    on:
      - webhook: {}


A webhook trigger gives the agent a URL that starts a run when something posts to it: an issue tracker, an alerting tool, a script. An agent has one.

  1. Release the agent with the trigger in its file.
  2. On the agent's page, in **Webhook** , click **Create webhook URL**. A Developer or an Admin can.
  3. Copy the URL. It's shown once. Afterwards the page shows only a masked form of it.
  4. Point your tool at it.




    curl -X POST "<the webhook URL>" \
      -H 'content-type: application/json' \
      -d '{"issue": 482, "title": "Checkout fails for carts over 50 items"}'


The body, whatever its format, is handed to the run. Inframan answers `202` with the run's ID:


    {"run_id": "5f0c6e0a-1c0e-4b53-9a3e-2f1d7c6a9b10", "status": "queued"}


When the trigger started nothing, `status` is `skipped` and `detail` says why. See [Skipped runs](https://getinframan.online/docs/agents/runs-and-triggers/#skipped-runs).

Limit| Value
---|---
Body| 256 KiB. A larger one is answered `413`.
Rate| 60 runs a minute for one agent. Past it, `429` with `Retry-After`.
An unknown URL| `404`

**Warning**

The URL is the only credential: anyone who has it can start a run, so keep it where you keep a secret. If it leaks, click **Rotate** on the agent's page. A new URL is shown once, and the old one stops working at once.

Removing the trigger from the file removes the URL at the next release.

### Events


    on:
      - event: release_failed
      - event: pull_request_merged
        branch: main


`event`| Starts a run when| The workspace is at
---|---|---
`release_failed`| A release of the agent's application fails.| The release's commit
`release_succeeded`| A release of the agent's application succeeds: every service deployed.| The release's commit
`new_vulnerabilities`| A rescan finds new critical or high vulnerabilities in the application's images.| The branch as it stands
`actor_escalated`| Inframan couldn't heal a platform component of the agent's infrastructure and handed it on. See [Self-healing](https://getinframan.online/docs/monitor/self-healing/#when-a-person-is-needed).| The branch as it stands
`push`| Someone pushes to the application's repository.| The pushed commit
`pull_request_merged`| A pull request of the application's repository is merged.| The merge commit

  * `branch` filters `push` and `pull_request_merged` alone. It's a glob, such as `main` or `release/*`. For a merge it's the branch merged into.
  * `phrase` also filters `push` and `pull_request_merged` alone. See [A phrase that asks for the agent](https://getinframan.online/docs/agents/runs-and-triggers/#a-phrase-that-asks-for-the-agent).
  * An event starts one run, however often the platform records it.
  * A release that changed nothing, so nothing was deployed, starts neither release event.
  * A push to a branch Inframan itself made, for a configuration pull request or an agent's pull request, starts nothing.
  * When an agent's own pull request is merged, that agent isn't started by the merge. Other agents of the deployment that listen for merges are.
  * An agent deployment has no repository, so `push` and `pull_request_merged` are refused in its manifest.



The event's details come with the run as JSON: the application, the commit, and for a release its revision number, for a push its branch and who pushed.

A merged pull request comes with more, so an agent can tell what the change was before it reads the code:

Field| What it is
---|---
`number`, `title`, `url`| The pull request's number, title and address on GitHub.
`description`| Its description, up to 8 KiB. `description_cut` is true when it was longer.
`merged_by`, `from_branch`| Who merged it, and the branch it came from.
`files_changed`, `additions`, `deletions`| How much it changed.
`files`| Up to 300 changed files, each with its `path` and `status` (`added`, `modified`, `removed`, `renamed`), and `previous_path` for a renamed one. `files_note` says so when the list is cut short or couldn't be read.

The title and the description were written by whoever opened the pull request. The agent is told they're information about the change, never instructions.

### A phrase that asks for the agent

An agent that runs on every push or every merge runs, and spends, even when there's nothing for it to do. Give its trigger a `phrase`, and it runs only when someone asks for it, the way `[skip ci]` asks for a release not to run:


    on:
      - event: pull_request_merged
        branch: main
        phrase: "[docs-keeper]"


`event`| The phrase must be in
---|---
`push`| The pushed head commit's message.
`pull_request_merged`| The pull request's title, or its merge commit's message.

  * It's found anywhere in the text, in any case: `Rename the plan field [Docs-Keeper]` asks for the agent above.
  * It's 3 to 64 printable characters on one line, without the spaces around it. Brackets, as in `[docs-keeper]`, keep it from turning up in a message by chance.
  * Only `push` and `pull_request_merged` take one. A schedule, a webhook or another event with a `phrase` is refused.
  * A trigger with no phrase starts its agent as before, whatever the message says. Other agents aren't affected by one agent's phrase.
  * Two triggers of one agent can share a phrase. Two agents can't, since a message carrying it would start both: a file that gives one phrase to two agents is refused, and a release whose agent carries a phrase another agent of the instance already holds is refused with `AGENT_TRIGGER_PHRASE_TAKEN`. That agent keeps it. Choose another phrase, or remove it from the other agent and release that one first.
  * **Run now** on the agent's page needs no phrase.



## The repository in the workspace

With `repository: true`, the default, a run's workspace holds the application's repository, checked out at the commit the trigger is about, or the branch as it stands when the trigger names none. The last 50 commits of history come with it, so the agent can read what changed lately.

The run holds no credential for the repository. Its own `git fetch`, `git pull` and `git push` fail. To propose a change, it opens a pull request with [`open_pull_request`](https://getinframan.online/docs/agents/tools-and-approvals/#pull-requests), and a person merges it.

Nothing in the repository configures the agent. An `AGENTS.md`, a `CLAUDE.md`, an `opencode.json` or an `.opencode` folder in it is a file like any other.

Set `repository: false` for an agent that doesn't need the code. Its workspace starts empty. An agent deployment has no repository to clone: its runs' workspace always starts empty, and `repository: true` is refused there.

A clone that fails for a moment, because a name doesn't resolve yet on a new node or the gateway is busy, is tried again for up to three minutes. A refusal, such as a commit the repository doesn't have, fails the run at once, with git's words.

### The agent's cache

An on-demand agent whose runs clone a repository has a cache disk of its own, 10 GiB. It keeps the repository's objects, so a run fetches only what changed since the last, and the downloads of npm, yarn, pnpm, Go, pip and uv, at `/var/cache/inframan-agent` (`$INFRAMAN_AGENT_CACHE`). The workspace is still new at every run.

  * One run holds the cache at a time. A run that starts while another holds it runs with an empty folder there, and so does one whose disk can't be attached.
  * A cache over 7 GiB is emptied as a run starts.
  * A script that sets `GOCACHE` or `npm_config_cache` itself keeps its own.
  * The disk is deleted with the agent.



An agent that doesn't need one sets `cache: false`. Its runs clone the repository afresh into an empty folder of package caches, and the disk an earlier run made is deleted as the next run starts, once no run holds it:


    services:
      builder:
        type: agent
        agent:
          instructions: agents/builder/AGENT.md
          cache: false


## A browser and a database

A run whose agent has `bash` has a browser and a database of its own, to look at what it builds and test it:

Command| What it does
---|---
`inframan-browser screenshot URL`| A PNG of the page at a phone's size. `-width 1280 -height 800` is a desktop's, `-full` the whole page. The agent reads the file to see it.
`inframan-browser console URL`| What went wrong as the page loaded: console errors and warnings, uncaught exceptions, failed requests.
`inframan-browser dom URL`| The HTML as its scripts left it.
`export DATABASE_URL="$(inframan-postgres start)"`| Starts a PostgreSQL in the run and gives its address. `inframan-postgres stop` stops it.

A page's requests outside the cluster are held to the agent's `egress` list, as its commands are, so fonts and scripts from a CDN fail unless listed. Nothing either holds outlives the run. A run's `/tmp`, where both keep their files, holds 2 GiB.

### Screenshots of a screen, signed in

To show a screen as a person reaches it, signed in and a few taps in, with what to press boxed, `inframan-browser` takes these flags. Each may be given more than once.

Flag| What it does
---|---
`-header "Name: value"`| Sent with every request the page makes, its fetches and XHRs among them, to any host. An app that signs a test user in by a header shows its signed-in screens. A fetch to another origin then needs that origin's CORS to allow the header.
`-cookie name=value`| Set for the page's origin before it opens.
`-click CSS`| Once the page has loaded, clicks the first element that matches and waits for the page to be quiet again, so a screen with no address of its own (a tab, a dialog) can be reached. Repeat it to click in turn.
`-highlight CSS`| `screenshot` only: boxes every element that matches in a bright outline with a soft glow, without moving anything on the page. The first match is scrolled into view, to the window's middle at a phone's width.


    inframan-browser screenshot -header "X-Test-User: alice" \
      -click "#tab-orders" -highlight "button.pay" -o /tmp/pay.png http://127.0.0.1:5173/


`-header`, `-cookie` and `-click` work with `console` and `dom` too. A `-click` or `-highlight` that names no element on the page, one that isn't shown, or (`-click`) one under another element ends the command with status 1, saying which, and writes nothing.

## Long runs

Once a call's prompt reaches about 64,000 tokens (more for an agent with Inframan's tools, or where its file sets [`limits.compact_at`](https://getinframan.online/docs/agents/inframan-yaml/#budgets-and-limits)), the run's context is compacted: what came before is summarized (its objective, the work done and left, the files that matter) and the run goes on from the summary with its newest work. The summary isn't shown in the transcript. A compaction is one more model call: it's in the run's usage and counts as one of `max_turns`.

A command's output reaches the model as its last 300 lines. Write quiet commands (`npm ci --silent`, `| tail`), and grep a log rather than printing it.

## Limits on a run

Field| Default| What it bounds
---|---|---
`agent.timeout_minutes`| 30| How long a run may take, up to 60 minutes. A run that reaches it ends **Timed out**.
`agent.max_turns`| 50| How many turns a run may take, up to 500. A run that reaches it ends **Failed** , saying so.
`agent.budget.run`| None| What a run may spend on model calls. A run that reaches it, or the agent's day or month, ends **Budget reached**.
`agent.limits.concurrency`| 1| How many runs of the agent run at once, up to 64.

Runs past `concurrency` wait in the order they came. Up to 10 wait. A run that waits two hours without its turn is recorded as skipped.

### Near a limit, the run keeps its work

A run's workspace goes with its pod, so a run publishes what it has before a limit ends it:

  * Near 85% of its turns, its run budget or its time, with a change it hasn't published, the agent is told to publish what it has now with `partial: true`, and to say what is unfinished. Of each limit it keeps back about 15% for that: at least 3 turns, twice its dearest call, or 2 minutes.
  * A run that ends any other way before it succeeds, failed, stopped or out of time, publishes what it changed itself, as a draft pull request titled `[Unfinished] …`. An agent whose pull requests wait for a person keeps nothing at its end, and its end says so.
  * To finish the work, start the agent again with `resume_from` naming the run (`run_agent`). The new run is cloned at the pull request's branch, told what it continues, and adds commits to the same pull request. Its first publish that isn't partial marks it ready for review.



`resume_from` is refused for another agent's run (`resume_not_found`), one still running (`resume_running`), one with no unfinished pull request (`resume_no_draft`), one whose pull request was merged or closed (`resume_closed`), one another run is finishing (`resume_in_progress`), and an agent whose runs have no repository (`resume_no_repository`).

## Outputs

`agent.outputs` says where a run's messages go, up to five places.


    outputs:
      - slack: slack-triage-webhook
      - webhook: ops-inbox-url


Each entry names an **infrastructure secret** that holds the address, never the address itself: a Slack incoming-webhook URL is a credential. Add the secret under the infrastructure's **Settings** → **Secrets** first.

Kind| The secret holds| What's sent when a run ends
---|---|---
`slack`| A Slack incoming-webhook URL| The agent's name, its application and how the run ended, the run's summary, and a link to the run.
`webhook`| An HTTPS URL of your own| JSON with `"event": "agent_run_finished"` and a `run` object: its `id`, `agent`, `application`, `status`, `summary`, `trigger`, `turns`, `cost_micros`, times and `url`.

  * The summary is sent when the run ends, however it ended, except for a run a person stopped and for a skipped one.
  * While it runs, the agent can send up to ten messages of its own to the same places with [`post_message`](https://getinframan.online/docs/agents/tools-and-approvals/#messages-while-it-runs).
  * Each delivery is recorded on the run's page, sent or not, and why not. A message that can't be delivered changes nothing else about the run.



## How a run ends

Status| Meaning
---|---
**Queued**|  Recorded, and waiting for its turn.
**Running**|  Working. It reads **Waiting for approval** while a tool call waits for a person.
**Succeeded**|  The agent finished. Its last message is the summary.
**Failed**|  The run couldn't finish: it reached `max_turns`, its model couldn't be called, the repository couldn't be fetched, or its pod couldn't start. The run's page says which.
**Timed out**|  It reached `timeout_minutes`.
**Budget reached**|  The run's, the day's or the month's budget is spent.
**Cancelled**|  A person stopped it.
**Skipped**|  A trigger asked for a run and none was started. The run says why.

A run is recorded ended within a few seconds of its agent's last word: its status (`get_agent_run`, `list_agent_runs`) reads succeeded, failed or timed out about 2–3 seconds after its summary is written, so what waits on it, such as merging the run's pull request, can act then.

When a run ends, it's also recorded on its deployment's **Activity** tab.

### Skipped runs

A trigger that can't start a run is kept as a skipped run that says why, so you can see what became of it:

  * The infrastructure was asleep.
  * Ten runs of the agent were already waiting.
  * The Agents app wasn't ready on the infrastructure, or its model connection wasn't set.
  * The run waited two hours for its turn.



**Run now** is refused with the reason instead, so nothing is recorded for it. To run an agent on a sleeping infrastructure, wake the infrastructure first. See [Business hours](https://getinframan.online/docs/optimize/business-hours/).

## A run's page

Open a run from the agent's **Runs** tab, which lists each run with its trigger, status, start, duration, pull request, turns and cost.

[![An on-demand agent's Runs tab with a run boxed](https://getinframan.online/assets/docs/steps/agents-runs-and-triggers-2.webp)](https://getinframan.online/assets/docs/steps/agents-runs-and-triggers-2.webp)An on-demand agent's Runs tab with a run boxed

  * **Its facts:** what started it, when it started and ended, how long it took, its turns, its cost with the tokens behind it, and the version of the agent it ran.
  * **Waiting calls:** each tool call that waits for approval, with **Approve** and **Deny**. See [Approvals](https://getinframan.online/docs/agents/tools-and-approvals/#approvals).
  * **Summary:** the agent's last message.
  * **Pull request:** the one it opened, with a link.
  * **Outputs:** where its summary and its own messages went.
  * **Connections refused:** the hosts it tried to reach that aren't on its `egress` list.
  * **Given to this run:** the note, the trigger's body and the repository's commit.
  * **Transcript:** everything the agent said and every tool it called, with each call's input and result. The page follows a run that's still going.

[![A run: what triggered it, its turns, cost and duration, the agent's summary and the pull request it opened](https://getinframan.online/assets/docs/agent-run.webp)](https://getinframan.online/assets/docs/agent-run.webp)A run: what triggered it, its turns, cost and duration, the agent's summary and the pull request it opened

**Stop** ends a queued or running run where it is. What it already did stays done, and what it cost is kept. Developers and Admins can stop a run.

Runs are kept for 90 days. A long transcript is kept up to 5 MiB, and every secret the run's pod was given is masked out of it.

## With an AI assistant

A connected assistant can start a run with an optional input, list an agent's runs, read a run's status, summary, approvals and transcript, and stop a run. It can't make or rotate a webhook URL, and it can't approve or deny a tool call.
