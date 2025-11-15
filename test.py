import unittest

from franks_jesse_hw01 import *


class MyTestCase(unittest.TestCase):

    def test_get_transpose(self):
        assert get_transpose([[2, 4, 6], [1, 5, 4]]) == [[2, 1], [4, 5], [6, 4]]
        assert get_transpose([[2, 3], [4, 5], [6, 7]]) == [[2, 4, 6], [3, 5, 7]]

    def test_merge_elements(self):
        assert merge_elements([[5, 6], [7, 8]]) == [5, 6, 7, 8]
        assert merge_elements(["xyz", (1, [2, 3])]) == ['x', 'y', 'z', 1, [2, 3]]

    def test_remove_tail(self):
        assert remove_tail("hello") == "hell"
        assert remove_tail([10, 20, 30]) == [10, 20]
        assert remove_tail("") == ""
        assert remove_tail(()) == ()

    def test_select_alternates(self):
       assert select_alternates([10, 20, 30, 40, 50]) == [10, 30, 50]
       assert select_alternates("uvwxyz") == "uwy"
       assert select_alternates([7, 14, 21, 28, 35, 42]) == [7, 21, 35]
       assert select_alternates("programming") == "pormig"

    def test_convert_to_mixed(self):
        assert convert_to_mixed("convert_to_mixed") == "convertToMixed"
        assert convert_to_mixed("__SAMPLE__IDENTIFIER__") == "sampleIdentifier"

    def test_prefixes(self):
        assert list(prefixes([7, 8, 9])) ==  [[], [7], [7, 8], [7, 8, 9]]
        assert list(prefixes("xyz")) == ["", "x", "xy", "xyz"]

    def test_suffixes(self):
        assert list(suffixes([7, 8, 9])) ==  [[7, 8, 9], [8, 9], [9], []]
        assert list(suffixes("xyz")) == ["xyz", "yz", "z", ""]

    def test_segments(self):
        assert list(segments([4, 5, 6])) == [[4], [4, 5], [4, 5, 6], [5], [5, 6], [6]]
        assert list(segments("lmn")) == ["l", "lm", "lmn", "m", "mn", "n"]

    def test_polynomial(self):
        poly = Polynomial([(3, 2), (4, 1)])
        assert poly.get_polynomial() == ((3, 2), (4, 1))

    def test_neg(self):
        f = Polynomial([(3, 2), (4, 1)])
        g = -f
        assert g.get_polynomial() == ((-3, 2), (-4, 1))
        f = Polynomial([(3, 2), (4, 1)])
        g = -(-f)
        assert g.get_polynomial() == ((3, 2), (4, 1))

    def test_add(self):
        a = Polynomial([(1, 2), (2, 0)])
        b = a + a
        assert b.get_polynomial() == ((1, 2), (2, 0), (1, 2), (2, 0))

        a = Polynomial([(1, 2), (2, 0)])
        b = Polynomial([(3, 5), (4, 3)])
        c = a + b
        assert c.get_polynomial() == ((1, 2), (2, 0), (3, 5), (4, 3))

    def test_sub(self):
        a = Polynomial([(1, 2), (2, 0)])
        b = a - a
        assert b.get_polynomial() == ((1, 2), (2, 0), (-1, 2), (-2, 0))

        a = Polynomial([(1, 2), (2, 0)])
        b = Polynomial([(3, 5), (4, 3)])
        c = a - b
        assert c.get_polynomial() == ((1, 2), (2, 0), (-3, 5), (-4, 3))

    def test_mul(self):
        a = Polynomial([(3, 2), (1, 0)])
        b = a * a
        assert b.get_polynomial() == ((9, 4), (3, 2), (3, 2), (1, 0))

        a = Polynomial([(3, 2), (1, 0)])
        b = Polynomial([(2, 3), (4, 1)])
        c = a * b
        assert c.get_polynomial() == ((6, 5), (12, 3), (2, 3), (4, 1))

    def test_call(self):
        a = Polynomial([(3, 2), (1, 0)])
        assert [a(x) for x in range(4)] == [1, 4, 13, 28]

        a = Polynomial([(3, 2), (1, 0)])
        b = -(a * a) + a
        assert [b(x) for x in range(4)] == [0, -12, -156, -756]

    def test_simplify(self):
        a = Polynomial([(3, 2), (1, 0)])
        b = -a + (a * a)
        assert b.get_polynomial() == ((-3, 2), (-1, 0), (9, 4), (3, 2), (3, 2), (1, 0))

        b.simplify()
        assert b.get_polynomial() == ((9, 4), (3, 2))
        a = Polynomial([(3, 2), (1, 0)])
        b = a - a
        assert b.get_polynomial() == ((3, 2), (1, 0), (-3, 2), (-1, 0))
        b.simplify()
        assert b.get_polynomial() == ((0, 0),)

    def test_str(self):
        a = Polynomial([(1, 1), (1, 0)])
        polynomials = (a, a + a, -a, -a - a, a * a)

        for poly in polynomials:
            poly.simplify()

        results = [str(poly) for poly in polynomials]
        assert results == ['x + 1', '2x + 2', '-x - 1', '-2x - 2', 'x^2 + 2x + 1']

        a = Polynomial([(0, 1), (2, 3)])
        assert str(a) == '0x + 2x^3'
        assert str(a * a) == '0x^2 + 0x^4 + 0x^4 + 4x^6'
        assert str(-a * a) == '0x^2 + 0x^4 + 0x^4 - 4x^6'

        b = Polynomial([(1, 1), (2, 3)])
        assert str(b) == 'x + 2x^3'
        assert str(b * b) == 'x^2 + 2x^4 + 2x^4 + 4x^6'
        assert str(-b * b) == '-x^2 - 2x^4 - 2x^4 - 4x^6'

    def test_poly(self):
        a = Polynomial([(3, 2), (4, 1)])
        b = Polynomial([(1, 2), (-2, 1)])
        assert str(a) == '3x^2 + 4x'
        assert str(b) == 'x^2 - 2x'

        c = (a + a) - (b * b) + (a * b)
        assert str(c) == '3x^2 + 4x + 3x^2 + 4x - x^4 + 2x^3 + 2x^3 - 4x^2 + 3x^4 - 6x^3 + 4x^3 - 8x^2'

        c.simplify()
        assert str(c) == '2x^4 + 2x^3 - 6x^2 + 8x'

        assert [(x, c(x)) for x in range(-3, 4)] == [(-3, 30), (-2, -24), (-1, -14), (0, 0), (1, 6), (2, 40), (3, 186)]

    def test_sort_array(self):
        import numpy as np
        mat_a = np.array([[10, 20], [30, 40]])
        mat_b = np.array([[15, 25, 35], [45, 55, 65], [5, -5, -15]])
        expected = np.array([65, 55, 45, 40, 35, 30, 25, 20, 15, 10, 5, -5, -15])
        assert np.array_equal(sort_array([mat_a, mat_b]), expected)

    def test_POS_tagging(self):
        sentence = "Python programming is fun and exciting!"
        assert POS_tag(sentence) == [('python', 'NN'), ('programming', 'VBG'), ('fun', 'NN'), ('exciting', 'VBG')]

    if __name__ == '__main__':
        unittest.main()
