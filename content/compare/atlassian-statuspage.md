+++
title = "yasp vs Atlassian Statuspage"
description = "A self-hosted alternative to Atlassian Statuspage: incidents, subscribers, private and per-audience pages, plus built-in monitoring, on your own server."
date = 2026-11-30
weight = 2
[extra]
them = "Atlassian Statuspage"
colour = "w"
+++

## In short

Atlassian Statuspage is the hosted standard for incident communication: components,
incidents, maintenance and subscribers, run by Atlassian. yasp covers the same ground and
adds monitoring, so the page can update itself. The big difference is where it runs: **yasp
runs on your server, and has no per-page, per-subscriber or per-audience pricing**.

## Side by side

| | yasp | Atlassian Statuspage |
|---|---|---|
| Where it runs | Your server | Atlassian's cloud |
| Price | Free, open source | Free plan; paid plans per page and subscribers |
| Built-in monitoring | 12 monitor types, remote probes | No; integrations with monitoring tools drive components |
| Incidents and maintenance | Yes, with templates, recurring windows and postmortems | Yes |
| Subscribers | Email, browser push, Slack, Teams, webhook | Email, SMS, Slack, Teams, webhook |
| Private pages | SSO groups, emailed links, shared password, IP allowlist | Paid plans |
| Per-audience components | Yes, included | Audience-specific pages, from $300 a month |
| Several pages | As many as you like, each with its own domain | Paid per page |
| Team sign-in | OIDC, SAML, email links; SCIM | Atlassian accounts; SSO with Atlassian Guard |
| Public JSON API | Statuspage-compatible `/api/v2` | `/api/v2` |
| Your data | In your database | In Atlassian's |

## Where yasp is the better fit

- **Cost doesn't grow with you.** More pages, private pages, audiences and subscribers
  don't move a price tier.
- **The page follows reality.** Monitors drive components directly, from several
  locations, and can open incidents for you, without a separate monitoring product.
- **Your data stays with you**: subscribers' email addresses, incident history, who changed
  what.
- **Compliance on your terms.** Run it in your own region and network, behind your own
  identity provider.

## Where Statuspage is the better fit

- **Nothing to run.** Atlassian handles hosting, upgrades, scaling and uptime.
- **SMS to subscribers.** yasp doesn't send SMS.
- **You're already deep in Atlassian:** Opsgenie, Jira Service Management and Confluence
  connect directly.

## Switching from Statuspage

1. **Subscribers:** export them from Statuspage as CSV and import the file under
   **Subscribers → Import** in yasp. Tick that they already confirmed if they did.
2. **Components and groups:** recreate them, then link each to the monitors that should
   drive it. [Status pages](@/docs/status-pages.md) explains the options.
3. **Anything that reads your status:** yasp serves Statuspage's public `/api/v2` JSON,
   so widgets and scripts that read `summary.json` or `status.json` keep working against
   your yasp address.
4. **Your domain:** point `status.yourcompany.com` at yasp; it gets its own certificate.
   See [HTTPS and custom domains](@/docs/https.md).

## Questions

**What happens if my server goes down?** Keep a static copy of your status page in
S3-compatible storage, which stays up when yasp doesn't, and run a standby on Postgres for
failover. See [high availability](@/docs/high-availability.md).

**Can customers have their own private page?** Yes: a page limited to their SSO group, a
list of email addresses or domains, a shared password, or their office network.
