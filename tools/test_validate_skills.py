"""Regression tests for the repository's skill validator."""

import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "validate_skills", Path(__file__).with_name("validate-skills.py")
)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)

FRONTMATTER = """---
name: example-skill
description: >-
  Checks a local input file. Use when validating
  a bundled example.
license: MIT # Repository license
compatibility: Python 3.11 or later.
metadata:
  author: example-org
  version: "1.0"
---
"""

BODY = """# Example Skill

## Guardrails

Use Fact, Inference, Speculation, Unverified, and `[PoB2 not simulated]`.
Never request POESESSID or copy GPL-3.0 code.

## Workflow

Run `python3 scripts/check.py`.

## Examples

Pass the supplied JSON input to the script.

## Output format

Return the result as JSON.

## References

See [Input guide](references/input.md).
"""


class ValidateSkillTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.skill = Path(temp.name) / "example-skill"
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "references/input.md").write_text("# Input\n", encoding="utf-8")
        (self.skill / "scripts").mkdir()
        (self.skill / "scripts/check.py").touch()

    def validate(self, frontmatter=FRONTMATTER, body=BODY):
        (self.skill / "SKILL.md").write_text(frontmatter + body, encoding="utf-8")
        return validator.validate_skill(self.skill)

    def test_valid_folded_yaml_and_linked_reference(self):
        self.assertEqual(self.validate(), [])

    def test_malformed_yaml_is_rejected(self):
        invalid = FRONTMATTER.replace('version: "1.0"', 'version: ["1.0"')
        self.assertTrue(any("YAML" in error for error in self.validate(invalid)))

    def test_duplicate_yaml_keys_are_rejected(self):
        invalid = FRONTMATTER.replace("name: example-skill", "name: wrong\nname: example-skill")
        self.assertTrue(any("duplicate YAML key" in error for error in self.validate(invalid)))

    def test_mapping_values_must_be_strings(self):
        invalid = FRONTMATTER.replace('version: "1.0"', "version: 1.0")
        self.assertTrue(any("metadata.version" in error for error in self.validate(invalid)))

    def test_empty_description_is_rejected(self):
        invalid = FRONTMATTER.replace(
            ">-\n  Checks a local input file. Use when validating\n  a bundled example.", '"  "'
        )
        self.assertTrue(any("description" in error for error in self.validate(invalid)))

    def test_reference_must_exist(self):
        body = BODY.replace("references/input.md", "references/missing.md")
        self.assertTrue(any("missing.md" in error for error in self.validate(body=body)))

    def test_reference_must_be_linked_directly(self):
        (self.skill / "references/extra.md").touch()
        self.assertTrue(any("extra.md" in error for error in self.validate()))

    def test_link_cannot_escape_the_bundle(self):
        (self.skill.parent / "outside.md").touch()
        body = BODY + "\n[Outside](../outside.md)\n"
        self.assertTrue(any("outside.md" in error for error in self.validate(body=body)))

    def test_invalid_path_reports_an_error_without_crashing(self):
        body = BODY + "\n[Invalid](references/%00.md)\n"
        self.assertTrue(any("%00.md" in error for error in self.validate(body=body)))

    def test_long_reference_needs_contents(self):
        ref = self.skill / "references/input.md"
        ref.write_text("Reference detail\n" * 101, encoding="utf-8")
        self.assertTrue(any("contents section" in error for error in self.validate()))
        ref.write_text("## Contents\n\n" + ref.read_text(encoding="utf-8"), encoding="utf-8")
        self.assertEqual(self.validate(), [])

    def test_fenced_headings_do_not_count(self):
        body = BODY.replace("## Workflow", "```md\n## Workflow\n```")
        self.assertTrue(any("## Workflow" in error for error in self.validate(body=body)))

    def test_example_json_must_parse(self):
        (self.skill / "examples").mkdir()
        (self.skill / "examples/data.json").write_text("{oops}", encoding="utf-8")
        self.assertTrue(any("examples/data.json" in error for error in self.validate()))


if __name__ == "__main__":
    unittest.main()
