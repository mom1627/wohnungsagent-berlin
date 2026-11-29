import unittest

from gewobag_adapter import upload_required


class OptionalUploadTest(unittest.TestCase):
    def test_no_upload_field(self):
        self.assertFalse(upload_required([]))

    def test_optional_upload_does_not_block(self):
        self.assertFalse(upload_required([{"id": "documents", "required": False}]))

    def test_mandatory_upload_blocks(self):
        self.assertTrue(upload_required([{"id": "a", "required": False},
                                         {"id": "wbs_copy", "required": True}]))


if __name__ == "__main__":
    unittest.main()
