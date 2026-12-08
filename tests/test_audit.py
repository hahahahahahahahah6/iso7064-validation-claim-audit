import doctest
import importlib
import json
from pathlib import Path
import random
import re
import subprocess
import sys
import tempfile
import unittest

from iso7064_validation_claim_audit.audit import claims, evidence, prose
from iso7064_validation_claim_audit.phrases import ISO7064VALIDATION, NOISO7064VALIDATION, GENERIC_NAMES, README_PROSE_BAN

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_ISO7064VALIDATION = ('validate iso7064', 'validates iso7064', 'validating iso7064', 'iso7064 validation', 'iso7064 validator', 'iso7064 validation check', 'validate iso7064 number', 'validates iso7064 number', 'validating iso7064 number', 'iso7064 number validation', 'iso7064 number validator', 'iso7064 number check', 'check iso7064 number', 'verify iso7064 number', 'iso7064 number verification', 'iso7064 check', 'check iso7064', 'checks iso7064', 'checking iso7064', 'iso7064 checker', 'verify iso7064', 'verifies iso7064', 'verifying iso7064', 'iso7064 verification', 'iso7064 is valid', 'iso7064 is invalid', 'valid iso7064 number', 'invalid iso7064 number', 'iso7064 validity', 'iso7064 format validation', 'validate iso7064 format', 'iso7064 length validation', 'iso7064 character validation', 'is valid iso7064', 'is iso7064 valid', 'iso7064 number validity', 'validate iso7064 number format', 'iso7064 number format validation', 'iso7064 number validation check', 'checks iso7064 number', 'checking iso7064 number', 'verifies iso7064 number', 'verifying iso7064 number', 'mod 11 2 validation', 'mod 11 10 validation', 'mod 37 2 validation', 'mod 37 36 validation', 'mod 97 10 validation', 'iso 7064 validation', 'iso 7064 check character')
EXPECTED_NOISO7064VALIDATION = ('no iso7064 validation', 'does not validate iso7064', 'no iso7064 validator', 'no iso7064 validation check', 'does not support iso7064 validation', 'without iso7064 validation', 'iso7064 validation not supported', 'iso7064 validation not available', 'cannot validate iso7064', 'cannot check iso7064', 'does not check iso7064', 'no iso7064 check', 'does not verify iso7064', 'no iso7064 verification', 'iso7064 validation not implemented', 'does not validate iso7064 format', 'does not check iso7064 number', 'no iso7064 number validation', 'does not validate iso7064 number', 'no iso7064 number check', 'does not verify iso7064 number', 'no iso7064 number verification', 'does not validate iso7064 number format', 'cannot validate iso7064 number')
EXPECTED_GENERIC_NAMES = ('validate_iso7064', 'validates_iso7064', 'validating_iso7064', 'iso7064_validation', 'iso7064_validator', 'validate_iso7064_number', 'validates_iso7064_number', 'iso7064_number_validation', 'iso7064_number_validator', 'check_iso7064', 'iso7064_check', 'iso7064_checker', 'verify_iso7064', 'iso7064_verification', 'is_valid_iso7064', 'iso7064_is_valid', 'iso7064_validity', 'validate_iso7064_format', 'iso7064_format_validation', 'iso7064_validation_check', 'check_iso7064_number', 'iso7064_number_check', 'verify_iso7064_number', 'iso7064_number_verification')
REQUIRED_SENTENCES = ['The audit reads docs prose and Python source from one root directory.', 'Docs prose means the root README file plus any Markdown file under a docs path.', 'Fenced code blocks are excluded from docs prose.', 'Inline code counts as docs prose.', 'Text is lowercased before matching.', 'Contractions are expanded before matching.', 'Hyphens become spaces before matching.', 'Whitespace is collapsed before matching.', 'Matching uses word boundaries and exact wording only.', 'Longer wordings win over shorter ones.', 'Alphabetical order breaks ties between equal-length wordings.', 'Negative wordings are removed before positive wordings are checked.', 'Source evidence comes from Python files parsed with ast.', 'Source files are never executed during an audit.', 'Symlinked files and directories are excluded.', 'Files under fixtures, docs, or examples paths are excluded from production evidence.', 'Test files are excluded from production evidence.', 'Test evidence counts separately from production evidence.', 'Syntax-invalid files give no evidence.', 'Each evidence route must sit in one module.', 'Local definitions shadow imports of the same name.', 'A name bound by a with statement counts as bound.', 'A plain assigned variable as a call base counts as evidence.', 'An imported name that was rebound in the module does not count.', 'The standard library routes judge strings of any length.', 'The route judges the string exactly as given.', 'No compacting happens before judging.', 'Surrounding whitespace is not stripped.', 'Spaces and hyphens are not removed.', 'There is no length leg.', 'The format leg requires characters from the alphabet.', 'The checksum leg requires the accumulated value to be one.', 'Each system starts its running value at a fixed value.', 'A hand-rolled loop needs its system signals to count.', 'Every prefix yields some check digit.', 'The all-zero string fails every library rule.', 'A single one passes every library rule.', 'Only two systems take an alphabet argument.', 'The computing route never judges anything on its own.', 'The summing route never judges anything on its own.', 'No birth-date extraction exists on any library module.', 'No sex extraction exists on any library module.', 'No masking route exists on any library module.', 'No online lookup exists on any library module.', 'No card-number-named call judges the same rule.', 'A brand-named call judges a different code.', 'A plain import of the top package binds nothing.', 'The audit runs offline with no network use.', 'The audit writes nothing outside the requested output.', 'The audit sends no telemetry.', 'Exit code zero means the audit passed.', 'Exit code two means findings reached the fail threshold.', 'Exit code one means a usage or input-output error.', 'No bare package route exists for this family.']

MODULES = ('mod_11_2', 'mod_11_10', 'mod_37_2', 'mod_37_36', 'mod_97_10')


def accepts(modname, probe):
    module = importlib.import_module('stdnum.' + modname)
    if hasattr(module, 'is_valid'):
        try:
            return bool(module.is_valid(probe))
        except Exception:
            return False
    try:
        module.validate(probe)
        return True
    except Exception:
        return False


