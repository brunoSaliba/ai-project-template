# Platform Profile — Shared VPS (example)

This file is a convenience profile for projects intentionally targeting the shared VPS used by `*.example.com`.

All values below are placeholders. Keep the real inventory outside this template (private repository or operator notes). **Treat every inventory item as a snapshot, not as live truth. Revalidate the VPS before choosing ports or performing production work.**

## Target

- Host: `<VPS_HOST>`
- DNS family: `*.example.com`
- Reverse proxy: NGINX on host
- TLS: Certbot/Nginx
- SSH: host port `22`

## Known reserved / occupied host ports

Never allocate these to a new project without explicit revalidation and owner approval:

- `22` — SSH
- `80` — host NGINX HTTP
- `443` — host NGINX HTTPS
- `<APP_A_PORT>` — known `app-a-web-1`
- `<APP_C_PORT>` — known `app-c-web-1`
- `<PUBLIC_PORT>` — known `app-d-*` public binding (existing occupancy, not a pattern to copy; new services bind to loopback only)

Known example loopback bindings also include:

- `127.0.0.1:<APP_B_WEB_PORT>` — app-b web
- `127.0.0.1:<APP_B_API_PORT>` — app-b API

Treat those ports as occupied too unless live evidence proves otherwise.

`5432` is prohibited as a host-published application/database port under the standard even if it appears free.

## Known NGINX sites

Known site names include:

- `app-c.example.com`
- `app-a.example.com`
- `app-b.example.com`

A new project must choose a distinct domain and distinct loopback host ports.

## Mandatory pre-allocation inventory

Before fixing any new ports, request fresh output from the operator:

```bash
echo '=== occupied sockets ==='
ss -tulpn
echo '=== docker ==='
docker ps --format 'table {{.Names}}\t{{.Ports}}'
echo '=== nginx ==='
ls -la /etc/nginx/sites-enabled
```

Do not infer port availability from this document alone. Record when the returned evidence was collected.

## Exposure policy

For this platform:

- internet ingress belongs to host NGINX on 80/443;
- app containers published to the host bind to `127.0.0.1` only;
- internal Compose services should use Docker networking without host ports when possible;
- do not expose PostgreSQL on the host;
- do not repurpose SSH/HTTP/HTTPS ports;
- any exception is a security-sensitive architecture/production change requiring explicit approval.

## Secrets / GHCR

Private-image authentication is host state, not repository content. Documentation may say that `docker login ghcr.io` is required but must never contain the real PAT.

Use environment-variable references such as `$GHCR_PAT`, interactive `read -s`, or a separately approved credential mechanism.
