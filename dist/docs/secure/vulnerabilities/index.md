# Vulnerability scanning

Every release's image and repository scanned in your own cluster, release policies that refuse what you won't ship, fix pull requests, daily rescans of what runs, and signed images.

[Read on the web](https://getinframan.online/docs/secure/vulnerabilities/)

Every release scans what it deploys. Each service's image is listed package by package and matched against a vulnerability database, and the code it was built from is checked too. It all happens inside your cluster, by a **Trivy** server that the CI/CD platform app runs there, so neither your images nor your code leave your cloud account.

A scan only reports, unless the service's [policy](https://getinframan.online/docs/secure/vulnerabilities/#refuse-a-release) says what to refuse.

## What's scanned

What| What Trivy looks for
---|---
The image| Vulnerable operating-system packages and language packages, and secrets left in its files
The repository| The service's build context at the release's commit: the dependencies its lockfiles pin, secrets committed to Git, and misconfigured Dockerfiles, Kubernetes manifests, Terraform and Helm charts

A secret is reported by its rule, file and line. Its value is never stored or shown.

Each release shows a **Scan image** step after **Build image** , with its counts and a line for the repository. An image that can't be scanned, such as one built on a builder machine running an older version, says why on the step.

[![A release's run for one service: generate the pipeline, start a build server, clone, build, scan \(the image's and the repository's findings\), sign, deploy and wait for ready, each with its duration](https://getinframan.online/assets/docs/release-run.webp)](https://getinframan.online/assets/docs/release-run.webp)A release's run for one service: generate the pipeline, start a build server, clone, build, scan (the image's and the repository's findings), sign, deploy and wait for ready, each with its duration

## Read the findings

  * **A service's Vulnerabilities tab** lists the findings of the release that serves, or of another release you pick: the image's, then the repository's, with how to fix each kind.
  * The infrastructure's **Vulnerabilities** tab shows its counts, then each image running on it, grouped by who updates it:
    * **Applications:** your services. You fix them in their repositories and release.
    * **Platform:** Istio, Knative, the monitoring stack and the rest. Inframan updates these with its releases.
    * **Other workloads:** anything else running on the cluster.
  * A revision lists each service's counts. See [Revisions and traffic](https://getinframan.online/docs/deploy/revisions/).

[![A service's Vulnerabilities tab: the serving image, when it was scanned, and its findings with fixed versions](https://getinframan.online/assets/docs/service-vulnerabilities.webp)](https://getinframan.online/assets/docs/service-vulnerabilities.webp)A service's Vulnerabilities tab: the serving image, when it was scanned, and its findings with fixed versions [![Vulnerabilities for an infrastructure: critical, high and medium counts, and every image in use with its findings](https://getinframan.online/assets/docs/vulnerabilities.webp)](https://getinframan.online/assets/docs/vulnerabilities.webp)Vulnerabilities for an infrastructure: critical, high and medium counts, and every image in use with its findings [![One image's findings: each CVE with its package, the version installed and the version that fixes it](https://getinframan.online/assets/docs/vulnerability-image.webp)](https://getinframan.online/assets/docs/vulnerability-image.webp)One image's findings: each CVE with its package, the version installed and the version that fixes it

A release whose scan finds anything critical or high, or a secret, is noted on the application's **Activity** tab.

## Daily rescans

New advisories are published every day, so an image that was clean when it shipped may not stay clean. Once a day, each infrastructure lists every image its pods run, the platform's included, and matches them again against the newest database. An image it has never seen, such as one of another workload, is listed then.

When a rescan finds new critical or high findings in an image already in use, it's recorded on the application's **Activity** tab, or for a platform image on the instance's **Activity** tab. It isn't sent to a [notification channel](https://getinframan.online/docs/monitor/notifications/).

To check now, click **Rescan** on the infrastructure's Vulnerabilities page, an application's header or a service's Vulnerabilities tab. Developers and Admins can.

## Refuse a release

A service's `security:` block in `inframan.yaml` decides what its release refuses:


    services:
      api:
        port: 8080
        security:
          fail_on: high          # none (the default), critical, high, medium or low
          only_fixable: true     # the default: a finding with no fixed version never refuses
          secrets: block         # report (the default) or block
          require_scan: false    # true: refuse a release whose image couldn't be scanned
          repository: report     # report (the default) or enforce: the same rules over the repository's findings
          ignore:
            - id: CVE-2025-1234
              package: libxml2   # optional: only in this package
              reason: "reached only by the XML importer, which we don't ship"
              until: 2026-12-31  # required: the ignore stops applying after this day


A service with a policy that can refuse waits for its scan before it deploys. A refused release fails the **Scan image** step and the release with the findings that refused it, and traffic stays on the revision that serves. The image stays in the registry, so a release that only adds an ignore doesn't rebuild it.

  * An ignore needs a reason of at least 10 characters and an end date. It applies through that day, then counts again. A service lists up to 200.
  * An environment's `security` block is laid over the service's field by field. Its `ignore` list, if it has one, replaces the service's.
  * **Ignore…** on a finding in the Vulnerabilities tab writes the entry into the service's configuration pull request for you.



## Fix pull requests

On a finding with a fixed version, **Open fix PR** opens a pull request on the application's repository that moves the package to that version. **Fix everything fixable in** a manifest moves every fixable package of that file at once.

Kind| How it's fixed
---|---
Go modules| `go get` of the fixed version, then `go mod tidy`
npm| `package-lock.json` updated; a package another one pulls in is pinned through `overrides`
Poetry| `poetry add --lock` with the fixed version
pip requirements files| The version pinned or its lower bound raised. A file with hashes is refused.
Operating-system packages| **Move base image** : your Dockerfile's last `FROM` moved to the newest tag of the same line, for every fixable one at once

A language package is fixed in the manifest the repository's scan found it in. One found only in the image came with the base image, and its fix is refused with why.

Go, npm and Poetry fixes are worked out by a short-lived Job in your cluster. Where the infrastructure builds in its cluster, a new base image is scanned before it's proposed, and the pull request says what it clears and what it still has; otherwise it's proposed unscanned, and says so. yarn, pnpm and Pipenv aren't covered yet, and neither is a base image from a private registry.

Nothing is released until you merge.

## Signed images

After its scan, each image a release built is signed with a key that lives in your cloud account: Cloud KMS on Google Cloud, AWS KMS on AWS. The key is made once per infrastructure and never leaves the KMS. The signature is pushed beside the image in cosign's format, with no transparency log, and with it an attestation of the scan's counts, so `cosign verify` and `cosign verify-attestation` read both with the key's public half.

Signing never fails a release. Where it can't sign, such as a published image, or a cloud account that lacks the signing grants and needs [reconfiguring](https://getinframan.online/docs/provision/cloud-accounts/), the **Sign image** step says why. The grants are in the [permissions reference](https://getinframan.online/docs/provision/permissions/).

## With an AI assistant

A connected assistant can read a service's findings and an infrastructure's images, rescan, and open a fix pull request.

## What stays with you

Inframan finds and proposes. You decide what ships: merging a fix, setting a policy, accepting a finding for a while. Images of other workloads on your cluster, and images from private registries, are yours to keep current.
