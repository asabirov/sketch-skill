import contextlib
import importlib.util
import io
import json
import os
import pathlib
import tempfile
import unittest
import unittest.mock


SCRIPT = pathlib.Path(__file__).parents[1] / "scripts" / "check_library.py"


def load_module():
    spec = importlib.util.spec_from_file_location("check_library", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class _FakeDirEntry:
    """A directory entry that reports a link as a directory or a file."""

    def __init__(self, name, is_dir):
        self.name = name
        self._is_dir = is_dir

    def is_dir(self, follow_symlinks=True):
        return self._is_dir

    def is_file(self, follow_symlinks=True):
        return not self._is_dir

    def is_symlink(self):
        return False


class _LyingScandir:
    """Wrap one scandir result and lie about one entry's type.

    It simulates the race where an entry is a directory or a file when the
    checker lists it, and a link when the checker opens it.
    """

    def __init__(self, real, lie_name, as_dir):
        self._real = real
        self._lie_name = lie_name
        self._as_dir = as_dir

    def __iter__(self):
        for entry in self._real:
            if entry.name == self._lie_name:
                yield _FakeDirEntry(entry.name, self._as_dir)
            else:
                yield entry

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        self._real.close()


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
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: dtaa/catalog -->", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name dtaa/catalog" in finding for finding in findings))

    def test_rejects_an_unknown_pattern_in_a_patterns_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: content/not-a-pattern -->", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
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
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: data/catalog2 -->", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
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
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "references").mkdir()
            (repo / "references" / "sample.md").write_text(
                "<!-- Patterns: data/missing-pattern -->", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name data/missing-pattern" in finding for finding in findings))

    def test_allows_a_slash_pair_with_an_unknown_category(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "data" / "sample").mkdir(parents=True)
            (root / "data" / "sample" / "pattern.md").write_text(
                "Captured: 2026-11-09, recorded by an agent\nBest for: a sample.\nPlatforms: all\nRow opens: no rows.\nPatterns: none\nRelated: none\nThe ratio is 44/100 and the date is 2026/11.\n", encoding="utf-8")
            result = self.module.main(["--root", str(root)])
        self.assertEqual(0, result)

    def test_name_check_reads_the_target_map(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "scripts").mkdir()
            (repo / "scripts" / "name_map.json").write_text(
                json.dumps({"library": {"old/sample": "data/sample"}, "templates": {}}),
                encoding="utf-8")
            (repo / "patterns" / "data" / "sample").mkdir(parents=True)
            (repo / "patterns" / "data" / "sample" / "pattern.md").write_text(
                "Related: `old/sample` shows a count.\n", encoding="utf-8")
            mapped = self.module.check_names(repo / "patterns")
            self.assertFalse(any("old/sample" in finding for finding in mapped))
            (repo / "patterns" / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/nothing` shows a count.\n", encoding="utf-8")
            unmapped = self.module.check_names(repo / "patterns")
            self.assertTrue(any("unknown name data/nothing" in finding for finding in unmapped))

    def test_rejects_a_backticked_name_with_an_unknown_category_in_a_related_line(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data" / "sample").mkdir(parents=True)
            (repo / "patterns" / "data" / "sample" / "pattern.md").write_text(
                "Related: `zzz/none` and `chat/chat-list` show a count.\n",
                encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name zzz/none" in finding for finding in findings))
        self.assertTrue(any("unknown name chat/chat-list" in finding for finding in findings))

    def test_rejects_a_patterns_entry_with_an_underscore(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: data/catalog_typo -->", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name data/catalog_typo" in finding for finding in findings))

    def test_rejects_a_patterns_entry_with_two_slashes(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: data/catalog/extra -->", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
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
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "patterns" / "data" / "sample").mkdir()
            (repo / "patterns" / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/catalog_typo` shows a count.\n", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name data/catalog_typo" in finding for finding in findings))

    def test_rejects_a_related_reference_with_two_slashes(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "patterns" / "data" / "sample").mkdir()
            (repo / "patterns" / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/catalog/extra` shows a count.\n", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name data/catalog/extra" in finding for finding in findings))

    def test_rejects_a_backticked_word_without_a_slash_in_a_related_line(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "patterns" / "data" / "sample").mkdir()
            (repo / "patterns" / "data" / "sample" / "pattern.md").write_text(
                "Related: `data/empty-state` holds the forms, and this page uses `ghost-rows`.\n",
                encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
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
            (repo / "patterns" / "navigation" / "account-menu").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: navigation/account-menu+typo -->", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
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
            root = outer / "patterns"
            (root / "data" / "sample").mkdir(parents=True)
            (outer / "etc").mkdir()
            (root / "data" / "sample" / "sketch.html").write_text(
                "<span>data/../../etc</span>", encoding="utf-8")
            findings = self.module.check_names(root)
        self.assertTrue(any("unknown name data/../../etc" in finding for finding in findings))

    def test_rejects_a_related_entry_with_a_plus_suffix(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "navigation" / "account-menu").mkdir(parents=True)
            (repo / "patterns" / "navigation" / "account-menu" / "pattern.md").write_text(
                "Related: `navigation/account-menu+typo` shows a count.\n", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name navigation/account-menu+typo" in finding for finding in findings))

    def test_rejects_a_related_entry_without_a_category(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "communication" / "comment-thread").mkdir(parents=True)
            (repo / "patterns" / "communication" / "comment-thread" / "pattern.md").write_text(
                "Related: `comment-comment-thread` shows a count.\n", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name comment-comment-thread" in finding for finding in findings))

    def test_rejects_a_patterns_comment_with_a_word_without_a_slash(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data" / "catalog").mkdir(parents=True)
            (repo / "templates").mkdir()
            (repo / "templates" / "sample.html").write_text(
                "<!-- Patterns: data/catalog, comment-comment-thread -->", encoding="utf-8")
            findings = self.module.check_names(repo / "patterns")
        self.assertTrue(any("unknown name comment-comment-thread" in finding for finding in findings))


STATE_PAGE = '<!doctype html><section data-state="first"></section><section data-state="second"></section>'


class RootLayoutTests(unittest.TestCase):
    """The checks of the templates root and the prototypes root."""

    def setUp(self):
        self.module = load_module()

    def write(self, repo, name, text):
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def make_prototype(self, repo, record="`side.html` `first` `second`", side_record="`first` `second`"):
        self.write(repo, "prototypes/support/chat/prototype.md", record)
        self.write(repo, "prototypes/support/chat/side.html", STATE_PAGE)
        if side_record is not None:
            self.write(repo, "prototypes/support/chat/side.md", side_record)

    def test_accepts_a_template_folder_with_one_sketch(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.write(repo, "templates/board/kanban/sketch.html", "<title>x</title>")
            self.assertEqual(self.module.check_template_folders(repo / "templates"), [])

    def test_rejects_a_template_that_is_a_file(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.write(repo, "templates/board/kanban.html", "<title>x</title>")
            findings = self.module.check_template_folders(repo / "templates")
        self.assertTrue(any("a template is a folder" in finding for finding in findings))

    def test_rejects_a_template_folder_with_no_sketch(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.write(repo, "templates/board/kanban/page.html", "<title>x</title>")
            findings = self.module.check_template_folders(repo / "templates")
        self.assertTrue(any("kanban: no sketch.html" in finding for finding in findings))

    def test_accepts_a_prototype_that_names_each_side_and_state(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.make_prototype(repo)
            self.assertEqual(self.module.check_prototypes(repo / "prototypes"), [])

    def test_rejects_a_prototype_with_no_record(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.write(repo, "prototypes/support/chat/side.html", STATE_PAGE)
            findings = self.module.check_prototypes(repo / "prototypes")
        self.assertTrue(any("no prototype.md" in finding for finding in findings))

    def test_rejects_a_prototype_that_does_not_name_a_state(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.make_prototype(repo, record="`side.html` `first`")
            findings = self.module.check_prototypes(repo / "prototypes")
        self.assertTrue(any("prototype.md does not name state second" in finding for finding in findings))

    def test_rejects_a_prototype_that_does_not_name_a_side(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.make_prototype(repo, record="`first` `second`")
            findings = self.module.check_prototypes(repo / "prototypes")
        self.assertTrue(any("prototype.md does not name side.html" in finding for finding in findings))

    def test_rejects_a_side_record_that_does_not_name_a_state(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.make_prototype(repo, side_record="`first`")
            findings = self.module.check_prototypes(repo / "prototypes")
        self.assertTrue(any("side.md does not name state second" in finding for finding in findings))

    def test_rejects_a_side_with_no_record(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.make_prototype(repo, side_record=None)
            findings = self.module.check_prototypes(repo / "prototypes")
        self.assertTrue(any("side.html has no side.md" in finding for finding in findings))

    def test_rejects_a_directory_named_sketch_html(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "templates" / "board" / "kanban" / "sketch.html").mkdir(parents=True)
            findings = self.module.check_template_folders(repo / "templates")
        self.assertTrue(any("sketch.html is not a file" in finding for finding in findings))

    def test_rejects_a_directory_named_prototype_md(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "prototypes" / "support" / "chat" / "prototype.md").mkdir(parents=True)
            findings = self.module.check_prototypes(repo / "prototypes")
        self.assertTrue(any("prototype.md is not a file" in finding for finding in findings))

    def test_rejects_a_side_page_that_is_a_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            self.make_prototype(repo)
            self.write(repo, "prototypes/support/chat/extra.md", "`first` `second`")
            (repo / "prototypes" / "support" / "chat" / "extra.html").mkdir()
            findings = self.module.check_prototypes(repo / "prototypes")
        self.assertTrue(any("extra.md has no sketch" in finding for finding in findings))

    def test_a_name_of_a_template_or_a_prototype_is_known(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "templates" / "board" / "kanban").mkdir(parents=True)
            (repo / "prototypes" / "support" / "chat").mkdir(parents=True)
            name_map = {"library": {}, "templates": {}}
            self.assertTrue(self.module.known_name("board/kanban", name_map, repo / "patterns"))
            self.assertTrue(self.module.known_name("support/chat", name_map, repo / "patterns"))
            self.assertFalse(self.module.known_name("board/missing", name_map, repo / "patterns"))

    def test_the_svg_namespace_is_not_a_web_address(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "page.html"
            path.write_text("document.createElementNS('http://www.w3.org/2000/svg', 'svg')", encoding="utf-8")
            self.assertEqual(self.module.check_file(path), [])
            path.write_text("see http://example.org/page", encoding="utf-8")
            self.assertTrue(any("web address" in finding for finding in self.module.check_file(path)))

    def test_a_count_is_not_a_name(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns" / "data").mkdir(parents=True)
            self.write(repo, "prototypes/support/chat/side.html", "<span>0/0</span> <span>data/missing</span>")
            findings = self.module.check_names(repo / "patterns")
        self.assertFalse(any("0/0" in finding for finding in findings))
        self.assertTrue(any("data/missing" in finding for finding in findings))


class PatternsLineTests(unittest.TestCase):
    def setUp(self):
        self.module = load_module()
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.repo = pathlib.Path(self.directory.name)
        self.write("patterns/data/sheet/pattern.md", "Patterns: none\n\n## Variations\n\n- `browse`: File: sketch.html\n")

    def write(self, name, text):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def findings(self, record, text):
        self.write(record, text)
        return self.module.check_patterns_lines(self.repo / "patterns")

    def test_accepts_patterns_variations_and_none(self):
        self.assertEqual(self.findings("patterns/data/list/pattern.md", "Patterns: data/sheet; data/sheet#browse\n"), [])
        self.assertEqual(self.findings("prototypes/data/import/prototype.md", "Patterns: data/sheet\n"), [])
        template = "<!-- Best for: a list. -->\n<!-- Patterns: data/sheet#browse (slot side); data/sheet -->\n"
        self.assertEqual(self.findings("templates/data/list/sketch.html", template), [])

    def test_rejects_a_record_with_no_patterns_line(self):
        findings = self.findings("prototypes/data/import/prototype.md", "Related: `data/sheet` is a sheet.\n")
        self.assertIn("prototypes/data/import/prototype.md: 0 Patterns lines, not 1", findings)
        findings = self.findings("templates/data/list/sketch.html", "<!-- Best for: a list. -->\n<!doctype html>\n")
        self.assertIn("templates/data/list/sketch.html: 0 Patterns lines, not 1", findings)

    def test_rejects_a_record_with_two_patterns_lines(self):
        findings = self.findings("patterns/data/list/pattern.md", "Patterns: none\nPatterns: data/sheet\n")
        self.assertIn("patterns/data/list/pattern.md: 2 Patterns lines, not 1", findings)
        template = "<!-- Best for: a list. -->\n<!-- Patterns: data/sheet -->\n<!-- Patterns: data/sheet -->\n"
        findings = self.findings("templates/data/list/sketch.html", template)
        self.assertIn("templates/data/list/sketch.html: 2 Patterns lines, not 1", findings)

    def test_rejects_a_patterns_comment_that_is_not_on_line_2(self):
        findings = self.findings("templates/data/list/sketch.html", "<!doctype html>\n<html>\n<!-- Patterns: data/sheet -->\n")
        self.assertEqual(findings, ["templates/data/list/sketch.html: the Patterns comment is not on line 2"])

    def test_rejects_a_name_that_does_not_resolve(self):
        line = "Patterns: data/sheet#peek; data/missing; data/sheet,; data/sheet/../sheet\n"
        findings = self.findings("patterns/data/list/pattern.md", line)
        self.assertEqual(findings, [
            "patterns/data/list/pattern.md: the Patterns line names 'data/sheet#peek', which is no pattern or variation",
            "patterns/data/list/pattern.md: the Patterns line names 'data/missing', which is no pattern or variation",
            "patterns/data/list/pattern.md: the Patterns line names 'data/sheet,', which is no pattern or variation",
            "patterns/data/list/pattern.md: the Patterns line names 'data/sheet/../sheet', which is no pattern or variation",
        ])
        template = "<!-- Best for: a list. -->\n<!-- Patterns: data/sheet#does-not-exist -->\n"
        findings = self.findings("templates/data/list/sketch.html", template)
        self.assertIn(
            "templates/data/list/sketch.html: the Patterns line names 'data/sheet#does-not-exist', which is no pattern or variation",
            findings)

    def test_rejects_a_link_out_of_the_repository(self):
        with tempfile.TemporaryDirectory() as outside:
            outside = pathlib.Path(outside)
            (outside / "pattern.md").write_text("Patterns: none\n", encoding="utf-8")
            (self.repo / "patterns" / "data" / "away").symlink_to(outside, target_is_directory=True)
            (self.repo / "prototypes" / "data" / "import").mkdir(parents=True)
            (self.repo / "prototypes" / "data" / "import" / "prototype.md").symlink_to(outside / "pattern.md")
            findings = self.findings("patterns/data/list/pattern.md", "Patterns: data/away\n")
        self.assertIn("patterns/data/away: a symbolic link outside the repository", findings)
        self.assertIn("prototypes/data/import/prototype.md: a symbolic link outside the repository", findings)
        self.assertIn("patterns/data/list/pattern.md: the Patterns line names 'data/away', which is no pattern or variation", findings)

    def test_rejects_an_empty_patterns_line(self):
        findings = self.findings("patterns/data/list/pattern.md", "Patterns:\n")
        self.assertIn("patterns/data/list/pattern.md: the Patterns line names '', which is no pattern or variation", findings)


class PlatformsLineTests(unittest.TestCase):
    def setUp(self):
        self.module = load_module()
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.repo = pathlib.Path(self.directory.name)
        self.write("patterns/data/sheet/pattern.md", "Platforms: all\nPatterns: none\n")

    def write(self, name, text):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def findings(self, record, text):
        self.write(record, text)
        return self.module.check_platforms_lines(self.repo / "patterns")

    def test_accepts_each_platform_value(self):
        for value in ("mobile app", "desktop app", "web", "all"):
            with self.subTest(value=value):
                self.assertEqual(self.findings("patterns/data/list/pattern.md", f"Platforms: {value}\n"), [])
        self.assertEqual(self.findings("prototypes/data/import/prototype.md", "Platforms: all\n"), [])
        template = "<!-- Best for: a list. -->\n<!-- Patterns: data/sheet -->\n<!-- Platforms: all -->\n"
        self.assertEqual(self.findings("templates/data/list/sketch.html", template), [])

    def test_rejects_a_record_with_no_platforms_line(self):
        findings = self.findings("patterns/data/list/pattern.md", "Patterns: none\n")
        self.assertIn("patterns/data/list/pattern.md: 0 Platforms lines, not 1", findings)
        template = "<!-- Best for: a list. -->\n<!-- Patterns: data/sheet -->\n<!doctype html>\n"
        findings = self.findings("templates/data/list/sketch.html", template)
        self.assertIn("templates/data/list/sketch.html: 0 Platforms lines, not 1", findings)

    def test_rejects_a_record_with_two_platforms_lines(self):
        findings = self.findings("patterns/data/list/pattern.md", "Platforms: all\nPlatforms: web\n")
        self.assertIn("patterns/data/list/pattern.md: 2 Platforms lines, not 1", findings)

    def test_rejects_an_unknown_platform_value(self):
        findings = self.findings("patterns/data/list/pattern.md", "Platforms: phone\n")
        self.assertIn("patterns/data/list/pattern.md: unknown platform 'phone'", findings)
        template = "<!-- Best for: a list. -->\n<!-- Patterns: data/sheet -->\n<!-- Platforms: phone -->\n"
        findings = self.findings("templates/data/list/sketch.html", template)
        self.assertIn("templates/data/list/sketch.html: unknown platform 'phone'", findings)


class NameMapTargetsTests(unittest.TestCase):
    def setUp(self):
        self.module = load_module()
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.repo = pathlib.Path(self.directory.name)

    def write(self, name, text):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def write_map(self, data):
        self.write("scripts/name_map.json", json.dumps(data))

    def findings(self, data):
        self.write_map(data)
        return self.module.check_name_map_targets(self.repo / "patterns")

    def pattern_with_variation(self, name, variation):
        self.write(
            f"patterns/{name}/pattern.md",
            f"Patterns: none\n\n## Variations\n\n- `{variation}`: File: sketch.html\n",
        )

    def test_accepts_targets_that_name_records_and_states(self):
        self.pattern_with_variation("data/sample", "browse")
        self.write("patterns/data/other/pattern.md", "Patterns: none\n")
        self.write("templates/board/kanban/sketch.html", "<title>x</title>")
        self.write("prototypes/support/chat/prototype.md", "Patterns: none\n")
        data = {
            "library": {
                "old/sample": "data/sample#browse",
                "other/alias": "data/other",
                "two/parts": ["data/sample", "data/other"],
                "gone/alias": None,
            },
            "templates": {
                "board/old-kanban": "board/kanban",
                "support/old-chat": "support/chat",
            },
            "paths": {
                "library/old/sample": "patterns/data/sample",
                "templates/board/old-kanban": "templates/board/kanban",
            },
        }
        self.assertEqual(self.findings(data), [])

    def test_rejects_a_library_target_that_is_no_record(self):
        self.write("patterns/data/sample/pattern.md", "Patterns: none\n")
        findings = self.findings({"library": {"old/sample": "data/missing"}, "templates": {}, "paths": {}})
        self.assertTrue(any("targets data/missing, which is no record" in f for f in findings))

    def test_rejects_a_library_target_state_that_the_record_lacks(self):
        self.pattern_with_variation("data/sample", "browse")
        findings = self.findings({"library": {"old/sample": "data/sample#peek"}, "templates": {}, "paths": {}})
        self.assertTrue(any("targets data/sample#peek, which has no such state" in f for f in findings))

    def test_rejects_a_template_target_that_is_no_record(self):
        findings = self.findings({"library": {}, "templates": {"app-shell/no-topbar": "layouts/missing"}, "paths": {}})
        self.assertTrue(any("targets layouts/missing, which is no record" in f for f in findings))

    def test_rejects_a_paths_target_that_is_missing(self):
        self.write("patterns/data/sample/pattern.md", "Patterns: none\n")
        findings = self.findings({"library": {}, "templates": {}, "paths": {"library/old/sample": "patterns/data/missing"}})
        self.assertTrue(any("targets patterns/data/missing, which is missing" in f for f in findings))

    def test_main_reports_a_stale_name_map_target(self):
        self.write_map({"library": {"old/sample": "data/missing"}, "templates": {}, "paths": {}})
        self.write(
            "patterns/data/sample/pattern.md",
            "Captured: 2026-11-09, recorded by an agent\nBest for: a sample.\nPlatforms: all\nRow opens: no rows.\nPatterns: none\nRelated: none\n",
        )
        output = io.StringIO()
        with contextlib.redirect_stderr(output):
            result = self.module.main(["--root", str(self.repo / "patterns")])
        self.assertEqual(1, result)
        self.assertIn("targets data/missing, which is no record", output.getvalue())


class SymlinkScanTests(unittest.TestCase):
    def setUp(self):
        self.module = load_module()

    def test_reports_an_outside_link_in_each_root_without_reading_it(self):
        with tempfile.TemporaryDirectory() as directory:
            base = pathlib.Path(directory)
            repo = base / "repo"
            outside = base / "outside"
            for name in ("patterns", "templates", "prototypes"):
                (repo / name).mkdir(parents=True)
            outside.mkdir()
            target = outside / "outside.md"
            target.write_text("Source: example\nsee http://example.org/page\n", encoding="utf-8")
            os.chmod(target, 0)  # a reader of the link target cannot read it
            for link in ("patterns/away.md", "templates/away.md", "prototypes/away.md"):
                (repo / link).symlink_to(target)
            for name in ("patterns", "templates", "prototypes"):
                (repo / name / "keep.md").write_text("Keep.\n", encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stderr(output):
                result = self.module.main(["--root", str(repo / "patterns")])
            findings = output.getvalue()
            self.assertEqual(1, result)
            for link in ("patterns/away.md", "templates/away.md", "prototypes/away.md"):
                self.assertIn(f"{link}: a symbolic link outside the repository", findings)
            self.assertNotIn("Source line", findings)
            self.assertNotIn("web address", findings)

    def test_reports_a_category_or_record_directory_link_without_listing_it(self):
        for level, link, path in (
            ("category", "awaycat", "patterns/awaycat"),
            ("record", "awayrec", "patterns/data/awayrec"),
        ):
            with self.subTest(level=level):
                with tempfile.TemporaryDirectory() as directory:
                    base = pathlib.Path(directory)
                    repo = base / "repo"
                    outside = base / "outside"
                    for name in ("patterns", "templates", "prototypes"):
                        (repo / name).mkdir(parents=True)
                    (repo / "patterns" / "data").mkdir()
                    outside.mkdir()
                    (outside / "pattern.md").write_text(
                        "Source: example\nsee http://example.org/page\n", encoding="utf-8")
                    (outside / "rec").mkdir()
                    (outside / "rec" / "pattern.md").write_text(
                        "Source: example\nsee http://example.org/page\n", encoding="utf-8")
                    (repo / path).symlink_to(outside, target_is_directory=True)
                    output = io.StringIO()
                    with contextlib.redirect_stderr(output):
                        result = self.module.main(["--root", str(repo / "patterns")])
                    findings = output.getvalue()
                    self.assertEqual(1, result)
                    self.assertIn(f"{path}: a symbolic link outside the repository", findings)
                    self.assertNotIn("pattern.md", findings)
                    self.assertNotIn("Source line", findings)
                    self.assertNotIn("web address", findings)

    def test_reports_a_root_directory_link_without_listing_it(self):
        for name in ("patterns", "templates", "prototypes"):
            with self.subTest(root=name):
                with tempfile.TemporaryDirectory() as directory:
                    base = pathlib.Path(directory)
                    repo = base / "repo"
                    outside = base / "outside"
                    for root_name in ("patterns", "templates", "prototypes"):
                        (repo / root_name).mkdir(parents=True)
                    outside.mkdir()
                    (outside / "pattern.md").write_text(
                        "Source: example\nsee http://example.org/page\n", encoding="utf-8")
                    (outside / "awaycat").mkdir()
                    if name == "patterns":
                        (repo / "templates" / "readme.md").write_text(
                            "See awaycat/xyz here.\n", encoding="utf-8")
                    (repo / name).rmdir()
                    (repo / name).symlink_to(outside, target_is_directory=True)
                    output = io.StringIO()
                    with contextlib.redirect_stderr(output):
                        result = self.module.main(["--root", str(repo / "patterns")])
                    findings = output.getvalue()
                    self.assertEqual(1, result)
                    self.assertIn(f"{name}: a symbolic link outside the repository", findings)
                    self.assertNotIn("pattern.md", findings)
                    self.assertNotIn("unknown name awaycat/xyz", findings)
                    self.assertNotIn("Source line", findings)
                    self.assertNotIn("web address", findings)

    def test_reports_guarded_links_at_each_reader_path(self):
        with tempfile.TemporaryDirectory() as directory:
            base = pathlib.Path(directory)
            repo = base / "repo"
            outside = base / "outside"
            for name in ("patterns/data/sample", "templates/board/kanban",
                         "prototypes/support/chat", "scripts", "docs"):
                (repo / name).mkdir(parents=True)
            outside.mkdir()
            target = outside / "target.md"
            target.write_text("Source: example\nsee http://example.org/page\n", encoding="utf-8")
            os.chmod(target, 0)
            links = (
                "patterns/data/sample/pattern.md",
                "patterns/data/sample/sketch.html",
                "templates/board/kanban/sketch.html",
                "prototypes/support/chat/prototype.md",
                "prototypes/support/chat/side.html",
                "prototypes/support/chat/side.md",
                "scripts/name_map.json",
                "docs/library.md",
                "docs/prototypes.md",
            )
            for link in links:
                (repo / link).symlink_to(target)
            output = io.StringIO()
            with contextlib.redirect_stderr(output):
                result = self.module.main(["--root", str(repo / "patterns")])
            findings = output.getvalue()
            self.assertEqual(1, result)
            for link in links:
                self.assertIn(f"{link}: a symbolic link outside the repository", findings)
            self.assertNotIn("Source line", findings)
            self.assertNotIn("web address", findings)

    def test_reports_a_directory_replaced_by_an_outside_link(self):
        with tempfile.TemporaryDirectory() as directory:
            base = pathlib.Path(directory)
            repo = base / "repo"
            outside = base / "outside"
            (repo / "patterns" / "data").mkdir(parents=True)
            outside.mkdir()
            target = outside / "pattern.md"
            target.write_text("Source: example\nsee http://example.org/page\n", encoding="utf-8")
            os.chmod(target, 0)
            (repo / "patterns" / "data" / "awaycat").symlink_to(outside, target_is_directory=True)
            real_scandir = os.scandir

            def lie(fd):
                return _LyingScandir(real_scandir(fd), "awaycat", True)

            with unittest.mock.patch.object(os, "scandir", side_effect=lie):
                findings = self.module.check_names(repo / "patterns")
            self.assertIn("patterns/data/awaycat: a symbolic link outside the repository", findings)
            self.assertNotIn("Source line", findings)
            self.assertNotIn("web address", findings)

    def test_reports_a_directory_replaced_by_a_regular_file(self):
        with tempfile.TemporaryDirectory() as directory:
            base = pathlib.Path(directory)
            repo = base / "repo"
            (repo / "patterns" / "data").mkdir(parents=True)
            (repo / "patterns" / "data" / "awaycat").write_text("not a directory\n", encoding="utf-8")
            real_scandir = os.scandir

            def lie(fd):
                return _LyingScandir(real_scandir(fd), "awaycat", True)

            with unittest.mock.patch.object(os, "scandir", side_effect=lie):
                findings = self.module.check_tree(repo / "patterns")
            self.assertIn("patterns/data/awaycat: cannot be opened", findings)
            self.assertNotIn("Source line", findings)
            self.assertNotIn("web address", findings)

    def test_does_not_read_a_file_replaced_by_an_outside_link(self):
        with tempfile.TemporaryDirectory() as directory:
            base = pathlib.Path(directory)
            repo = base / "repo"
            outside = base / "outside"
            (repo / "patterns").mkdir(parents=True)
            outside.mkdir()
            target = outside / "away.md"
            target.write_text("Source: example\nsee http://example.org/page\n", encoding="utf-8")
            os.chmod(target, 0)
            (repo / "patterns" / "away.md").symlink_to(target)
            real_scandir = os.scandir
            real_open = os.open
            target_id = (os.stat(target).st_dev, os.stat(target).st_ino)

            def lie(fd):
                return _LyingScandir(real_scandir(fd), "away.md", False)

            def guard(path, flags, *args, **kwargs):
                try:
                    fd = real_open(path, flags, *args, **kwargs)
                except OSError:
                    raise
                try:
                    info = os.fstat(fd)
                except OSError:
                    return fd
                if (info.st_dev, info.st_ino) == target_id:
                    self.fail("the checker opened the link target")
                return fd

            with unittest.mock.patch.object(os, "scandir", side_effect=lie), \
                    unittest.mock.patch.object(os, "open", side_effect=guard):
                findings = self.module.check_tree(repo / "patterns")
            self.assertIn("patterns/away.md: a symbolic link outside the repository", findings)
            self.assertNotIn("Source line", findings)
            self.assertNotIn("web address", findings)

    def test_reports_an_unreadable_documentation_file(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = pathlib.Path(directory)
            (repo / "patterns").mkdir(parents=True)
            (repo / "docs").mkdir()
            library = repo / "docs" / "library.md"
            library.write_text("Patterns: data/sheet\n", encoding="utf-8")
            os.chmod(library, 0)
            findings = self.module.check_names(repo / "patterns")
        self.assertIn("docs/library.md: cannot be opened", findings)


if __name__ == "__main__":
    unittest.main()
