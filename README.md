# Northstar E-Commerce Platform — Cloud & DevOps Project

# 1. Project Overview

Northstar is an e-commerce demo application divided into multiple backend microservices.

The frontend communicates with the API Gateway. The gateway forwards requests to the appropriate backend services.

The project includes:

- React frontend
- FastAPI backend microservices
- Docker containerization
- Docker Compose for local testing
- Azure Container Registry (ACR)
- Azure Kubernetes Service (AKS)
- Helm charts for Kubernetes deployment
- Istio service mesh
- MySQL with persistent storage
- Prometheus for metrics collection
- Grafana for monitoring and visualization
- Prometheus alert rules

## Architecture

```text
                     Users
                       |
                       v
                React Frontend
                       |
                       v
                  API Gateway
                       |
       +---------------+----------------+
       |               |                |
       v               v                v
   Auth Service   Catalog Service   Cart Service
       |               |                |
       +---------------+----------------+
                       |
              +--------+--------+
              |                 |
              v                 v
         Order Service     Other Services
              |
              v
        Payment Service
```

The application is deployed on Azure AKS. Istio provides service-mesh capabilities for communication between workloads.

Prometheus collects application and Kubernetes metrics, while Grafana provides monitoring dashboards and alert visibility.

---

# 2. Technology Stack

| Category | Technology |
|---|---|
| Frontend | React |
| Backend | Python, FastAPI |
| Containerization | Docker |
| Local orchestration | Docker Compose |
| Cloud provider | Microsoft Azure |
| Container registry | Azure Container Registry |
| Kubernetes | Azure Kubernetes Service |
| Package management | Helm |
| Infrastructure as Code | Terraform |
| Service mesh | Istio |
| Database | MySQL |
| Persistent storage | Azure Managed Disk through Kubernetes PVC |
| Metrics collection | Prometheus |
| Monitoring visualization | Grafana |
| Source control | Git and GitHub |

---

# 3. Repository Folder Structure

This is a high-level representation of the project structure. Some generated files, dependencies, and individual templates are omitted for readability.

```text
northstar-ecommerce-platform/
|
|-- backend/
|   |-- gateway/
|   |-- auth-service/
|   |-- catalog-service/
|   |-- cart-service/
|   |-- order-service/
|   |-- payment-service/
|   |-- analytics-service/
|   |-- quiz-service/
|
|-- frontend/
|
|-- docker/
|
|-- monitoring/
|   |-- helm/
|       |-- values.yaml
|
|-- northstar/
|   |-- Chart.yaml
|   |-- values.yaml
|   |-- charts/
|   |   |-- frontend/
|   |   |-- backend/
|   |       |-- gateway/
|   |       |-- auth-service/
|   |       |-- catalog-service/
|   |       |-- cart-service/
|   |       |-- order/
|   |       |-- payment/
|   |       |-- analytics/
|   |       |-- quiz/
|   |
|   |-- templates/
|
|-- terraform/
|   |-- terraform-azure/
|       |-- modules/
|           |-- resource-group/
|           |-- v-networking/
|           |-- nsg/
|           |-- acr/
|           |-- aks/
|
|-- docker-compose.yml
|-- README.md
```

### Important directories

# [Backend](./backend)
    FastAPI microservices and API Gateway.
# [Frontend](./frontend)
    React application.
# [Docker](./docker-compose.yml)
    Docker-related configuration.
#  [Terraform](./terraform/terraform-azure/) 
    Terraform modules for Azure infrastructure.
#  [Northstar](./northstar)
    Umbrella Helm chart and application Kubernetes deployment charts.
# [Monitoring](./monitoring)
    Helm configuration for Prometheus and Grafana.

---

# 4. Run the Application Locally Using Docker Compose

## Prerequisites

Install:

- Docker Desktop
- Git
- Node.js (if working with the frontend separately)
- Python (if running backend services separately)

Start Docker Desktop.

Open PowerShell or Git Bash in the repository root.

## Start the application

```powershell
docker compose up --build
```

