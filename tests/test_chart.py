"""Exercise Helm output locally. No cluster or kubeconfig required."""
from pathlib import Path
import subprocess
import unittest

import yaml


FOLDER = Path("Junior/Helm-J-2")
CHART = FOLDER / "prerequisites/helm-chart"


def render(*args):
    return subprocess.run(
        ["helm", "template", "practice", str(CHART), *args],
        capture_output=True, text=True, check=False,
    )


class ChartTests(unittest.TestCase):
    def test_submitted_template_matches_chart(self):
        self.assertEqual(
            (FOLDER / "solution_deployment.yaml").read_text(encoding="utf-8"),
            (CHART / "templates/deployment.yaml").read_text(encoding="utf-8"),
        )

    def test_extra_label_preserves_selectors_and_default_account(self):
        output = render("--set", "podLabels.team=operations")
        self.assertEqual(output.returncode, 0, output.stderr)
        spec = yaml.safe_load(output.stdout)["spec"]
        pod = spec["template"]
        labels = pod["metadata"]["labels"]
        self.assertEqual(labels["team"], "operations")
        self.assertEqual(labels["app.kubernetes.io/managed-by"], "helm")
        self.assertTrue(spec["selector"]["matchLabels"].items() <= labels.items())
        self.assertEqual(pod["spec"]["serviceAccountName"], "default")
        self.assertFalse(pod["spec"]["automountServiceAccountToken"])

    def test_reserved_labels_cannot_be_overwritten(self):
        for suffix in ("name", "instance", "managed-by"):
            with self.subTest(label=suffix):
                output = render("--set-string", rf"podLabels.app\.kubernetes\.io/{suffix}=other")
                self.assertNotEqual(output.returncode, 0)
                self.assertIn("cannot override reserved label", output.stderr)
