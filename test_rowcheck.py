import unittest
from rowcheck import cases, score, read_predictions

class TestLookup(unittest.TestCase):
    def test_labels(self):
        for split, n in [("dev",40),("test",120)]:
            reference = {}
            for item,label in cases(split):
                quantities = {}
                for page in item["pages"]:
                    lines = page.replace("|"," ").replace(";"," ").splitlines()
                    headers = lines[1].split()
                    for line in lines[2:]:
                        row = dict(zip(headers,line.split()))
                        quantities[row["SKU"]] = row["Units"]
                self.assertEqual(len(quantities),6)
                reference[item["id"]] = quantities.get(item["sku"],"MISSING")
                self.assertEqual(label,reference[item["id"]])
            self.assertEqual(len(reference),n)
            self.assertEqual(score(split,reference)["correct"],n)
            self.assertEqual(score(split,dict.fromkeys(reference,"MISSING"))["missed"],n*4//5)
            self.assertEqual(score(split,dict.fromkeys(reference,"0")),
                             dict(correct=0,wrong_units=n*4//5,false_match=n//5,missed=0))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            score("test",{})
        with self.assertRaises(ValueError):
            read_predictions([("dev-000",1),("dev-000",2)])

if __name__ == "__main__":
    unittest.main()

