import os
from types import SimpleNamespace
from unittest import TestCase

from mkdocs_unused_files.plugin import UnusedFilesPlugin


class TestPageContent(TestCase):
    def test_only_tags_with_file_references_count(self):
        page = SimpleNamespace(file=SimpleNamespace(dest_uri='guide/index.html'))
        html = '''
            <a name="intro"></a><img alt="placeholder">
            <a href="../manual.pdf">Manual</a><img src="icon.png">
        '''
        icon = os.path.join('guide', 'icon.png')
        for types, remaining in (([], []), (['pdf'], [icon]), (['png'], ['manual.pdf'])):
            with self.subTest(file_types=types):
                plugin = UnusedFilesPlugin()
                plugin.load_config({'file_types': types})
                plugin.file_list = ['unused.pdf', 'manual.pdf', icon]

                plugin.on_page_content(html, page, None, None)

                self.assertEqual(plugin.file_list, ['unused.pdf'] + remaining)
