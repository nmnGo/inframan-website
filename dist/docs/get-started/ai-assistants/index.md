# Connect an AI assistant

Connect Claude Code, Claude or Cursor to Inframan's MCP server, and let an assistant provision, deploy and debug with your permissions.

[Read on the web](https://getinframan.online/docs/get-started/ai-assistants/)

Inframan has a built-in [MCP](https://modelcontextprotocol.io) server. Connect an AI assistant to it and the assistant can do what you can do in the console: read logs, metrics and traces, create applications, change traffic, provision infrastructure. It acts as you, with your role, and asks you before each action.

## Get your server URL

In the console, click **Connect AI** , the plug icon at the right of the header (on a phone, it's in the account menu). It shows the URL for your instance:

Your console| MCP server URL
---|---
Hosted| `https://<console-domain>/api/i/<instance-id>/mcp`
In your own Google Cloud project| `https://<console-domain>/api/mcp`

## Connect

**Claude Code**


    claude mcp add --transport http inframan <your-mcp-url>


Then run `/mcp` inside Claude Code and pick **Authenticate**. A browser window completes the sign-in.

**Claude.ai and Claude Desktop**

  1. Open **Settings** , then **Connectors**.
  2. Choose **Add custom connector**.
  3. Paste your MCP server URL and save.
  4. Press **Connect** and sign in when the browser opens.



**Cursor**

Save this as `.cursor/mcp.json` in your project:


    {
      "mcpServers": {
        "inframan": {
          "url": "<your-mcp-url>"
        }
      }
    }


Reload Cursor and sign in when prompted.

Signing in shows a consent screen with the assistant's name, the instance, the account you're signed in as, and the role it will act with. See [AI assistant access](https://getinframan.online/docs/secure/ai-assistants/) for how tokens and permissions work.

## The assistant reads the playbook first

Alongside its tools, the server publishes a resource, `inframan://instructions`, that the assistant is told to read before any Inframan work. It's rebuilt on every read, with your instance's current state, and carries the platform's rules: the order to do things in, the `inframan.yaml` schema, how to make a service public, and which steps need a person. The assistant works from Inframan's own instructions rather than guessing.

## Things to ask

  * _Why did the last release of`shop` fail?_
  * _Show me the error logs for the`api` service in the last hour._
  * _Which requests to`checkout` are slowest? Open the slowest trace._
  * _Deploy`github.com/acme/shop` on my non-production infrastructure._
  * _Install PostgreSQL called`main` and connect it to `api` as `DATABASE_URL`._
  * _Send 10% of traffic to the newest revision of`shop`._
  * _Roll`shop` back to revision 41._
  * _Delete the`backend-worker` service from `shop`, and keep its disk._



The assistant asks for metrics and logs by name, and Inframan builds the queries, so you never need to write PromQL or LogQL.

## What an assistant won't do

Some actions stay with a person in the console, such as destroying an infrastructure, deleting a deployment, deleting data, setting secret values, changing node pools and approving an agent's tool call. The assistant tells you when a step is yours. See the [full list](https://getinframan.online/docs/secure/ai-assistants/#what-always-stays-with-a-person).

**Warning**

An assistant can create resources your cloud provider bills for, such as an infrastructure or a database. Keep tool approvals switched on.
