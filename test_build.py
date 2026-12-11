import struct
import unittest
from pathlib import Path

import build


class IllegalExeTests(unittest.TestCase):
    def setUp(self):
        build.build()
        self.path = Path(build.OUTPUT)
        self.data = self.path.read_bytes()

    def test_mz_header(self):
        self.assertEqual(self.data[:2], b"MZ")
        fields = struct.unpack("<14H", self.data[:28])
        magic, cblp, pages, relocations, header_paragraphs = fields[:5]
        self.assertEqual(magic, 0x5A4D)
        self.assertEqual(cblp, len(self.data) % 512)
        self.assertEqual(pages, (len(self.data) + 511) // 512)
        self.assertEqual(relocations, 0)
        self.assertEqual(header_paragraphs, 2)

    def test_entry_point_and_message(self):
        entry = struct.unpack("<I", self.data[20:24])[0]
        self.assertEqual(entry, 0)

        image = self.data[32:]
        self.assertTrue(image.startswith(build.CODE))
        self.assertIn(build.MESSAGE, image)

    def test_no_html_file(self):
        self.assertFalse((self.path.parent / "index.html").exists())


if __name__ == "__main__":
    unittest.main()
