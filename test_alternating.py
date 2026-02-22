import unittest
from alternating import alternating_characters

class TestAlternatingCharacters(unittest.TestCase):

    def test_no_adjacent_duplicates(self):
        s = "ABABABA"
        expected = 0
        
        result = alternating_characters(s)
        
        self.assertEqual(result, expected)

    def test_all_same_characters(self):
        s = "AAAA"
        expected = 3
        
        result = alternating_characters(s)
        
        self.assertEqual(result, expected)

    def test_mixed_characters(self):
        s = "AAABBB"
        expected = 4
        
        result = alternating_characters(s)
        
        self.assertEqual(result, expected)

    def test_single_character_boundary(self):
        s = "A"
        expected = 0
        
        result = alternating_characters(s)
        
        self.assertEqual(result, expected)