+++
title = "yasp vs Uptime Kuma"
description = "Uptime Kuma is a popular self-hosted monitor for one person. yasp adds incidents, subscribers, private pages, remote probes and team sign-in."
date = 2026-11-30
weight = 1
[extra]
them = "Uptime Kuma"
colour = "o"
+++

## In short

Uptime Kuma and yasp are both self-hosted and both monitor your services. They're built
for different jobs. **Uptime Kuma is a monitoring tool with a status page attached**,
designed around one person watching their own services. **yasp is a status page and
incident tool with monitoring built in**, designed for a team telling its users what's
going on.

If you only want to know when your homelab is down, Uptime Kuma is excellent and has a much
bigger community. If other people depend on your services and need to hear from you when
they break, that's what yasp is for.

## Side by side

| | yasp | Uptime Kuma |
|---|---|---|
| Built with | Rust, one static binary | Node.js |
| Database | SQLite or Postgres | SQLite or MariaDB (since 2.0) |
| Monitors | 12 types: HTTP, TCP, DNS, ping, TLS, databases, mail, processes, heartbeats, domain expiry, other status pages, alerts from your monitoring | Many types, including Docker containers, gRPC and game servers |
| Checks from several locations | Yes, with remote probes | No, from where it runs |
| Private networks | Outbound-only probes inside them | Only what the server itself can reach |
| Incidents | Timelines with updates, templates, postmortems, automatic incidents | A pinned message on a status page |
| Scheduled maintenance | Yes, including recurring windows | Yes |
| Subscribers | Email, browser push, Slack, Teams, webhook | No |
| Private status pages | SSO groups, emailed links, shared password, IP allowlist | No |
| Sign-in | OIDC, SAML, email links; roles; SCIM | One local account |
| Alert channels | 9, with escalation and on-call rotations | 90+ notification services |
| Audit log | Yes | No |
| High availability | Active/standby on Postgres | No |
| Licence | Apache-2.0 | MIT |

## Where yasp is the better fit

- **You talk to customers.** Incidents with a timeline of updates, subscribers who get
  them by email, Slack, Teams or push, and postmortems on the incident's own page.
- **More than one person runs it.** Sign in with your identity provider, map groups to
  roles, provision with SCIM, and see who changed what in the audit log.
- **You need to check from outside, or from inside.** Remote probes check from other
  regions, and from networks your server can't see, like a LAN, Tailscale or NetBird.
- **Some pages aren't public.** A page for one customer behind their SSO group, an emailed
  link, a password or their office network.

## Where Uptime Kuma is the better fit

- **More monitor types out of the box**, like Docker containers, gRPC and game servers.
- **Far more notification services.** If your alerts need to reach something unusual,
  Uptime Kuma probably supports it.
- **A big, mature community.** Years of answered questions, third-party add-ons and guides.
- **The simplest possible setup** for one person: one container, one account.

## Switching from Uptime Kuma

There's no importer yet. Recreate your monitors in the dashboard, or describe them once with
the [Terraform provider](@/docs/api.md) so they're in version control. Then link monitors
to components; the components are what your status page shows. Use **Test now** on each
monitor to check it works from the probe you picked before you rely on it.

## Questions

**Can I run both?** Yes. Some people keep Uptime Kuma for personal alerts and use yasp for
the public status page and incidents.

**Is yasp heavier?** On our demo server yasp uses about 29 MB of memory. It's one static
binary with no runtime to install.
