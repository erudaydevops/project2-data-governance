# 📊 Data Governance Tool (Project 2)

## Stack
- Python / Flask (Backend API)
- HTML / CSS / JS (Frontend Dashboard)
- PostgreSQL
- Docker & Docker Compose
- AWS CodePipeline / CodeBuild
- Terraform
- GitHub Actions

## Architecture
```
[User Browser] -> [Nginx (Frontend)] -> [Flask API]
```

## Running Locally
```bash
docker-compose up --build
```
Access at `http://localhost`.

## Deployment
AWS resources managed by Terraform. CI/CD powered by GitHub Actions.
