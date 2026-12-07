import importlib.util
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "validate_learning_record.py"
SPEC = importlib.util.spec_from_file_location("validate_learning_record", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class ValidateLearningRecordTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.vault = Path(self.temp.name)
        (self.vault / "raw" / "02-资产" / "品牌内容").mkdir(parents=True)
        (self.vault / "raw" / "02-资产" / "品牌内容" / "brief.md").write_text(
            "# approved brief\n", encoding="utf-8"
        )
        nested_raw = self.vault / "raw" / "02-资产" / "示例项目" / "品牌内容"
        nested_raw.mkdir(parents=True)
        (nested_raw / "brief.md").write_text("# nested brief\n", encoding="utf-8")
        render = self.vault / "raw" / "02-资产" / "品牌内容" / "render.mp4"
        render.write_bytes(b"\x00\x00\x00\x18ftypisom\x00\x00\x00\x00")
        self.note_dir = self.vault / "wiki" / "02-资产" / "品牌内容"
        self.note_dir.mkdir(parents=True)

    def tearDown(self):
        self.temp.cleanup()

    def write_note(self, **overrides):
        values = {
            "domain": "品牌内容",
            "category": "资产",
            "learning_status": "approved",
            "source": "[[raw/02-资产/品牌内容/brief.md]]",
            "extra_frontmatter": "",
            "sections": "\n".join(
                [
                    "## 摘要\n已批准案例。",
                    "## 核心内容\n最终版本与适用边界。",
                    "## 关系\n仅用于当前业务。",
                    "## 来源依据\n用户明确批准。",
                    "## 相关页面\n无。",
                ]
            ),
        }
        values.update(overrides)
        note = self.note_dir / "case.md"
        note.write_text(
            f"""---
title: 测试案例
type: asset
category: {values['category']}
domain: {values['domain']}
status: active
created: 2025-01-01
updated: 2025-01-01
case_id: SV-20250101-001
learning_status: {values['learning_status']}
approved_on: 2025-01-01
approval_basis: user-explicit
{values['extra_frontmatter']}sources:
  - \"{values['source']}\"
tags:
  - 短视频
---

# 测试案例

{values['sections']}
""",
            encoding="utf-8",
        )
        return note

    def test_accepts_approved_record_with_resolving_source(self):
        result = MODULE.validate_record(self.write_note(), self.vault)
        self.assertEqual([], result.errors)

    def test_accepts_generic_reference_with_original_video_and_hash(self):
        raw = self.vault / "raw" / "03-资源" / "通用灵感"
        raw.mkdir(parents=True)
        video = raw / "reference.mp4"
        video.write_bytes(b"\x00\x00\x00\x18ftypisom\x00\x00\x00\x00")
        self.note_dir = self.vault / "wiki" / "03-资源" / "通用灵感"
        self.note_dir.mkdir(parents=True)
        fields = (
            'learning_kind: reference\n'
            'reference_video: "[[raw/03-资源/通用灵感/reference.mp4]]"\n'
            f'raw_sha256: {hashlib.sha256(video.read_bytes()).hexdigest()}\n'
            'quality_basis: user-selected\n'
            'method_status: candidate\n'
        )
        note = self.write_note(
            domain="通用灵感",
            category="资源",
            source="[[raw/03-资源/通用灵感/reference.mp4]]",
            extra_frontmatter=fields,
        )
        self.assertEqual([], MODULE.validate_record(note, self.vault).errors)

    def test_rejects_reference_with_wrong_hash(self):
        raw = self.vault / "raw" / "03-资源" / "通用灵感"
        raw.mkdir(parents=True)
        video = raw / "reference.mp4"
        video.write_bytes(b"\x00\x00\x00\x18ftypisom\x00\x00\x00\x00")
        self.note_dir = self.vault / "wiki" / "03-资源" / "通用灵感"
        self.note_dir.mkdir(parents=True)
        note = self.write_note(
            domain="通用灵感",
            category="资源",
            source="[[raw/03-资源/通用灵感/reference.mp4]]",
            extra_frontmatter=(
                'learning_kind: reference\n'
                'reference_video: "[[raw/03-资源/通用灵感/reference.mp4]]"\n'
                f'raw_sha256: {"0" * 64}\n'
                'quality_basis: user-selected\n'
                'method_status: candidate\n'
            ),
        )
        self.assertIn("raw_sha256 mismatch", MODULE.validate_record(note, self.vault).errors)

    def test_rejects_unconfirmed_method_claimed_as_active(self):
        raw = self.vault / "raw" / "03-资源" / "通用灵感"
        raw.mkdir(parents=True)
        video = raw / "reference.mp4"
        video.write_bytes(b"\x00\x00\x00\x18ftypisom\x00\x00\x00\x00")
        self.note_dir = self.vault / "wiki" / "03-资源" / "通用灵感"
        self.note_dir.mkdir(parents=True)
        note = self.write_note(
            domain="通用灵感",
            category="资源",
            source="[[raw/03-资源/通用灵感/reference.mp4]]",
            extra_frontmatter=(
                'learning_kind: reference\n'
                'reference_video: "[[raw/03-资源/通用灵感/reference.mp4]]"\n'
                f'raw_sha256: {hashlib.sha256(video.read_bytes()).hexdigest()}\n'
                'quality_basis: user-selected\n'
                'method_status: active\n'
            ),
        )
        self.assertIn(
            "reference method_status must remain candidate",
            MODULE.validate_record(note, self.vault).errors,
        )

    def test_accepts_custom_domain_config(self):
        (self.vault / "xiaofu-domains.json").write_text('["自有栏目"]', encoding="utf-8")
        raw = self.vault / "raw" / "02-资产" / "自有栏目"
        raw.mkdir(parents=True)
        (raw / "brief.md").write_text("source", encoding="utf-8")
        self.note_dir = self.vault / "wiki" / "02-资产" / "自有栏目"
        self.note_dir.mkdir(parents=True)
        note = self.write_note(domain="自有栏目", source="[[raw/02-资产/自有栏目/brief.md]]")
        self.assertEqual([], MODULE.validate_record(note, self.vault).errors)

    def test_rejects_unsuitable_config_directory_names(self):
        for payload in ['["../other"]', '["X:Y"]', '[]', '{}']:
            with self.subTest(payload=payload):
                (self.vault / "xiaofu-domains.json").write_text(payload, encoding="utf-8")
                self.assertFalse(MODULE.validate_record(self.write_note(), self.vault).ok)

    def test_rejects_asset_segment_identifier(self):
        values = self.finalized_fields(final_decisions=["asset|picture|all|S01|v1|adopted|final|na"])
        result = MODULE.validate_record(self.write_note(extra_frontmatter=values), self.vault)
        self.assertIn("asset final_decision segment_id must be na", result.errors)

    def test_rejects_unapproved_record(self):
        result = MODULE.validate_record(
            self.write_note(learning_status="proposed"), self.vault
        )
        self.assertIn("learning_status must be approved", result.errors)

    def test_rejects_domain_path_mismatch(self):
        result = MODULE.validate_record(
            self.write_note(domain="产品演示"), self.vault
        )
        self.assertTrue(any("domain path mismatch" in error for error in result.errors))

    def test_rejects_missing_source_target(self):
        result = MODULE.validate_record(
            self.write_note(source="[[raw/02-资产/品牌内容/missing.md]]"), self.vault
        )
        self.assertTrue(any("source target missing" in error for error in result.errors))

    def test_rejects_learning_record_without_raw_evidence(self):
        wiki_source = self.vault / "wiki" / "02-资产" / "品牌内容" / "prior.md"
        wiki_source.write_text("# prior\n", encoding="utf-8")
        result = MODULE.validate_record(
            self.write_note(source="[[wiki/02-资产/品牌内容/prior.md]]"), self.vault
        )
        self.assertIn(
            "learning record requires at least one Raw source", result.errors
        )

    def test_accepts_same_domain_raw_source_with_extra_hierarchy(self):
        result = MODULE.validate_record(
            self.write_note(
                source="[[raw/02-资产/示例项目/品牌内容/brief.md]]"
            ),
            self.vault,
        )
        self.assertEqual([], result.errors)

    def test_rejects_raw_source_from_another_domain(self):
        other = self.vault / "raw" / "02-资产" / "产品演示"
        other.mkdir(parents=True)
        (other / "brief.md").write_text("# other domain\n", encoding="utf-8")
        result = MODULE.validate_record(
            self.write_note(source="[[raw/02-资产/产品演示/brief.md]]"), self.vault
        )
        self.assertIn("Raw source domain mismatch", result.errors)

    def test_rejects_raw_source_containing_two_known_domains(self):
        mixed = self.vault / "raw" / "02-资产" / "品牌内容" / "产品演示"
        mixed.mkdir(parents=True)
        (mixed / "brief.md").write_text("# mixed domain\n", encoding="utf-8")
        result = MODULE.validate_record(
            self.write_note(
                source="[[raw/02-资产/品牌内容/产品演示/brief.md]]"
            ),
            self.vault,
        )
        self.assertIn("Raw source must identify exactly one known domain", result.errors)

    def test_rejects_missing_required_section(self):
        sections = "\n".join(
            [
                "## 摘要\n已批准案例。",
                "## 核心内容\n最终版本。",
                "## 关系\n仅用于当前业务。",
                "## 来源依据\n用户明确批准。",
            ]
        )
        result = MODULE.validate_record(self.write_note(sections=sections), self.vault)
        self.assertIn("missing section: 相关页面", result.errors)

    def finalized_fields(self, **overrides):
        final = self.note_dir / "final-package.md"
        final.write_text("# final package\n", encoding="utf-8")
        target = self.note_dir / "target.md"
        target.write_text("# target\n", encoding="utf-8")
        values = {
            "learning_kind": "finalized-package",
            "final_artifact": "[[wiki/02-资产/品牌内容/final-package.md]]",
            "confirmed_reason": "镜头目标更明确，删除无法验证的风格词。",
            "reason_status": "confirmed",
            "habit_scope": "domain",
            "finalization_phrase": "适用小付master收录/学习",
            "target_page": "[[wiki/02-资产/品牌内容/target.md]]",
            "final_decisions": [
                "asset|asset-character|all|na|v4|adopted|final|na",
                "seedance-prompt|prompt-main|9x16|S01|v3|adopted|final|30",
                "seedance-prompt|prompt-main|16x9|S01|v2|adopted|final|29.5",
            ],
        }
        values.update(overrides)
        return "".join(
            [
                f"learning_kind: {values['learning_kind']}\n",
                f'final_artifact: "{values["final_artifact"]}"\n',
                f'confirmed_reason: "{values["confirmed_reason"]}"\n',
                f"reason_status: {values['reason_status']}\n",
                f"habit_scope: {values['habit_scope']}\n",
                f'finalization_phrase: "{values["finalization_phrase"]}"\n',
                "target_pages:\n",
                f'  - "{values["target_page"]}"\n',
                "final_decisions:\n",
                *[f'  - "{item}"\n' for item in values["final_decisions"]],
            ]
        )

    def test_accepts_finalized_preference_record(self):
        note = self.write_note(extra_frontmatter=self.finalized_fields())
        result = MODULE.validate_record(note, self.vault)
        self.assertEqual([], result.errors)

    def test_finalized_package_can_archive_unconfirmed_diff_without_promoting_habit(self):
        fields = self.finalized_fields()
        fields = "".join(
            line
            for line in fields.splitlines(keepends=True)
            if not line.startswith(("confirmed_reason:", "reason_status:", "habit_scope:"))
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertEqual([], result.errors)

    def test_legacy_learning_record_remains_compatible(self):
        result = MODULE.validate_record(self.write_note(), self.vault)
        self.assertEqual([], result.errors)

    def test_rejects_finalized_record_without_resolving_final_artifact(self):
        fields = self.finalized_fields(
            final_artifact="[[wiki/02-资产/品牌内容/missing-final.md]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertTrue(any("final_artifact target missing" in e for e in result.errors))

    def test_rejects_finalized_record_without_confirmed_reason(self):
        fields = self.finalized_fields(confirmed_reason="")
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("confirmed_reason must be non-empty", result.errors)

    def test_rejects_finalized_record_with_invalid_habit_scope(self):
        fields = self.finalized_fields(habit_scope="cross-business")
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn(
            "habit_scope must be project, domain, or global-personal",
            result.errors,
        )

    def test_rejects_finalized_record_without_exact_finalization_phrase(self):
        fields = self.finalized_fields(finalization_phrase="请收录")
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn(
            "finalization_phrase must equal 适用小付master收录/学习",
            result.errors,
        )

    def test_rejects_finalized_record_without_resolving_target_pages(self):
        fields = self.finalized_fields(
            target_page="[[wiki/02-资产/品牌内容/missing-target.md]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertTrue(any("target_page target missing" in e for e in result.errors))

    def test_rejects_raw_source_path_traversal_into_wiki(self):
        escaped = self.note_dir / "escaped-source.md"
        escaped.write_text("# escaped\n", encoding="utf-8")
        result = MODULE.validate_record(
            self.write_note(
                source="[[raw/../wiki/02-资产/品牌内容/escaped-source.md]]"
            ),
            self.vault,
        )
        self.assertIn("Raw source must resolve inside vault/raw", result.errors)

    def test_rejects_target_page_path_traversal_out_of_wiki(self):
        fields = self.finalized_fields(
            target_page="[[wiki/../raw/02-资产/品牌内容/brief.md]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("target_page must resolve inside vault/wiki", result.errors)

    def test_rejects_target_page_from_another_domain(self):
        other = self.vault / "wiki" / "02-资产" / "产品演示"
        other.mkdir(parents=True)
        (other / "target.md").write_text("# other target\n", encoding="utf-8")
        fields = self.finalized_fields(
            target_page="[[wiki/02-资产/产品演示/target.md]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("target_page domain mismatch", result.errors)

    def test_rejects_system_index_as_target_page(self):
        index = self.note_dir / "index.md"
        index.write_text("# index\n", encoding="utf-8")
        fields = self.finalized_fields(
            target_page="[[wiki/02-资产/品牌内容/index.md]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn(
            "target_page must be a content page, not an index or log",
            result.errors,
        )

    def test_rejects_duplicate_frontmatter_key(self):
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter="title: 重复标题\n"), self.vault
        )
        self.assertIn("duplicate frontmatter key: title", result.errors)

    def test_rejects_finalization_phrase_without_learning_kind(self):
        result = MODULE.validate_record(
            self.write_note(
                extra_frontmatter='finalization_phrase: "适用小付master收录/学习"\n'
            ),
            self.vault,
        )
        self.assertIn(
            "specialized learning fields require learning_kind", result.errors
        )

    def test_rejects_final_artifact_without_learning_kind(self):
        final = self.note_dir / "orphan-final.md"
        final.write_text("# final\n", encoding="utf-8")
        result = MODULE.validate_record(
            self.write_note(
                extra_frontmatter=(
                    'final_artifact: "[[wiki/02-资产/品牌内容/orphan-final.md]]"\n'
                )
            ),
            self.vault,
        )
        self.assertIn(
            "specialized learning fields require learning_kind", result.errors
        )

    def test_rejects_empty_learning_kind_without_crashing(self):
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter="learning_kind:\n"), self.vault
        )
        self.assertIn("invalid learning_kind: []", result.errors)

    def test_rejects_final_manifest_outside_asset_category(self):
        project = self.vault / "wiki" / "01-项目" / "品牌内容"
        project.mkdir(parents=True)
        (project / "manifest.md").write_text("# wrong category\n", encoding="utf-8")
        fields = self.finalized_fields(
            final_artifact="[[wiki/01-项目/品牌内容/manifest.md]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("final_artifact must be inside wiki/02-资产", result.errors)

    def test_rejects_final_manifest_from_another_domain(self):
        other = self.vault / "wiki" / "02-资产" / "产品演示"
        other.mkdir(parents=True)
        (other / "manifest.md").write_text("# other manifest\n", encoding="utf-8")
        fields = self.finalized_fields(
            final_artifact="[[wiki/02-资产/产品演示/manifest.md]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("final_artifact domain mismatch", result.errors)

    def test_rejects_unconfirmed_reason_promotion(self):
        fields = self.finalized_fields(reason_status="inferred")
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("reason_status must be confirmed", result.errors)

    def test_rejects_nonadopted_final_decision(self):
        fields = self.finalized_fields(
            final_decisions=[
                "seedance-prompt|prompt-main|9x16|S01|v3|modified|final|30"
            ]
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("final_decision must be adopted and final", result.errors)

    def test_rejects_segment_over_thirty_seconds(self):
        fields = self.finalized_fields(
            final_decisions=[
                "seedance-prompt|prompt-main|9x16|S01|v3|adopted|final|30.1"
            ]
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("final_decision duration must be >0 and <=30", result.errors)

    def test_rejects_missing_independent_format_identifier(self):
        fields = self.finalized_fields(
            final_decisions=[
                "seedance-prompt|prompt-main||S01|v3|adopted|final|30"
            ]
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("final_decision identifiers must be non-empty", result.errors)

    def test_rejects_unknown_final_decision_artifact_kind(self):
        fields = self.finalized_fields(
            final_decisions=[
                "video|prompt-main|9x16|S01|v3|adopted|final|30"
            ]
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("invalid final_decision artifact_kind: video", result.errors)

    def test_rejects_asset_disguised_as_seedance_prompt(self):
        fields = self.finalized_fields(
            final_decisions=[
                "seedance-prompt|asset-character|9x16|na|v4|adopted|final|na"
            ]
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn(
            "seedance-prompt requires a real segment_id and duration >0 and <=30",
            result.errors,
        )

    def test_rejects_asset_with_video_duration(self):
        fields = self.finalized_fields(
            final_decisions=["asset|asset-character|all|na|v4|adopted|final|10"]
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("asset final_decision duration must be na", result.errors)

    def effect_fields(self, **overrides):
        values = {
            "render_evidence": "[[raw/02-资产/品牌内容/render.mp4]]",
            "visible_evidence": "角色身份稳定，片段结束状态可见。",
            "qa_result": "pass",
        }
        values.update(overrides)
        return "".join(
            [
                "learning_kind: effect\n",
                f'render_evidence: "{values["render_evidence"]}"\n',
                f'visible_evidence: "{values["visible_evidence"]}"\n',
                f"qa_result: {values['qa_result']}\n",
            ]
        )

    def test_accepts_effect_record_with_actual_video_evidence(self):
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=self.effect_fields()), self.vault
        )
        self.assertEqual([], result.errors)

    def test_accepts_supported_video_container_signatures(self):
        samples = {
            "sample.mov": b"\x00\x00\x00\x18ftypqt  \x00\x00\x00\x00",
            "sample.webm": b"\x1aE\xdf\xa3\x9fB\x86\x81\x01",
            "sample.avi": b"RIFF\x10\x00\x00\x00AVI ",
        }
        for filename, payload in samples.items():
            with self.subTest(filename=filename):
                path = self.vault / "raw" / "02-资产" / "品牌内容" / filename
                path.write_bytes(payload)
                fields = self.effect_fields(
                    render_evidence=f"[[raw/02-资产/品牌内容/{filename}]]"
                )
                result = MODULE.validate_record(
                    self.write_note(extra_frontmatter=fields), self.vault
                )
                self.assertEqual([], result.errors)

    def test_rejects_effect_record_without_video_and_qa_evidence(self):
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter="learning_kind: effect\n"), self.vault
        )
        self.assertIn("missing effect field: render_evidence", result.errors)
        self.assertIn("missing effect field: visible_evidence", result.errors)
        self.assertIn("missing effect field: qa_result", result.errors)

    def test_rejects_text_file_with_video_extension(self):
        fake = self.vault / "raw" / "02-资产" / "品牌内容" / "fake.mp4"
        fake.write_text("not a video", encoding="utf-8")
        fields = self.effect_fields(
            render_evidence="[[raw/02-资产/品牌内容/fake.mp4]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn(
            "render_evidence has no recognized video container signature",
            result.errors,
        )

    def test_rejects_render_evidence_path_traversal_into_wiki(self):
        fake = self.note_dir / "fake.mp4"
        fake.write_bytes(b"\x00\x00\x00\x18ftypisom\x00\x00\x00\x00")
        fields = self.effect_fields(
            render_evidence="[[raw/../wiki/02-资产/品牌内容/fake.mp4]]"
        )
        result = MODULE.validate_record(
            self.write_note(extra_frontmatter=fields), self.vault
        )
        self.assertIn("render_evidence must be a durable Raw video", result.errors)


if __name__ == "__main__":
    unittest.main()
