#!/usr/bin/env python3
"""Generates architecture.svg for the office dev lab case study (icons embedded as data URIs)."""
import base64, pathlib

D = pathlib.Path(__file__).parent
W, H = 1600, 1020
BG, CARD, LINE, TXT, SUB = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
ACC = {"pub": "#f38020", "adm": "#f0605d", "int": "#58a6ff", "dat": "#3fb950", "obs": "#a371f7", "exp": "#d29922"}
DARK = {"mikrotik", "minio", "portainer", "vmware-esxi", "vmware", "linux"}
out = []; a = out.append


def icon(n):
    for ext, mime in (("svg", "image/svg+xml"), ("png", "image/png")):
        p = D / "icons" / f"{n}.{ext}"
        if p.exists():
            return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()
    raise FileNotFoundError(n)


def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")


def text(x, y, s, size=15, color=TXT, weight=400, anchor="start"):
    a(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>')


def box(x, y, w, h, stroke=LINE, fill=CARD, r=14, dash=None, sw=1.5):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def put_icon(n, x, y, s):
    if n in DARK:
        a(f'<rect x="{x - 3}" y="{y - 3}" width="{s + 6}" height="{s + 6}" rx="{s / 4}" fill="#e6edf3"/>')
    a(f'<image href="{icon(n)}" x="{x}" y="{y}" width="{s}" height="{s}"/>')


def node(x, y, w, h, ico, title, sub=None, sub2=None, accent=LINE, isz=40):
    box(x, y, w, h, stroke=accent)
    icons = ico if isinstance(ico, list) else [ico]
    ix, iy = x + 16, y + (h - isz) / 2
    if icons[0] == "terminal":
        terminal(ix, iy, isz)
    else:
        put_icon(icons[0], ix, iy, isz)
    if len(icons) > 1:
        bx, by = ix + isz - 12, iy + isz - 12
        a(f'<circle cx="{bx + 10}" cy="{by + 10}" r="13" fill="{CARD}" stroke="{LINE}"/>')
        a(f'<image href="{icon(icons[1])}" x="{bx}" y="{by}" width="20" height="20"/>')
    tx = x + 16 + isz + 18
    lines = [l for l in (sub, sub2) if l]
    ty = y + h / 2 - len(lines) * 9 + 5
    text(tx, ty, title, 16.5, TXT, 600)
    for i, l in enumerate(lines):
        text(tx, ty + 20 + i * 18, l, 13, SUB)


def terminal(x, y, s):
    a(f'<g transform="translate({x},{y}) scale({s / 44})" fill="none" stroke="{TXT}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
      '<rect x="3" y="6" width="38" height="32" rx="5"/><path d="M11 17l6 5-6 5M21 29h10"/></g>')


def glyph(x, y, kind, color):
    g = f'<g transform="translate({x},{y})" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
    if kind == "globe":
        g += '<circle cx="22" cy="22" r="18"/><ellipse cx="22" cy="22" rx="8" ry="18"/><path d="M4 22h36M7 12h30M7 32h30"/>'
    elif kind == "rss":
        g += '<path d="M8 8a28 28 0 0 1 28 28M8 18a18 18 0 0 1 18 18"/><circle cx="10" cy="34" r="3"/>'
    elif kind == "search":
        g += '<circle cx="19" cy="19" r="12"/><path d="M28 28l10 10"/><path d="M13 22l4-5 4 4 3-3"/>'
    elif kind == "tag":
        g += '<path d="M6 6h16l16 16-16 16L6 22z"/><circle cx="14" cy="14" r="3"/>'
    elif kind == "phone":
        g += '<rect x="11" y="3" width="22" height="38" rx="4"/><path d="M19 36h6"/><path d="M22 12l6 3v5c0 4-3 7-6 8-3-1-6-4-6-8v-5z"/>'
    elif kind == "battery":
        g += '<rect x="4" y="12" width="32" height="20" rx="3"/><path d="M36 18h4v8h-4"/><path d="M21 15l-5 8h7l-4 7"/>'
    elif kind == "shield":
        g += '<path d="M22 4l15 6v11c0 9-7 16-15 19C14 37 7 30 7 21V10z"/><path d="M15 22l5 5 9-10"/>'
    elif kind == "box":
        g += '<path d="M6 13l16-8 16 8v18l-16 8-16-8z"/><path d="M6 13l16 8 16-8M22 21v18"/>'
    else:
        g += '<rect x="7" y="8" width="30" height="21" rx="2"/><path d="M2 36h40l-4-7H6z"/>'
    a(g + "</g>")


def client(x, y, kind, title, sub, color):
    box(x, y, 220, 92, stroke=color)
    glyph(x + 16, y + 24, kind, color)
    text(x + 76, y + 42, title, 16.5, TXT, 600)
    text(x + 76, y + 63, sub, 13, SUB)


def arrow(d, color, label=None, lx=0, ly=0, dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    a(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.5" marker-end="url(#m-{color[1:]})"{ds}/>')
    if label:
        w = len(label) * 7.4 + 12
        a(f'<rect x="{lx - w / 2}" y="{ly - 14}" width="{w}" height="19" rx="5" fill="{BG}"/>')
        text(lx, ly, label, 12.5, color, 600, "middle")




def gnode(x, y, w, h, kind, title, sub=None, sub2=None, accent=LINE):
    box(x, y, w, h, stroke=accent)
    glyph(x + 14, y + (h - 44) / 2, kind, accent if accent != LINE else TXT)
    lines = [l for l in (sub, sub2) if l]
    tx, ty = x + 16 + 40 + 18, y + h / 2 - len(lines) * 9 + 5
    text(tx, ty, title, 16.5, TXT, 600)
    for i, l in enumerate(lines):
        text(tx, ty + 20 + i * 18, l, 13, SUB)



def gnode(x, y, w, h, kind, title, sub=None, sub2=None, accent=LINE):
    box(x, y, w, h, stroke=accent)
    glyph(x + 14, y + (h - 44) / 2, kind, accent if accent != LINE else TXT)
    lines = [l for l in (sub, sub2) if l]
    tx, ty = x + 16 + 40 + 18, y + h / 2 - len(lines) * 9 + 5
    text(tx, ty, title, 16.5, TXT, 600)
    for i, l in enumerate(lines):
        text(tx, ty + 20 + i * 18, l, 13, SUB)



a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
  'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Inter, Helvetica, Arial, sans-serif">')
a("<defs>" + "".join(
    f'<marker id="m-{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for c in set(ACC.values())) + "</defs>")
a(f'<rect width="{W}" height="{H}" rx="20" fill="{BG}"/>')

text(40, 60, "Office dev lab", 32, TXT, 700)
text(262, 60, "· self-hosted infrastructure of an outsourcing company (sanitized)", 19, SUB)
for i, (c, l) in enumerate([(ACC["pub"], "network"), (ACC["adm"], "team access"),
                            (ACC["exp"], "power & security"), (ACC["obs"], "observability")]):
    x = 900 + i * 165
    a(f'<rect x="{x}" y="46" width="14" height="14" rx="3" fill="{c}"/>')
    text(x + 22, 58, l, 13, SUB)

# Office column
text(40, 128, "OFFICE", 13, SUB, 700)
node(40, 150, 260, 96, "mikrotik", "MikroTik", "internet · firewall · NAT", "OpenVPN for remote devs", accent=ACC["pub"])
gnode(40, 262, 260, 96, "battery", "EcoFlow DELTA 2", "UPS for server and network", "until generators start", accent=ACC["exp"])
gnode(40, 374, 260, 96, "shield", "Ajax", "office alarm", "door and motion sensors", accent=ACC["exp"])
node(40, 486, 260, 96, "home-assistant", "Home Assistant", "server power on/off (iBMC)", "one menu for office systems", accent=ACC["obs"])
client(40, 640, "laptop", "Developers", "LAN or OpenVPN", ACC["adm"])

# Server
box(330, 100, 1230, 700, stroke="#484f58", fill="#0f141a", r=20, sw=2)
put_icon("huawei", 352, 116, 30)
put_icon("vmware-esxi", 392, 116, 30)
text(434, 138, "Huawei rack server · VMware ESXi", 18.5, TXT, 700)
text(764, 138, "everything below runs as VMs on one hypervisor", 13.5, SUB)
c = [354, 648, 942, 1236]; nw, nh = 280, 96
text(c[0], 188, "TEAM TOOLS", 12.5, ACC["int"], 700)
node(c[0], 200, nw, nh, "jira", "Jira", "tasks and sprints", "self-hosted Server edition", accent=LINE)
node(c[1], 200, nw, nh, "confluence", "Confluence", "docs · runbooks", "handover packages", accent=LINE)
node(c[2], 200, nw, nh, "gitlab", "GitLab CE", "repos · CI/CD", "pipelines per project", accent=LINE)
node(c[3], 200, nw, nh, "nextcloud", "Nextcloud", "shared files", "for the team", accent=LINE)
text(c[0], 330, "PLATFORM", 12.5, ACC["int"], 700)
node(c[0], 342, nw, nh, "kubernetes", "Kubernetes cluster", "multi-node, on VMs", "staging for client apps", accent=LINE)
node(c[1], 342, nw, nh, "portainer", "Portainer + Docker", "quick test containers", accent=LINE)
node(c[2], 342, nw, nh, "hashicorp-vault", "Vault", "secrets for CI", "and environments", accent=LINE)
node(c[3], 342, nw, nh, "minio", "MinIO", "S3: artifacts,", "backups, test data", accent=LINE)
text(c[0], 472, "ACCESS, MONITORING & ALERTS", 12.5, ACC["obs"], 700)
node(c[0], 484, nw, nh, "kubernetes", "Lens", "cluster access for devs", "RBAC per project", accent=ACC["adm"])
node(c[1], 484, nw, nh, "grafana", "Grafana", "cluster and VM", "dashboards", accent=ACC["obs"])
node(c[2], 484, nw, nh, "uptime-kuma", "Uptime Kuma", "uptime checks for", "services and dev stands", accent=ACC["obs"])
for i, l in enumerate(["Deploy results from GitLab CI", "and status changes from", "Uptime Kuma go to Discord."]):
    text(c[3], 512 + i * 22, l, 14, SUB)
text(c[0], 614, "PER-PROJECT DEV VMs", 12.5, ACC["int"], 700)
for i, (t, s) in enumerate([("Project A", "dev + test VMs"), ("Project B", "dev + test VMs"),
                            ("Project C", "dev + test VMs"), ("…", "one set per client")]):
    node(c[i], 626, nw, nh, "linux", t, s, "emulate client prod", accent=LINE)
text(c[0], 770, "One long-running project for the whole job: the lab grew with every new client project.", 13, SUB)

# Flows
arrow("M300 198 H326", ACC["pub"])
arrow("M260 686 H300 Q312 686 312 674 V266 Q312 254 300 254 H182 Q170 254 170 250", ACC["adm"], "OpenVPN", 312, 626)
# Home Assistant controls server power through iBMC
arrow("M300 534 H326", ACC["exp"])

# Alerts to Discord: GitLab CI (deploy results) and Uptime Kuma (status)
a(f'<path d="M1222 236 H1229 V862" fill="none" stroke="{ACC["obs"]}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#m-{ACC["obs"][1:]})"/>')
a(f'<path d="M1222 556 H1229" fill="none" stroke="{ACC["obs"]}" stroke-width="2" stroke-dasharray="5 4"/>')

# Home Assistant reads power, alarm and network state
a(f'<path d="M40 310 H26 Q18 310 18 322 V522 Q18 534 30 534 H36" fill="none" stroke="{ACC["obs"]}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#m-{ACC["obs"][1:]})"/>')
a(f'<path d="M40 422 H18" fill="none" stroke="{ACC["obs"]}" stroke-width="2" stroke-dasharray="5 4"/>')
a(f'<path d="M40 198 H26 Q18 198 18 210 V322" fill="none" stroke="{ACC["obs"]}" stroke-width="2" stroke-dasharray="5 4"/>')

# Bottom
text(40, 850, "BEYOND THE OFFICE", 13, SUB, 700)
box(40, 868, 1120, 100, stroke=ACC["pub"], fill="#16120b", dash="6 5")
glyph(60, 896, "globe", ACC["pub"])
text(120, 904, "CLIENT PRODUCTION", 12.5, ACC["pub"], 700)
text(120, 928, "Each project was handed over as turnkey production on AWS, Azure or GCP", 14.5, TXT)
text(120, 950, "(Terraform, Kubernetes, Helm, Argo CD), built from what was tested in this lab.", 14, SUB)
node(1180, 868, 380, 100, "discord", "Discord", "team chat: a channel per project", "deploys · errors · status", accent=ACC["obs"])

text(W - 40, H - 12, "Sanitized: company, hosts and addresses removed", 12, "#6e7681", 400, "end")
a("</svg>")
(D / "architecture.svg").write_text("\n".join(out), encoding="utf-8")
print("ok")
