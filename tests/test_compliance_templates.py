"""Verify the fields available when a reader copies a form on its own."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ComplianceFormsTest(unittest.TestCase):
    def test_contact_details_and_notification_records(self):
        for language, data, heading, fields in (
            ("", ("一般个人信息", "其他个人信息", "不得与"), "事件报告模板",
             ("报告版本", "关联证据编号", "责任人", "复核人", "受影响版本", "是否通知", "判断时间", "判断依据")),
            ("en", ("Ordinary personal data", "Other personal data", "select alone"),
             "Incident Report Template", ("Report version", "Evidence IDs", "Owner", "Reviewer",
                                          "Affected versions", "Notify", "Decision time", "Decision basis")),
        ):
            with self.subTest(language=language):
                text = (ROOT / language / "16_appendix/E_compliance_templates.md").read_text(encoding="utf-8")
                report = text.split(f"## {heading}", 1)[1].split("```text", 1)[1].split("```", 1)[0]
                for item in fields:
                    self.assertIn(item, report)
                for item in data:
                    self.assertIn(item, text.split("### 2.1", 1)[0])
