import unittest
from main import Problem


class TestProblem(unittest.TestCase):

    def setUp(self):
        self.obj = Problem("tests/test_requests.csv", "tests/test_vlans.csv", output_file="tests/test_out_compare.csv")

    def test_start(self):
        self.obj.start()
        filedata = self.obj.fetch_request_data("tests/test_output.csv")
        self.assertEqual(self.obj.output[1:], filedata)


if __name__ == '__main__':
    unittest.main()
