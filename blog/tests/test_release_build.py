import contextlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('release_build',ROOT/'blog/scripts/build.py')
build=importlib.util.module_from_spec(spec);spec.loader.exec_module(build)

class ReleaseBuildTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.out=Path(self.temp.name)/'site'
    def test_current_release_excludes_drafts_everywhere(self):
        with contextlib.redirect_stdout(io.StringIO()): report=build.build(self.out)
        for slug in report['excluded']:
            self.assertFalse((self.out/'blog'/slug).exists(),slug)
            self.assertNotIn('/blog/'+slug+'/',(self.out/'sitemap.xml').read_text())
            self.assertNotIn('blog/'+slug+'/',(self.out/'blog/index.html').read_text())
            for p in report['published']:
                self.assertNotIn('/blog/'+slug+'/',(self.out/'blog'/p['slug']/'index.html').read_text())
        for p in report['published']:
            self.assertTrue((self.out/'blog'/p['slug']/'index.html').is_file())
            self.assertTrue((self.out/'blog'/p['slug']/'article.md').is_file())
        self.assertFalse((self.out/'blog/drafts').exists())
        self.assertFalse((self.out/'.git').exists())
    def test_publishing_a_dated_draft_updates_build_only(self):
        old=build.ROOT; self.addCleanup(setattr,build,'ROOT',old)
        fake=Path(self.temp.name)/'source'
        shutil.copytree(old,fake,ignore=shutil.ignore_patterns('.git','node_modules','dist','__pycache__'))
        build.ROOT=fake
        meta=fake/'blog/on-chain-go/metadata.json'
        source_before=(old/'blog/on-chain-go/metadata.json').read_text()
        value=json.loads(meta.read_text());value['draft']=False;meta.write_text(json.dumps(value))
        with contextlib.redirect_stdout(io.StringIO()): build.build(self.out)
        page=(self.out/'blog/on-chain-go/index.html').read_text()
        self.assertIn('<time datetime="2026-10-03">03-10-2026</time>',page)
        self.assertNotIn('name="robots" content="noindex',page)
        self.assertIn('blog/on-chain-go/',(self.out/'blog/index.html').read_text())
        self.assertIn('blog/on-chain-go/',(self.out/'sitemap.xml').read_text())
        self.assertEqual((old/'blog/on-chain-go/metadata.json').read_text(),source_before)
    def test_missing_date_for_published_article_fails_closed(self):
        old=build.ROOT; self.addCleanup(setattr,build,'ROOT',old)
        fake=Path(self.temp.name)/'src';fake.mkdir();build.ROOT=fake
        d=fake/'blog'/'example';d.mkdir(parents=True)
        (d/'metadata.json').write_text(json.dumps({'slug':'example','draft':False,'date':None}))
        (d/'index.html').write_text('<main class="article-page"></main>')
        (d/'article.md').write_text('# Example')
        with self.assertRaisesRegex(ValueError,'requires date'): build.metadata()
    def test_draft_with_a_date_is_still_excluded(self):
        old=build.ROOT; self.addCleanup(setattr,build,'ROOT',old)
        fake=Path(self.temp.name)/'src';fake.mkdir();build.ROOT=fake
        d=fake/'blog'/'example';d.mkdir(parents=True)
        (d/'metadata.json').write_text(json.dumps({'slug':'example','draft':True,'date':'2026-12-25'}))
        (d/'index.html').write_text('<main class="article-page"></main>')
        (d/'article.md').write_text('# Example')
        self.assertTrue(build.metadata()['example']['draft'])

if __name__=='__main__': unittest.main()