Open:

http://localhost

## Local service ports

| Service | Host port |
|---|---:|
| Frontend | 80 |
| Gateway | 8000 |
| Auth | 8001 |
| Catalog | 8002 |
| Cart | 8003 |
| Orders | 8004 |
| Payments | 8005 |
| Analytics | 8006 |
| Quiz | 8007 |

Stop the application with `Ctrl+C`, or run:

```powershell
docker compose down
```

---

# 5. Run Backend Services Without Docker

From the repository root, create a Python virtual environment.

```powershell
python -m venv backend\.venv
```

Install dependencies:

```powershell
backend\.venv\Scripts\python.exe -m pip install fastapi "uvicorn[standard]" httpx pyjwt
```

Start each service in a separate PowerShell terminal.

### [Auth Service](./backend/auth-service)

```powershell
$env:JWT_SECRET = "replace-this-with-a-long-local-development-secret"

backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend\auth-service --port 8001 --reload
```

### [Catalog Service](./backend/catalog-service/)

```powershell
backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend\catalog-service --port 8002 --reload
```

### [Cart Service](./backend/cart-service/)

```powershell
backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend\cart-service --port 8003 --reload
```

### [Payment Service](./backend/payment/)

```powershell
backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend\payment-service --port 8005 --reload
```

### [Order Service](./backend/order/)

```powershell
backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend\order-service --port 8004 --reload
```

### [Gateway](./backend/gateway/)

```powershell
backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend\gateway --port 8000 --reload
```

### [Analytics](./backend/analytics-service/)
```powershell
backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend\analytics-service --port 8006 --reload
```
### [Quiz](./backend/quiz-service/)
```powershell
backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend\quiz-service --port 8007 --reload
``` 


### [Frontend](./frontend)

Open another terminal:

```powershell
cd frontend
npm ci
npm run dev
```

Open the Vite URL shown in the terminal, normally:

http://localhost:5173

---

# 6. [Azure Infrastructure Using Terraform](./terraform/terraform-azure/)

Terraform is used to manage Azure infrastructure.

The project contains modules for:

# [Resource Group](./terraform/terraform-azure/modules/resource-group/)
# [Virtual Network](./terraform/terraform-azure/modules/v-networking)
# [Network Security Groups](./terraform/terraform-azure/modules/nsg)
# [Azure Container Registry](./terraform/terraform-azure/modules/acr)
# [Azure Kubernetes Service](./terraform/terraform-azure/modules/aks)

### Azure resources

| Resource | Purpose |
|---|---|
| Resource Group | Groups project resources |
| Virtual Network | Provides network isolation |
| Network Security Group | Controls network traffic |
| ACR | Stores Docker images |
| AKS | Runs Kubernetes workloads |

### Azure project information

| Setting | Value |
|---|---|
| Resource Group | northstar |
| Region | eastus |
| AKS Cluster | northstar-Cluster |
| AKS Node Resource Group | MC_northstar_northstar-Cluster_eastus |
| ACR | northstarregistry.azurecr.io |

### Connect to Azure

```powershell
az login
```

Check the active subscription:

```powershell
az account show --output table
```

Get AKS credentials:

```powershell
az aks get-credentials --resource-group northstar --name northstar-Cluster
```

Verify the cluster connection:

```powershell
kubectl get nodes
```

> Run Terraform commands from the actual Terraform root module directory, using the project's configured variable files. Review the plan before applying changes because Azure resources can incur charges.

---

# 7. Docker Images and Azure Container Registry

The application services are containerized using Docker.

The container images are stored in Azure Container Registry.

Registry:

```text
northstarregistry.azurecr.io
```

Check ACR:

```powershell
az acr show --name northstarregistry --resource-group northstar
```

List repositories:

```powershell
az acr repository list --name northstarregistry --output table
```

---

# 8. Kubernetes Deployment Using Helm

Helm is used to manage Kubernetes application resources.

The project uses an umbrella chart in the `northstar/` directory.

## Helm Chart Structure 

