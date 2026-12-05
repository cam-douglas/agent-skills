# HostHatch API lookup

Read this only while building a call. Base: `https://console.hosthatch.com/api/v1`. Header: `Authorization: Bearer` from `CAMPBELL_HOSTHATCH_API_KEY`. JSON. Errors are `application/problem+json` with `code`. Lists use `page` and `page_size` (max 100) and return `next`.

Server ids are strings (`"774736"` or `"kvm12345"`). Other ids are integers. Money is a decimal string. Times are UTC with `Z`.

| Result | Meaning |
| --- | --- |
| `200` | Property update (`PATCH` / `PUT`) |
| `201` | Something billed (an order) |
| `202` | Action to poll |
| `204` | Delete |

`POST` an action with `Idempotency-Key` (1–64 chars, new UUID each operation). Same key and body returns the original action and `Idempotent-Replayed: true`. Same key, different body: `409 idempotency_key_reused`. A `502` with `action_id`: poll that action. Poll the action resource, not the list. Status `unknown`: keep polling. Still `running` after 24h becomes `error` / `timeout`.

Rates per key: GET 300/min, other methods 60/min, orders 10/min. 20 failed key checks from one IP in 10 minutes refuse every key from that IP. Wait `Retry-After`.

Roles: members can read, power, snapshot, and manage firewalls, hostnames, SSH keys, ISOs, and reverse DNS. Admins or owners reset the root password and cancel. Only the owner orders, upgrades, buys bandwidth, changes IPs, and moves servers. A read-only key cannot write. Projects are created in the console, not the API.

## Calls

Paths are under `/projects/{slug}/` unless noted.

| Need | Call |
| --- | --- |
| Who am I | `GET /me/` |
| Projects | `GET /projects/` and `GET /projects/{slug}/` |
| Servers | `GET .../servers/` · `GET .../servers/{id}/` · `PATCH` hostname |
| Power | `POST .../servers/{id}/actions/power-on\|shutdown\|power-off\|reboot/` |
| Reinstall / root password | `POST .../actions/reinstall/` · `POST .../actions/reset-password/` (no body; password is only on that action's `result.password` for 15 minutes) |
| Snapshot | `POST .../actions/create-snapshot/` (no body) · `POST .../actions/restore-snapshot/` `{"snapshot_id":N}` replaces the disk |
| Snapshots | `GET .../snapshots/` · `PATCH` name · `DELETE` |
| Firewall group | `POST .../firewall-groups/` `{"name","direction":"ingress"\|"egress"}` |
| Firewall rule | `POST .../firewall-groups/{id}/rules/` `{"protocol":"tcp"\|"udp"\|"icmp"\|"any","port_min","port_max","source_cidr","destination_cidr","comment"}`. Only `protocol` is required. Rules allow; unmatched traffic is dropped once a group is attached. No group means allow all. `[]` on the server detaches every group. |
| Attach | `PUT .../servers/{id}/firewall-groups/` `{"firewall_groups":[ids]}` replaces the set |
| SSH key | `POST .../ssh-keys/` with one OpenSSH line. Prefer `ssh-ed25519`. No `sk-` types, certificates, or DSA. |
| ISO | `POST .../actions/mount-iso/` · `unmount-iso/` |
| Catalogue (read) | `GET .../products/` · `images/` · `locations/` · `pricing/` · `servers/{id}/upgrade-options/` |
| Billed (password gate) | `POST .../servers/` order · `POST .../servers/{id}/upgrade/` `{"product_id","upgrade_disk"}` · `POST .../bandwidth/` `{"size_gb"}` · `POST .../ip-change/` · `POST /invoices/{id}/pay/` · `POST .../cancel/` |
| Orders | `GET .../orders/` and `GET .../orders/{id}/` are reads. Credit pays an invoice when it covers it; otherwise status stays `awaiting_payment`. |

Do not send `user_data` (answers `400 feature_unavailable`). Do not use `https://cloud.hosthatch.com`.
