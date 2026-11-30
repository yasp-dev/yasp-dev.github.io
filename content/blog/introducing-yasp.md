+++
title = "Introducing yasp: status pages and uptime monitoring in one binary"
description = "Why we built yet another status page, what it does differently, and what's in the first releases."
date = 2026-11-30
[extra]
colour = "o"
+++

There are good uptime monitors you can host yourself, and good status page products you
can pay for. What we couldn't find was one tool, on our own server, that handles the whole
arc of an outage: noticing it, being sure it's real, saying so in public, telling the people
who care, and writing it up afterwards. So we built **yasp**, Yet Another Status Page.

## What it does

yasp checks your services from one place or many, turns the results into the status of the
components your users recognise ("API", "Website", "Payments"), and shows them on a status
page. When something breaks, it can draft or publish an incident, notify subscribers by
email, Slack, Teams, browser push or webhook, and page whoever is on call. When it's fixed,
the incident resolves itself, and you write the postmortem on the page people already
looked at.

All of that is one Rust binary with a SQLite file or a Postgres database. No runtime to
install, no queue or cache to run next to it. On our demo server it uses about 29 MB of
memory.

## What's different

**It checks before it shouts.** A failure from one probe doesn't change anything on its
own. Flap damping waits out blips, and with several probes a failure counts once they agree,
so one bad network path doesn't put "Major outage" in front of your customers.

**Probes go where your services are.** `yasp-probe` is a small static binary that only
connects out. Put one in another region to see what your users see, or inside a LAN,
WireGuard, Tailscale or NetBird network to check what your server can't reach.

**Pages for every audience.** A public page, and private ones for a customer or an
internal team, behind their SSO group, an emailed sign-in link, a shared password, or their
office network.

**It's built for teams.** Sign in with OpenID Connect, SAML or email links, map your
identity provider's groups to roles, provision with SCIM, and see every change in the audit
log. Alerts from Prometheus Alertmanager, Grafana, Datadog, New Relic and CloudWatch can
drive components too.

**Public pages are quiet.** They're rendered on the server, work without JavaScript, set
no cookies and load nothing from anyone else.

## Try it

The [live demo](https://yasp.akshit.me) is a read-only yasp you can click through: the
status page and the whole dashboard behind it. When you're ready, [getting
started](@/docs/getting-started.md) takes about fifteen minutes.

yasp is open source under the Apache License 2.0. It's young, so if something doesn't work
the way you expect, [open an issue](https://github.com/yasp-dev/yasp/issues). We read them
all.
