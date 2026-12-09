# Troubleshooting

Diagnose cloud provisioning, IAM, failed builds, OOMKills, domains, TLS, and API errors before escalating an Inframan issue.

[Read on the web](https://getinframan.online/docs/troubleshooting/)

Record the instance and environment, the failed step and the time it first went wrong. For a release, capture its revision and commit. Use that evidence to choose a starting point.

## Provisioning and IAM

If a cloud account fails to connect, compare the identity you configured with the one shown in the console. Verify that the deployment is using the intended account or project and that the generated setup completed. Inspect the failing provider operation before broadening permissions. See [Connect cloud accounts](https://getinframan.online/docs/provision/cloud-accounts/), [Cloud permissions](https://getinframan.online/docs/provision/permissions/) and [Cloud quotas](https://getinframan.online/docs/provision/quotas/).

## Build failures and OOMKills

Start at the first failed build step. If the image built and the container later restarted, compare its termination reason, memory limit and recent application logs with the last healthy revision. A build can fail in the image builder while a running pod can be killed by its runtime memory limit. Check [build settings](https://getinframan.online/docs/deploy/builds/), [service resources](https://getinframan.online/docs/deploy/services/) and the [restart checklist](https://getinframan.online/docs/monitor/troubleshooting/#restarts).

## Domains and TLS

Check the address type, whether the service is public, and the current revision’s readiness. For a custom hostname, compare the DNS record with the target the console gives you and inspect the certificate state. For an automatic address, confirm `auto_domain: true` and the instance’s certificate readiness. See [Domains and certificates](https://getinframan.online/docs/deploy/domains/).

## API errors

Capture the HTTP status and the exact error reported by the API or SDK. A `401` points to authentication, while a `403` calls for checking the role required by the operation and the scope of the caller. Before retrying, confirm the operation is safe to repeat and follow any retry guidance in the response. See [SDK errors and retries](https://getinframan.online/docs/get-started/sdk/#errors-and-retries) and the [API reference](https://getinframan.online/docs/api/).

## Prepare a support report

Include the failed step, approximate time with time zone, revision, relevant error and steps already attempted. Remove secrets and customer data before sharing. For issues that include sensitive security information, use the [security contact](https://getinframan.online/trust/).
