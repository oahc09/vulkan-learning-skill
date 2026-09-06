from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    result = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip('"')
    return result


class SkillContract(unittest.TestCase):
    def test_required_top_level_files_exist(self):
        for relative in [
            "SKILL.md", "agents/openai.yaml", "references/learning-path.md",
            "references/teaching-method.md", "references/accuracy-baseline.md",
            "references/coverage-index.md",
        ]:
            self.assertTrue((SKILL / relative).is_file(), relative)

    def test_skill_is_explicit_only(self):
        metadata = frontmatter(SKILL / "SKILL.md")
        self.assertEqual(metadata.get("name"), "vulkan-learning-skill")
        self.assertIn("仅在", metadata.get("description", ""))
        self.assertIn("不得触发", metadata.get("description", ""))
        openai = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn("allow_implicit_invocation: false", openai)

    def test_all_stages_have_runtime_contract(self):
        stages = sorted((SKILL / "references/stages").glob("stage-*.md"))
        self.assertEqual(len(stages), 18)
        required = [
            "# Learning Goal", "# Position in the Main Flow",
            "# Prerequisite Recall", "# Opening Question", "# Socratic Flow",
            "# Reveal Rules", "# Required Cards", "# Required Diagrams",
            "# Checkpoint", "# Completion", "# Transition",
        ]
        for order, path in enumerate(stages):
            text = path.read_text(encoding="utf-8")
            meta = frontmatter(path)
            self.assertEqual(int(meta["order"]), order, path.name)
            self.assertGreaterEqual(len(re.findall(r"^## Q\d+", text, re.M)), 3, path.name)
            for heading in required:
                self.assertIn(heading, text, f"{path.name}: {heading}")

    def test_legacy_svg_diagrams_are_removed(self):
        self.assertEqual(list((SKILL / "assets/diagrams").glob("*.svg")), [])

    def test_seven_generated_png_diagrams_exist(self):
        diagrams = sorted((SKILL / "assets/diagrams").glob("*.png"))
        self.assertEqual(len(diagrams), 7)
        for diagram in diagrams:
            self.assertGreater(diagram.stat().st_size, 100_000, diagram.name)

    def test_markdown_links_resolve(self):
        broken = []
        for path in SKILL.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^]]*\]\(([^)#]+)(?:#[^)]*)?\)", text):
                if "://" not in target and not (path.parent / target).resolve().exists():
                    broken.append(f"{path.relative_to(SKILL)} -> {target}")
        self.assertEqual(broken, [])

    def test_object_cards_and_coverage_are_bidirectional(self):
        coverage = (SKILL / "references/coverage-index.md").read_text(encoding="utf-8")
        cards = sorted((SKILL / "references/knowledge-cards/objects").glob("*.md"))
        self.assertGreaterEqual(len(cards), 25)
        for card in cards:
            self.assertIn(f"knowledge-cards/objects/{card.name}", coverage, card.name)
        for target in re.findall(r"`(knowledge-cards/objects/[^`]+\.md)`", coverage):
            self.assertTrue((SKILL / "references" / target).is_file(), target)

    def test_non_object_cards_and_coverage_are_bidirectional(self):
        coverage = (SKILL / "references/coverage-index.md").read_text(encoding="utf-8")
        sections = ["concepts", "flows", "evolution"]
        for section in sections:
            cards = sorted((SKILL / f"references/knowledge-cards/{section}").glob("*.md"))
            self.assertGreater(len(cards), 0, section)
            for card in cards:
                self.assertIn(f"knowledge-cards/{section}/{card.name}", coverage, card.name)
        for target in re.findall(
            r"`(knowledge-cards/(?:concepts|flows|evolution)/[^`]+\.md)`", coverage
        ):
            self.assertTrue((SKILL / "references" / target).is_file(), target)

    def test_frontmatter_is_well_formed(self):
        def check(path: Path, required_keys: list[str]):
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), f"{path}: missing frontmatter")
            end = text.find("\n---\n", 4)
            self.assertGreater(end, 0, f"{path}: unterminated frontmatter")
            block = text[4:end]
            seen = set()
            for line in block.splitlines():
                self.assertRegex(
                    line,
                    r"^(\s*- |\s*[A-Za-z_][A-Za-z0-9_-]*:|#)",
                    f"{path}: bad line {line!r}",
                )
                if not line.lstrip().startswith(("-", "#")):
                    seen.add(line.strip().split(":", 1)[0].strip())
            for key in required_keys:
                self.assertIn(key, seen, f"{path}: missing {key}")

        check(SKILL / "SKILL.md", ["name", "description", "license", "metadata"])
        for card in (SKILL / "references/knowledge-cards").rglob("*.md"):
            check(card, ["id", "type"])
        for stage in (SKILL / "references/stages").glob("stage-*.md"):
            check(stage, ["id", "title", "order", "previous", "next"])

    def test_error_cards_and_coverage_are_bidirectional(self):
        coverage = (SKILL / "references/coverage-index.md").read_text(encoding="utf-8")
        cards = sorted((SKILL / "references/knowledge-cards/errors").glob("*.md"))
        self.assertGreaterEqual(len(cards), 6)
        for card in cards:
            self.assertIn(f"knowledge-cards/errors/{card.name}", coverage, card.name)
        for target in re.findall(r"`(knowledge-cards/errors/[^`]+\.md)`", coverage):
            self.assertTrue((SKILL / "references" / target).is_file(), target)

    def test_quizzes_cover_foundation_stages(self):
        quiz_dir = SKILL / "references/quizzes"
        stage_ids = [
            path.stem for path in sorted((SKILL / "references/stages").glob("stage-0*.md"))
        ]
        self.assertEqual(len(stage_ids), 10)
        for stage_id in stage_ids:
            quiz = quiz_dir / f"quiz-{stage_id}.md"
            self.assertTrue(quiz.is_file(), stage_id)
            text = quiz.read_text(encoding="utf-8")
            meta = frontmatter(quiz)
            self.assertEqual(meta.get("stage"), stage_id, quiz.name)
            self.assertIn("level", meta, quiz.name)
            for tier in ["## R1", "## R2", "## R3"]:
                self.assertIn(tier, text, f"{quiz.name}: {tier}")
            blocks = re.findall(r"^## R\d+[^\n]*\n(.*?)(?=\n## R\d+|\Z)", text, re.S | re.M)
            self.assertEqual(len(blocks), 3, quiz.name)
            for index, block in enumerate(blocks):
                for field in ["Question:", "Expected:", "If-wrong:"]:
                    self.assertIn(field, block, f"{quiz.name} R{index + 1}: {field}")
                for target in re.findall(r"\]\((\.\./[^)]+)\)", block):
                    self.assertTrue((quiz_dir / target).resolve().is_file(), target)

    def test_level_routes_are_gated(self):
        path = (SKILL / "references/learning-path.md").read_text(encoding="utf-8")
        self.assertIn("current_level", path)
        self.assertIn("LEVEL1_ENTRY", path)
        self.assertIn("LEVEL2_ENTRY", path)
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Level 1", skill)
        self.assertIn("复习", skill)
        for stage_file in ["stage-10-lifecycle.md", "stage-14-frame-graph-motivation.md"]:
            text = (SKILL / "references/stages" / stage_file).read_text(encoding="utf-8")
            self.assertIn("---", text)

    def test_runtime_rules_cover_behavior_scenarios(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        method = (SKILL / "references/teaching-method.md").read_text(encoding="utf-8")
        combined = skill + method
        for rule in [
            "understood", "partial", "misconception", "不知道", "一句预览",
            "不改变进度", "暂停", "恢复", "普通问答", "不得触发",
        ]:
            self.assertIn(rule, combined, rule)
        self.assertIn("一次展示 1～3 张", skill)
        self.assertIn("连续两次", skill)

    def test_every_question_has_beginner_protocol(self):
        required = ["Context:", "Question:", "Think time:", "Hint 1:", "Hint 2:", "Reveal:", "Bridge:"]
        for path in sorted((SKILL / "references/stages").glob("stage-*.md")):
            text = path.read_text(encoding="utf-8")
            opening = re.search(r"# Opening Question\n(.*?)(?=\n# Socratic Flow)", text, re.S)
            self.assertIsNotNone(opening, path.name)
            blocks = [opening.group(1)] + re.findall(r"^## Q\d+\n(.*?)(?=\n## Q\d+|\n# )", text, re.S | re.M)
            self.assertGreaterEqual(len(blocks), 4, path.name)
            for index, block in enumerate(blocks):
                for field in required:
                    self.assertIn(field, block, f"{path.name} block {index}: {field}")

    def test_shared_policy_supports_timeout_and_skips(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        method = (SKILL / "references/teaching-method.md").read_text(encoding="utf-8")
        path = (SKILL / "references/learning-path.md").read_text(encoding="utf-8")
        combined = skill + method + path
        for phrase in ["建议思考", "20 秒", "软超时", "跳过本题", "跳过本阶段", "skipped_stages", "revealed_questions"]:
            self.assertIn(phrase, combined, phrase)
        self.assertIn("skipped 不等于 completed", combined)

    def test_accuracy_labels_preserve_core_extension_boundary(self):
        baseline = (SKILL / "references/accuracy-baseline.md").read_text(encoding="utf-8")
        self.assertIn("VK_EXT_descriptor_buffer", baseline)
        self.assertIn("VK_EXT_mesh_shader", baseline)
        self.assertIn("VK_KHR_ray_tracing_pipeline", baseline)
        self.assertIn("非 Core", baseline)
        self.assertIn("Vulkan 1.3", baseline)


if __name__ == "__main__":
    unittest.main()
