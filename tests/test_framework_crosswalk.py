import copy
import json
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "data" / "framework_crosswalk.json"

OWASP_SOURCE = (
    "https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/"
)
NIST_SOURCE = "https://airc.nist.gov/docs/playbook.json"
ATLAS_SOURCE = (
    "https://raw.githubusercontent.com/mitre-atlas/atlas-data/"
    "main/dist/v6/ATLAS-2026.10.yaml"
)
ASI_SOURCE = (
    "https://genai.owasp.org/resource/"
    "owasp-top-10-for-agentic-applications-for-2026/"
)
EU_ELI = "http://data.europa.eu/eli/reg/2024/1689/oj"

EXPECTED_OWASP = {
    "LLM01:2026": "Prompt Injection",
    "LLM02:2026": "Sensitive Information Disclosure",
    "LLM03:2026": "Excessive Agency",
    "LLM04:2026": "Supply Chain",
    "LLM05:2026": "Data and Model Poisoning",
    "LLM06:2026": "Unbounded Consumption",
    "LLM07:2026": "Misinformation",
    "LLM08:2026": "Hidden Context Exposure",
    "LLM09:2026": "Vector and Embedding Weaknesses",
    "LLM10:2026": "Improper Output Handling",
}
EXPECTED_NIST = {
    "GOVERN": "Govern",
    "MAP": "Map",
    "MEASURE": "Measure",
    "MANAGE": "Manage",
}
EXPECTED_ATLAS = {
    "AML.T0020": "Training Data Poisoning",
    "AML.T0051": "LLM Prompt Injection",
    "AML.T0053": "AI Agent Tool Invocation",
    "AML.T0069": "Discover LLM System Information",
    "AML.T0070": "RAG Poisoning",
    "AML.T0080": "AI Agent Context Poisoning",
    "AML.T0085.002": "Data from AI Services: Conversation Context and Memory",
    "AML.T0085.003": "Data from AI Services: System Instructions",
    "AML.T0086": "Exfiltration via AI Agent Tool Invocation",
    "AML.T0093": "Prompt Infiltration via Public-Facing Application",
    "AML.T0110": "AI Agent Tool Poisoning",
}
EXPECTED_ASI = {
    "ASI01": "Agent Goal Hijack",
    "ASI02": "Tool Misuse and Exploitation",
    "ASI03": "Identity and Privilege Abuse",
    "ASI04": "Agentic Supply Chain Vulnerabilities",
    "ASI05": "Unexpected Code Execution (RCE)",
    "ASI06": "Memory & Context Poisoning",
    "ASI07": "Insecure Inter-Agent Communication",
    "ASI08": "Cascading Failures",
    "ASI09": "Human-Agent Trust Exploitation",
    "ASI10": "Rogue Agents",
}
EXPECTED_MAPPINGS = {
    "owasp:LLM01:2026": ("atlas:AML.T0051", "atlas:AML.T0093"),
    "owasp:LLM02:2026": (
        "atlas:AML.T0085.003",
        "atlas:AML.T0085.002",
        "atlas:AML.T0086",
    ),
    "owasp:LLM03:2026": ("atlas:AML.T0053", "atlas:AML.T0110"),
    "owasp:LLM05:2026": (
        "atlas:AML.T0020",
        "atlas:AML.T0070",
        "atlas:AML.T0080",
    ),
    "owasp:LLM08:2026": ("atlas:AML.T0085.003", "atlas:AML.T0069"),
}


# OWASP Agentic AI - Threats and Mitigations, T1-T17.
EXPECTED_THREATS = (
    "Memory Poisoning",
    "Tool Misuse",
    "Privilege Compromise",
    "Resource Overload",
    "Cascading Hallucination Attacks",
    "Intent Breaking & Goal Manipulation",
    "Misaligned & Deceptive Behaviors",
    "Repudiation & Untraceability",
    "Identity Spoofing & Impersonation",
    "Overwhelming Human in the Loop",
    "Unexpected RCE and Code Attacks",
    "Agent Communication Poisoning",
    "Rogue Agents in Multi-Agent Systems",
    "Human Attacks on Multi-Agent Systems",
    "Human Manipulation",
    "Insecure Inter-Agent Protocol Abuse",
    "Supply Chain Compromise",
)


def editions(chapters):
    return [prefix + chapter for chapter in chapters for prefix in ("", "en/")]


def table_rows(relative):
    text = (ROOT / relative).read_text(encoding="utf-8")
    return [line for line in text.splitlines() if line.lstrip().startswith("|")]


class FrameworkCrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def entries_for(self, framework):
        return {
            entry["identifier"]: entry
            for entry in self.data["entries"]
            if entry["framework"] == framework
        }

    def test_registry_has_unique_ids_and_required_provenance(self):
        self.assertEqual(self.data["schema_version"], "1.0")
        ids = [entry["id"] for entry in self.data["entries"]]
        self.assertEqual(len(ids), len(set(ids)))
        for entry in self.data["entries"]:
            with self.subTest(entry=entry.get("id")):
                for field in (
                    "id",
                    "framework",
                    "identifier",
                    "name",
                    "version",
                    "source",
                    "verified_at",
                    "chapters",
                ):
                    self.assertTrue(entry.get(field), field)

        mapping_ids = [mapping["id"] for mapping in self.data["mappings"]]
        self.assertEqual(len(mapping_ids), len(set(mapping_ids)))
        for mapping in self.data["mappings"]:
            for field in ("id", "from", "to", "chapter", "verified_at"):
                self.assertTrue(mapping.get(field), field)

    def test_registry_uses_only_official_canonical_or_machine_readable_sources(self):
        expected = {
            "OWASP Top 10 for LLM Applications": ("2026", OWASP_SOURCE),
            "NIST AI RMF": ("1.0", NIST_SOURCE),
            "MITRE ATLAS": ("2026.10", ATLAS_SOURCE),
            "OWASP Top 10 for Agentic Applications": ("2026", ASI_SOURCE),
            "EU AI Act": ("2024/1689", EU_ELI),
        }
        for entry in self.data["entries"]:
            with self.subTest(entry=entry["id"]):
                self.assertIn(entry["framework"], expected)
                self.assertEqual(
                    (entry["version"], entry["source"]), expected[entry["framework"]]
                )

    def test_official_framework_identifiers_and_names_are_exact(self):
        actual_owasp = {
            key: value["name"]
            for key, value in self.entries_for(
                "OWASP Top 10 for LLM Applications"
            ).items()
        }
        actual_nist = {
            key: value["name"]
            for key, value in self.entries_for("NIST AI RMF").items()
        }
        actual_atlas = {
            key: value["name"]
            for key, value in self.entries_for("MITRE ATLAS").items()
        }
        actual_asi = {
            key: value["name"]
            for key, value in self.entries_for(
                "OWASP Top 10 for Agentic Applications"
            ).items()
        }
        self.assertEqual(actual_owasp, EXPECTED_OWASP)
        self.assertEqual(actual_nist, EXPECTED_NIST)
        self.assertEqual(actual_atlas, EXPECTED_ATLAS)
        self.assertEqual(actual_asi, EXPECTED_ASI)

        eu = self.entries_for("EU AI Act")
        self.assertEqual(set(eu), {"Regulation (EU) 2024/1689"})
        self.assertEqual(eu["Regulation (EU) 2024/1689"]["source"], EU_ELI)

    def test_chapter_tables_match_registry_identifiers_and_names(self):
        for entry in self.data["entries"]:
            for relative in editions(entry["chapters"]):
                with self.subTest(entry=entry["id"], chapter=relative):
                    rows = table_rows(relative)
                    self.assertTrue(
                        any(
                            entry["identifier"] in row and entry["name"] in row
                            for row in rows
                        )
                    )

    def test_every_listed_chapter_exists(self):
        listed = []

        def collect(node):
            if isinstance(node, dict):
                listed.extend(node.get("chapters", []))
                node = node.values()
            elif not isinstance(node, list):
                return
            for child in node:
                collect(child)

        collect(self.data)
        self.assertGreater(len(listed), 10)
        self.assertEqual([page for page in listed if not (ROOT / page).is_file()], [])

    def test_agentic_threat_table_lists_every_official_name(self):
        for relative in editions(["16_appendix/D_owasp_agentic_crosswalk.md"]):
            rows = table_rows(relative)
            for number, name in enumerate(EXPECTED_THREATS, start=1):
                with self.subTest(chapter=relative, threat=f"T{number}"):
                    found = [row for row in rows if row.startswith(f"| T{number} ")]
                    self.assertEqual(len(found), 1)
                    self.assertIn(name, found[0])

    def test_owasp_atlas_crosswalk_relations_are_explicit_and_exact(self):
        actual = {
            mapping["from"]: tuple(mapping["to"])
            for mapping in self.data["mappings"]
        }
        self.assertEqual(actual, EXPECTED_MAPPINGS)

        entries = {entry["id"]: entry for entry in self.data["entries"]}
        for mapping in self.data["mappings"]:
            identifiers = [entries[mapping["from"]]["identifier"]] + [
                entries[target]["identifier"] for target in mapping["to"]
            ]
            for relative in editions([mapping["chapter"]]):
                with self.subTest(mapping=mapping["id"], chapter=relative):
                    self.assertTrue(
                        any(
                            all(identifier in row for identifier in identifiers)
                            for row in table_rows(relative)
                        )
                    )

    def test_validator_rejects_duplicate_missing_and_unofficial_entries(self):
        from tools.validate_framework_crosswalk import validate_registry_data

        duplicate = copy.deepcopy(self.data)
        duplicate["entries"].append(copy.deepcopy(duplicate["entries"][0]))
        self.assertTrue(validate_registry_data(duplicate, ROOT))

        missing = copy.deepcopy(self.data)
        del missing["entries"][0]["verified_at"]
        self.assertTrue(validate_registry_data(missing, ROOT))

        unofficial = copy.deepcopy(self.data)
        unofficial["entries"][0]["source"] = "https://example.com/top-10.json"
        self.assertTrue(validate_registry_data(unofficial, ROOT))

        broken_reference = copy.deepcopy(self.data)
        broken_reference["mappings"][0]["to"] = ["atlas:AML.T9999"]
        self.assertTrue(validate_registry_data(broken_reference, ROOT))

        malformed = copy.deepcopy(self.data)
        malformed["entries"][0]["framework"] = ["OWASP"]
        malformed["mappings"][0]["to"] = [{"id": "atlas:AML.T0051"}]
        self.assertTrue(validate_registry_data(malformed, ROOT))

    def test_validator_cli_passes_repository_registry(self):
        result = subprocess.run(
            ["python3", "tools/validate_framework_crosswalk.py"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
