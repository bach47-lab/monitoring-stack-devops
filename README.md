# Docker Compose + Nginx + Ansible Monitoring Stack

A small DevOps portfolio project using:

- Docker Compose
- Nginx reverse proxy
- Prometheus monitoring
- Grafana dashboards
- Ansible deployment automation
- Fedora / Podman-compatible setup

## Architecture

```mermaid
flowchart LR
    U["User"] --> N["Nginx"] --> A["Flask app"]
    P["Prometheus + AppDown alert"] -->|scrapes /metrics| A
    G["Grafana dashboard"] -->|queries| P
    AN["Ansible"] -.->|deploys| S["Fedora server"]
```

## Stack

- Python Flask app
- Docker Compose orchestration
- Nginx reverse proxy
- Prometheus metrics scraping
- Grafana visualization
- Ansible automated deployment

## Run Locally

### 1. Install dependencies

Fedora:

```bash
sudo dnf install docker docker-compose git ansible -y
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
```

Log out and back in after adding yourself to docker group.

## Set the Grafana password

Create a `.env` file (ignored by Git) before starting:

```bash
echo "GRAFANA_ADMIN_PASSWORD=choose-a-password" > .env
```

## Start services

```bash
docker compose up -d --build
```

## Access

- App: http://localhost
- Grafana: http://localhost:3000
- Prometheus: http://localhost:9090

## Grafana login

```text
username: admin
password: the value from .env
```

## Deploy with Ansible

Update inventory:

```ini
[servers]
your_server_ip ansible_user=your_user
```

Run:

```bash
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
```

## Suggested GitHub Repo Name

```text
docker-compose-nginx-ansible-monitoring
```

## Suggested GitHub Topics

```text
docker compose nginx ansible prometheus grafana devops
```

## Portfolio Notes

This project demonstrates:

- Infrastructure automation
- Container orchestration
- Reverse proxy configuration
- Monitoring stack deployment
- Infrastructure-as-code practices
- Linux server administration
