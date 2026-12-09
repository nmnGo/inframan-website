# The Go SDK

Call Inframan's API from Go with inframan-go: sign in as a person or a service account, and call any operation by name or through typed methods.

[Read on the web](https://getinframan.online/docs/get-started/sdk/)

`inframan-go` is Inframan's open-source client for Go, under the Apache 2.0 licence. It calls every operation the console, the CLI and AI assistants use, so you can build your own tools and platforms on Inframan: a program can make applications, release them, run agents and read logs as a [service account](https://getinframan.online/docs/secure/service-accounts/), with no key stored anywhere.

The client uses Go’s standard library. [Browse the Go SDK source on GitHub](https://github.com/inframan-tech/inframan-go).

## Install


    go get github.com/inframan-tech/inframan-go



    import inframan "github.com/inframan-tech/inframan-go"


## Make a client

A client calls one instance's API, at your console's address followed by `/api`:


    base := "https://inframan-1234abcd.console.inframan.cloud/api"
    instanceID := "1234abcd-…"

    c, err := inframan.New(base,
        inframan.WithInstance(instanceID),
        inframan.WithTokenSource(inframan.GoogleWorkloadIdentity(base, instanceID)))


Option| Does
---|---
`WithTokenSource(ts)`| Signs every request with the token `ts` gives.
`WithInstance(id)`| Names the instance every request is for, on a console that serves several.
`WithHTTPClient(h)`| Replaces the HTTP client, which times out after 60 seconds.
`WithUserAgent(ua)`| Names your program in the `User-Agent` header.

## Sign in as a service account

A program that runs as a verified service account's Google service account signs in with `GoogleWorkloadIdentity(base, instanceID)`. It asks the metadata server for an ID token for the audience `inframan:<instance ID>`, exchanges it for an Inframan token, keeps that until two minutes before it expires, and exchanges a new one after the API answers `401`. It fetches one token at a time, however many calls are waiting.

On GKE the workload's Kubernetes service account must be allowed to act as the Google one (Workload Identity), and on a Compute Engine VM the VM must run as it. A service that runs on Inframan has that from its [workload identity](https://getinframan.online/docs/secure/workload-identity/).

Where the ID token comes from elsewhere, pass your own source to `ServiceAccountExchange(base, instanceID, idTokens)`: any `TokenSource` that gives a Google ID token of the account, for the audience `inframan:<instance ID>`.

## Sign in as a person

For a script you run yourself, or a test, `StaticToken(token)` signs every request with one token. `inframan login --url <your console>` keeps yours in `~/.inframan/credentials.json`. It lasts 15 minutes, so a program that runs longer should sign in as a service account.


    c, err := inframan.New(base, inframan.WithTokenSource(inframan.StaticToken(token)))


A `TokenSource` is asked before every request, so one of your own can renew its token there:


    src := inframan.TokenFunc(func(ctx context.Context) (string, error) {
        return myTokens.Current(ctx)
    })


## Call an operation

Every operation has a name, the one an AI assistant knows it by. Call it with its arguments, and decode its answer into a value of yours:


    var app struct {
        Name     string `json:"name"`
        Status   string `json:"status"`
        Services []struct {
            Name string `json:"name"`
        } `json:"services"`
    }
    err := c.Call(ctx, "get_application", map[string]any{"application_id": id}, &app)


The client puts each argument where the operation reads it: in the path, the query or the body.

Each operation also has a method of its own, named for it in Go, with its arguments as a struct: required arguments as values, optional ones as pointers, and the values an argument takes as constants.


    err := c.GetApplication(ctx, inframan.GetApplicationParams{ApplicationID: id}, &app)


## Errors and retries

An answer that isn't `2xx` is an `*inframan.Error`, with the operation's name, the HTTP `Status`, the API's `Code` and `Message`, `RetryAfter` when the answer said to wait, and the answer's whole `Body`:


    switch {
    case inframan.StatusOf(err) == 404:
        // not there
    case inframan.CodeOf(err) == "service_account_scope":
        // an operation a service account may not call
    case err != nil:
        return err
    }


The client tries a call again when the API answers `429`, `502`, `503` or `504`, up to three times, waiting as long as `Retry-After` says. A call that changes something is tried again only on `429` and `503`, the answers that say the request was turned away, so a change is not made twice.

## The spec

The operations, their arguments and where each goes are the instance's capability spec, served without signing in:


    curl https://<your console>/api/v1/capabilities.json


It names each operation's method and path, its permission, whether it changes anything, and its parameters. Its `ETag` is the spec's hash, so a client can tell when it changed. The SDK's typed methods are generated from it; an operation your instance has and your SDK version doesn't can still be called by name, after `inframan.RegisterRoute` gives its route.

## Find an API operation

The [hosted API capabilities catalog](https://central.inframan.cloud/api/v1/capabilities.json) lists the operations exposed by that instance. For an integration, confirm the operation in the catalog of the instance you actually use. Authenticate using the method documented for your SDK and account.
