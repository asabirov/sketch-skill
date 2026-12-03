import importlib.util
import json
import pathlib
import tempfile
import unittest


SCRIPT = pathlib.Path(__file__).parents[1] / "scripts" / "check_library.py"


def load_module():
    spec = importlib.util.spec_from_file_location("check_library", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class LibraryCheckTests(unittest.TestCase):
    def setUp(self):
        self.module = load_module()

    def findings_for(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "pattern.md"
            path.write_text(text, encoding="utf-8")
            return self.module.check_file(path)

    def assert_finds_source(self, text):
        findings = self.findings_for(text)
        self.assertTrue(any("Source line" in finding for finding in findings))

    def test_rejects_a_plain_source_note(self):
        self.assert_finds_source("A note source: first")

    def test_rejects_a_source_note_in_an_html_comment(self):
        self.assert_finds_source("<!-- Source: example -->")

    def test_rejects_a_source_note_in_single_star_emphasis(self):
        self.assert_finds_source("*Source:*")

    def test_rejects_a_source_note_in_double_star_emphasis(self):
        self.assert_finds_source("**Source**:")

    def test_rejects_a_source_note_in_underscore_emphasis(self):
        self.assert_finds_source("_Source_:")

    def test_rejects_a_source_note_in_html_tags(self):
        self.assert_finds_source("<b>Source</b>:")

    def test_rejects_a_source_note_in_any_case(self):
        self.assert_finds_source("sOuRcE: example")

    def test_rejects_a_source_note_with_spaces_before_the_colon(self):
        self.assert_finds_source("Source : example")

    def test_allows_neutral_text(self):
        self.assertEqual([], self.findings_for("resource: a list"))
        self.assertEqual([], self.findings_for("the source of the data"))

    def test_rejects_invalid_encoding(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "pattern.md"
            path.write_bytes(b"Source: example\n\xff")
            findings = self.module.check_tree(pathlib.Path(directory))
        self.assertTrue(findings)

    def test_main_checks_a_given_root(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "pattern.md"
            path.write_text("Source: example\n", encoding="utf-8")
            result = self.module.main(["--root", directory])
        self.assertEqual(1, result)

    def test_rejects_an_unknown_category_in_a_patterns_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: dtaa/catalog -->", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name dtaa/catalog" in finding for finding in findings))

    def test_rejects_an_unknown_pattern_in_a_patterns_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: content/not-a-pattern -->", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name content/not-a-pattern" in finding for finding in findings))

    def test_name_check_uses_the_supplied_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "data" / "sample").mkdir(parents=True)
            (root / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/missing-pattern` shows a count.\n", encoding="utf-8")
            result = self.module.main(["--root", str(root)])
        self.assertEqual(1, result)

    def test_rejects_a_malformed_patterns_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: data/catalog2 -->", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name data/catalog2" in finding for finding in findings))

    def test_rejects_an_unknown_name_in_a_library_sketch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "data" / "sample").mkdir(parents=True)
            (root / "data" / "sample" / "sketch.html").write_text(
                "<span>data/missing-pattern</span>", encoding="utf-8")
            result = self.module.main(["--root", str(root)])
        self.assertEqual(1, result)

    def test_rejects_an_unknown_name_in_references(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "references").mkdir()
            (repo / "references" / "sample.md").write_text(
                "<!-- Patterns: data/missing-pattern -->", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name data/missing-pattern" in finding for finding in findings))

    def test_allows_a_slash_pair_with_an_unknown_category(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "data" / "sample").mkdir(parents=True)
            (root / "data" / "sample" / "pattern.md").write_text(
                "The ratio is 44/100 and the date is 2026/11.\n", encoding="utf-8")
            result = self.module.main(["--root", str(root)])
        self.assertEqual(0, result)

    def test_name_check_reads_the_target_map(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "scripts").mkdir()
            (repo / "scripts" / "name_map.json").write_text(
                json.dumps({"library": {"old/sample": "data/sample"}, "templates": {}}),
                encoding="utf-8")
            (repo / "library" / "data" / "sample").mkdir(parents=True)
            (repo / "library" / "data" / "sample" / "pattern.md").write_text(
                "Related: `old/sample` shows a count.\n", encoding="utf-8")
            mapped = self.module.check_names(repo / "library")
            self.assertFalse(any("old/sample" in finding for finding in mapped))
            (repo / "library" / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/nothing` shows a count.\n", encoding="utf-8")
            unmapped = self.module.check_names(repo / "library")
            self.assertTrue(any("unknown name data/nothing" in finding for finding in unmapped))

    def test_rejects_a_backticked_name_with_an_unknown_category_in_a_related_line(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data" / "sample").mkdir(parents=True)
            (repo / "library" / "data" / "sample" / "pattern.md").write_text(
                "Related: `zzz/none` and `chat/chat-list` show a count.\n",
                encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name zzz/none" in finding for finding in findings))
        self.assertTrue(any("unknown name chat/chat-list" in finding for finding in findings))

    def test_rejects_a_patterns_entry_with_an_underscore(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: data/catalog_typo -->", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name data/catalog_typo" in finding for finding in findings))

    def test_rejects_a_patterns_entry_with_two_slashes(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: data/catalog/extra -->", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name data/catalog/extra" in finding for finding in findings))

    def test_rejects_a_pattern_annotation_with_an_underscore(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "data" / "sample").mkdir(parents=True)
            (root / "data" / "sample" / "sketch.html").write_text(
                "<span>Pattern: data/catalog_typo</span>", encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name data/catalog_typo" in finding for finding in findings))

    def test_rejects_a_pattern_annotation_with_two_slashes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "data" / "sample").mkdir(parents=True)
            (root / "data" / "sample" / "sketch.html").write_text(
                "<span>Pattern: data/catalog/extra</span>", encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name data/catalog/extra" in finding for finding in findings))

    def test_rejects_a_related_reference_with_an_underscore(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "library" / "data" / "sample").mkdir()
            (repo / "library" / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/catalog_typo` shows a count.\n", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name data/catalog_typo" in finding for finding in findings))

    def test_rejects_a_related_reference_with_two_slashes(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "library" / "data" / "sample").mkdir()
            (repo / "library" / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/catalog/extra` shows a count.\n", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name data/catalog/extra" in finding for finding in findings))

    def test_rejects_a_backticked_word_without_a_slash_in_a_related_line(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data").mkdir(parents=True)
            (repo / "library" / "data" / "sample").mkdir()
            (repo / "library" / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/empty-state` holds the forms, and this page uses `ghost-rows`.\n",
                encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name data/empty-state" in finding for finding in findings))
        self.assertTrue(any("unknown name ghost-rows" in finding for finding in findings))

    def test_rejects_a_component_label_with_an_underscore(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span class=\"sketch-muted\">communication/chat-list_typo</span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name communication/chat-list_typo" in finding for finding in findings))

    def test_rejects_a_component_label_with_an_extra_segment(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span class=\"sketch-muted\">communication/chat-list/extra</span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name communication/chat-list/extra" in finding for finding in findings))

    def test_rejects_a_component_label_with_a_plus_suffix(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span class=\"sketch-muted\">communication/chat-list+typo</span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name communication/chat-list+typo" in finding for finding in findings))

    def test_rejects_a_component_label_with_a_trailing_slash(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span class=\"sketch-muted\">communication/chat-list/</span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name communication/chat-list/" in finding for finding in findings))

    def test_rejects_a_component_label_with_a_misspelled_category(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span class=\"sketch-muted\">communciation/chat-list</span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name communciation/chat-list" in finding for finding in findings))

    def test_rejects_a_component_label_with_an_unknown_category(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span>zzz/chat-list</span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name zzz/chat-list" in finding for finding in findings))

    def test_allows_a_slash_pair_inside_a_sentence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<p>read/write access</p>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertFalse(any("read/write" in finding for finding in findings))

    def test_rejects_a_component_label_with_spaces_around_it(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span class=\"sketch-muted\"> communciation/chat-list </span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name communciation/chat-list" in finding for finding in findings))

    def test_rejects_a_component_label_with_newlines_around_it(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span>\n  zzz/chat-list\n</span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name zzz/chat-list" in finding for finding in findings))

    def test_rejects_a_component_label_with_an_underscore_in_a_unknown_category(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span>zzz/chat-list_typo</span>",
                encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name zzz/chat-list_typo" in finding for finding in findings))

    def test_rejects_a_pattern_label_with_an_unknown_category_in_inline_markup(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "chat-list").mkdir(parents=True)
            (root / "communication" / "avatar-badges").mkdir()
            (root / "communication" / "avatar-badges" / "sketch.html").write_text(
                "<span>Pattern: <code>dtaa/catalog</code></span>", encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name dtaa/catalog" in finding for finding in findings))

    def test_rejects_a_patterns_entry_with_a_plus_suffix(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "navigation" / "account-menu").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: navigation/account-menu+typo -->", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name navigation/account-menu+typo" in finding for finding in findings))

    def test_rejects_a_pattern_annotation_without_a_category(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "communication" / "comment-row").mkdir(parents=True)
            (root / "communication" / "comment-thread").mkdir()
            (root / "communication" / "comment-thread" / "sketch.html").write_text(
                "<span>Pattern: comment-comment-thread</span>", encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name comment-comment-thread" in finding for finding in findings))

    def test_rejects_a_parent_segment_in_a_name(self):
        with tempfile.TemporaryDirectory() as directory:
            outer = pathlib.Path(directory)
            root = outer / "library"
            (root / "data" / "sample").mkdir(parents=True)
            (outer / "etc").mkdir()
            (root / "data" / "sample" / "sketch.html").write_text(
                "<span>data/../../etc</span>", encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name data/../../etc" in finding for finding in findings))

    def test_rejects_a_related_entry_with_a_plus_suffix(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "navigation" / "account-menu").mkdir(parents=True)
            (repo / "library" / "navigation" / "account-menu" / "pattern.md").write_text(
                "Related: `navigation/account-menu+typo` shows a count.\n", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name navigation/account-menu+typo" in finding for finding in findings))

    def test_rejects_a_related_entry_without_a_category(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "communication" / "comment-thread").mkdir(parents=True)
            (repo / "library" / "communication" / "comment-thread" / "pattern.md").write_text(
                "Related: `comment-comment-thread` shows a count.\n", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name comment-comment-thread" in finding for finding in findings))

    def test_rejects_a_patterns_comment_with_a_word_without_a_slash(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "library" / "data" / "catalog").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: data/catalog, comment-comment-thread -->", encoding="utf-8")
            findings = self.module.check_names(repo / "library")
        self.assertTrue(any("unknown name comment-comment-thread" in finding for finding in findings))
