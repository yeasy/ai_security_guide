"""Check facts that the book states in more than one place."""

import ast
import builtins
import json
import re
import symtable
import textwrap
import unittest
from pathlib import Path

import check_project_rules


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ("", "en/")
PAGES = sorted(path.relative_to(ROOT).as_posix() for path in ROOT.glob("[01]*_*/*.md"))

# Names that a page tells the reader to provide. Anything else is a typo or a lost import.
SUPPLIED_BY_READER = {
    "08_architecture/8.4_security_sdlc.md": {"user_input"},
    "09_io_protection/9.1_input_validation.md": {"count_tokens"},
    "09_io_protection/9.2_output_moderation.md": {"CHECK_INTERVAL", "model", "moderator"},
    "09_io_protection/9.4_watermarking_detection.md": {"inputs", "model"},
    "10_operations/10.5_fallback_strategy.md": {
        "ModelUnavailableError", "Request", "Response", "SafetyCheckUnavailableError",
        "load_canned_responses",
    },
    "10_operations/10.6_modern_redteam_tools.md": {"attacker_chat", "scorer", "target_chat"},
    "11_agent_foundations/11.1_agent_implementation.md": {
        "SYSTEM_PROMPT", "TOOL_DEFINITIONS", "execute", "model", "tool_result",
    },
    "13_agent_architecture/13.2_architectural_defenses.md": {"Decision", "Provenance"},
}


