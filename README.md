# Office dev lab: self-hosted infrastructure case study

<p align="center"><img src="docs/architecture.png" alt="Architecture: a MikroTik router, an EcoFlow DELTA 2 as UPS and an Ajax alarm in the office, combined in one Home Assistant menu that also powers the server on and off through iBMC; developers connect over OpenVPN on the MikroTik; a Huawei rack server running VMware ESXi with Jira, Confluence, GitLab CE, Nextcloud, a Kubernetes cluster, Portainer, Vault, MinIO, Grafana, Uptime Kuma, Lens access and per-project dev VMs; deploy results, errors and status go to a Discord channel per project outside the server; client production handed over on AWS, Azure or GCP" width="100%"></p>

A sanitized write-up of the on-prem infrastructure I built and ran in the office of an outsourcing
software company with fintech and blockchain clients in Ukraine (Sep 2023 – Jul 2024). I was the only DevOps
engineer in the company. Many client projects came and went, but this lab was the one project that
ran for my whole time there: every client project was developed and tested on it before going to production.
This was during Russia's full-scale war against Ukraine: Russian strikes on power plants caused scheduled and
emergency blackouts, so the lab had to survive regular power cuts. Names, hostnames and addresses are removed.

**My role:** designed and built the lab from bare hardware, then ran it: network, power, security,
virtualization, team tools, the Kubernetes cluster and dev environments for each client project.

## Results

- One self-hosted platform for the whole development team: tasks, docs, code, CI/CD, files, secrets and storage.
- A separate set of dev and test VMs for every client project, emulating that client's production.
- A Kubernetes cluster for staging client apps, with per-project access for developers.
- The lab survived regular blackouts caused by Russian strikes on the power grid: during the day the UPS carried the server and network until the office generators started; at night the server was shut down and started again safely.
- Safe server power-on and shutdown, plus network, power and alarm state, in one Home Assistant menu.
- Every project had its own Discord channel with deploy results, errors and service status, so the team saw problems without opening any dashboard.

## Architecture

### Office: network, power and security

- **MikroTik** is the router and firewall: internet uplink, NAT, and an **OpenVPN** server for developers working remotely. All access to the lab goes through it.
- An **EcoFlow DELTA 2** power station works as the UPS for the server and network gear. During the day its job was to hold the load until the office generators started, so a blackout did not interrupt the team.
- An **Ajax** alarm with door and motion sensors protects the office and the server.
- **Home Assistant** had two jobs:
  - **power the server on and off correctly** through the Huawei **iBMC** (the built-in management controller with KVM),
    so the server was shut down gracefully and started again. At night, when power went out on schedule or in an emergency,
    the server was shut down; it came back either remotely or automatically when power returned;
  - **one convenient menu for the office systems**: internet status from MikroTik, battery level and load from EcoFlow,
    alarm state from Ajax and server health. One screen answers "is everything OK in the office?".

### Compute: Huawei server with VMware ESXi

- A **Huawei rack server** with **VMware ESXi**. Every service below runs in its own VM.
- New VMs come from templates, so a new project gets its dev environment quickly.

### Team tools

- **Jira** for tasks and sprints, and **Confluence** for documentation, runbooks and client handover packages.
  Both were older self-hosted Server editions, but they did the job for task tracking and docs.
- **GitLab CE**: repositories and CI/CD with pipelines configured per project.
- **Nextcloud**: shared files for the team.

### Platform services

- **Kubernetes cluster** on VMs: staging for client applications before they moved to cloud production.
- **Portainer + Docker** for quick test containers that do not need the cluster.
- **HashiCorp Vault** for CI and environment secrets.
- **MinIO** as S3-compatible storage for build artifacts, backups and test data.

### Access, monitoring and alerts

- Developers work with the cluster through **Lens**, with **RBAC** limiting each person to their project's namespaces.
- **Grafana** dashboards for the cluster and the VMs.
- **Uptime Kuma** checks that services and per-project dev environments are up.
- Team communication ran in **Discord**, with a **separate channel for every project**. Notifications came from three sources:
  - **GitLab CI/CD** jobs posting deploy results: what was deployed, where, and whether it passed or failed;
  - **GitLab's built-in integrations** for pipeline and merge request events;
  - **Uptime Kuma** for status changes: a service down and back up.
- Remote access goes through OpenVPN on the MikroTik only.

### Per-project dev environments

- Every client project gets its own set of **dev and test VMs** that emulate the client's production stack.
- When development ends, the project is handed over as turnkey production on **AWS, Azure or GCP**
  (Terraform, Kubernetes, Helm, Argo CD), built from what had been tested in the lab.

## Trade-offs and what I would change

- **One physical server.** ESXi on a single host was cheap and simple, but the server was a single point of failure.
  I would add a second host (or a small cluster) and keep critical VMs replicated.
- **A power station as a UPS.** The EcoFlow bridged the gap until the generators started, and Home Assistant handled night shutdowns through iBMC.
  A rack UPS with NUT support would add a second, standard path for graceful shutdown that does not depend on Home Assistant.
- **OpenVPN.** It worked, but every developer needed a profile and certificate. Today I would use WireGuard or an identity-aware access proxy with SSO.
- **Old Jira and Confluence.** The Server editions reached end of support. Today I would move to Cloud or a self-hosted alternative.
- **VMs built by hand from templates.** Terraform for vSphere and Ansible for VM setup would make environments reproducible and reviewable.
- **Lab and office on one network.** I would put servers, office devices and the alarm and power gear into separate VLANs.
- **Alerts spread across three sources.** GitLab integrations, CI jobs and Uptime Kuma each posted in their own format. Today I would route alerts through one place (Alertmanager or Grafana alerting) with a shared message format and severity levels.
- **Backups.** MinIO lived on the same server it backed up. An off-site copy of critical data would close that gap.

## Repository contents

| Path | What it is |
|---|---|
| `docs/architecture.png` | the diagram above |
| `docs/architecture.svg` | the same diagram as SVG |
| `docs/gen.py` | script that generates the SVG (icons from [homarr-labs/dashboard-icons](https://github.com/homarr-labs/dashboard-icons)) |
| `docs/linkedin.md` | LinkedIn project description (EN/UA) |

No configuration from the real system is published here.

## License

Text and diagram: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Script: MIT.
