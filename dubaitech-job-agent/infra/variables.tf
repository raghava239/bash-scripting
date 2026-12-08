variable "project_id" {
  description = "Existing GCP project ID with billing enabled."
  type        = string
}

variable "region" {
  description = "Primary GCP region."
  type        = string
  default     = "asia-south1"
}

variable "bucket_name" {
  description = "Globally unique Cloud Storage bucket name for resume/artifact files."
  type        = string
}

variable "github_repository" {
  description = "GitHub repository in OWNER/REPO format."
  type        = string
}

variable "service_name" {
  type    = string
  default = "dubaitech-agent-api"
}

variable "artifact_registry_repository" {
  type    = string
  default = "dubaitech-agent"
}
