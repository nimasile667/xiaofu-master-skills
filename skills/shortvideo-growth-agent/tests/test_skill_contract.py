import json
import re
import runpy
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]


class SkillContractTests(unittest.TestCase):
    def test_required_files_exist(self):
        required = [
            "SKILL.md",
            "references/knowledge-intake.md",
            "references/creator-buddy-integration.md",
            "references/drama-skills-integration.md",
            "references/production.workflow.json",
            "scripts/validate_installation.py",
            "tests/test_validate_learning_record.py",
            "tests/test_skill_contract.py",
            "agents/openai.yaml",
            "references/workflow.md",
            "references/output-contract.md",
            "references/knowledge-contract.md",
            "references/preference-learning.md",
            "references/reference-intake.md",
            "references/script-reference-fastlane.md",
            "references/evidence-case-retrieval.md",
            "scripts/validate_learning_record.py",
        ]
        for relative in required:
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_all_local_markdown_links_resolve_inside_package(self):
        for doc in ROOT.rglob("*.md"):
            for target in re.findall(r"\[[^\]\n]+\]\(([^()\s]+)\)", doc.read_text(encoding="utf-8")):
                if target.startswith(("https://", "http://", "#")):
                    continue
                dest = (doc.parent / target.split("#", 1)[0]).resolve()
                self.assertTrue(dest.is_relative_to(ROOT.resolve()), (doc.name, target))
                self.assertTrue(dest.is_file(), (doc.name, target))

    def test_machine_readable_graph_edges_have_existing_endpoints(self):
        graph = json.loads((ROOT / "references" / "production.workflow.json").read_text(encoding="utf-8"))
        nodes = {node["id"] for node in graph["nodes"]}
        lanes = {lane["id"] for lane in graph["lanes"]}
        self.assertEqual(len(nodes), len(graph["nodes"]))
        for node in graph["nodes"]:
            self.assertIn(node["lane"], lanes)
        for edge in graph["edges"]:
            self.assertIn(edge["from"], nodes)
            self.assertIn(edge["to"], nodes)

    def test_nested_creator_and_oside_entries_are_detected(self):
        helper = runpy.run_path(str(ROOT / "scripts" / "validate_installation.py"))
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            examples = [
                ("creator-buddy/video-Skills", "space-video", "space-video"),
                ("creator-buddy/gzh-Skills", "xhs-hotnotes", "xiaohongshu-search"),
                ("creator-buddy/xhs-Skills", "space-xhs-hotspot", "space-xhs-hotspot"),
                ("oside-higgsfield/skills", "higgsfield-camera", "higgsfield-camera"),
                ("", "oside-higgsfield", "higgsfield"),
            ]
            for relative, directory, declared in examples:
                dest = root / relative / directory / "SKILL.md"
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(f"---\nname: {declared}\n---\n", encoding="utf-8")
            inventory = dict(helper["extension_inventory"](root))
            for _, directory, _ in examples:
                self.assertEqual("entry-present", inventory[directory])
            self.assertEqual("entry-present", helper["probe"](root, "xiaohongshu-search"))

    def test_entrypoint_preserves_approval_and_scope_boundaries(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        required_phrases = [
            "五个候选选题",
            "用户确认脚本",
            "不调用图片生成",
            "明确批准入库",
            "结构通过不等于生成质量通过",
            "不得跨业务",
        ]
        for phrase in required_phrases:
            self.assertIn(phrase, text)

    def test_feedback_learning_contract_is_discoverable(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references" / "workflow.md").read_text(encoding="utf-8")
        output = (ROOT / "references" / "output-contract.md").read_text(
            encoding="utf-8"
        )
        preference = (ROOT / "references" / "preference-learning.md").read_text(
            encoding="utf-8"
        )

        for state in [
            "package-review",
            "feedback-confirmation",
            "revision",
            "finalized-package",
        ]:
            self.assertIn(state, workflow)
        self.assertIn("适用小付master收录/学习", skill)
        self.assertIn("每段严格 `≤30秒`", workflow)
        self.assertIn("版本决策表", output)
        self.assertIn("修改原因确认表", output)
        self.assertIn("最终采用清单", output)
        self.assertIn("本次已应用习惯", output)
        self.assertIn("artifact_id", preference)
        self.assertIn("global-personal", preference)
        self.assertIn("preference learning", preference)
        self.assertIn("effect learning", preference)

    def test_no_external_service_dependency_is_declared(self):
        yaml = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertNotIn("dependencies:", yaml)
        self.assertNotIn("api_key", yaml.lower())

    def test_reference_route_is_independent_and_not_auto_promoted(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        reference = (ROOT / "references" / "reference-intake.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references" / "workflow.md").read_text(encoding="utf-8")
        self.assertIn("reference-intake", skill)
        self.assertIn("reference-intake → reference-analysis → reference-archived", workflow)
        self.assertIn("无法保存原片", reference)
        self.assertIn("未经具体业务验证", reference)
        self.assertIn("不借助 Cookie", reference)

    def test_storyboard_breakdown_routes_after_measured_shots(self):
        helper = runpy.run_path(str(ROOT / "scripts" / "validate_installation.py"))
        name = "storyboard-shot-breakdown"
        self.assertIn(name, helper["optional_names"]())
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.assertEqual("not-installed", helper["probe"](root, name))
            entry = root / name / "SKILL.md"
            entry.parent.mkdir()
            entry.write_text("---\nname: other\n---\n", encoding="utf-8")
            self.assertEqual("invalid-entry", helper["probe"](root, name))
            entry.write_text("---\nname: storyboard-shot-breakdown\n---\n", encoding="utf-8")
            self.assertEqual("entry-present", helper["probe"](root, name))
        for relative in [
            "SKILL.md",
            "references/reference-intake.md",
            "references/script-reference-fastlane.md",
            "references/knowledge-intake.md",
        ]:
            text = (ROOT / relative).read_text(encoding="utf-8")
            self.assertIn("video-shots", text, relative)
            self.assertIn("storyboard-shot-breakdown", text, relative)
            self.assertIn("reference-media-analysis", text, relative)

    def test_script_reference_fastlane_preserves_single_gate_and_archive_boundary(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references" / "workflow.md").read_text(encoding="utf-8")
        output = (ROOT / "references" / "output-contract.md").read_text(encoding="utf-8")
        route = (ROOT / "references" / "script-reference-fastlane.md").read_text(encoding="utf-8")
        self.assertIn("script-reference-fastlane.md", skill)
        self.assertIn("script-reference-alignment", workflow)
        self.assertIn("跳过五选题", route)
        self.assertIn("借鉴结构与节奏", route)
        self.assertIn("一次对齐审批", route)
        self.assertIn("脚本内容", output)
        self.assertIn("不可照搬内容", output)
        self.assertIn("每段提示词 ≤30 秒", route)
        self.assertIn("不会自动进入通用灵感", route)

    def test_two_stage_package_review_and_diagram_paths(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references" / "workflow.md").read_text(encoding="utf-8")
        output = (ROOT / "references" / "output-contract.md").read_text(encoding="utf-8")
        fastlane = (ROOT / "references" / "script-reference-fastlane.md").read_text(encoding="utf-8")
        diagram = json.loads(
            (ROOT / "references" / "production.workflow.json").read_text(
                encoding="utf-8"
            )
        )
        edges = {(edge["from"], edge["to"]) for edge in diagram["edges"]}
        for relation in [
            ("project_scope", "direct_script"),
            ("direct_script", "script_draft"),
            ("script_draft", "asset_prompt"),
            ("asset_prompt", "asset_review"),
            ("asset_review", "asset_prompt"),
            ("asset_review", "segment_prompt"),
            ("segment_prompt", "prompt_review"),
            ("prompt_review", "segment_prompt"),
            ("prompt_review", "video_qa"),
        ]:
            self.assertIn(relation, edges)
        self.assertNotIn(("direct_script", "topic_options"), edges)
        self.assertIn("资产提示词确认后", skill)
        self.assertIn("asset-prompt-review", workflow)
        self.assertIn("seedance-prompt-review", workflow)
        self.assertIn("资产提示词审核", output)
        self.assertIn("提示词审核", output)
        self.assertIn("资产提示词确认后", fastlane)

    def test_user_facing_agent_name_is_xiaofu_master(self):
        yaml = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('display_name: "小付master"', yaml)
        self.assertIn("$shortvideo-growth-agent", yaml)
        self.assertIn("小付master", yaml)
        self.assertIn("# 小付master", skill)

    def test_evidence_case_retrieval_is_scoped_and_auditable(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references" / "workflow.md").read_text(encoding="utf-8")
        output = (ROOT / "references" / "output-contract.md").read_text(
            encoding="utf-8"
        )
        evidence = (ROOT / "references" / "evidence-case-retrieval.md").read_text(
            encoding="utf-8"
        )

        self.assertIn("evidence-case-retrieval.md", skill)
        self.assertIn("锚点案例", workflow)
        self.assertIn("案例依据卡", output)
        for phrase in [
            "只选一个锚点案例",
            "复测状态",
            "可迁移结构",
            "不可照搬表达",
            "不得声称已验证",
            "不自动写入知识库",
        ]:
            self.assertIn(phrase, evidence)


if __name__ == "__main__":
    unittest.main()
