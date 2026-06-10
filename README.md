# SkyBook — Airline Ticket Booking Application

A full-stack Java Spring Boot application for searching, booking, and managing airline tickets. Includes a REST API, web UI, JWT authentication, and Azure DevOps CI/CD pipeline.

## Features

- **Flight Search** — Search by origin, destination, and date
- **Multi-class Booking** — Economy, Premium Economy, Business, First Class
- **User Accounts** — Registration, login, booking history
- **Payment Processing** — Simulated card payment with confirmation
- **Booking Management** — View, confirm, and cancel bookings with refunds
- **Admin Dashboard** — Manage flights, view all bookings
- **REST API** — Full API with JWT auth for integrations
- **Azure DevOps CI/CD** — Automated build, test, and deploy pipeline

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Java 17, Spring Boot 3.2 |
| Security | Spring Security, JWT, BCrypt |
| Database | H2 (dev), PostgreSQL (prod) |
| Frontend | Thymeleaf, Bootstrap 5 |
| Build | Maven |
| CI/CD | Azure DevOps Pipelines |
| Cloud | Azure App Service |

## Quick Start (Local)

### Prerequisites

- Java 17+
- Maven 3.8+

### Run

```bash
cd airline-booking
mvn spring-boot:run
```

Open http://localhost:8080

### Demo Accounts

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@skybook.com | admin123 |
| User | john@example.com | password123 |

## API Endpoints

### Authentication
```
POST /api/auth/register   — Register new user
POST /api/auth/login      — Login (returns JWT token)
```

### Flights (Public)
```
GET  /api/flights              — List all active flights
GET  /api/flights/{id}         — Get flight details
POST /api/flights/search       — Search flights
GET  /api/flights/origins      — List origins
GET  /api/flights/destinations — List destinations
```

### Bookings (Authenticated)
```
POST /api/bookings             — Create booking
GET  /api/bookings             — My bookings
GET  /api/bookings/{reference} — Booking details
POST /api/bookings/{id}/cancel — Cancel booking
```

### Admin
```
GET/POST/PUT/DELETE /api/admin/flights   — Manage flights
GET/POST            /api/admin/airlines  — Manage airlines
GET                 /api/admin/bookings  — All bookings
```

## Azure DevOps Setup

### 1. Push to Azure Repos

```bash
git init
git add .
git commit -m "Initial commit: SkyBook airline booking app"
git remote add origin https://dev.azure.com/{org}/{project}/_git/airline-booking
git push -u origin main
```

### 2. Create Pipeline

1. Go to **Azure DevOps** → **Pipelines** → **New Pipeline**
2. Select **Azure Repos Git** → choose your repository
3. Select **Existing Azure Pipelines YAML file**
4. Choose `/azure-pipelines.yml`
5. Update pipeline variables:
   - `azureServiceConnection` — your Azure service connection name
   - `webAppName` — your App Service name
   - `resourceGroupName` — your resource group

### 3. Provision Azure Infrastructure

```bash
az group create --name skybook-rg --location eastus

az deployment group create \
  --resource-group skybook-rg \
  --template-file azure/deploy-app-service.bicep \
  --parameters jwtSecret='your-secure-jwt-secret-min-32-chars'
```

### 4. Create Service Connection

1. **Project Settings** → **Service connections** → **New**
2. Select **Azure Resource Manager** → **Service principal (automatic)**
3. Select your subscription and resource group
4. Name it `Azure-Service-Connection` (or update the pipeline variable)

### 5. Run Pipeline

Push to `main` branch — the pipeline will build, test, and deploy automatically.

## Docker

```bash
docker build -t skybook-airline .
docker run -p 8080:8080 \
  -e JWT_SECRET=your-secret \
  -e SPRING_PROFILES_ACTIVE=prod \
  skybook-airline
```

## Project Structure

```
airline-booking/
├── src/main/java/com/airline/booking/
│   ├── config/          # Security, data initialization
│   ├── controller/
│   │   ├── api/         # REST API controllers
│   │   └── web/         # Thymeleaf web controllers
│   ├── dto/             # Request/response DTOs
│   ├── exception/       # Exception handling
│   ├── model/           # JPA entities
│   ├── repository/      # Data access
│   ├── security/        # JWT authentication
│   └── service/         # Business logic
├── src/main/resources/
│   ├── templates/       # Thymeleaf HTML templates
│   └── static/css/      # Stylesheets
├── azure/               # Azure Bicep infrastructure
├── azure-pipelines.yml  # CI/CD pipeline
└── Dockerfile
```

## License

MIT
