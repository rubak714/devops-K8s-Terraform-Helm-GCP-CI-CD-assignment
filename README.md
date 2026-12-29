# Kubernetes and Terraform practice lab

**Can you catch a broken deployment before it reaches a cluster?** This collection of DevOps assignments starts with two small checks you can run without a Google Cloud account.

| Start here | What could go wrong? | What to check |
| --- | --- | --- |
| [Helm chart](Junior/Helm-J-2/prerequisites/helm-chart) | An extra Pod label changes which Pods the Deployment selects. | Render the template and try a conflicting label. |
| [Terraform bucket](Junior/TF-J-1/solution_main.tf) | A sample uses the wrong project or allows a non-empty bucket to be removed. | Inspect a mock plan and reject an empty project ID. |

## Explain it to a ten-year-old

Imagine a class makes lunch boxes. Helm is the reusable packing list. Each box gets a team sticker so it reaches the right table. A new sticker is fine, but replacing the team sticker could send the box to the wrong table. Terraform is the plan for the storage cupboard. We test the plan with a pretend cupboard before ordering one.

## 1. Render an example deployment

From the repository root, use Helm 3 and Python in a virtual environment.

```sh
python -m pip install PyYAML
helm lint Junior/Helm-J-2/prerequisites/helm-chart
helm template practice Junior/Helm-J-2/prerequisites/helm-chart --set podLabels.team=operations
python -m unittest discover -s tests -v
```

Look at `spec.template.metadata.labels`. The extra team label should appear alongside the selector labels and the required lowercase `helm` value. The chart renders only a Deployment. It uses the namespace's default service account and disables automatic mounting of its token.

**Evidence.** Helm 3.17.4 linted one chart with zero failures. Three [local tests](tests/test_chart.py) passed in the Codex-assisted check. These cover template consistency, a valid extra label and conflicts with three reserved keys.

## 2. Check a storage configuration

Use Terraform 1.7+ for mock providers. Initialisation needs network access to download the locked provider binaries. No GCP login is needed. Use a fresh checkout. Terraform can add a platform-specific checksum to the local lock file after verifying the downloaded package.

```sh
terraform -chdir=Junior/TF-J-1 fmt -check -recursive
terraform -chdir=Junior/TF-J-1 init -input=false -backend=false
terraform -chdir=Junior/TF-J-1 validate
terraform -chdir=Junior/TF-J-1 test
```

[Two tests](Junior/TF-J-1/tests/bucket.tftest.hcl) use mock Google and random providers with plan-only runs. The first checks the project, region, uniform access, public access prevention and non-empty bucket protection. The second expects validation to reject a blank project.

Follow the [GitHub Actions results](https://github.com/rubak714/devops-K8s-Terraform-Helm-GCP-CI-CD-assignment/actions/workflows/junior-checks.yml). A green check verifies the configuration against these examples. It cannot confirm live IAM permissions, billing or a working GKE cluster.

## Troubleshooting

- **Reserved label error.** Use a team or environment label instead of overriding name, instance or managed-by.
- **Provider unavailable.** Check network access to the Terraform registry and HashiCorp releases. Keep the lock file and backend setting intact.
- **Older instructions differ.** Some original assignment notes describe historical deployments. The bucket now has force deletion disabled and the chart uses the default service account.

## What I learned and my proof

A Deployment needs a stable way to find its Pods. The [label test](tests/test_chart.py) tries to overwrite each reserved key and checks that Helm refuses. A separate [bucket test](Junior/TF-J-1/tests/bucket.tftest.hcl) checks how Terraform handles an empty project ID. The test output is evidence of automated checks. My own explanation and screenshots are still open.

## Remaining practice for Rubaiya

Render once with a team label, then change the release name and render again. Find which selector changed and explain why two releases should select different Pods. Save your own output and explanation before marking this complete.

## Scope and credits

Rubaiya Kabir Pranti is the sole human project lead and owns the decisions and analysis. The [Junior](Junior) and [Mid-Level](Mid-Level) folders are assignment categories. They describe the exercises, not a professional seniority level. The original task descriptions and prerequisite charts remain credited as starting material. OpenAI Codex assisted with the label safeguards, Terraform changes, automated tests and guide.

The [original assignment notes and references](https://github.com/rubak714/devops-K8s-Terraform-Helm-GCP-CI-CD-assignment/blob/ed7bf08/README.md) include [WIF background](https://alexanderhose.com/how-to-integrate-github-actions-with-google-cloud-platform/) and [GitHub Actions setup](https://faun.pub/building-ci-cd-pipeline-with-github-action-63082aa0bd1d). Older integration workflows can change cloud resources. Leave those workflows alone for this exercise.

The beginner-friendly writing style follows the earlier [NYC Taxi Dashboard](https://github.com/rubak714/nyc-taxi-dashboard) portfolio example developed with Claude. That credit is for the reference style.
