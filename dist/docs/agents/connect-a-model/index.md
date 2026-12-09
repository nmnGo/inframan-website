# Connect a model

Install the Agents app and connect an infrastructure to a model provider: Anthropic, OpenAI, Azure OpenAI, Google's Gemini API, Vertex AI and Amazon Bedrock in your own cloud account, or any endpoint that speaks OpenAI's API, a model server in your cluster among them. Keep several connections, choose one per agent, and price the models Inframan has no price for.

[Read on the web](https://getinframan.online/docs/agents/connect-a-model/)

The **Agents** app is what an infrastructure's agents call a model through. It runs the **agent gateway** in your cluster, and the gateway holds the infrastructure's **model connections**. An agent's pod never holds a key: it calls the gateway, and the gateway adds the credential of the agent's connection, lets the agent call only the model its file names, and counts what each call costs.

An infrastructure has one Agents app and up to eight model connections. Each connection has a **name** , and one of them is the **default**. An agent's file can name the connection its model is called through. See [Several connections](https://getinframan.online/docs/agents/connect-a-model/#several-connections).

## Install the Agents app

On the infrastructure's **Apps** tab, select **Add app** , then **Agents** , and install it. Only an Admin can install it, from the console. A connected AI assistant can't.

  * It needs the gateway and CI/CD, which every infrastructure has. The agent gateway's image is copied into the infrastructure's own container registry, Artifact Registry on Google Cloud or ECR on AWS, and runs from there.
  * It installs on Google Cloud and AWS infrastructures.
  * Installed, it does nothing until a connection is set.



The gateway runs as two replicas and is watched by Inframan's [self-healing](https://getinframan.online/docs/monitor/self-healing/), like the platform's other components. It stops when the infrastructure [sleeps](https://getinframan.online/docs/optimize/business-hours/).

## Ways to connect

A connection is to a **model provider** : your Anthropic organization, OpenAI, an Azure OpenAI resource, Google's Gemini API, Anthropic's and Google's models in your own Google Cloud project through Vertex AI, Anthropic's models in your own AWS account through Amazon Bedrock, or any endpoint that speaks OpenAI's API, which includes most model providers and a model server running in your own cluster.

Connection| Who bills the model calls| A key exists| You set up
---|---|---|---
**Anthropic, by federation**|  Anthropic| Nowhere| A rule in Anthropic's console, once per connection
**Anthropic, with an API key**|  Anthropic| In your secret manager, and in the gateway's own Kubernetes Secret| An infrastructure secret that holds the key
**OpenAI**|  OpenAI| In your secret manager, and in the gateway's own Kubernetes Secret| An infrastructure secret that holds the key
**Azure OpenAI**|  Azure| In your secret manager, and in the gateway's own Kubernetes Secret| The resource's endpoint and an infrastructure secret
**An OpenAI-compatible endpoint**|  Whoever runs the endpoint| Where it takes one: as above. A model server of your own may take none| The endpoint's address, and prices for its models
**Google's Gemini API**|  Google| In your secret manager, and in the gateway's own Kubernetes Secret| An infrastructure secret that holds the key
**Google Vertex AI**|  Your Google Cloud project| Nowhere| A setup script, run once in the infrastructure's project
**Amazon Bedrock**|  Your AWS account| Nowhere| A setup script, run once in the infrastructure's account

For Anthropic, prefer **workload identity federation**. Use an API key when federation isn't an option for you.

## Connect by workload identity federation

**Open the connection form**

Open the Agents app's page for the infrastructure. On the **Model connections** card, click **Connect a model** , or **Add a connection** if the infrastructure already has one. Under **How the gateway authenticates** choose **Anthropic, by workload identity federation**.

[![The Model connections card with a new connection open and How the gateway authenticates set to Anthropic, by workload identity federation, boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-1.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-1.webp)The Model connections card with a new connection open and How the gateway authenticates set to Anthropic, by workload identity federation, boxed

**Create the rule in Anthropic's console**

The card links to Anthropic's console. There, open **Workload identity** and choose **Connect workload**. Its wizard asks for the values below in four steps, in this order, and the card shows them in the same order, each with a **Copy** button.

[![The connection form's In Anthropic's console panel, with Open Anthropic's console and the issuer URL's Copy button boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-2.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-2.webp)The connection form's In Anthropic's console panel, with Open Anthropic's console and the issuer URL's Copy button boxed

**1\. Issuer.** Choose **Kubernetes** , not **Google Cloud**. The gateway signs in with its cluster's own service-account token. A GKE cluster's issuer URL is Google's, but a Google Cloud rule matches a Google service account, which the gateway never signs in as.

Value| What to enter
---|---
**Issuer URL**|  Your cluster's own token issuer. On GKE it has the form `https://container.googleapis.com/v1/projects/<project>/locations/<location>/clusters/<cluster>`. Leave the signing keys to discovery.

**2\. Federation rule.** Any rule name. Type the match conditions in: the greyed `default` in each box is only a placeholder.

Value| What to enter
---|---
**Namespace**| `inframan-agents`
**Service account**| `agent-gateway`. With the namespace, it's the subject `system:serviceaccount:inframan-agents:agent-gateway`, matched exactly: the agent gateway's own service account.
**Audience**| `https://api.anthropic.com`, under **Advanced match options** , if it asks for one.

Under **Enable in workspaces** , tick one workspace of the agents' own, not **All workspaces**.

**Tip**

Give that workspace a monthly spend limit. It's your Anthropic organization's backstop under every agent's own [budget](https://getinframan.online/docs/agents/security-and-budgets/#budgets).

**3\. Target.** Create a service account for the gateway.

Value| What to enter
---|---
**Scope**| `workspace:inference`: the Messages API, token counting and the model list, which is all the gateway calls. `workspace:developer` works too.
**Token lifetime (seconds)**| `3600`

**4\. Test.** Skip it. You test the connection from Inframan once it's saved.

**Bring back the four IDs**

Anthropic's console gives you identifiers for what you created. Enter them on the card. None of them is a secret.

Field| Looks like
---|---
**Organization ID**|  A UUID
**Federation rule ID**| `fdrl_…`
**Service account ID**| `svac_…`
**Workspace ID**| `wrkspc_…`. Needed when the rule spans several workspaces.

[![The four IDs the Console gives back, filled with example values, boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-3.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-3.webp)The four IDs the Console gives back, filled with example values, boxed

**Name it, save and test**

The infrastructure's first connection is named `anthropic` unless you write another **Name**. Click **Save connection** , then **Test** on the connection.

[![The bottom of the filled federation form with Save connection boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-4.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-4.webp)The bottom of the filled federation form with Save connection boxed

The gateway asks its cluster for a fresh token at every exchange and renews its Anthropic token before it expires, so there's nothing to rotate.

## Connect with an API key

**Add the key as an infrastructure secret**

Open the infrastructure's **Settings** , select **Secrets** , and add a secret whose value is the Anthropic API key. The infrastructure needs its secret manager turned on. See [Secrets](https://getinframan.online/docs/deploy/environment-variables/#secrets).

[![The infrastructure's Secrets settings with a new secret ANTHROPIC_API_KEY: its name, its value and Save boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-5.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-5.webp)The infrastructure's Secrets settings with a new secret ANTHROPIC_API_KEY: its name, its value and Save boxed

**Name the secret in the connection**

On the **Model connections** card, click **Connect a model** or **Add a connection** , choose **Anthropic, with an API key** , and pick the secret under **Infrastructure secret holding the key**.

[![A new connection with How the gateway authenticates set to Anthropic, with an API key, and Infrastructure secret holding the key boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-6.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-6.webp)A new connection with How the gateway authenticates set to Anthropic, with an API key, and Infrastructure secret holding the key boxed

**Name it, save and test**

Give the connection a **Name** if it isn't the infrastructure's first. Click **Save connection** , then **Test** on the connection.

[![The API key connection form with the Name anthropic-key and Save connection boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-7.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-7.webp)The API key connection form with the Name anthropic-key and Save connection boxed

The connection keeps only the secret's **name**. You never paste the key into the form, and an AI assistant is never given it. Its value is read from your secret manager and delivered to the gateway alone.

## Connect OpenAI

**Add the key as an infrastructure secret**

Open the infrastructure's **Settings** , select **Secrets** , and add a secret whose value is an OpenAI API key. A key of a project of its own, with a budget at OpenAI, keeps your agents' spend apart.

[![The infrastructure's Secrets settings with a new secret OPENAI_API_KEY: its name, its value and Save boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-8.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-8.webp)The infrastructure's Secrets settings with a new secret OPENAI_API_KEY: its name, its value and Save boxed

**Name the secret in the connection**

On the **Model connections** card, click **Connect a model** or **Add a connection** , choose **OpenAI** , and pick the secret. Its name is `openai` unless you give another.

[![A new connection with How the gateway authenticates set to OpenAI and Infrastructure secret holding the key boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-9.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-9.webp)A new connection with How the gateway authenticates set to OpenAI and Infrastructure secret holding the key boxed

**Save and test**

Click **Save connection** , then **Test**. The test asks `gpt-5-nano` for a few tokens unless you name another **Test model**.

[![The OpenAI connection form with Save connection and the Test model field boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-10.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-10.webp)The OpenAI connection form with Save connection and the Test model field boxed

An agent then names an OpenAI model with the connection's name:


    agent:
      model: openai/gpt-5


The gateway calls OpenAI's Responses API, the API OpenAI's own SDKs and the agent runtime use.

## Connect Azure OpenAI

Choose **Azure OpenAI** and give it:

  * **The resource's endpoint** , as the Azure portal shows it under **Keys and Endpoint** , such as `https://acme.openai.azure.com`. The gateway calls the resource's v1 API, at `/openai/v1`.
  * **The secret** that holds one of the resource's keys.
  * **A test deployment** : the name of a deployment of the resource. On Azure, a model is called by its deployment's name, so an agent's file names a deployment: `model: azure/gpt5-prod`.



Name a deployment after its model, such as `gpt-5`, and Inframan prices it at OpenAI's list price. Any other name needs a price of the connection's own. See [Prices](https://getinframan.online/docs/agents/connect-a-model/#prices).

## Connect an OpenAI-compatible endpoint

Choose **An OpenAI-compatible endpoint** for any provider whose API is OpenAI's, or for a model server you run, such as vLLM, Ollama or LM Studio.

  * **Base URL** : the endpoint's API, with its version, such as `https://api.together.xyz/v1`. A public endpoint is `https://` on a public name. The gateway calls it at a public address alone, so a name can't point it into your network.
  * **A model server in your cluster** : `http://<service>.<namespace>.svc.cluster.local:<port>/v1`, such as `http://vllm.models.svc.cluster.local:8000/v1`. This is the one address the gateway calls inside the cluster. It must be a Service in a namespace of its own, never one of the platform's.
  * **API** : most endpoints speak **Chat Completions** , the default. Choose **Responses** for one that speaks OpenAI's newer API.
  * **Key** : the secret that holds the endpoint's key, or **None** for an endpoint that takes no key.
  * **Test model** : a model the endpoint serves.
  * **Prices** for its models. See [Prices](https://getinframan.online/docs/agents/connect-a-model/#prices).




    agent:
      model: local/qwen3-32b


An agent needs a model that calls tools. A model that can't still answers, but can't read its knowledge or use its tools.

## Connect Google's Gemini API

**Add the key as an infrastructure secret**

Create a key in Google AI Studio, then open the infrastructure's **Settings** , select **Secrets** , and add a secret whose value is the key. A key of a project of its own keeps your agents' spend apart.

[![The infrastructure's Secrets settings with a new secret GEMINI_API_KEY: its name, its value and Save boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-11.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-11.webp)The infrastructure's Secrets settings with a new secret GEMINI_API_KEY: its name, its value and Save boxed

**Name the secret in the connection**

On the **Model connections** card, click **Connect a model** or **Add a connection** , choose **Google's Gemini API** , and pick the secret. Its name is `gemini` unless you give another.

[![A new connection with How the gateway authenticates set to Google's Gemini API and Infrastructure secret holding the key boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-12.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-12.webp)A new connection with How the gateway authenticates set to Google's Gemini API and Infrastructure secret holding the key boxed

**Save and test**

Click **Save connection** , then **Test**. The test asks `gemini-3.5-flash-lite` for a few tokens unless you name another **Test model**.

[![The Gemini API connection form with Save connection and the Test model field boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-13.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-13.webp)The Gemini API connection form with Save connection and the Test model field boxed

An agent then names a Gemini model with the connection's name:


    agent:
      model: gemini/gemini-3.8-flash


The gateway calls the Gemini API's `generateContent` and `streamGenerateContent` at `generativelanguage.googleapis.com`, with the key in Google's own header.

## Connect Google Vertex AI

For an infrastructure on Google Cloud. Anthropic's and Google's models are called in the infrastructure's own project, and the calls are on that project's bill.

The agent gateway calls Vertex AI as a Google service account of yours, which only the gateway's pods can act as. You create it: Inframan isn't granted anything that creates service accounts. No key exists anywhere.

**Open the connection form**

On the **Model connections** card, click **Connect a model** or **Add a connection** , and choose **Google Vertex AI**.

[![A new connection with How the gateway authenticates set to Google Vertex AI, boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-14.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-14.webp)A new connection with How the gateway authenticates set to Google Vertex AI, boxed

**Run the setup in your project**

The card shows one script, with **Copy script** and a link to **Cloud Shell**. Run it once in the infrastructure's project. **Show the steps** explains each command. It:

  1. Turns on the Vertex AI API, `aiplatform.googleapis.com`.
  2. Creates the service account `im-agents-<first 8 characters of the infrastructure's ID>`.
  3. Grants it `roles/aiplatform.user` on the project, which is what calling a model needs.
  4. Lets the agent gateway's Kubernetes service account, `agent-gateway` in `inframan-agents`, act as it through Workload Identity. No other pod can.



The script is safe to run again.

[![The Vertex AI setup panel with its script, Copy script and the Cloud Shell link boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-15.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-15.webp)The Vertex AI setup panel with its script, Copy script and the Cloud Shell link boxed

**Enable Anthropic's models**

Google's models are offered to every project with the Vertex AI API on. Anthropic's, and partners' open models such as DeepSeek's, are enabled first: click **Open Model Garden** and enable each one your agents name. A model that isn't enabled answers a call with an error that says so.

[![The Vertex AI connection form with Open Model Garden boxed under Enable the models you use](https://getinframan.online/assets/docs/steps/agents-connect-a-model-16.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-16.webp)The Vertex AI connection form with Open Model Garden boxed under Enable the models you use

**Choose where the model is called**

Field| What to enter
---|---
**Project**|  Shown, not asked for. It's the infrastructure's own project.
**Location**|  A Vertex AI location: `global` (the default), a multi-region (`us`, `eu`), or a region such as `us-central1` or `us-east5`. Every model your agents name must be offered there.
**Test model**|  Optional. The model **Test** calls. Leave it empty for `gemini-3.5-flash-lite`.

[![Where the model is called: the project shown, the Location set to us-east5 and the Test model field boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-17.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-17.webp)Where the model is called: the project shown, the Location set to us-east5 and the Test model field boxed

**Save and test**

Click **Save connection**. Saving applies the Agents app again: Inframan reads the service account and its two grants back from your project, binds the gateway to it, and restarts the gateway's pods. Once the app is ready, click **Test**.

If the script hasn't been run, the apply fails and the Agents app's page says what's missing. Run the script, then save the connection again.

[![The bottom of the Vertex AI connection form, below the note that saving reconciles Agents, with Save connection boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-18.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-18.webp)The bottom of the Vertex AI connection form, below the note that saving reconciles Agents, with Save connection boxed

An agent names a model with the connection's name. An alias is called as Vertex AI writes Anthropic's model, which is Anthropic's own ID, such as `claude-opus-5-5`:


    agent:
      model: vertex/opus



    agent:
      model: vertex/gemini-3.8-flash


### A partner's open model through Vertex AI

Vertex AI also serves open models from other publishers, such as DeepSeek's, as an API. Write one as `<publisher>/<model>`, exactly as its Model Garden card names it: for DeepSeek V4.1 Flash, `deepseek-ai/deepseek-v4.1-flash-maas`. Use it as the connection's **Test model** to test it, and in an agent's file after the connection's name:


    agent:
      model: vertex/deepseek-ai/deepseek-v4.1-flash-maas


The gateway calls it at Vertex AI's OpenAI-compatible endpoint, as the same service account, in the connection's project and location, on your Google Cloud bill. Set the connection's **Location** to one the model's card lists; DeepSeek V4.1 Flash is served at `global`. Inframan ships no price for a partner's model, so give the connection its own price for it, by its ID or by its publisher (`deepseek-ai/*`): until then, a release of an agent on it is refused with `MODEL_PRICE_UNKNOWN`.

## Connect Amazon Bedrock

For an infrastructure on AWS. Anthropic's models are called in the infrastructure's own AWS account, and the calls are on that account's bill.

The agent gateway calls Bedrock as an IAM role of yours, which only the gateway's pods in this cluster can take, through EKS Pod Identity. You create it: Inframan isn't granted anything that creates roles. No key exists anywhere.

**Open the connection form**

On the **Model connections** card, click **Connect a model** or **Add a connection** , and choose **Amazon Bedrock**.

[![The Agents app's Model connections card with Add a connection boxed](https://getinframan.online/assets/docs/steps/agents-connect-a-model-19.webp)](https://getinframan.online/assets/docs/steps/agents-connect-a-model-19.webp)The Agents app's Model connections card with Add a connection boxed

**Run the setup in your account**

The card shows one script, with **Copy script** and a link to **AWS CloudShell**. Run it once in the infrastructure's account. It:

  1. Creates the role `inframan-<first 8 characters of the infrastructure's ID>-agents`. Its trust admits only EKS Pod Identity, for the `agent-gateway` service account in the `inframan-agents` namespace of this cluster.
  2. Gives it an inline policy with `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` on Anthropic's models and their cross-region inference profiles, and nothing else. Bedrock's Converse API, which the agent runtime calls, takes the same two.



The script is safe to run again. It resets the role's trust each time.

**Enable the models you use**

Click **Open the Bedrock model catalog** , select an Anthropic model and submit the use case form, once for the account. A model the account has no access to answers a call with an error that says so.

**Choose where the model is called**

Field| What to enter
---|---
**Region**|  The AWS region Bedrock is called in. It starts at the infrastructure's own region.
**Test model**|  Optional. The model **Test** calls, as Bedrock writes it. The default is the United States' inference profile, `us.anthropic.claude-haiku-4-5-20251001-v1:0`. In another geography, name its profile, such as `eu.anthropic.…`.

**Save and test**

Click **Save connection**. Saving applies the Agents app again: Inframan reads the role's trust back, hands the role to the gateway's service account, and restarts the gateway's pods, which take the role as they start. Once the app is ready, click **Test**.

If the script hasn't been run, the apply fails and the Agents app's page says what's missing. Run the script, then save the connection again.

An agent names a model with the connection's name. An alias is called as Bedrock writes Anthropic's model, `anthropic.` before its ID, such as `anthropic.claude-opus-5-5`. To route through a cross-region inference profile, name it, such as `global.anthropic.claude-opus-5-5`: the model is called as the file writes it.


    agent:
      model: bedrock/global.anthropic.claude-opus-5-5


### Good to know about a cloud connection

  * **One location for every agent.** Each call goes to the connection's location or region, whatever model it's for.
  * **Application inference profiles aren't supported on Bedrock.** A call names an Anthropic model or one of its cross-region inference profiles, so the gateway can tell which model an agent is calling.
  * **Budgets count at list prices,** or at the connection's own where it gives them. See [Prices](https://getinframan.online/docs/agents/connect-a-model/#prices).



## Prices

An agent's [budgets](https://getinframan.online/docs/agents/security-and-budgets/#budgets) are held to what each model call costs, so every model an agent calls has a price:

  * **Inframan's list prices.** Inframan ships Anthropic's, OpenAI's and the Gemini API's published list prices, and prices a call of one of their models at them. Where a provider publishes a price change from a date, as Google does for several Gemini models, the new price is charged from that date. A call through Vertex AI or Bedrock is priced at the model's list price: Anthropic's for Anthropic's models, the Gemini API's for Google's. On a Vertex AI connection, give your cloud's own where it differs: your cloud's bill is the authority on what it charged.
  * **The connection's own prices.** On the connection's form, under **Prices** , give a model's price in dollars a million tokens: input, cached input and output. Every provider's form has **Prices** but Anthropic's and Amazon Bedrock's, whose models are Anthropic's alone. A model ending in `*` prices every model that begins so, such as `llama-3*`. A connection's own price comes before the list price, for a discount or a model the list doesn't have yet. Give `0` for a model that costs nothing, such as one you host.



A model of Anthropic's that the list doesn't have yet is counted at Anthropic's highest rates. A model of any other provider that neither prices refuses the agent's release with `MODEL_PRICE_UNKNOWN`: nothing would bound what it costs. Give the connection a price for it, then release again.

## Several connections

An infrastructure keeps up to eight connections: Anthropic for some agents and OpenAI for others, a model server of your own beside them, or two workspaces of one Anthropic organization with spend limits of their own.

  * **A name.** Lower-case letters, digits and hyphens, 32 at most. It's what an agent's file writes before its model, and it can't change once the connection is made.
  * **A default.** The infrastructure's first connection is its default. Click **Make default** on another to change it.
  * **A default model.** Optional. It's the model an agent gets when its file names none and this is the default connection. Left empty, that model is `opus` on a connection that serves Anthropic's models. On any other, an agent whose file names no model is refused with `AGENT_MODEL_CONNECTION`.



An agent's file names its connection with its model:


    agent:
      model: team-b/sonnet      # <connection>/<model>


  * `<connection>/<model>` is called through that connection. The model is its ID as the provider writes it.
  * An alias or a `claude-` model ID written alone, such as `model: opus`, is called through the default connection where that serves Anthropic's models, and otherwise through the infrastructure's one connection that does.
  * Any other model names its connection: `model: gpt-5` alone is refused when the file is read.
  * A file that names no model is given the default connection's default model.



An agent is held to the connection its release chose. It can't call through another one, and it keeps its connection until its next release, so changing the default moves an agent only when it's released again. A release whose file names a connection the infrastructure doesn't have is refused with `AGENT_MODEL_CONNECTION`, naming the connections it has.

Each connection on the card lists the agents that use it.

## Test the connection

**Test** on a connection has the gateway authenticate once and make one small call to its test model, through that connection. It costs a fraction of a cent, on the account the connection calls. The result stays with the connection, with when it was run and by whom.

When it fails, the card says where it stopped, what the provider answered, and where to look next:

The card says| What it means
---|---
**The agent gateway could not be asked**|  The gateway isn't installed or none of its pods is ready. Check that the Agents app is ready on the infrastructure.
**The gateway has no connection to use**|  No connection is set, or the gateway hasn't read this one yet. A new connection reaches the gateway within about half a minute.
**Anthropic refused the cluster's token**|  The federation rule doesn't match what the cluster presents. It's nearly always the rule's issuer type or URL, its namespace and service account, or its audience. Anthropic's answer says only that authentication failed. The reason is in the authentication history in Anthropic's console, which the card links as **Open Anthropic's authentication history**.
**The model call failed**|  The gateway authenticated, but the model call was refused. With an API key, check the key and the secret that holds it. With federation, check the rule's scope and that its workspace is allowed the model. If the provider was limiting or overloaded, the connection works: test again later.

A connection can be tested once the Agents app is ready.

## Change or remove a connection

Click **Change** on a connection. Its name stays; everything else can change. A federation connection takes effect within about half a minute.

Click **Remove** to remove one. Two things hold a removal:

  * **An agent uses it.** Point each agent at another connection in its `inframan.yaml`, or an agent deployment's manifest, and release it first. The card names the agents.
  * **It's the default and there are others.** Make another connection the default first.



Saving or removing an API key connection also applies the Agents app again, so the infrastructure must be awake and the app not in the middle of another change. The gateway's secret is rewritten, and its pods pick it up without a restart. Removing a connection leaves the infrastructure secret that held its key as it is.

Setting, changing and removing connections, and choosing the default, are an Admin's, in the console.

## What the agents spent

The bottom of the card says what the infrastructure's agents spent this month, for example "This infrastructure's 3 agents spent $41.20 this month.", with a link to **See its agents**. Every agent calls its model through one of these connections, so this is what they cost together, at the prices above. Months are counted in UTC.

## Uninstall

Uninstalling the Agents app is refused while any deployment on the infrastructure has an agent. Delete each agent from its deployment with **Delete…** , delete or deactivate each agent deployment, or deactivate the deployment an agent is part of, then uninstall. Taking an agent out of `inframan.yaml` doesn't delete it: the release stops instead. See [Deleting resources](https://getinframan.online/docs/deploy/deleting-resources/).

## With an AI assistant

A connected assistant can read the infrastructure's connections, which agents use each, and the values to enter in Anthropic's console, and it can test a connection. It can't install the Agents app, or set, remove or choose a connection: those are yours, in the console.
