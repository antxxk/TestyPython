import unittest
import tkinter as tk
from main import SumApp


class TestSumApp(unittest.TestCase):

    def setUp(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.app = SumApp(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_addition_correct(self):
        self.app.entry1.insert(0, "5")
        self.app.entry2.insert(0, "10")
        self.app.calculate()
        self.assertEqual(self.app.result_label["text"], "15.0")

    def test_text_input_error(self):
        self.app.entry1.insert(0, "abc")
        self.app.entry2.insert(0, "5")
        self.app.calculate()
        self.assertEqual(self.app.result_label["text"], "Błąd danych")

    def test_empty_input_error(self):
        self.app.calculate()
        self.assertEqual(self.app.result_label["text"], "Błąd danych")


if __name__ == "__main__":
    unittest.main()
