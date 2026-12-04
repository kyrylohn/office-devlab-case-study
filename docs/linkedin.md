# LinkedIn: Projects section

**Name:** Office Dev Lab: self-hosted infrastructure for an outsourcing company
**Dates:** Sep 2023 – Jul 2024 (Custom Solutions)
**Skills:** VMware ESXi · Uptime Kuma · Discord · Kubernetes · GitLab CI/CD · HashiCorp Vault · MinIO · Grafana · MikroTik · Home Assistant · Docker · Portainer

**Description (EN):**
Designed, built and ran the on-prem dev platform in the company office, from bare hardware to team services.
A Huawei rack server with VMware ESXi hosted Jira, Confluence, GitLab CE (CI/CD per project), Nextcloud,
a Kubernetes cluster (developer access through Lens with per-project RBAC, Grafana dashboards),
HashiCorp Vault, MinIO and Portainer, plus a separate set of dev and test VMs for every client project.
Each project had its own Discord channel with deploy results, errors and status from GitLab CI/CD, GitLab integrations and Uptime Kuma.
MikroTik handled internet, firewall and OpenVPN for remote developers; during blackouts caused by Russian strikes on the power grid, an EcoFlow DELTA 2 held the server and network until the generators started;
an Ajax alarm protected the office. At night Home Assistant shut the server down safely through its iBMC and brought it back remotely or when power returned. It also combined the office systems in one menu.
Tested projects were then handed over as turnkey production on AWS, Azure or GCP (Terraform, Helm, Argo CD).
Write-up and architecture: github.com/kyrylohn/office-devlab-case-study

**Опис (UA):**
Спроєктував, побудував і підтримував власну dev-платформу в офісі компанії: від заліза до сервісів для команди.
На сервері Huawei з VMware ESXi працювали Jira, Confluence, GitLab CE (CI/CD для кожного проєкту), Nextcloud,
кластер Kubernetes (доступ розробників через Lens з RBAC по проєктах, дашборди Grafana),
HashiCorp Vault, MinIO і Portainer, а також окремі dev- і test-VM під кожен клієнтський проєкт.
Для кожного проєкту — окремий канал у Discord з результатами деплоїв, помилками й статусами з GitLab CI/CD, інтеграцій GitLab і Uptime Kuma.
MikroTik відповідав за інтернет, firewall і OpenVPN для віддалених розробників; під час відключень через російські удари по енергосистемі EcoFlow DELTA 2 тримав сервер і мережу до запуску генераторів;
Ajax охороняв офіс. Вночі Home Assistant коректно вимикав сервер через iBMC і вмикав його віддалено або з подачею живлення; також він зводив системи офісу в одне зручне меню.
Після тестування проєкти передавались «під ключ» у продакшн на AWS, Azure або GCP (Terraform, Helm, Argo CD).
