mock_provider "google" {}
mock_provider "random" {}

run "private_bucket" {
  command = plan
  variables {
    project_id = "offline-lab-example"
  }
  assert {
    condition = (
      google_storage_bucket.bucket.project == var.project_id &&
      google_storage_bucket.bucket.location == "europe-west3" &&
      google_storage_bucket.bucket.public_access_prevention == "enforced" &&
      google_storage_bucket.bucket.uniform_bucket_level_access &&
      !google_storage_bucket.bucket.force_destroy
    )
    error_message = "Check project, region and bucket protection settings."
  }
}

run "reject_empty_project" {
  command = plan
  variables {
    project_id = " "
  }
  expect_failures = [var.project_id]
}
