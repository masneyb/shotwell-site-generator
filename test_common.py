#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Brian Masney <masneyb@onstation.org>

import unittest
from common import strip_default_lang

class TestStripDefaultLang(unittest.TestCase):
    def test_strips_qualifier(self):
        self.assertEqual(strip_default_lang('lang="x-default" A title'), 'A title')

    def test_multiline_comment(self):
        self.assertEqual(strip_default_lang('lang="x-default" Line 1\nLine 2\n'),
                         'Line 1\nLine 2\n')

    def test_only_qualifier(self):
        self.assertIsNone(strip_default_lang('lang="x-default"'))
        self.assertIsNone(strip_default_lang('lang="x-default" '))

    def test_unqualified_text_is_unchanged(self):
        for text in (None, '', 'A title', ' padded ', 'Uses lang="x-default" inside'):
            self.assertEqual(strip_default_lang(text), text)

if __name__ == '__main__':
    unittest.main()