## [Frontend Chart](./northstar/charts/frontend/)

## [Backend Chart](./northstar/charts/backend/)


## [MySQL Chart](./northstar/charts/mysql/)

## [Storage Chart](./northstar/charts/storage/)

## [Istio Chart](./northstar/charts/istio/)

## Backend Micro Services 
## [Analytics](./northstar/charts/backend/charts/analytics-service/)

## [Auth-service](./northstar/charts/backend/charts/auth-service/)

## [Cart-Services](./northstar/charts/backend/charts/cart-service/) 

## [Catalog-Services](./northstar/charts/backend/charts/catalog-service/) 

## [Gateway-Services](./northstar/charts/backend/charts/gateway/) 

## [Order-Services](./northstar/charts/backend/charts/order-service/) 

## [Payment-Services](./northstar/charts/backend/charts/payment-service/) 

## [Quiz-Services](./northstar/charts/backend/charts/quiz-service/)



The application namespace is:

```text
northstar
```

### Check Helm

```powershell
helm version
```

### Update chart dependencies

From the `northstar/` directory:

```powershell
helm dependency update .
```

### Validate the chart

```powershell
helm lint .
```

### Preview Kubernetes resources

```powershell
helm template northstar . -n northstar
```

### Deploy the application

```powershell
helm upgrade --install northstar . --namespace northstar --create-namespace
```
# For DB password:
```powershell
kubectl create secret generic mysql-secret `
  --namespace northstar `
  --from-literal=MYSQL_USER= <password> `
  --from-literal=MYSQL_PASSWORD='<password>' `
  --from-literal=MYSQL_ROOT_PASSWORD='<password>'
```


### Verify deployment

```powershell
kubectl get pods -n northstar
kubectl get services -n northstar
kubectl get deployments -n northstar
helm list -n northstar
```

### Inspect a pod

```powershell
kubectl describe pod <pod-name> -n northstar
```

View logs:

```powershell
kubectl logs <pod-name> -n northstar
```

For a pod with an Istio sidecar, select the application container using `-c <container-name>`.

---

# 9. MySQL Persistent Storage

MySQL is deployed inside the Kubernetes cluster.

A PersistentVolumeClaim is used to request persistent storage.

### Storage configuration

| Setting | Value |
|---|---|
| PVC | mysql-pvc |
| Namespace | northstar |
| Capacity | 5Gi |
| Access Mode | ReadWriteOnce |
| Storage Class | northstar-managed-retain |
| Reclaim Policy | Retain |

### Verify PVC

```powershell
kubectl get pvc -n northstar
```

### Verify Persistent Volumes

```powershell
kubectl get pv
```

### Verify MySQL pod

```powershell
kubectl get pods -n northstar
```

### Why persistent storage is important

Without persistent storage, database data stored only inside a container can be lost when the container is replaced.

The PVC connects MySQL to persistent storage so that database data can survive pod replacement.

**Important:** A `Retain` reclaim policy can leave the underlying Azure managed disk behind after a PVC is deleted. This disk may continue to incur charges.

---

# 10. Istio Service Mesh

Istio is enabled on the AKS cluster.

It provides service-mesh functionality for workloads running inside Kubernetes.

### Main capabilities

- Service-to-service communication management
- Traffic management
- mTLS support
- Observability
- Ingress traffic management

### Check Istio-related pods

```powershell
kubectl get pods -n aks-istio-system
```

### Check Istio ingress gateway

```powershell
kubectl get services -n aks-istio-ingress
```

### Check application pods and sidecars

```powershell
kubectl get pods -n northstar
```

---

# 11. Prometheus and Grafana Monitoring

Prometheus and Grafana are deployed using the community `kube-prometheus-stack` Helm chart.

Prometheus collects metrics, and Grafana provides a user interface for querying and visualizing them.

### Monitoring architecture

```text
Northstar Microservices
          |
          | /metrics
          v
      Prometheus
          |
          | PromQL
          v
       Grafana
          |
          v
   Monitoring Views
```

