import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import check_blog_images as images
import write_release_log as writer


POLICY = {"blogImagePolicy": "latin-euro"}
MDX = """export const metadata = {"coverImage": "posts/table.webp"};
<Image src={getImageUrl('posts/receipt.webp')} alt="Dutch receipt" />
"""


class BlogImageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.inventory = self.root / "image-inventory.json"
        (self.root / "reviewed.mdx").write_text(MDX)
        (self.root / "assets").mkdir()
        self.assets = []
        for name in ["table.webp", "receipt.webp"]:
            data = name.encode()
            (self.root / "assets" / name).write_bytes(data)
            self.assets.append(dict(file=name, sha256=hashlib.sha256(data).hexdigest(),
                                    localeFit="neutral", localeEvidence="No visible text"))
        self.inventory.write_text(json.dumps({"assets": self.assets}))
        self.record = dict(slug="lunch", date="2025-01-02", hash=hashlib.sha256(MDX.encode()).hexdigest())

    def test_text_conflicts(self):
        for text in ["납부 방법", "餐厅", "領収書", "€ 10\n合計", "$25", "£2", "₩ 10"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                images.check_text("neutral-name.webp", text)
        for text in ["", "Koffie met crème € 3,50", "Totaal incl. btw"]:
            images.check_text("bon.webp", text)

    def test_only_static_image_sources_count(self):
        js = MDX.replace('"coverImage"', "coverImage").replace(" src=", "\n  src=")
        self.assertEqual(images.image_names(js), {"table.webp", "receipt.webp"})
        for mdx in [
            MDX.replace("src=", "src={other} placeholder="),
            MDX.replace("src=", "src={other} src="),
            MDX.replace("src=", "srcSet={other} src="),
            MDX.replace("'posts/receipt.webp'", "filename"),
            MDX.replace('"posts/table.webp"', '"posts/table.webp" + suffix'),
            MDX + "![additional photo](other.webp)",
            MDX + '<img src="other.webp" />',
        ]:
            with self.subTest(mdx=mdx), self.assertRaises(ValueError):
                images.image_names(mdx)

    def test_explicit_review_is_never_silently_ignored(self):
        with self.assertRaisesRegex(ValueError, "blogImagePolicy"):
            images.check_releases({}, [self.record], [self.inventory])
        argv = ["writer", "--profile", "sample", "--records", "records.json",
                "--check", "--image-review", str(self.inventory)]
        with patch.object(sys, "argv", argv), patch.object(sys, "stderr", io.StringIO()) as stderr:
            with self.assertRaises(SystemExit) as error:
                writer.main()
            self.assertEqual(error.exception.code, 2)
            self.assertIn("--image-review", stderr.getvalue())

    def test_missing_inspection_or_asset_fails_before_ocr(self):
        for assets in [self.assets[:1], self.assets[1:], self.assets * 2,
                       [self.assets[0], dict(self.assets[1], localeFit="unclear")],
                       [self.assets[0], dict(self.assets[1], localeEvidence=" ")]]:
            self.inventory.write_text(json.dumps({"assets": assets}))
            with self.subTest(assets=assets), self.assertRaises(ValueError):
                images.validate_review(self.inventory)

    def test_changed_crop_requires_new_review(self):
        (self.root / "assets/receipt.webp").write_bytes(b"new")
        with self.assertRaisesRegex(ValueError, "stale image hash"):
            images.validate_review(self.inventory)

    @patch.object(images, "scan_images")
    def test_exact_article_and_batch_coverage(self, scan):
        other = dict(self.record, slug="other", hash="b" * 64)
        images.check_releases(POLICY, [self.record], [self.inventory])
        self.assertEqual({p.name for p in scan.call_args.args[0]}, {"table.webp", "receipt.webp"})
        with self.assertRaisesRegex(ValueError, "per new release"):
            images.check_releases(POLICY, [self.record, other], [self.inventory])
        with self.assertRaisesRegex(ValueError, "exact MDX"):
            images.check_releases(POLICY, [self.record, other], [self.inventory, self.inventory])
        images.check_releases({}, [self.record], [])
        images.check_releases(POLICY, [], [])

    def test_ocr_failures_and_incomplete_results_do_not_pass(self):
        for output in ['[]', '"ok"', '[null, ""]', '["", "납부 방법"]']:
            with patch.object(images.subprocess, "run", return_value=SimpleNamespace(stdout=output)):
                with self.assertRaises(ValueError):
                    images.validate_review(self.inventory)
        with patch.object(images.subprocess, "run", side_effect=FileNotFoundError):
            with self.assertRaisesRegex(ValueError, "OCR failed"):
                images.validate_review(self.inventory)

    def test_writer_blocks_before_put_and_keeps_review_private(self):
        previous = dict(self.record, slug="past", date="2025-01-01", hash="a" * 64)
        records = [previous, self.record]
        path = self.root / "records.json"
        path.write_text(json.dumps(records))
        args = SimpleNamespace(records=path, profile="sample", key="releases.json",
                               image_review=[], allow_backfill=False, check=False)
        profiles = self.root / ".local/context/ink-profiles.local.json"
        profiles.parent.mkdir(parents=True)
        profiles.write_text(json.dumps({"profiles": {"sample": {
            **POLICY, "imageUploadConfig": str(self.root / "upload.json")}}}))
        (self.root / "upload.json").write_text(json.dumps(dict(
            bucket="sample", region="eu-west-1", access_key_id="test", secret_access_key="test")))
        calls = []

        def request(req, **kwargs):
            if isinstance(req, str):
                return io.BytesIO(path.read_bytes())
            calls.append(req.get_method())
            if req.get_method() == "GET":
                return io.BytesIO(json.dumps([previous]).encode())
            self.assertEqual(json.loads(req.data), records)
            response = io.BytesIO()
            response.status = 200
            return response

        # Run the real client against a temporary profile with all HTTP mocked.
        (self.root / ".agents").symlink_to(images.ROOT / ".agents", target_is_directory=True)
        with patch.object(writer, "ROOT", self.root), patch.object(writer.urllib.request, "urlopen", request), \
                patch.object(sys, "stdout", io.StringIO()):
            with self.assertRaisesRegex(ValueError, "--image-review"):
                writer.publish(args)
            self.assertEqual(calls, ["GET"])
            args.image_review = [self.inventory]
            with patch.object(images.subprocess, "run", return_value=SimpleNamespace(stdout='["", "납부 방법"]')):
                with self.assertRaisesRegex(ValueError, "non-Latin"):
                    writer.publish(args)
            self.assertEqual(calls, ["GET", "GET"])
            with patch.object(images, "scan_images"):
                writer.publish(args)
            self.assertEqual(calls, ["GET", "GET", "GET", "PUT"])
