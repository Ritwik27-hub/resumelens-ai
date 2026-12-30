import unittest
from resumelens.matcher import analyze, cosine_tfidf, extract_skills


class MatcherTests(unittest.TestCase):
    def test_skills_and_aliases(self):
        self.assertEqual(extract_skills("Python, sklearn and PowerBI"),
                         {"python", "scikit-learn", "power bi"})

    def test_boundaries(self):
        self.assertNotIn("java", extract_skills("JavaScript"))

    def test_similarity(self):
        self.assertAlmostEqual(cosine_tfidf("Python SQL", "Python SQL"), 1)
        self.assertEqual(cosine_tfidf("Python", "Tableau"), 0)
        self.assertEqual(cosine_tfidf("", ""), 0)

    def test_analysis(self):
        result = analyze("Python and SQL", "Python and Tableau")
        self.assertEqual(result["matched"], ["python"])
        self.assertEqual(result["missing"], ["tableau"])
        self.assertEqual(result["coverage"], 50)

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            analyze("", "Python")


if __name__ == "__main__":
    unittest.main()
