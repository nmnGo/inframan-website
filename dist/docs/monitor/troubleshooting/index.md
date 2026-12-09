# Troubleshoot a failed release

Find the first failing build step, check service readiness and decide when to restore traffic to an earlier revision.

[Read on the web](https://getinframan.online/docs/monitor/troubleshooting/)

Start with the environment, revision and time of the failure. A build failure, a running service that cannot receive traffic, and a problem inside a healthy container leave evidence in different places.

## The build stopped before deployment

Open the release and find the first failed pipeline step. Check the commit, build context and error in that step’s logs. A later skipped step is a consequence of the failure. [Inspect a build](https://getinframan.online/docs/deploy/builds/).

## The release exists but requests fail

Confirm which revision is receiving traffic. Check the service port and the readiness of its pods, then look at application logs around the first failed request. If an older revision was healthy, review its compatibility with the current database before moving traffic back. [Inspect revisions and traffic](https://getinframan.online/docs/deploy/revisions/).

## A new web service has no public address

Check whether the service uses a custom domain or an automatic HTTPS address. An automatic address requires an eligible public service, the setting enabled, and the instance certificate ready. For a private service, use its internal connection path. [Check address requirements](https://getinframan.online/docs/deploy/domains/#automatic-addresses).

## The application keeps restarting

Compare the last working revision with the current configuration. Check the termination reason, memory limit and application logs before increasing resources. For an application fault, assign an owner on your team. [Find the relevant logs](https://getinframan.online/docs/monitor/logs/).