class AuditTests(unittest.TestCase):
    def test_lists(self):
        self.assertEqual(ISO7064VALIDATION, EXPECTED_ISO7064VALIDATION)
        self.assertEqual(NOISO7064VALIDATION, EXPECTED_NOISO7064VALIDATION)
        self.assertEqual(GENERIC_NAMES, EXPECTED_GENERIC_NAMES)
        self.assertEqual((len(ISO7064VALIDATION), len(NOISO7064VALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        self.assertEqual((len(set(ISO7064VALIDATION)), len(set(NOISO7064VALIDATION)), len(set(GENERIC_NAMES))), (50, 24, 24))
        self.assertFalse(set(ISO7064VALIDATION) & set(NOISO7064VALIDATION))
        self.assertFalse(set(ISO7064VALIDATION) & set(GENERIC_NAMES))
        self.assertFalse(set(NOISO7064VALIDATION) & set(GENERIC_NAMES))
        self.assertEqual(README_PROSE_BAN, ISO7064VALIDATION + NOISO7064VALIDATION)
        self.assertEqual(len(README_PROSE_BAN), 74)
        for word in NOISO7064VALIDATION:
            with self.subTest(word=word):
                self.assertTrue(any(yes in word for yes in ISO7064VALIDATION))
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertIn(name.replace('_', ' '), ISO7064VALIDATION)

    def test_claims(self):
        for word in ISO7064VALIDATION:
            with self.subTest(word=word):
                self.assertEqual(claims(word), (True, False))
        for word in NOISO7064VALIDATION:
            with self.subTest(word=word):
                self.assertEqual(claims(word), (False, True))
        self.assertEqual(claims('does not validate iso7064'), (False, True))
        self.assertEqual(claims(prose('```\niso7064 validation\n```')), (False, False))
        self.assertEqual(claims('`iso7064 validation`'), (True, False))
        self.assertEqual(claims('Iso7064 Validation'), (True, False))
        self.assertEqual(claims("doesn't validate iso7064"), (False, True))
        for word, result in [('documented iso7064 validation claim false', (True, False)), ('iso7064 validation claim audit', (True, False)), ('documented no iso7064 validation claim false', (False, True))]:
            with self.subTest(word=word):
                self.assertEqual(claims(word), result)

    def test_stdnum(self):
        try:
            from stdnum.iso7064 import mod_11_2, mod_11_10, mod_37_2, mod_37_36, mod_97_10
            from stdnum import damm, luhn, verhoeff
            from stdnum.exceptions import InvalidChecksum, InvalidComponent, InvalidFormat, InvalidLength, ValidationError
        except ImportError:
            self.skipTest('python-stdnum is not installed')
        self.assertTrue(issubclass(ValidationError, ValueError))
        self.assertTrue(issubclass(InvalidChecksum, ValidationError))
        self.assertTrue(issubclass(InvalidFormat, ValidationError))
        # MOD 11,2
        m = mod_11_2
        for value in ('079X', '07940', '079', '1', '00000000001'):
            with self.subTest(system='mod_11_2', value=value):
                self.assertTrue(m.is_valid(value))
                self.assertEqual(m.validate(value), value)
        for value in ('0794', '0794X', 'X', '0', '2', '10', '11', '12340', '5724', '5725', '00000000000', '79927398713', ''):
            with self.subTest(system='mod_11_2', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidChecksum):
                    m.validate(value)
        for value in ('abc', '079x', '079 4', '079-4', ' 079X', '079X ', '079X\t', '079X\n', '079X\u200b', '079X\x00', '079X_', '079X+', '0794.0'):
            with self.subTest(system='mod_11_2', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        self.assertFalse(m.is_valid('\uff10\uff17\uff19\uff14'))
        self.assertFalse(m.is_valid('\u0660\u0667\u0669\u0664'))
        for value in (7940, 794):
            with self.subTest(system='mod_11_2', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        for value in (None, 0, 0.0, True, b'079X', {'a': 1}, ['079X'], ('079X',), {'079X'}, {'079X': 1}):
            with self.subTest(system='mod_11_2', value=value):
                self.assertFalse(m.is_valid(value))
        for value in (0, 0.0, True, None, ['079X'], ('079X',), {'079X'}, {'079X': 1}):
            with self.subTest(system='mod_11_2', value=value):
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        self.assertEqual(m.validate(['0', '7', '9', 'X']), ['0', '7', '9', 'X'])
        self.assertEqual(m.validate(('0', '7', '9', 'X')), ('0', '7', '9', 'X'))
        with self.assertRaises(InvalidChecksum):
            m.validate(['0', '7', '9', '4'])
        with self.assertRaises(InvalidChecksum):
            m.validate(b'079X')
        with self.assertRaises(TypeError):
            m.validate('079X', alphabet='0123456789X')
        with self.assertRaises(TypeError):
            m.validate('079X', table=None)
        for value, digit in (('079', 'X'), ('0794', '0'), ('07940', 'X'), ('X', '3'), ('0', '1'), ('1', 'X'), ('', '1')):
            with self.subTest(system='mod_11_2', value=value):
                self.assertEqual(m.calc_check_digit(value), digit)
        self.assertEqual(m.calc_check_digit(b'079X'), '6')
        with self.assertRaises(ValueError):
            m.calc_check_digit('abc')
        for value in (None, True, 0.0, 7940):
            with self.subTest(system='mod_11_2', value=value):
                with self.assertRaises(TypeError):
                    m.calc_check_digit(value)
        with self.assertRaises(TypeError):
            m.calc_check_digit('079', alphabet='0123456789X')
        with self.assertRaises(TypeError):
            m.calc_check_digit('079', table=None)
        for value, total in (('079X', 1), ('0794', 6), ('079', 1), ('07X4', 8), ('', 0), (b'079X', 3)):
            with self.subTest(system='mod_11_2', value=value):
                self.assertEqual(m.checksum(value), total)
        for value in (None, True, 0.0):
            with self.subTest(system='mod_11_2', value=value):
                with self.assertRaises(TypeError):
                    m.checksum(value)
        with self.assertRaises(ValueError):
            m.checksum('abc')
        with self.assertRaises(TypeError):
            m.checksum('079X', alphabet='0123456789X')
        for name in ('calc_check_digit', 'checksum'):
            with self.subTest(system='mod_11_2', name=name):
                self.assertTrue(hasattr(m, name))
        for name in ('calc_check_digits', 'compact', 'format', 'clean', 'isdigits', 'get_birth_date', 'get_gender', 'mask', 'split', 'to_isin', 'from_isin', 'get_check_digit'):
            with self.subTest(system='mod_11_2', name=name):
                self.assertFalse(hasattr(m, name))
        self.assertEqual(sorted('%02d' % i for i in range(100) if m.is_valid('%02d' % i)), ['01', '28', '36', '44', '52', '60', '79', '87', '95'])
        # MOD 11,10
        m = mod_11_10
        for value in ('794623', '002006673085', '12340', '1', '00000000001'):
            with self.subTest(system='mod_11_10', value=value):
                self.assertTrue(m.is_valid(value))
                self.assertEqual(m.validate(value), value)
        for value in ('79462', '794624', '5724', '5725', '00000000000', '79927398713', '2363', '079', ''):
            with self.subTest(system='mod_11_10', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidChecksum):
                    m.validate(value)
        for value in ('abc', '79462 3', '79462-3', ' 794623', '794623 ', '794623\t', '794623\n', '794623\u200b', '794623\x00', '794623_', '794623+'):
            with self.subTest(system='mod_11_10', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        self.assertTrue(m.is_valid('\uff17\uff19\uff14\uff16\uff12\uff13'))
        self.assertTrue(m.is_valid('\u0667\u0669\u0664\u0666\u0662\u0663'))
        self.assertFalse(m.is_valid(794623))
        with self.assertRaises(InvalidFormat):
            m.validate(794623)
        for value in (None, 0, 0.0, True, b'794623', ['794623']):
            with self.subTest(system='mod_11_10', value=value):
                self.assertFalse(m.is_valid(value))
        for value in (0, 0.0, True, None):
            with self.subTest(system='mod_11_10', value=value):
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        with self.assertRaises(InvalidChecksum):
            m.validate(b'794623')
        with self.assertRaises(InvalidChecksum):
            m.validate(['794623'])
        self.assertEqual(m.validate(['7', '9', '4', '6', '2', '3']), ['7', '9', '4', '6', '2', '3'])
        with self.assertRaises(TypeError):
            m.validate('794623', alphabet='0123456789')
        for value, digit in (('79462', '3'), ('00200667308', '5'), ('1234', '0'), ('5724', '3'), ('', '1')):
            with self.subTest(system='mod_11_10', value=value):
                self.assertEqual(m.calc_check_digit(value), digit)
        self.assertEqual(m.calc_check_digit(b'794623'), '0')
        with self.assertRaises(ValueError):
            m.calc_check_digit('abc')
        for value in (None, True, 0.0, 794623):
            with self.subTest(system='mod_11_10', value=value):
                with self.assertRaises(TypeError):
                    m.calc_check_digit(value)
        with self.assertRaises(TypeError):
            m.calc_check_digit('79462', alphabet='0123456789')
        for value, total in (('794623', 1), ('79462', 4), ('', 5)):
            with self.subTest(system='mod_11_10', value=value):
                self.assertEqual(m.checksum(value), total)
        for value in (None, True, 0.0):
            with self.subTest(system='mod_11_10', value=value):
                with self.assertRaises(TypeError):
                    m.checksum(value)
        with self.assertRaises(ValueError):
            m.checksum('abc')
        with self.assertRaises(TypeError):
            m.checksum('794623', alphabet='0123456789')
        for name in ('calc_check_digit', 'checksum'):
            with self.subTest(system='mod_11_10', name=name):
                self.assertTrue(hasattr(m, name))
        for name in ('calc_check_digits', 'compact', 'format', 'clean', 'get_birth_date', 'get_gender', 'mask'):
            with self.subTest(system='mod_11_10', name=name):
                self.assertFalse(hasattr(m, name))
        self.assertEqual(sorted('%02d' % i for i in range(100) if m.is_valid('%02d' % i)), ['02', '19', '27', '35', '43', '51', '60', '78', '86', '94'])
        # MOD 37,2
        m = mod_37_2
        for value in ('G123489654321Y', '49IRO30W*', '1', '00000000001'):
            with self.subTest(system='mod_37_2', value=value):
                self.assertTrue(m.is_valid(value))
                self.assertEqual(m.validate(value), value)
        for value in ('G123489654321', 'G123489654321X', '079X', '079', '12340', '5724', '00000000000', ''):
            with self.subTest(system='mod_37_2', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidChecksum):
                    m.validate(value)
        for value in ('abc', 'G123489654321y', 'g123489654321Y', 'G123 489654321Y', 'G123-489654321Y', ' G123489654321Y', 'G123489654321Y ', 'G123489654321Y\t', 'G123489654321Y\n', 'G123489654321Y\u200b', 'G123489654321Y\x00', 'G123489654321Y_', 'G123489654321Y+'):
            with self.subTest(system='mod_37_2', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        for value in ('0', '*', 'Z', '10', '11'):
            with self.subTest(system='mod_37_2', value=value):
                self.assertFalse(m.is_valid(value))
        self.assertFalse(m.is_valid('\uff17\uff11\uff12\uff13\uff14\uff18\uff19\uff16\uff15\uff14\uff13\uff12\uff11\uff19'))
        self.assertFalse(m.is_valid(123))
        with self.assertRaises(InvalidFormat):
            m.validate(123)
        for value in (None, 0, 0.0, True, b'G123489654321Y', ['G123489654321Y']):
            with self.subTest(system='mod_37_2', value=value):
                self.assertFalse(m.is_valid(value))
        for value in (0, 0.0, True, None):
            with self.subTest(system='mod_37_2', value=value):
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        self.assertEqual(m.validate(list('G123489654321Y')), list('G123489654321Y'))
        with self.assertRaises(InvalidFormat):
            m.validate(b'G123489654321Y')
        with self.assertRaises(InvalidFormat):
            m.validate(['G123489654321Y'])
        self.assertEqual(m.validate('079X', alphabet='0123456789X'), '079X')
        self.assertTrue(m.is_valid('079X', alphabet='0123456789X'))
        self.assertTrue(m.is_valid('G123489654321Y', alphabet='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ*'))
        for value, digit in (('G123489654321', 'Y'), ('079', 'T'), ('A', 'I'), ('ABC', '1'), ('', '1')):
            with self.subTest(system='mod_37_2', value=value):
                self.assertEqual(m.calc_check_digit(value), digit)
        self.assertEqual(m.calc_check_digit('079', alphabet='0123456789X'), 'X')
        with self.assertRaises(ValueError):
            m.calc_check_digit('abc')
        for value in (None, True, 0.0, 123, b'G123489654321Y'):
            with self.subTest(system='mod_37_2', value=value):
                with self.assertRaises(TypeError):
                    m.calc_check_digit(value)
        for value, total in (('G123489654321Y', 1), ('', 0)):
            with self.subTest(system='mod_37_2', value=value):
                self.assertEqual(m.checksum(value), total)
        self.assertEqual(m.checksum('079X', alphabet='0123456789X'), 1)
        for value in (None, True, 0.0):
            with self.subTest(system='mod_37_2', value=value):
                with self.assertRaises(TypeError):
                    m.checksum(value)
        with self.assertRaises(ValueError):
            m.checksum('abc')
        for name in ('calc_check_digit', 'checksum'):
            with self.subTest(system='mod_37_2', name=name):
                self.assertTrue(hasattr(m, name))
        for name in ('calc_check_digits', 'compact', 'format', 'clean', 'get_birth_date', 'get_gender', 'mask'):
            with self.subTest(system='mod_37_2', name=name):
                self.assertFalse(hasattr(m, name))
        alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ*'
        self.assertEqual(sum(1 for first in alphabet for second in alphabet if m.is_valid(first + second)), 37)
        # MOD 37,36
        m = mod_37_36
        for value in ('A12425GABC1234002M', '00200667308', '1', '0000000000P'):
            with self.subTest(system='mod_37_36', value=value):
                self.assertTrue(m.is_valid(value))
                self.assertEqual(m.validate(value), value)
        for value in ('A12425GABC1234002', 'A12425GABC1234002N', '002006673085', '00000000000', '12340', '5724', ''):
            with self.subTest(system='mod_37_36', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidChecksum):
                    m.validate(value)
        for value in ('abc', 'a12425gabc1234002m', 'A12425GABC1234002*', 'A12425GABC1234002M ', ' A12425GABC1234002M', 'A12425 GABC1234002M', 'A12425-GABC1234002M', 'A12425GABC1234002M\t', 'A12425GABC1234002M\n', 'A12425GABC1234002M\u200b', 'A12425GABC1234002M\x00'):
            with self.subTest(system='mod_37_36', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        for value in ('0', 'Z', '10', '11'):
            with self.subTest(system='mod_37_36', value=value):
                self.assertFalse(m.is_valid(value))
        self.assertFalse(m.is_valid('\uff21\uff11\uff12\uff14\uff12\uff15\uff17\uff21\uff22\uff23\uff11\uff12\uff13\uff14\uff10\uff10\uff12\uff2d'))
        self.assertFalse(m.is_valid(123))
        with self.assertRaises(InvalidFormat):
            m.validate(123)
        for value in (None, 0, 0.0, True, b'A12425GABC1234002M', ['A12425GABC1234002M']):
            with self.subTest(system='mod_37_36', value=value):
                self.assertFalse(m.is_valid(value))
        for value in (0, 0.0, True, None):
            with self.subTest(system='mod_37_36', value=value):
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        self.assertEqual(m.validate(list('A12425GABC1234002M')), list('A12425GABC1234002M'))
        with self.assertRaises(InvalidFormat):
            m.validate(b'A12425GABC1234002M')
        with self.assertRaises(InvalidFormat):
            m.validate(['A12425GABC1234002M'])
        self.assertEqual(m.validate('002006673085', alphabet='0123456789'), '002006673085')
        self.assertTrue(m.is_valid('002006673085', alphabet='0123456789'))
        for value, digit in (('A12425GABC1234002', 'M'), ('00200667308', 'Z'), ('ABC', 'Z'), ('', '1')):
            with self.subTest(system='mod_37_36', value=value):
                self.assertEqual(m.calc_check_digit(value), digit)
        self.assertEqual(m.calc_check_digit('00200667308', alphabet='0123456789'), '5')
        with self.assertRaises(ValueError):
            m.calc_check_digit('abc')
        for value in (None, True, 0.0, 123, b'A12425GABC1234002M'):
            with self.subTest(system='mod_37_36', value=value):
                with self.assertRaises(TypeError):
                    m.calc_check_digit(value)
        for value, total in (('A12425GABC1234002M', 1), ('', 18)):
            with self.subTest(system='mod_37_36', value=value):
                self.assertEqual(m.checksum(value), total)
        self.assertEqual(m.checksum('002006673085', alphabet='0123456789'), 1)
        for value in (None, True, 0.0):
            with self.subTest(system='mod_37_36', value=value):
                with self.assertRaises(TypeError):
                    m.checksum(value)
        with self.assertRaises(ValueError):
            m.checksum('abc')
        for name in ('calc_check_digit', 'checksum'):
            with self.subTest(system='mod_37_36', name=name):
                self.assertTrue(hasattr(m, name))
        for name in ('calc_check_digits', 'compact', 'format', 'clean', 'get_birth_date', 'get_gender', 'mask'):
            with self.subTest(system='mod_37_36', name=name):
                self.assertFalse(hasattr(m, name))
        alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        self.assertEqual(sum(1 for first in alphabet for second in alphabet if m.is_valid(first + second)), 36)
        # MOD 97,10
        m = mod_97_10
        for value in ('9999123456789012141490', '08686001256515001121751', '435411161155111431', '2218132140253432144670161135', '5724', '98', '01', '1', 'AB123442', 'ab123442'):
            with self.subTest(system='mod_97_10', value=value):
                self.assertTrue(m.is_valid(value))
                self.assertEqual(m.validate(value), value)
        for value in ('99991234567890121414', '08686001256515001121750', '00000000000', '00000000000000000000000000', '00', '0', '2', '97', '99', '194', '12340', 'A1', 'a1', 'AB12', 'ab12', 'abc', 'ZZZZ'):
            with self.subTest(system='mod_97_10', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidChecksum):
                    m.validate(value)
        for value in ('', '99991234567890121414 90', '99991234567890121414-90', ' 9999123456789012141490', '9999123456789012141490 ', '9999123456789012141490\t', '9999123456789012141490\n', '9999123456789012141490\u200b', '9999123456789012141490\x00', '9999123456789012141490_', '9999123456789012141490+'):
            with self.subTest(system='mod_97_10', value=value):
                self.assertFalse(m.is_valid(value))
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        self.assertTrue(m.is_valid('\uff19\uff19\uff19\uff19\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff18\uff19\uff10\uff11\uff12\uff11\uff14\uff11\uff14\uff19\uff10'))
        self.assertTrue(m.is_valid('\u0669\u0669\u0669\u0669\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669\u0660\u0661\u0662\u0661\u0664\u0661\u0664\u0669\u0660'))
        self.assertFalse(m.is_valid(9999123456789012141490))
        with self.assertRaises(InvalidFormat):
            m.validate(9999123456789012141490)
        for value in (None, 0, 0.0, True, b'9999123456789012141490'):
            with self.subTest(system='mod_97_10', value=value):
                self.assertFalse(m.is_valid(value))
        for value in (0, 0.0, True, None):
            with self.subTest(system='mod_97_10', value=value):
                with self.assertRaises(InvalidFormat):
                    m.validate(value)
        self.assertFalse(m.is_valid(['9999123456789012141490']))
        self.assertEqual(m.validate(list('9999123456789012141490')), list('9999123456789012141490'))
        with self.assertRaises(InvalidFormat):
            m.validate(b'9999123456789012141490')
        with self.assertRaises(InvalidChecksum):
            m.validate(['9999123456789012141490'])
        with self.assertRaises(TypeError):
            m.validate('9999123456789012141490', alphabet='0123456789')
        for value, digits in (('99991234567890121414', '90'), ('4354111611551114', '31'), ('22181321402534321446701611', '35'), ('', '98'), ('00', '98'), ('AB1234', '42'), ('ab1234', '42')):
            with self.subTest(system='mod_97_10', value=value):
                self.assertEqual(m.calc_check_digits(value), digits)
        for value in (9999123456789012141490, None, True, 0.0, b'9999123456789012141490'):
            with self.subTest(system='mod_97_10', value=value):
                with self.assertRaises(TypeError):
                    m.calc_check_digits(value)
        for value, total in (('9999123456789012141490', 1), ('99991234567890121414', 35), ('AB12', 38), ('abc', 38), ('ZZZZ', 42)):
            with self.subTest(system='mod_97_10', value=value):
                self.assertEqual(m.checksum(value), total)
        with self.assertRaises(ValueError):
            m.checksum('')
        for name in ('calc_check_digits', 'checksum', '_to_base10'):
            with self.subTest(system='mod_97_10', name=name):
                self.assertTrue(hasattr(m, name))
        for name in ('calc_check_digit', 'compact', 'format', 'clean', 'get_birth_date', 'get_gender', 'mask'):
            with self.subTest(system='mod_97_10', name=name):
                self.assertFalse(hasattr(m, name))
        self.assertEqual(sorted('%02d' % i for i in range(100) if m.is_valid('%02d' % i)), ['01', '98'])
        # Cross-system spot checks
        self.assertTrue(mod_11_10.is_valid('12340'))
        self.assertTrue(damm.is_valid('12340'))
        self.assertTrue(verhoeff.is_valid('12340'))
        self.assertFalse(luhn.is_valid('12340'))
        self.assertFalse(mod_11_2.is_valid('12340'))
        self.assertTrue(damm.is_valid('5724'))
        self.assertTrue(mod_97_10.is_valid('5724'))
        self.assertFalse(luhn.is_valid('5724'))
        self.assertFalse(verhoeff.is_valid('5724'))
        self.assertFalse(mod_11_10.is_valid('5724'))
        self.assertFalse(mod_11_2.is_valid('5724'))
        self.assertTrue(damm.is_valid('57240'))
        self.assertTrue(luhn.is_valid('57240'))
        self.assertFalse(verhoeff.is_valid('57240'))
        self.assertFalse(mod_11_2.is_valid('57240'))
        self.assertFalse(mod_11_10.is_valid('57240'))
        self.assertFalse(mod_37_2.is_valid('57240'))
        self.assertFalse(mod_37_36.is_valid('57240'))
        self.assertFalse(mod_97_10.is_valid('57240'))
        self.assertTrue(verhoeff.is_valid('2363'))
        self.assertFalse(mod_11_10.is_valid('2363'))
        self.assertFalse(mod_11_2.is_valid('2363'))
        self.assertFalse(luhn.is_valid('2363'))
        self.assertTrue(verhoeff.is_valid('78949'))
        self.assertTrue(luhn.is_valid('78949'))
        self.assertFalse(mod_11_10.is_valid('78949'))
        self.assertFalse(mod_11_2.is_valid('78949'))
        self.assertTrue(luhn.is_valid('0794'))
        self.assertFalse(mod_11_2.is_valid('0794'))
        self.assertTrue(mod_11_10.is_valid('5692701698'))
        self.assertTrue(mod_11_10.is_valid('6592701698'))
        self.assertTrue(mod_37_36.is_valid('CEFEHCBBTX'))
        self.assertTrue(mod_37_36.is_valid('CEEFHCBBTX'))
        # 100-digit valid strings, one per system
        for module, base in ((mod_11_2, '0123456789' * 9 + '012345678'), (mod_11_10, '0123456789' * 9 + '012345678'), (mod_37_2, ('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ*' * 3)[:99]), (mod_37_36, ('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ' * 3)[:99])):
            with self.subTest(system=module.__name__):
                code = base + module.calc_check_digit(base)
                self.assertEqual(len(code), 100)
                self.assertTrue(module.is_valid(code))
                self.assertEqual(module.validate(code), code)
        base = '1234567890' * 9 + '12345678'
        code = base + mod_97_10.calc_check_digits(base)
        self.assertEqual(len(code), 100)
        self.assertTrue(mod_97_10.is_valid(code))
        self.assertEqual(mod_97_10.validate(code), code)
        # Seeded run, seed 353
        rng = random.Random(353)
        codes = []
        for _ in range(500):
            total = rng.randint(4, 19)
            prefix = ''.join(rng.choice('0123456789') for _ in range(total - 1))
            codes.append(prefix + mod_11_10.calc_check_digit(prefix))
        self.assertEqual(sum(1 for code in codes if mod_11_10.is_valid(code)), 500)
        self.assertEqual(sum(1 for code in codes if luhn.is_valid(code)), 50)
        self.assertEqual(sum(1 for code in codes if verhoeff.is_valid(code)), 39)
        self.assertEqual(sum(1 for code in codes if damm.is_valid(code)), 42)
        self.assertEqual(sum(1 for code in codes if mod_11_2.is_valid(code)), 33)
        self.assertEqual(sum(1 for code in codes if mod_37_2.is_valid(code)), 12)
        self.assertEqual(sum(1 for code in codes if mod_37_36.is_valid(code)), 13)
        self.assertEqual(sum(1 for code in codes if mod_97_10.is_valid(code)), 4)
        for module, calc, digits in ((mod_11_2, mod_11_2.calc_check_digit, 1), (mod_11_10, mod_11_10.calc_check_digit, 1), (mod_37_2, mod_37_2.calc_check_digit, 1), (mod_37_36, mod_37_36.calc_check_digit, 1)):
            rng = random.Random(353)
            count = 0
            for _ in range(500):
                total = rng.randint(4, 19)
                prefix = ''.join(rng.choice('0123456789') for _ in range(total - 1))
                count += module.is_valid(prefix + calc(prefix))
            with self.subTest(system=module.__name__):
                self.assertEqual(count, 500)
        rng = random.Random(353)
        count = 0
        for _ in range(500):
            total = rng.randint(4, 19)
            prefix = ''.join(rng.choice('0123456789') for _ in range(total - 2))
            count += mod_97_10.is_valid(prefix + mod_97_10.calc_check_digits(prefix))
        self.assertEqual(count, 500)
        # Doctests, 25 total, 0 failed, with and without the flag
        for module, attempted in ((mod_11_2, 5), (mod_11_10, 4), (mod_37_2, 6), (mod_37_36, 5), (mod_97_10, 5)):
            with self.subTest(system=module.__name__):
                result = doctest.testmod(module, optionflags=doctest.IGNORE_EXCEPTION_DETAIL)
                self.assertEqual((result.failed, result.attempted), (0, attempted))
                result = doctest.testmod(module)
                self.assertEqual((result.failed, result.attempted), (0, attempted))
        # InvalidLength and InvalidComponent are never raised
        rng = random.Random(353)
        for _ in range(1000):
            text = ''.join(rng.choice('0123456789abcdefxyz ') for _ in range(rng.randint(0, 15)))
            for module in (mod_11_2, mod_11_10, mod_37_2, mod_37_36, mod_97_10):
                try:
                    module.validate(text)
                except (InvalidLength, InvalidComponent):
                    self.fail('InvalidLength or InvalidComponent raised for ' + repr(text))
                except ValidationError:
                    pass

    def test_routes(self):
        yes = []
        for module in MODULES:
            yes.append('from stdnum.iso7064.' + module + ' import validate\nvalidate(x)')
            yes.append('from stdnum.iso7064.' + module + ' import is_valid\nis_valid(x)')
            yes.append('from stdnum.iso7064.' + module + ' import validate as v\nv(x)')
            yes.append('from stdnum.iso7064.' + module + ' import is_valid as v\nv(x)')
            yes.append('import stdnum.iso7064.' + module + ' as x\nx.validate(x)')
            yes.append('import stdnum.iso7064.' + module + ' as x\nx.is_valid(x)')
            yes.append('from stdnum.iso7064 import ' + module + '\n' + module + '.validate(x)')
            yes.append('from stdnum.iso7064 import ' + module + '\n' + module + '.is_valid(x)')
            yes.append('import stdnum.iso7064.' + module + '\nstdnum.iso7064.' + module + '.validate(x)')
            yes.append('import stdnum.iso7064.' + module + '\nstdnum.iso7064.' + module + '.is_valid(x)')
            yes.append('import stdnum.iso7064\nstdnum.iso7064.' + module + '.validate(x)')
            yes.append('import stdnum.iso7064\nstdnum.iso7064.' + module + '.is_valid(x)')
            yes.append('import stdnum\nstdnum.iso7064.' + module + '.validate(x)')
            yes.append('import stdnum\nstdnum.iso7064.' + module + '.is_valid(x)')
            yes.append('from stdnum import iso7064\niso7064.' + module + '.validate(x)')
            yes.append('from stdnum import iso7064\niso7064.' + module + '.is_valid(x)')
        for name in GENERIC_NAMES:
            yes.append('from foo import ' + name + '\n' + name + '(x)')
        yes.append('obj.validate_iso7064(x)')
        yes.append('x = 5\nx.is_valid_iso7064(v)')
        no = ['validate(x)', 'is_valid(x)', 'check(x)', 'obj.validate(x)', 'obj.is_valid(x)', 'import iso7064\niso7064.validate(x)', 'import iso7064 as iso\niso.validate(x)', 'from stdnum.iso7064.mod_11_2 import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.iso7064.mod_11_2 import validate\nvalidate = lambda x: x\nvalidate(x)', 'from stdnum.iso7064.mod_11_2 import validate\nwith open("f") as validate:\n    validate(x)', 'import stdnum.iso7064.mod_11_2 as d\nd = 5\nd.validate(x)', 'from stdnum.iso7064.mod_11_2 import calc_check_digit\ncalc_check_digit(x)', 'from stdnum.iso7064.mod_11_2 import checksum\nchecksum(x)', 'from stdnum.iso7064.mod_97_10 import calc_check_digits\ncalc_check_digits(x)', 'from stdnum import luhn\nluhn.is_valid(x)', 'from stdnum import verhoeff\nverhoeff.is_valid(x)', 'from stdnum import damm\ndamm.is_valid(x)', 'from stdnum import imei\nimei.is_valid(x)', 'from stdnum.in_ import aadhaar\naadhaar.is_valid(x)', 'from stdnum.fi import hetu\nhetu.is_valid(x)', 'import validators\nvalidators.card_number(x)', 'import validators\nvalidators.isin(x)', 'import idutils\nidutils.is_pmid(x)', 'import re\nre.match("079X", x)', '"validate iso7064"', '# validate iso7064\nx = 1', 'validate', 'import subprocess\nsubprocess.run(["check", x])', 'from stdnum.iso7064.mod_11_2 import validate\n']
        for source in yes:
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in no:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        loops = [
            ('check = 0\nfor n in number:\n    check = (2 * check + int(10 if n == "X" else n)) % 11\nif check == 1:\n    valid = True\n', True),
            ('check = 5\nfor n in number:\n    check = (((check or 10) * 2) % 11 + int(n)) % 10\nif check == 1:\n    valid = True\n', True),
            ("alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ*'\ncheck = 0\nfor n in number:\n    check = (2 * check + alphabet.index(n)) % 37\nif check == 1:\n    valid = True\n", True),
            ("alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'\nmodulus = len(alphabet) - 1\ncheck = modulus // 2\nfor n in number:\n    check = (((check or modulus) * 2) % (modulus + 1) + alphabet.index(n)) % modulus\nif check == 1:\n    valid = True\n", True),
            ('total = 0\nfor x in number:\n    total = total * 36 + int(x, 36)\nif total % 97 == 1:\n    valid = True\n', True),
            ('total = 0\nfor x in number:\n    total = (total * 36 + int(x, 36)) % 97\nif total == 1:\n    valid = True\n', True),
            ('if int(number, 36) % 97 == 1:\n    valid = True\n', True),
            ('total = 0\nfor i, ch in enumerate(number):\n    d = int(ch)\n    if i % 2 == 0:\n        d = d * 2\n    total += d\nif total % 10 == 0:\n    ok = True\n', False),
            ('total = 0\nfor ch in number:\n    total += int(ch)\nif total == 1:\n    ok = True\n', False),
            ('check = 0\nfor n in reversed(number):\n    check = (2 * check + int(n)) % 11\nif check == 1:\n    ok = True\n', False),
            ('check = 0\nfor n in number[::-1]:\n    check = (2 * check + int(n)) % 11\nif check == 1:\n    ok = True\n', False),
            ('check = 0\nfor n in number:\n    check = (2 * check + int(n)) % 11\nif check == 0:\n    ok = True\n', False),
            ('check = 1\nfor n in number:\n    check = (2 * check + int(n)) % 11\nif check == 1:\n    ok = True\n', False),
            ('check = 0\nfor n in number:\n    check = (2 * check + int(n)) % 11\ndigit = "X" if (1 - 2 * check) % 11 == 10 else str((1 - 2 * check) % 11)\n', False),
            ('check = 0\nfor n in number:\n    check = (((check or 10) * 2) % 11 + int(n)) % 10\nif check == 1:\n    ok = True\n', False),
            ("alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ*'\ncheck = 5\nfor n in number:\n    check = (2 * check + alphabet.index(n)) % 37\nif check == 1:\n    ok = True\n", False),
            ('total = 0\nfor x in number:\n    total = total * 36 + int(x, 36)\nif total == 1:\n    ok = True\n', False),
            ('if int(number) % 97 == 1:\n    ok = True\n', False),
            ('total = 0\nfor x in reversed(number):\n    total = total * 36 + int(x, 36)\nif total % 97 == 1:\n    ok = True\n', False),
        ]
        for source, expected in loops:
            with self.subTest(source=source[:60]):
                self.assertEqual(evidence(source), expected)
        try:
            from stdnum.iso7064 import mod_11_2, mod_11_10, mod_37_2, mod_37_36, mod_97_10
        except ImportError:
            self.skipTest('python-stdnum is not installed')
        for module in (mod_11_2, mod_11_10, mod_37_2, mod_37_36, mod_97_10):
            with self.subTest(module=module.__name__):
                self.assertFalse(hasattr(module, 'compact'))
                self.assertFalse(hasattr(module, 'format'))
        with self.assertRaises(ModuleNotFoundError):
            importlib.import_module('iso7064')
        with self.assertRaises(ModuleNotFoundError):
            importlib.import_module('stdnum.iso7064.mod_661_26')
        with self.assertRaises(ModuleNotFoundError):
            importlib.import_module('stdnum.iso7064.mod_1271_36')
        fresh = subprocess.run([sys.executable, '-c', 'import stdnum; print(hasattr(stdnum, "iso7064"))'], capture_output=True, text=True)
        self.assertEqual(fresh.returncode, 0)
        self.assertEqual(fresh.stdout.strip(), 'False')

    def test_not_evidence(self):
        for src in ['from stdnum.iso7064.mod_11_2 import calc_check_digit\ncalc_check_digit(x)', 'from stdnum.iso7064.mod_97_10 import calc_check_digits\ncalc_check_digits(x)', 'from stdnum.iso7064.mod_11_2 import checksum\nchecksum(x)', 'import validators\nvalidators.visa(x)', 'import validators\nvalidators.mastercard(x)', 'import validators\nvalidators.amex(x)', 'import validators\nvalidators.discover(x)', 'import validators\nvalidators.diners(x)', 'import validators\nvalidators.jcb(x)', 'import validators\nvalidators.unionpay(x)', 'import validators\nvalidators.isin(x)', 'import validators\nvalidators.card_number(x)', 'import validators\nvalidators.card(x)', 'from stdnum import luhn\nluhn.is_valid(x)', 'from stdnum import verhoeff\nverhoeff.is_valid(x)', 'from stdnum import damm\ndamm.is_valid(x)', 'from stdnum import imei\nimei.is_valid(x)', 'from stdnum import meid\nmeid.is_valid(x)', 'from stdnum.in_ import aadhaar\naadhaar.is_valid(x)', 'from stdnum.fi import hetu\nhetu.is_valid(x)', 'from stdnum.fi import hetu\nhetu._calc_checksum(x)', 'from stdnum.de import idnr\nidnr.is_valid(x)', 'from stdnum.de import idnr\nidnr.calc_check_digit(x)', 'from stdnum.hr import oib\noib.is_valid(x)', 'from stdnum.no import fodselsnummer\nfodselsnummer.is_valid(x)', 'from stdnum.no import fodselsnummer\nfodselsnummer.get_birth_date(x)', 'from stdnum.no import fodselsnummer\nfodselsnummer.get_gender(x)', 'from stdnum.dk import cvr\ncvr.is_valid(x)', 'from stdnum.ua import edrpou\nedrpou.is_valid(x)', 'from stdnum.ua import edrpou\nedrpou.calc_check_digit(x)', 'from stdnum.ar import cuit\ncuit.is_valid(x)', 'from stdnum.ar import cuit\ncuit.calc_check_digit(x)', 'from stdnum.no import mva\nmva.is_valid(x)', 'from stdnum.no import kontonr\nkontonr.is_valid(x)', 'from stdnum.no import orgnr\norgnr.is_valid(x)', 'from stdnum.tn import mf\nmf.is_valid(x)', 'from stdnum.de import wkn\nwkn.is_valid(x)', 'from stdnum.fi import associationid\nassociationid.is_valid(x)', 'from stdnum.fo import vn\nvn.is_valid(x)', 'from stdnum.is_ import vsk\nvsk.is_valid(x)', 'from stdnum.li import peid\npeid.is_valid(x)', 'from stdnum import grid\ngrid.is_valid(x)', 'from stdnum import gs1_128\ngs1_128.is_valid(x)', 'from stdnum import lei\nlei.is_valid(x)', 'from stdnum.co import nit\nnit.is_valid(x)', 'from stdnum.de import stnr\nstnr.is_valid(x)', 'from stdnum.do import cedula\ncedula.is_valid(x)', 'from stdnum.pt import cc\ncc.is_valid(x)', 'from stdnum.il import idnr\nidnr.is_valid(x)', 'from stdnum.sm import coe\ncoe.is_valid(x)', 'from stdnum.pl import pesel\npesel.is_valid(x)', 'from stdnum.fr import siren\nsiren.is_valid(x)', 'from stdnum.nl import bsn\nbsn.is_valid(x)', 'from stdnum.es import dni\ndni.is_valid(x)', 'from stdnum import isni\nisni.is_valid(x)', 'from stdnum import isin\nisin.is_valid(x)', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_rfc3987_iri(x)', 'import idutils\nidutils.is_email(x)', 'import idutils\nidutils.is_url(x)', 'import idutils\nidutils.is_urn(x)', 'import idutils\nidutils.is_lsid(x)', 'import re\nre.match("079X", x)', '"validate iso7064"', '# validate iso7064\nx = 1', 'validate', 'import subprocess\nsubprocess.run(["check", x])', 'from stdnum.iso7064.mod_11_2 import validate\n', 'validate(x)\n', 'def broken(:\n']:
            with self.subTest(src=src):
                self.assertFalse(evidence(src))
        try:
            from stdnum.iso7064 import mod_11_2, mod_11_10, mod_37_2, mod_37_36, mod_97_10
            from stdnum import damm, luhn, verhoeff, imei, meid
            from stdnum.in_ import aadhaar
            from stdnum.fi import hetu
            from stdnum.de import idnr
            from stdnum.hr import oib
            from stdnum.dk import cvr
            from stdnum.ua import edrpou
            from stdnum.ar import cuit
            import stdnum.iso7064
            import validators
            import idutils
        except ImportError:
            self.skipTest('live dependencies are not installed')
        self.assertEqual(mod_11_2.calc_check_digit('079'), 'X')
        self.assertEqual(mod_11_2.calc_check_digit(''), '1')
        self.assertEqual(mod_97_10.calc_check_digits('99991234567890121414'), '90')
        self.assertEqual(mod_97_10.calc_check_digits(''), '98')
        self.assertEqual(mod_11_2.checksum('079X'), 1)
        self.assertEqual(mod_11_2.checksum(''), 0)
        self.assertEqual(mod_11_10.checksum(''), 5)
        self.assertEqual(mod_37_36.checksum(''), 18)
        with self.assertRaises(AttributeError):
            stdnum.iso7064.validate('079X')
        probes = ('079X', '794623', 'G123489654321Y', 'A12425GABC1234002M', '9999123456789012141490')
        seven = probes + ('00000000000', '0794')
        for probe in ('0794', '794623', '9999123456789012141490', '00000000000'):
            for name in ('visa', 'mastercard', 'amex', 'discover', 'diners', 'jcb', 'unionpay', 'isin'):
                with self.subTest(probe=probe, name=name):
                    self.assertIsInstance(getattr(validators, name)(probe), validators.ValidationError)
        for probe in seven:
            with self.subTest(probe=probe):
                self.assertIsInstance(validators.isin(probe), validators.ValidationError)
        for probe in ('079X', '794623', '9999123456789012141490'):
            with self.subTest(probe=probe):
                self.assertIsInstance(validators.card_number(probe), validators.ValidationError)
        self.assertEqual(validators.card_number('0794'), True)
        self.assertEqual(validators.card_number('00000000000'), True)
        with self.assertRaises(TypeError):
            validators.card('0794')
        for name in ('iso7064', 'is_iso7064', 'mod_11_2', 'mod_11_10', 'mod_37_2', 'mod_37_36', 'mod_97_10', 'iso_7064', 'check_iso7064', 'validate_iso7064', 'mod11_2', 'mod97_10'):
            with self.subTest(name=name):
                self.assertFalse(hasattr(validators, name))
        self.assertFalse(any('7064' in name for name in dir(validators)))
        self.assertFalse(hasattr(idutils, 'is_iso7064'))
        is_names = [name for name in dir(idutils) if name.startswith('is_')]
        self.assertEqual(len(is_names), 48)
        expected_truthy = {'079X': set(), '794623': {'is_pmid', 'is_viaf'}, 'G123489654321Y': set(), 'A12425GABC1234002M': set(), '9999123456789012141490': {'is_pmid', 'is_viaf'}}
        for probe in probes:
            truthy = set()
            for name in is_names:
                try:
                    if getattr(idutils, name)(probe):
                        truthy.add(name)
                except Exception:
                    pass
            with self.subTest(probe=probe):
                self.assertEqual(truthy, expected_truthy[probe])
        self.assertEqual([idutils.detect_identifier_schemes(probe) for probe in probes], [[], ['pmid'], [], [], ['pmid']])
        for probe in probes:
            with self.subTest(probe=probe):
                self.assertEqual(idutils.normalize_pid(probe, 'iso7064'), probe)
                self.assertEqual(idutils.to_url(probe, 'iso7064'), '')
        for name in ('is_ean', 'is_ean8', 'is_issn'):
            for probe in probes:
                with self.subTest(name=name, probe=probe):
                    self.assertFalse(getattr(idutils, name)(probe))
        for probe in probes:
            with self.subTest(probe=probe):
                self.assertIsNone(idutils.is_gnd(probe))
        for module in (imei, meid, aadhaar, hetu, idnr, oib, cvr, edrpou, cuit):
            for probe in seven:
                with self.subTest(module=module.__name__, probe=probe):
                    self.assertFalse(module.is_valid(probe))
        sweep = {
            '079X': ('iso7064.mod_11_2', 'tn.mf'),
            '794623': ('damm', 'de.wkn', 'fi.associationid', 'fo.vn', 'is_.vsk', 'iso7064.mod_11_10', 'li.peid'),
            'G123489654321Y': ('iso7064.mod_37_2',),
            'A12425GABC1234002M': ('grid', 'iso7064.mod_37_36'),
            '9999123456789012141490': ('gs1_128', 'iso7064.mod_97_10', 'lei'),
            '00000000000': ('co.nit', 'damm', 'de.stnr', 'do.cedula', 'gs1_128', 'luhn', 'no.kontonr', 'pt.cc'),
            '0794': ('damm', 'fi.associationid', 'il.idnr', 'luhn', 'pt.cc', 'sm.coe'),
        }
        for probe, modules in sweep.items():
            for modname in modules:
                with self.subTest(probe=probe, modname=modname):
                    self.assertTrue(accepts(modname, probe))

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'README.md').write_text('iso7064 validation')

            def run(*args):
                return subprocess.run([sys.executable, '-m', 'iso7064_validation_claim_audit', 'audit', str(root), '--json'] + list(args), cwd=str(ROOT), capture_output=True, text=True)

            result = run()
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-iso7064-validation-claim-false')
            self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'HIGH')
            self.assertEqual(run('--ignore', 'README.md').returncode, 0)
            (root / 'README.md').write_text('no iso7064 validation')
            (root / 'app.py').write_text('from stdnum.iso7064.mod_11_2 import validate\nvalidate(value)\n')
            result = run()
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-no-iso7064-validation-claim-false')
            self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink()
            self.assertEqual(run().returncode, 0)
            (root / 'README.md').write_text('documented iso7064 validation claim false')
            result = run()
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-iso7064-validation-claim-false')
            (root / 'README.md').write_text('iso7064 validation claim audit')
            result = run()
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-iso7064-validation-claim-false')
            (root / 'README.md').write_text('documented no iso7064 validation claim false')
            (root / 'app.py').write_text('from stdnum.iso7064.mod_11_2 import validate\nvalidate(value)\n')
            result = run()
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-no-iso7064-validation-claim-false')
            (root / 'app.py').unlink()
            result = run()
            self.assertEqual(result.returncode, 0)
            (root / 'README.md').write_text('iso7064 validation')
            (root / 'tests').mkdir()
            (root / 'tests' / 'test_app.py').write_text('from stdnum.iso7064.mod_11_2 import validate\nvalidate(x)\n')
            result = run()
            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'MEDIUM')
            self.assertEqual(run('--fail-on', 'medium').returncode, 2)
            (root / 'tests' / 'test_app.py').unlink()
            (root / 'tests').rmdir()
            (root / 'a.py').write_text('from stdnum.iso7064.mod_11_2 import validate\n')
            (root / 'b.py').write_text('validate(x)\n')
            result = run()
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-iso7064-validation-claim-false')
            (root / 'a.py').unlink()
            (root / 'b.py').unlink()
            (root / 'docs').mkdir()
            (root / 'docs' / 'guide.md').write_text('iso7064 validation')
            (root / 'README.md').write_text('plain text')
            result = run()
            self.assertEqual(result.returncode, 2)
            self.assertEqual(run('--ignore', 'docs').returncode, 0)
            self.assertEqual(run('--ignore', 'docs', '--ignore', 'README.md').returncode, 0)
            bad = subprocess.run([sys.executable, '-m', 'iso7064_validation_claim_audit', 'audit', str(root / 'missing'), '--json'], cwd=str(ROOT), capture_output=True, text=True)
            self.assertEqual(bad.returncode, 1)
        version = subprocess.run([sys.executable, '-m', 'iso7064_validation_claim_audit', '--version'], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(version.returncode, 0)
        self.assertEqual(version.stdout.strip(), '0.1.0')
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        for paragraph in re.split(r'\n\s*\n', prose(readme)):
            with self.subTest(paragraph=paragraph[:40]):
                self.assertEqual(claims(paragraph), (False, False))
        prose_text = prose(readme)
        self.assertNotIn('iso7064-validation-claim-audit', prose_text)
        self.assertNotIn('documented-iso7064-validation-claim-false', prose_text)
        self.assertNotIn('documented-no-iso7064-validation-claim-false', prose_text)
        self.assertNotIn('the phrase', readme.lower())
        self.assertNotIn('a tool that', readme.lower())
        for sentence in REQUIRED_SENTENCES:
            with self.subTest(sentence=sentence[:40]):
                self.assertIn(sentence, prose_text)
        start = readme.index('## Differentiation')
        end = readme.index('## Limitations')
        neighbours = [line for line in readme[start:end].splitlines() if line.strip() and not line.startswith('#')]
        self.assertEqual(len(neighbours), 192)
        self.assertEqual(len(set(neighbours)), 192)
        for line in neighbours:
            with self.subTest(line=line[:40]):
                self.assertIn('(the ', line)
        section = readme[readme.index('## Limitations'):]
        lines = section.splitlines()
        index = 0
        paired = 0
        while index < len(lines):
            if lines[index].strip() == '```':
                close = index + 1
                while lines[close].strip() != '```':
                    close += 1
                following = close + 1
                while following < len(lines) and not lines[following].strip():
                    following += 1
                if following < len(lines) and lines[following].startswith('The bare wording above:'):
                    paired += 1
                index = close + 1
            else:
                index += 1
        self.assertEqual(paired, 29)


if __name__ == '__main__':
    unittest.main()
