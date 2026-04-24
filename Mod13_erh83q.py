import unittest
import re


def validate_symbol(symbol):
    """symbol: capitalized, 1-7 alpha characters"""
    return bool(re.fullmatch(r'[A-Z]{1,7}', symbol))


def validate_chart_type(chart_type):
    """chart type: 1 numeric character, 1 or 2"""
    return chart_type in ('1', '2')


def validate_time_series(time_series):
    """time series: 1 numeric character, 1-4"""
    return time_series in ('1', '2', '3', '4')


def validate_date(date_str):
    """date: YYYY-MM-DD format"""
    return bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}', date_str))


class TestSymbol(unittest.TestCase):

    #Valid
    def test_symbol_single_char(self):
        self.assertTrue(validate_symbol('A'))

    def test_symbol_max_length(self):
        self.assertTrue(validate_symbol('ABCDEFG'))

    def test_symbol_typical(self):
        self.assertTrue(validate_symbol('AAPL'))

    #Invalid
    def test_symbol_lowercase(self):
        self.assertFalse(validate_symbol('aapl'))

    def test_symbol_mixed_case(self):
        self.assertFalse(validate_symbol('Aapl'))

    def test_symbol_too_long(self):
        self.assertFalse(validate_symbol('ABCDEFGH'))

    def test_symbol_empty(self):
        self.assertFalse(validate_symbol(''))

    def test_symbol_with_digit(self):
        self.assertFalse(validate_symbol('AAP1'))

    def test_symbol_with_space(self):
        self.assertFalse(validate_symbol('AA PL'))


class TestChartType(unittest.TestCase):

    #Valid
    def test_chart_type_1(self):
        self.assertTrue(validate_chart_type('1'))

    def test_chart_type_2(self):
        self.assertTrue(validate_chart_type('2'))

    #Invalid
    def test_chart_type_0(self):
        self.assertFalse(validate_chart_type('0'))

    def test_chart_type_3(self):
        self.assertFalse(validate_chart_type('3'))

    def test_chart_type_empty(self):
        self.assertFalse(validate_chart_type(''))

    def test_chart_type_letter(self):
        self.assertFalse(validate_chart_type('a'))

    def test_chart_type_two_digits(self):
        self.assertFalse(validate_chart_type('12'))


class TestTimeSeries(unittest.TestCase):

    #Valid
    def test_time_series_1(self):
        self.assertTrue(validate_time_series('1'))

    def test_time_series_2(self):
        self.assertTrue(validate_time_series('2'))

    def test_time_series_3(self):
        self.assertTrue(validate_time_series('3'))

    def test_time_series_4(self):
        self.assertTrue(validate_time_series('4'))

    #Invalid
    def test_time_series_0(self):
        self.assertFalse(validate_time_series('0'))

    def test_time_series_5(self):
        self.assertFalse(validate_time_series('5'))

    def test_time_series_empty(self):
        self.assertFalse(validate_time_series(''))

    def test_time_series_letter(self):
        self.assertFalse(validate_time_series('b'))

    def test_time_series_two_digits(self):
        self.assertFalse(validate_time_series('14'))


class TestStartDate(unittest.TestCase):

    #Valid
    def test_start_date_valid(self):
        self.assertTrue(validate_date('2024-01-01'))

    def test_start_date_typical(self):
        self.assertTrue(validate_date('2023-06-15'))

    #Invalid
    def test_start_date_wrong_separator(self):
        self.assertFalse(validate_date('2024/01/01'))

    def test_start_date_missing_dashes(self):
        self.assertFalse(validate_date('20240101'))

    def test_start_date_wrong_order(self):
        self.assertFalse(validate_date('01-01-2024'))

    def test_start_date_empty(self):
        self.assertFalse(validate_date(''))

    def test_start_date_letters(self):
        self.assertFalse(validate_date('YYYY-MM-DD'))

    def test_start_date_short_year(self):
        self.assertFalse(validate_date('24-01-01'))


class TestEndDate(unittest.TestCase):

    #Valid
    def test_end_date_valid(self):
        self.assertTrue(validate_date('2024-12-31'))

    def test_end_date_typical(self):
        self.assertTrue(validate_date('2025-03-22'))

    #Invalid
    def test_end_date_wrong_separator(self):
        self.assertFalse(validate_date('2024/12/31'))

    def test_end_date_missing_dashes(self):
        self.assertFalse(validate_date('20241231'))

    def test_end_date_wrong_order(self):
        self.assertFalse(validate_date('31-12-2024'))

    def test_end_date_empty(self):
        self.assertFalse(validate_date(''))

    def test_end_date_letters(self):
        self.assertFalse(validate_date('YYYY-MM-DD'))

    def test_end_date_short_year(self):
        self.assertFalse(validate_date('24-12-31'))


if __name__ == '__main__':
    unittest.main()