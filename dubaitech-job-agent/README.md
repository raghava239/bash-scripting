# DubaiTech Job Agent — Phase 1

A GCP foundation for a personal Dubai/UAE job-search agent.

**Phase 1 includes**
- FastAPI backend on Cloud Run
- Firestore Native database for job records
- Cloud Storage bucket for resume artifacts
- Artifact Registry Docker repository
- Dedicated Cloud Run runtime service account
- GitHub Actions Workload Identity Federation (keyless deployment)
- Terraform-managed GCP infrastructure

**Not included yet:** job-site scraping, Gemini analysis, resume generation, Playwright automation, interactive browser sessions, or application submission. Those are later phases.

## Architecture

```text
GitHub Actions (OIDC / Workload Identity Federation)
        |
        +-- Terraform --> APIs, Artifact Registry, Firestore, GCS, IAM, WIF
        |
        +-- Docker build/push --> Artifact Registry
        |
        +-- gcloud run deploy --> Cloud Run (private)
                                      |
                                      +--> Firestore (jobs)
                                      +--> Cloud Storage (artifacts)
```

## Prerequisites

- A GCP project with billing enabled
- Permissions to enable APIs, create IAM resources, Artifact Registry, Firestore and buckets
- `gcloud`, Terraform >= 1.6, Docker, and Python 3.12 locally
- A GitHub repository to host this code

Choose a globally unique Cloud Storage bucket name. The default Terraform value includes your project ID, but verify it is not already taken.

## 1. Configure Terraform

```bash
cd infra
cp terraform.tfvars.example terraform.tfvars
```

Edit `terraform.tfvars` and set:
- `project_id`
- `github_repository` in `OWNER/REPO` format
- `bucket_name` (globally unique)

Do not commit `terraform.tfvars` if it contains environment-specific values.

## 2. Authenticate and apply infrastructure

```bash
gcloud auth login
gcloud auth application-default login
gcloud config set project YOUR_GCP_PROJECT_ID
gcloud services enable serviceusage.googleapis.com cloudresourcemanager.googleapis.com --project YOUR_GCP_PROJECT_ID

terraform init
terraform fmt -recursive
terraform validate
terraform plan
terraform apply
```

Terraform creates a GitHub Workload Identity Federation pool/provider and a deploy service account. It does not create a service-account key.

After apply, note the outputs:

```bash
terraform output
```

Configure these GitHub repository Actions variables (Settings → Secrets and variables → Actions → Variables):

| Variable | Value |
|---|---|
| `GCP_PROJECT_ID` | Your project ID |
| `GCP_REGION` | `asia-south1` |
| `AR_REPOSITORY` | Terraform output `artifact_registry_repository` |
| `CLOUD_RUN_SERVICE` | `dubaitech-agent-api` |
| `WIF_PROVIDER` | Terraform output `workload_identity_provider` |
| `DEPLOY_SERVICE_ACCOUNT` | Terraform output `deploy_service_account` |
| `RUNTIME_SERVICE_ACCOUNT` | Terraform output `runtime_service_account` |
| `ARTIFACTS_BUCKET` | Terraform output `artifacts_bucket` |

## 3. Push to GitHub

```bash
git init
git add .
git commit -m "Initial DubaiTech Job Agent Phase 1"
git branch -M main
git remote add origin https://github.com/YOUR_OWNER/YOUR_REPO.git
git push -u origin main
```

The workflow `.github/workflows/deploy.yml` builds the Docker image, pushes it to Artifact Registry and deploys a private Cloud Run service.

The GitHub repository must match `github_repository` in Terraform exactly (`OWNER/REPO`).

## 4. Test the service

After GitHub Actions completes:

```bash
SERVICE_URL=$(gcloud run services describe dubaitech-agent-api \
  --region asia-south1 --format='value(status.url)')

TOKEN=$(gcloud auth print-identity-token)
curl -H "Authorization: Bearer ${TOKEN}" "${SERVICE_URL}/healthz"
curl -H "Authorization: Bearer ${TOKEN}" "${SERVICE_URL}/readyz"
curl -H "Authorization: Bearer ${TOKEN}" "${SERVICE_URL}/api/v1/jobs"
```

Create a sample job record:

```bash
curl -X POST "${SERVICE_URL}/api/v1/jobs" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "company": "Example Technologies",
    "title": "Senior GCP DevOps Engineer",
    "location": "Dubai, UAE",
    "source": "company_careers",
    "url": "https://example.com/careers/job-123",
    "description": "GCP, GKE, Terraform, Python and CI/CD",
    "visa_sponsorship": "unknown"
  }'
```

List records:

```bash
curl -H "Authorization: Bearer ${TOKEN}" "${SERVICE_URL}/api/v1/jobs"
```

## 5. Local development

```bash
cd app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GOOGLE_CLOUD_PROJECT=YOUR_GCP_PROJECT_ID
export GOOGLE_APPLICATION_CREDENTIALS="$HOME/.config/gcloud/application_default_credentials.json"
uvicorn main:app --reload --host 127.0.0.1 --port 8080
```

Open `http://127.0.0.1:8080/docs`.

For local Firestore/GCS access, your ADC identity needs the relevant permissions. Do not use service-account key files in production.

## Important security notes

- Cloud Run is deployed without unauthenticated access.
- The runtime service account has Firestore access and object-level access to the configured bucket.
- GitHub Actions uses OIDC Workload Identity Federation, not a long-lived JSON key.
- The API is currently protected by Cloud Run IAM. Do not expose it publicly until application-level authentication and authorization are added.
- Do not store passwords, OTPs, CAPTCHA answers, browser cookies or session tokens in Firestore, logs, GitHub variables or source control.
- Only automate career websites and actions where the site's terms and available interfaces permit it. Human intervention must handle CAPTCHA/MFA; never attempt to bypass them.
- Review the Terraform plan before applying. GCP resources can incur charges.

## Cleanup

This deletes resources managed by this Terraform configuration (and can delete stored data):
```bash
cd infra
terraform destroy
```
The Cloud Run service is deployed by GitHub Actions rather than Terraform. Delete it separately if needed:
```bash
gcloud run services delete dubaitech-agent-api --region asia-south1
```