def read(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8")


def fenced(text: str) -> list[tuple[str, str]]:
    """Return (language, content) for each fenced block, including indented ones."""
    pattern = r"^( *)(`{3,})(\w*)[^\n]*\n(.*?)^\1\2\s*$"
    return [(m[3], m[4]) for m in re.finditer(pattern, text, re.MULTILINE | re.DOTALL)]


def prose(text: str) -> str:
    return re.sub(r"^( *)(`{3,}).*?^\1\2\s*$", "", text, flags=re.MULTILINE | re.DOTALL)


def title(name: str) -> str:
    return re.search(r"^#+ (.+?)\s*$", read(name), re.MULTILINE)[1]


class BookConsistencyTests(unittest.TestCase):
    def test_trace_table_identifies_each_span_and_its_parent(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition):
                page = read(edition + "10_operations/10.1_monitoring.md")
                fields = next(line.split("|")[1] for line in page.splitlines()
                              if line.startswith("| ") and "`trace_id`" in line)
                for name in ("trace_id", "span_id", "parent_span_id"):
                    self.assertIn(f"`{name}`", fields)

    def test_contents_match_page_headings(self):
        for edition in EDITIONS:
            entries = re.findall(r"\* \[(.+?)\]\((\S+?\.md)\)", read(edition + "SUMMARY.md"))
            self.assertGreater(len(entries), 100)
            for name, target in entries:
                with self.subTest(contents=edition + target):
                    self.assertEqual(title(edition + target), name)

    def test_editions_have_the_same_structure(self):
        def outline(text):
            body = prose(text)
            return (
                [language for language, _ in fenced(text)],
                [len(mark) for mark in re.findall(r"^(#+) ", body, re.MULTILINE)],
                len(re.findall(r"^ *\|", body, re.MULTILINE)),
            )

        for page in PAGES:
            with self.subTest(page=page):
                self.assertEqual(outline(read(page)), outline(read("en/" + page)))

    def test_editions_cite_the_same_evidence(self):
        def evidence(text):
            return (
                set(re.findall(r"CVE-\d{4}-\d+", text)),
                set(re.findall(r"\bC-\d+\b", text)),
                set(re.findall(r"arxiv\.org/abs/(\d{4}\.\d+)", text)),
                set(re.findall(r"AML\.[A-Z]+\d+(?:\.\d+)?", text)),
            )

        for page in PAGES:
            with self.subTest(page=page):
                self.assertEqual(evidence(read(page)), evidence(read("en/" + page)))

    def test_english_edition_keeps_every_identifier(self):
        """Inline code in ASCII is a name or value, not wording, so both editions need it."""
        def identifiers(text):
            return {code for code in re.findall(r"(?<!`)`([^`\n]+)`(?!`)", prose(text)) if code.isascii()}

        for page in PAGES:
            with self.subTest(page=page):
                self.assertEqual(identifiers(read(page)) - identifiers(read("en/" + page)), set())

    def test_reference_list_matches_across_editions(self):
        def entries(name):
            return {
                number: re.findall(r"\]\((https?://[^)\s]+)\)", entry)
                for number, entry in re.findall(r"^(\d+)\.\s+(.+)$", read(name), re.M)
            }

        chinese, english = (entries(edition + "16_appendix/C_references.md") for edition in EDITIONS)
        self.assertGreater(len(chinese), 300)
        self.assertEqual(chinese, english)

    def test_citation_gate_reads_ranges_and_both_languages(self):
        for text, expected in (
            ("（[附录 C-3](../C.md) 至 C-5）", [3, 4, 5]),
            ("（[附录 C-3](../C.md)、C-998）", [3, 998]),
            ("([Appendix C-3](../C.md) through C-5, and C-999)", [3, 4, 5, 999]),
            ("ABC-12 与 C-3PO 不是编号", []),
        ):
            with self.subTest(text=text):
                cited = check_project_rules.cited_appendix_c_numbers(text)
                self.assertEqual([number for _, number in cited], expected)

    def test_glossary_terms_keep_one_translation(self):
        for page in PAGES:
            with self.subTest(page=page):
                self.assertNotRegex(read(page), r"混淆代理(?!人)|Token（令牌）")

    def test_cited_references_exist(self):
        for edition in EDITIONS:
            defined = re.findall(r"^(\d+)\. ", read(edition + "16_appendix/C_references.md"), re.MULTILINE)
            numbers = {int(number) for number in defined}
            self.assertGreater(len(numbers), 300)
            for page in PAGES:
                for number in re.findall(r"\bC-(\d+)\b", read(edition + page)):
                    with self.subTest(page=edition + page, reference=number):
                        self.assertIn(int(number), numbers)

    def test_figures_are_numbered_in_order(self):
        for edition, pattern in (("", r"^图 (\d+)-(\d+)："), ("en/", r"^Figure (\d+)-(\d+): ")):
            captions: dict[str, list[int]] = {}
            for page in PAGES:
                for chapter, number in re.findall(pattern, read(edition + page), re.MULTILINE):
                    captions.setdefault(chapter, []).append(int(number))
            self.assertGreater(len(captions), 10)
            for chapter, numbers in captions.items():
                with self.subTest(edition=edition or "zh", chapter=chapter):
                    self.assertEqual(numbers, list(range(1, len(numbers) + 1)))

    def test_json_samples_parse(self):
        checked = 0
        for edition in EDITIONS:
            for page in PAGES:
                for language, sample in fenced(read(edition + page)):
                    if language == "json":
                        with self.subTest(page=edition + page, sample=sample[:60]):
                            json.loads(sample)
                            checked += 1
        self.assertGreater(checked, 10)

    def test_python_samples_define_every_name_they_use(self):
        supplied: dict[str, set[str]] = {}
        for edition in EDITIONS:
            for page in PAGES:
                known = set(dir(builtins)) | {"__conditional_annotations__"}
                for language, sample in fenced(read(edition + page)):
                    if language != "python":
                        continue
                    with self.subTest(page=edition + page, sample=sample[:60]):
                        # A coroutine wrapper lets samples use top-level await.
                        wrapped = "async def sample():\n" + textwrap.indent(sample, "    ")
                        names = [n.name for n in ast.parse(wrapped).body[0].body
                                 if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
                        self.assertEqual(len(names), len(set(names)), "defined twice in one sample")
                        module = symtable.symtable(wrapped, page, "exec")
                        scope = next(s for s in module.get_children() if s.get_name() == "sample")
                        known |= set(scope.get_locals())
                        missing, scopes = set(), [scope]
                        while scopes:
                            scope = scopes.pop()
                            scopes += scope.get_children()
                            missing |= {s.get_name() for s in scope.get_symbols()
                                        if s.is_referenced() and s.is_global()} - known
                        supplied.setdefault(edition + page, set()).update(missing)
        supplied = {page: names for page, names in supplied.items() if names}
        expected = {edition + page: names for edition in EDITIONS
                    for page, names in SUPPLIED_BY_READER.items()}
        self.assertEqual(supplied, expected)


if __name__ == "__main__":
    unittest.main()