The monitoring configuration is maintained in:

```text
monitoring/
    helm/
        values.yaml
```

## 11.1 Monitoring prerequisites

Install or configure:

- Helm
- kubectl
- Access to the AKS cluster

Check the tools:

```powershell
helm version
kubectl version --client
kubectl get nodes
```

## 11.2 Add the Prometheus Community Helm repository

From the repository root:

```powershell
cd monitoring
```

Add the Helm repository:

```powershell
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
```

Update repositories:

```powershell
helm repo update
```

## 11.3 Install Prometheus and Grafana

The project uses `kube-prometheus-stack` version `96.0.0`.

```powershell
helm upgrade --install monitoring prometheus-community/kube-prometheus-stack --version 96.0.0 --namespace monitoring --create-namespace -f ./helm/values.yaml
```

Check the Helm release:

```powershell
helm list -n monitoring
```

Check monitoring pods:

```powershell
kubectl get pods -n monitoring
```

Check services:

```powershell
kubectl get services -n monitoring
```

## 11.4 Access Grafana

Start port forwarding:

```powershell
kubectl port-forward svc/monitoring-grafana 3000:80 -n monitoring
```

Open:

http://localhost:3000

The default Grafana username configured by the chart is normally:

```text
admin
```

Retrieve the generated password:

```powershell
$encoded = kubectl get secret monitoring-grafana -n monitoring -o jsonpath="{.data.admin-password}"

[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($encoded))
```

## 11.5 Access Prometheus

Open another PowerShell terminal:

```powershell
kubectl port-forward svc/monitoring-kube-prometheus-prometheus 9090:9090 -n monitoring
```

Open:

http://localhost:9090

## 11.6 Verify Prometheus targets

In the Prometheus interface, open:

**Status → Targets**

Find:

```text
northstar-services
```

Alternatively, run:

```promql
up{job="northstar-services"}
```

A value of `1` means that Prometheus successfully scraped the target.

## 11.7 Useful PromQL queries

### Check service availability

```promql
up{job="northstar-services"}
```

### Total HTTP requests

```promql
http_requests_total
```

### HTTP request rate by service

```promql
sum by (service) (
  rate(http_requests_total{job="northstar-services"}[5m])
)
```

### HTTP request rate by service and status

```promql
sum by (service, status) (
  rate(http_requests_total{job="northstar-services"}[5m])
)
```

### HTTP error rate

```promql
sum by (service, status) (
  rate(http_requests_total{
    job="northstar-services",
    status=~"4xx|5xx"
  }[5m])
)
```

### CPU usage by Northstar pod

```promql
sum by (pod) (
  rate(container_cpu_usage_seconds_total{
    namespace="northstar",
    container!="",
    image!=""
  }[5m])
)
```

Note: HTTP request counters can include health checks and Prometheus metric scrapes, not just customer requests.

## 11.8 Prometheus alert rules

The project includes these alert rules:

| Alert | Purpose |
|---|---|
| ServiceDown | Detects unavailable application services |
| HighCPUUsage | Detects high CPU usage |

Check alert rules through the Prometheus API:

```powershell
curl.exe -s http://localhost:9090/api/v1/rules
```

To display the Northstar rules in Git Bash:

```bash
curl -s http://localhost:9090/api/v1/rules | python -c "import sys,json; d=json.load(sys.stdin); [print(r['name'], '| state:', r['state'], '| health:', r['health']) for g in d['data']['groups'] if g['name']=='northstar-alerts' for r in g['rules']]"
```

Possible rule states:

- `inactive`: The alert condition is not currently firing.
- `pending`: The condition has been met but the configured waiting period has not completed.
- `firing`: The alert condition has triggered.

A rule health of `ok` indicates that Prometheus is evaluating the rule successfully.

## 11.9 Recommended Grafana dashboard panels

| Panel | Purpose |
|---|---|
| Service Availability | Shows which services are UP |
| HTTP Request Rate | Shows request rates by service |
| HTTP Error Rate | Shows 4xx and 5xx request rates |
| CPU Usage by Pod | Shows pod CPU consumption |

