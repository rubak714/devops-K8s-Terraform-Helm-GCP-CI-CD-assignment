variable "project_id" {
  description = "GCP project ID to deploy resources into"
  type        = string
  nullable    = false

  validation {
    condition     = length(trimspace(var.project_id)) > 0
    error_message = "Supply a non-empty project ID."
  }
}
