+++
title = "yasp vs Gatus"
description = "Gatus is a developer-focused health dashboard configured in YAML. yasp adds incidents, subscribers, private pages, remote probes and a dashboard for your team."
date = 2026-11-30
weight = 3
[extra]
them = "Gatus"
colour = "d"
+++

## In short

Gatus is a lean, developer-oriented health dashboard: you describe endpoints and the
conditions they must meet in a YAML file, and Gatus checks them and alerts you. yasp is a
status page and incident tool with monitoring built in, configured from a dashboard, the
API or Terraform. **Choose Gatus to watch endpoints from config in Git; choose yasp to
communicate incidents to the people who depend on you.**

## Side by side

| | yasp | Gatus |
|---|---|---|
| Built with | Rust, one static binary | Go, one binary |
| Configured with | Web dashboard, REST API, Terraform | A YAML file |
| Storage | SQLite or Postgres | Memory, SQLite or Postgres |
| Checks | 12 monitor types | HTTP, TCP, UDP, ICMP, DNS, SSH, STARTTLS, TLS, WebSocket, gRPC, with conditions on status, body and response time |
| Checks from several locations | Remote probes, including inside private networks | From where it runs; results can be pushed in from elsewhere |
| Incidents | Timelines, updates, postmortems, automatic incidents | Announcements |
| Subscribers | Email, browser push, Slack, Teams, webhook | No |
| Private pages | Per page: SSO groups, emailed links, password, IP allowlist | The whole instance behind OIDC or basic auth |
| Team sign-in and roles | OIDC, SAML, SCIM, roles, audit log | OIDC, no roles |
| Licence | Apache-2.0 | Apache-2.0 |

## Where yasp is the better fit

- **Incidents are a first-class thing**: declare one, post updates, notify subscribers,
  write the postmortem.
- **Several audiences**: a public page, plus private pages for customers or internal teams.
- **Changes without a deploy.** Whoever is on call can update the page from the dashboard
  or their phone.

## Where Gatus is the better fit

- **Config as code from day one.** One YAML file in Git is the whole setup. (yasp gets
  there with its [Terraform provider](@/docs/api.md), or config export and import.)
- **Expressive conditions**: assertions on response bodies, JSON paths, certificate
  expiry and response time in one place.
- **More protocols**: UDP, SSH, WebSocket and gRPC checks.

## Switching from Gatus

Describe your endpoints as yasp monitors, by hand or with Terraform. Body checks map to an
HTTP monitor's expected text; response-time conditions to its thresholds. Then link the
monitors to components for the status page.
