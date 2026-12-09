# Licensing

Inframan's own code runs on your instance under a license. This is what a license is, how it renews, and what happens to a managed instance without one.

[Read on the web](https://getinframan.online/docs/secure/licensing/)

Inframan's own code — the control plane that builds, deploys, heals and observes — runs on your instance under a **license** that Inframan signs. Your own services, the open-source components you install (PostgreSQL, Redis, and the rest) and all of their data are **not** licensed by Inframan and keep running regardless.

## How it renews

A managed instance renews its license automatically — there is nothing to set up and nothing to carry by hand. The license is short-lived and renewed often, so a healthy, paid-up instance always holds one with nearly its whole window left. You can see its state any time in the console, under **Settings → Organization → License** : whether it is valid, when it last renewed, and when Inframan's code would stop if it could not renew.

## What happens without one

If an instance cannot hold a valid license — the subscription lapses, it is suspended, or a copy is run somewhere it was not issued for — everything keeps working for a **grace window of up to 7 days**. During that window the console shows a banner with the date, and the organization's owners are emailed.

If the window closes with no valid license, **Inframan's own code stops for that instance** : new deployments, builds, agents and the console's actions are refused with a clear message, and the platform's background work pauses. What keeps running, untouched:

  * your own services keep serving the traffic already routed to them;
  * the open-source components (databases, caches) and their data keep running — nothing is deleted, scaled down or changed;
  * anything already asleep stays asleep.



Nothing is handed over or torn down. The warnings beforehand say exactly what will keep running without Inframan.

## Getting back

Once the license is set right, everything comes back on its own within a minute or two: the console returns, deployments and builds work again, and the platform's background work resumes where it stood. An administrator can press **Renew now** on the License page to pick up a restored license at once instead of waiting for the next automatic check — a lapsed or suspended license is set right by Inframan, not from the console.