The dashboard must be created separately in Grafana. Prometheus scraping and alert rules can work without a custom dashboard.

---

# 12. Useful Kubernetes Commands

### List namespaces

```powershell
kubectl get namespaces
```

### List all resources in Northstar

```powershell
kubectl get all -n northstar
```

### Watch pods

```powershell
kubectl get pods -n northstar -w
```

### View pod logs

```powershell
kubectl logs <pod-name> -n northstar
```

### View recent events

```powershell
kubectl get events -n northstar --sort-by=.metadata.creationTimestamp
```

### Inspect services

```powershell
kubectl get svc -n northstar
```

### Inspect persistent storage

```powershell
kubectl get pvc -n northstar
kubectl get pv
```

---

# 13. Delete Azure Infrastructure — Complete Cleanup

This section explains how to remove the Northstar Azure infrastructure after completing the project.

**Warning:** These commands permanently delete cloud resources. Database data, Azure container images, Kubernetes workloads, and cloud configuration may be lost. Make sure any important data has been backed up and your local project files are committed to GitHub.

The Northstar Azure deployment uses two resource groups:

| Resource Group | Contents |
|---|---|
| `northstar` | AKS, ACR, VNet, NSG and other project resources |
| `MC_northstar_northstar-Cluster_eastus` | AKS-managed infrastructure, including node resources and potentially managed disks |

Do not delete unrelated resource groups such as `keys` or `NetworkWatcherRG`.

## 13.1 Confirm the Azure subscription

```powershell
az account show --output table
```

If necessary, select the correct subscription:

```powershell
az account set --subscription "<subscription-id>"
```

## 13.2 List Northstar resources

```powershell
az resource list --resource-group northstar --output table
```

List AKS-managed resources:

```powershell
az resource list --resource-group MC_northstar_northstar-Cluster_eastus --output table
```

List managed disks:

```powershell
az disk list --resource-group MC_northstar_northstar-Cluster_eastus --output table
```

If you want to preserve database data, back it up before proceeding. The MySQL disk may have a `Retain` reclaim policy.

## 13.3 Delete the AKS cluster

Run:

```powershell
az aks delete `
  --resource-group northstar `
  --name northstar-Cluster `
  --yes
```

This removes the AKS cluster and normally triggers cleanup of its AKS-managed node resource group.

Check whether the cluster still exists:

```powershell
az aks list --output table
```

Check the node resource group:

```powershell
az group exists --name MC_northstar_northstar-Cluster_eastus
```

## 13.4 Check for remaining AKS-managed resources

If the node resource group still exists, inspect it:

```powershell
az resource list `
  --resource-group MC_northstar_northstar-Cluster_eastus `
  --output table
```

Check disks:

```powershell
az disk list `
  --resource-group MC_northstar_northstar-Cluster_eastus `
  --output table
```

If you have confirmed that no data or resources need to be retained, delete the remaining AKS node resource group:

```powershell
az group delete `
  --name MC_northstar_northstar-Cluster_eastus `
  --yes
```

Do not run this command if you still need any resources or disks in that group.

## 13.5 Delete the Northstar resource group

This removes the remaining Northstar resources, including:

- Azure Container Registry
- Virtual Network
- Network Security Group
- Other resources in the `northstar` resource group

Run:

```powershell
az group delete `
  --name northstar `
  --yes
```

This is a permanent deletion. Do not run it against an unrelated resource group.

## 13.6 Verify resource group deletion

Check:

```powershell
az group list --output table
```

The Northstar resource groups should no longer appear.

Check for any remaining project disks across the subscription:

```powershell
az disk list --output table
```

Review the list carefully. Delete only disks that you have positively identified as belonging to Northstar and no longer need.

> **Important:** Do not run `terraform destroy` after manually deleting these resources unless you have first reviewed and reconciled the Terraform state. The Azure resource groups are the primary cleanup boundary in this procedure.
