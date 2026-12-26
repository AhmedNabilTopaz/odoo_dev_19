import asyncio
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import inspect
import logging
import re

from psycopg2 import IntegrityError
import requests

from odoo import api, fields, models

from .hroof_translation_cache import compute_source_hash, normalize_translation_source

_logger = logging.getLogger(__name__)

# Arabic letters ONLY — intentionally excludes Arabic-Indic digits (\u0660-\u0669)
# and Extended Arabic-Indic digits (\u06F0-\u06F9) so numeric-only strings are skipped.
_ARABIC_LETTER_RE = re.compile(
    r'[\u0600-\u065F\u066E-\u06EF\u06FA-\u06FF'
    r'\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]'
)

# Latin letters for English -> Arabic detection
_LATIN_LETTER_RE = re.compile(r'[A-Za-z]')

# Short technical codes / currency symbols / unit abbreviations that must NOT be
# translated when printing Arabic reports (unless explicitly in glossary).
_NON_TRANSLATABLE_EN_TOKENS = {
    'SAR', 'SR', 'USD', 'EUR', 'EGP', 'AED', 'GBP', 'KSA', 'UAE', 'VAT', 'CR',
    'PO', 'SO', 'DN', 'INV', 'RINV', 'BC', 'WR', 'ID', 'N/A', 'NA', 'OK', 'PDF',
    'URL', 'QR', 'IBAN', 'SWIFT', 'A3', 'A4', 'A5', '4K', 'HD', 'FHD', '2D', '3D',
    'UI', 'UX', 'SEO', 'CRM', 'ERP', 'HR', 'IT', 'PR', 'KPI', 'ROI', 'B2B', 'B2C',
    'KG', 'G', 'CM', 'MM', 'M', 'M2', 'M3', 'PC', 'PCS', 'QTY', 'NO', 'REF',
}

# Arabic diacritics / harakat to strip before phonetic transliteration
_ARABIC_DIACRITICS_RE = re.compile(r'[\u064B-\u065F\u0670\u0640]')

# Structured / protected tokens that MUST remain verbatim after translation.
# Order matters: longer / more specific patterns first.
_PROTECTED_TOKEN_PATTERNS = [
    # Email addresses
    r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}',
    # IBANs (e.g. SA8520000002582140899940)
    r'\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b',
    # Document / reference / national short codes (e.g. INV/2026/00142, PO/2026/0089, AWB-998877, RARA7438)
    r'\b[A-Z]{2,6}(?:[-/]\d+){1,4}\b',
    r'\b[A-Z]{4}\d{4}\b',
    # ISO / Slash Dates (YYYY/MM/DD, DD/MM/YYYY, YYYY-MM-DD)
    r'\b\d{4}[/-]\d{1,2}[/-]\d{1,2}\b',
    r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
    # International or local phone numbers (+20 100 555 0199, 0501234567)
    r'(?:\+|00)\d[\d\s\-]{6,18}\d',
    r'\b0\d{8,11}\b',
    # VAT / CR / long numeric IDs (7+ digits)
    r'\b\d{7,20}\b',
    # Monetary / comma-formatted numbers / percentages / decimals / integers
    r'\b\d{1,3}(?:,\d{3})+(?:\.\d+)?(?:%|\b)',
    r'\b\d+(?:\.\d+)?%',
    r'\b\d+(?:\.\d+)?\b',
]
_PROTECTED_TOKEN_RE = re.compile('|'.join(_PROTECTED_TOKEN_PATTERNS))

# Numeric-only token extractor for post-restoration numeric integrity audit
_NUMERIC_AUDIT_RE = re.compile(r'\d+(?:[.,]\d+)*%?')

# Contact separator regex ("أحمد علي · 0501234567")
_CONTACT_SPLIT_RE = re.compile(r'(\s*[·|•\-–—/]\s*)')

# Common Arabic given & family names dictionary for accurate transliteration
_COMMON_ARABIC_NAMES = {
    'محمد': 'Mohamed',
    'أحمد': 'Ahmed',
    'احمد': 'Ahmed',
    'محمود': 'Mahmoud',
    'محسن': 'Mohsen',
    'علي': 'Ali',
    'حسن': 'Hassan',
    'حسين': 'Hussein',
    'إبراهيم': 'Ibrahim',
    'ابراهيم': 'Ibrahim',
    'مصطفى': 'Mostafa',
    'يوسف': 'Youssef',
    'عمر': 'Omar',
    'عمرو': 'Amr',
    'خالد': 'Khaled',
    'طارق': 'Tarek',
    'كريم': 'Karim',
    'عادل': 'Adel',
    'سعيد': 'Saeed',
    'السعيد': 'El-Saeed',
    'منصور': 'Mansour',
    'النجار': 'El-Naggar',
    'الشريف': 'El-Sherif',
    'شريف': 'Sherif',
    'العتيبي': 'Al-Otaibi',
    'نور': 'Nour',
    'الهدى': 'El-Hoda',
    'جمال': 'Gamal',
    'الدين': 'El-Din',
    'صلاح': 'Salah',
    'هبة': 'Heba',
    'الله': 'Allah',
    'عبدالله': 'Abdullah',
    'عبد': 'Abdel',
    'الرحمن': 'Rahman',
    'الرحيم': 'Rahim',
    'العزيز': 'Aziz',
    'الكريم': 'Karim',
    'اللطيف': 'Latif',
    'بن': 'Bin',
    'ياسر': 'Yasser',
    'وليد': 'Walid',
    'فيصل': 'Faisal',
    'سعود': 'Saud',
    'فهد': 'Fahad',
    'سلمان': 'Salman',
    'سلطان': 'Sultan',
    'ماجد': 'Majed',
    'مازن': 'Mazen',
    'رامي': 'Rami',
    'سامي': 'Sami',
    'هاني': 'Hani',
    'أشرف': 'Ashraf',
    'اشرف': 'Ashraf',
    'تامر': 'Tamer',
    'أيمن': 'Ayman',
    'ايمن': 'Ayman',
    'هشام': 'Hesham',
    'باسم': 'Bassem',
    'زياد': 'Zeyad',
    'أسامة': 'Osama',
    'اسامة': 'Osama',
    'أسامه': 'Osama',
    'آدم': 'Adam',
    'ادم': 'Adam',
    'سارة': 'Sara',
    'ساره': 'Sara',
    'مريم': 'Mariam',
    'فاطمة': 'Fatima',
    'فاطمه': 'Fatima',
    'نورا': 'Nora',
    'منى': 'Mona',
    'أمل': 'Amal',
    'سلمى': 'Salma',
    'ليلى': 'Layla',
    'ياسمين': 'Yasmin',
    'رانيا': 'Rania',
    'دينا': 'Dina',
    'مها': 'Maha',
    'علاء': 'Alaa',
    'حسام': 'Hossam',
    'إسلام': 'Islam',
    'اسلام': 'Islam',
    'مصطفي': 'Mostafa',
    'عزاز': 'Azaz',
    'السيد': 'El-Sayed',
    'سيد': 'Sayed',
    'كمال': 'Kamal',
    'نبيل': 'Nabil',
    'سمير': 'Samir',
    'فؤاد': 'Fouad',
    'جلال': 'Galal',
    'عصام': 'Essam',
    'وائل': 'Wael',
    'حاتم': 'Hatem',
    'بدر': 'Badr',
    'تركي': 'Turki',
    'ناصر': 'Nasser',
    'راشد': 'Rashed',
    'حمد': 'Hamad',
    'زايد': 'Zayed',
    'منير': 'Mounir',
    'أنور': 'Anwar',
    'انور': 'Anwar',
    'فارس': 'Fares',
    'مروان': 'Marwan',
    'يحيى': 'Yehia',
    'يحيي': 'Yehia',
    'زكريا': 'Zakaria',
    'إسماعيل': 'Ismail',
    'اسماعيل': 'Ismail',
    'سليمان': 'Soliman',
    'داود': 'Dawoud',
    'موسى': 'Moussa',
    'عيسى': 'Issa',
}

# Fallback character-level Arabic-to-Latin romanization table for unknown name tokens
_CHAR_TRANSLIT_MAP = {
    'ا': 'a', 'أ': 'a', 'إ': 'e', 'آ': 'aa', 'ى': 'a',
    'ب': 'b', 'ت': 't', 'ث': 'th', 'ج': 'g', 'ح': 'h',
    'خ': 'kh', 'د': 'd', 'ذ': 'dh', 'ر': 'r', 'ز': 'z',
    'س': 's', 'ش': 'sh', 'ص': 's', 'ض': 'd', 'ط': 't',
    'ظ': 'z', 'ع': 'a', 'غ': 'gh', 'ف': 'f', 'ق': 'q',
    'ك': 'k', 'ل': 'l', 'م': 'm', 'ن': 'n', 'ه': 'h',
    'ة': 'a', 'و': 'w', 'ؤ': 'o', 'ي': 'y', 'ئ': 'e',
    'ء': '',
}

_VALID_TRANSLIT_RE = re.compile(r"^[A-Za-z0-9\s\-'.·,]+$")

# Common English -> Arabic person name dictionary (for EN -> AR transliteration)
_COMMON_ENGLISH_NAMES_AR = {
    'mohamed': 'محمد', 'mohammed': 'محمد', 'muhammad': 'محمد', 'mohammad': 'محمد',
    'ahmed': 'أحمد', 'ahmad': 'أحمد',
    'mahmoud': 'محمود', 'mohsen': 'محسن',
    'ali': 'علي', 'hassan': 'حسن', 'hasan': 'حسن', 'hussein': 'حسين', 'hussain': 'حسين',
    'ibrahim': 'إبراهيم', 'ebrahim': 'إبراهيم',
    'khaled': 'خالد', 'khalid': 'خالد',
    'tarek': 'طارق', 'tariq': 'طارق',
    'adel': 'عادل', 'saeed': 'سعيد', 'said': 'سعيد',
    'omar': 'عمر', 'umar': 'عمر', 'amr': 'عمرو',
    'youssef': 'يوسف', 'yusuf': 'يوسف', 'yousef': 'يوسف',
    'mustafa': 'مصطفى', 'mostafa': 'مصطفى',
    'abdullah': 'عبدالله', 'abdallah': 'عبدالله',
    'abdelrahman': 'عبدالرحمن', 'abdulrahman': 'عبدالرحمن',
    'abdulaziz': 'عبدالعزيز', 'abdelaziz': 'عبدالعزيز',
    'osama': 'أسامة', 'oussama': 'أسامة',
    'faisal': 'فيصل', 'fahad': 'فهد', 'fahd': 'فهد',
    'saad': 'سعد', 'salman': 'سلمان', 'sultan': 'سلطان',
    'nasser': 'ناصر', 'nasr': 'نصر',
    'walid': 'وليد', 'waleed': 'وليد',
    'karim': 'كريم', 'kareem': 'كريم',
    'zeyad': 'زياد', 'ziad': 'زياد', 'zyad': 'زياد',
    'hossam': 'حسام', 'husam': 'حسام',
    'sherif': 'شريف', 'sharif': 'شريف',
    'hany': 'هاني', 'hani': 'هاني',
    'ayman': 'أيمن', 'ehab': 'إيهاب', 'ihab': 'إيهاب',
    'sameh': 'سامح', 'wael': 'وائل',
    'rami': 'رامي', 'ramy': 'رامي',
    'sami': 'سامي', 'samy': 'سامي',
    'nabil': 'نبيل', 'adnan': 'عدنان', 'mansour': 'منصور',
    'yasser': 'ياسر', 'yasir': 'ياسر',
    'hisham': 'هشام', 'hesham': 'هشام',
    'ashraf': 'أشرف', 'essam': 'عصام', 'issam': 'عصام',
    'tamer': 'تامر', 'hatem': 'حاتم', 'hazem': 'حازم',
    'majed': 'ماجد', 'majid': 'ماجد', 'maged': 'ماجد',
    'turki': 'تركي', 'bandar': 'بندر', 'nawaf': 'نواف',
    'mishari': 'مشاري', 'meshari': 'مشاري', 'saud': 'سعود',
    'saleh': 'صالح', 'salih': 'صالح', 'salah': 'صلاح',
    'gamal': 'جمال', 'jamal': 'جمال', 'kamal': 'كمال',
    'noor': 'نور', 'nour': 'نور', 'sara': 'سارة', 'sarah': 'سارة',
    'fatima': 'فاطمة', 'fatma': 'فاطمة', 'mariam': 'مريم', 'maryam': 'مريم',
    'mona': 'منى', 'maha': 'مها', 'reem': 'ريم', 'lama': 'لمى',
    'amal': 'أمل', 'hend': 'هند', 'hind': 'هند', 'nada': 'ندى',
    'salma': 'سلمى', 'yasmine': 'ياسمين', 'yasmin': 'ياسمين',
    'naggar': 'النجار', 'najjar': 'النجار', 'otaibi': 'العتيبي',
    'qahtani': 'القحطاني', 'ghamdi': 'الغامدي', 'zahrani': 'الزهراني',
    'harbi': 'الحربي', 'dosari': 'الدوسري', 'shammari': 'الشمري',
    'shehri': 'الشهري', 'mutairi': 'المطيري', 'subai': 'السبيعي',
}

# Fallback digraph + character Latin-to-Arabic phonetic map for unknown EN person names
_LATIN_DIGRAPHS_AR = [
    ('sh', 'ش'), ('ch', 'تش'), ('kh', 'خ'), ('gh', 'غ'),
    ('th', 'ث'), ('ph', 'ف'), ('dh', 'ذ'), ('oo', 'و'),
    ('ou', 'و'), ('ee', 'ي'), ('aa', 'ا'),
]
_LATIN_CHARS_AR = {
    'a': 'ا', 'b': 'ب', 'c': 'ك', 'd': 'د', 'e': 'ي',
    'f': 'ف', 'g': 'ج', 'h': 'ه', 'i': 'ي', 'j': 'ج',
    'k': 'ك', 'l': 'ل', 'm': 'م', 'n': 'ن', 'o': 'و',
    'p': 'ب', 'q': 'ق', 'r': 'ر', 's': 'س', 't': 'ت',
    'u': 'و', 'v': 'ف', 'w': 'و', 'x': 'كس', 'y': 'ي',
    'z': 'ز',
}


class HroofTranslationService(models.AbstractModel):
    _name = 'hroof.translation.service'
    _description = 'HROOF Centralized Bidirectional Arabic/English Translation Service'

    # ------------------------------------------------------------------
    # Detection & Filtering
    # ------------------------------------------------------------------
    @api.model
    def contains_arabic(self, value):
        """Return True iff value is a non-empty str containing at least one Arabic letter."""
        if not value or not isinstance(value, str):
            return False
        return bool(_ARABIC_LETTER_RE.search(value))

    @api.model
    def contains_latin(self, value):
        """Return True iff value is a non-empty str containing at least one Latin letter."""
        if not value or not isinstance(value, str):
            return False
        return bool(_LATIN_LETTER_RE.search(value))

    @api.model
    def get_record_translations(self, record, field_name):
        """Return the raw stored JSONB translations of a translate=True field.

        Reading a translated field through the ORM falls back to ``en_US`` when
        the requested language is missing, so it cannot tell an explicit
        translation apart from a fallback.  This helper returns only the keys
        explicitly stored in the database for that record/field.
        """
        if not record or len(record) != 1:
            return {}
        field = record._fields.get(field_name)
        if field is None or not getattr(field, 'translate', False) or not getattr(field, 'store', False):
            return {}
        try:
            raw = field._get_stored_translations(record)
        except Exception as exc:  # pragma: no cover - defensive
            _logger.debug(
                'HROOF could not read stored translations for %s.%s: %s',
                record._name, field_name, exc,
            )
            return {}
        return raw if isinstance(raw, dict) else {}

    @api.model
    def get_native_translation(self, record, field_name, lang):
        """Return the user-stored native translation of ``field_name`` for ``lang``.

        Priority rules:
        1. A value explicitly stored for ``lang`` is authoritative and returned
           verbatim (typed values never get replaced by API/automatic results).
        2. In the base ``en_US`` slot, pure Arabic text is treated as
           untranslated source content (legacy/migrated data), not as an
           English translation.
        3. For a non-base language without an explicit value, an Arabic base
           value is accepted as-is for Arabic reports (it is already Arabic).
        """
        raw = self.get_record_translations(record, field_name)
        if not raw:
            return ''
        lang = lang or 'en_US'
        explicit = raw.get(lang)
        if isinstance(explicit, str) and explicit.strip():
            value = explicit.strip()
            if lang == 'en_US' and self.contains_arabic(value) and not self.contains_latin(value):
                return ''
            return value
        if lang != 'en_US':
            base = raw.get('en_US')
            if isinstance(base, str) and base.strip() and self.contains_arabic(base):
                return base.strip()
        return ''

    @api.model
    def is_eligible_for_translation(self, value, source_lang='ar'):
        """Return True if value contains translatable letters for ``source_lang``."""
        if not value or not isinstance(value, str):
            return False
        stripped = value.strip()
        if not stripped:
            return False
        # Remove protected tokens (numbers, phones, emails, IBANs, codes)
        residual = _PROTECTED_TOKEN_RE.sub('', stripped).strip()
        if not residual:
            return False
        if (source_lang or 'ar').startswith('en'):
            if not _LATIN_LETTER_RE.search(residual):
                return False
            # Skip standalone short technical codes / currency / unit abbreviations
            words = [w.strip(".,:;()[]{}-_/\\") for w in residual.split() if w.strip(".,:;()[]{}-_/\\")]
            if not words:
                return False
            if all(w.upper() in _NON_TRANSLATABLE_EN_TOKENS or len(w) <= 1 for w in words):
                return False
            return True
        return bool(_ARABIC_LETTER_RE.search(residual))

    # ------------------------------------------------------------------
    # Configuration helpers
    # ------------------------------------------------------------------
    @api.model
    def _is_enabled(self):
        val = self.env['ir.config_parameter'].sudo().get_param('hroof.translation.enabled', 'True')
        return str(val).strip().lower() not in ('0', 'false', 'no', 'off', '')

    @api.model
    def _get_timeout(self):
        raw = self.env['ir.config_parameter'].sudo().get_param('hroof.translation.timeout', '4.0')
        try:
            timeout = float(raw)
            return max(0.5, min(timeout, 30.0))
        except (TypeError, ValueError):
            return 4.0

    @api.model
    def _get_max_calls_per_render(self):
        raw = self.env['ir.config_parameter'].sudo().get_param('hroof.translation.max_calls_per_render', '50')
        try:
            return max(1, int(raw))
        except (TypeError, ValueError):
            return 50

    # ------------------------------------------------------------------
    # Numeric & Content Protection (Phase 1D)
    # ------------------------------------------------------------------
    @api.model
    def _protect_tokens(self, text):
        """Replace protected tokens with opaque placeholders and return (masked_text, token_map)."""
        tokens = []

        def _repl(match):
            idx = len(tokens)
            tokens.append(match.group(0))
            return f'HROOFTOK{idx}X'

        masked = _PROTECTED_TOKEN_RE.sub(_repl, text)
        return masked, tokens

    @api.model
    def _restore_and_verify_tokens(self, original_text, translated_masked, tokens):
        """Restore protected tokens and verify exact integrity.

        Returns restored string if valid, or None if any protected token or
        numeric value was lost, duplicated, or corrupted.
        """
        if not translated_masked or not isinstance(translated_masked, str):
            return None

        restored = translated_masked
        for idx, tok in enumerate(tokens):
            placeholder = f'HROOFTOK{idx}X'
            # Match case-insensitively in case provider alters placeholder casing
            pattern = re.compile(re.escape(placeholder), re.IGNORECASE)
            matches = pattern.findall(restored)
            if len(matches) != 1:
                _logger.warning(
                    'HROOF translation rejected: placeholder %s expected once, found %s (source=%r)',
                    placeholder, len(matches), original_text,
                )
                return None
            restored = pattern.sub(lambda _m, v=tok: v, restored, count=1)

        # Post-restoration numeric & token audit: every numeric token in the
        # original text must appear with identical multiplicity in the output.
        orig_nums = Counter(_NUMERIC_AUDIT_RE.findall(original_text))
        out_nums = Counter(_NUMERIC_AUDIT_RE.findall(restored))
        if orig_nums != out_nums:
            _logger.warning(
                'HROOF translation rejected: numeric mismatch orig=%s out=%s (source=%r, out=%r)',
                dict(orig_nums), dict(out_nums), original_text, restored,
            )
            return None

        # Verify every protected non-numeric token (emails, IBANs, refs) still exists verbatim
        for tok in tokens:
            if tok not in restored:
                _logger.warning(
                    'HROOF translation rejected: protected token %r missing in output %r',
                    tok, restored,
                )
                return None

        return restored.strip()

    # ------------------------------------------------------------------
    # Person-Name Transliteration (Phase 1E)
    # ------------------------------------------------------------------
    @api.model
    def _transliterate_arabic_word(self, word):
        clean = _ARABIC_DIACRITICS_RE.sub('', word).strip()
        if not clean:
            return ''
        if clean in _COMMON_ARABIC_NAMES:
            return _COMMON_ARABIC_NAMES[clean]

        # Handle definite article "ال" prefix
        prefix = ''
        stem = clean
        if clean.startswith('ال') and len(clean) > 3:
            prefix = 'Al-'
            stem = clean[2:]
            if stem in _COMMON_ARABIC_NAMES:
                return prefix + _COMMON_ARABIC_NAMES[stem]

        # Character-level romanization fallback
        chars = []
        for ch in stem:
            if ch in _CHAR_TRANSLIT_MAP:
                chars.append(_CHAR_TRANSLIT_MAP[ch])
            elif ch.isascii():
                chars.append(ch)
        roman = ''.join(chars)
        if not roman:
            return ''
        # Collapse triple repeated letters
        roman = re.sub(r'(.)\1{2,}', r'\1\1', roman)
        return prefix + roman.capitalize()

    @api.model
    def _transliterate_person_name(self, text):
        """Deterministically transliterate an Arabic person name without semantic translation.

        Returns None if a reliable Latin transliteration cannot be produced.
        """
        if not self.contains_arabic(text):
            return text
        words = text.split()
        out_words = []
        for word in words:
            if self.contains_arabic(word):
                translit = self._transliterate_arabic_word(word)
                if not translit:
                    return None
                out_words.append(translit)
            else:
                out_words.append(word)
        result = ' '.join(out_words).strip()
        if not result or self.contains_arabic(result) or not _VALID_TRANSLIT_RE.match(result):
            return None
        return result

    @api.model
    def _transliterate_english_word_to_arabic(self, word):
        """Deterministic phonetic transliteration of an English/Latin name token to Arabic."""
        raw = word.strip()
        if not raw:
            return ''
        low = raw.lower()
        # Handle Al- / El- prefix
        prefix = ''
        if low.startswith(('al-', 'el-')) and len(low) > 3:
            prefix = 'ال'
            low = low[3:]
        elif low in ('al', 'el'):
            return 'ال'

        if low in _COMMON_ENGLISH_NAMES_AR:
            mapped = _COMMON_ENGLISH_NAMES_AR[low]
            if prefix and not mapped.startswith('ال'):
                return prefix + mapped
            return mapped

        # Phonetic digraph + character fallback
        out = []
        i = 0
        n = len(low)
        while i < n:
            matched = False
            if i + 1 < n:
                pair = low[i:i + 2]
                for dg, ar_ch in _LATIN_DIGRAPHS_AR:
                    if pair == dg:
                        out.append(ar_ch)
                        i += 2
                        matched = True
                        break
            if not matched:
                ch = low[i]
                if ch in _LATIN_CHARS_AR:
                    # Skip silent trailing 'e'
                    if not (ch == 'e' and i == n - 1 and n > 2):
                        out.append(_LATIN_CHARS_AR[ch])
                i += 1
        res = ''.join(out)
        if not res:
            return None
        return prefix + res

    @api.model
    def _transliterate_english_name_to_arabic(self, text):
        """Transliterate an English person name into Arabic without semantic translation."""
        words = text.strip().split()
        if not words:
            return None
        out_words = []
        for word in words:
            if self.contains_latin(word):
                tr = self._transliterate_english_word_to_arabic(word)
                if not tr:
                    return None
                out_words.append(tr)
            else:
                out_words.append(word)
        result = ' '.join(out_words).strip()
        if not result or not self.contains_arabic(result):
            return None
        return result

    # ------------------------------------------------------------------
    # External Provider Wrapper (googletrans)
    # ------------------------------------------------------------------
    @api.model
    def _call_googletrans(self, text, source_lang='ar', target_lang='en', timeout=4.0):
        """Invoke googletrans.Translator (supports both async 4.x and sync versions)
        with a hard timeout.

        Separated into its own method so unit tests can mock it cleanly
        without requiring live network access.
        """
        import httpx
        from googletrans import Translator

        if inspect.iscoroutinefunction(Translator.translate):
            async def _run_async():
                async with Translator(timeout=httpx.Timeout(timeout)) as tr:
                    res = await tr.translate(text, src=source_lang, dest=target_lang)
                    return (res.text or '').strip() if res else ''

            try:
                asyncio.get_running_loop()
            except RuntimeError:
                return asyncio.run(_run_async())

            # Active event loop detected -> execute in a dedicated worker thread
            executor = ThreadPoolExecutor(max_workers=1)
            future = executor.submit(asyncio.run, _run_async())
            try:
                return future.result(timeout=timeout + 1.0)
            finally:
                executor.shutdown(wait=False, cancel_futures=True)

        # Fallback for synchronous googletrans versions (e.g. 4.0.0rc1)
        tr = Translator(timeout=httpx.Timeout(timeout))
        res = tr.translate(text, src=source_lang, dest=target_lang)
        return (res.text or '').strip() if res else ''

    @api.model
    def _call_mymemory_api(self, text, source_lang='ar', target_lang='en', timeout=4.0):
        """Zero-dependency MyMemory REST API (uses Odoo's built-in requests).

        Works reliably on Odoo.sh / cloud IPs without API keys or extra packages.
        Automatically splits strings longer than 450 chars to stay under MyMemory's
        500-char per-request limit.
        """
        lang_map = {'ar': 'ar-SA', 'en': 'en-US'}
        src = lang_map.get(source_lang, source_lang)
        tgt = lang_map.get(target_lang, target_lang)
        email = (self.env['ir.config_parameter'].sudo().get_param(
            'hroof.translation.mymemory_email', '',
        ) or '').strip()

        def _fetch_chunk(chunk):
            params = {'q': chunk, 'langpair': f'{src}|{tgt}'}
            if email:
                params['de'] = email
            response = requests.get(
                'https://api.mymemory.translated.net/get',
                params=params,
                headers={'Accept': 'application/json'},
                timeout=timeout,
            )
            response.raise_for_status()
            data = response.json()
            if int(data.get('responseStatus') or 0) != 200:
                raise ValueError(f"MyMemory API error: {data.get('responseDetails') or data}")
            translated = ((data.get('responseData') or {}).get('translatedText') or '').strip()
            if not translated or 'MYMEMORY WARNING' in translated.upper():
                raise ValueError(f'MyMemory returned invalid/quota response: {translated!r}')
            return translated

        if len(text) <= 450:
            return _fetch_chunk(text)

        # Split long descriptions into <=450-char chunks preserving newlines
        chunks = []
        buf = ''
        for line in text.splitlines(keepends=True):
            if len(buf) + len(line) <= 450:
                buf += line
            else:
                if buf:
                    chunks.append(buf)
                while len(line) > 450:
                    cut = line.rfind(' ', 0, 450)
                    if cut <= 0:
                        cut = 450
                    chunks.append(line[:cut])
                    line = line[cut:].lstrip()
                buf = line
        if buf:
            chunks.append(buf)

        return '\n'.join(_fetch_chunk(c.strip()) for c in chunks if c.strip())

    # ------------------------------------------------------------------
    # Cache & Glossary Persistence Helpers
    # ------------------------------------------------------------------
    @api.model
    def _lookup_cache(self, source_hash, source_lang, target_lang, mode):
        Cache = self.env['hroof.translation.cache'].sudo()
        return Cache.search([
            ('source_hash', '=', source_hash),
            ('source_lang', '=', source_lang),
            ('target_lang', '=', target_lang),
            ('translation_mode', '=', mode),
        ], limit=1)

    @api.model
    def _lookup_glossary(self, normalized_text, source_lang, target_lang, mode):
        Glossary = self.env['hroof.translation.glossary'].sudo()
        return Glossary.search([
            ('normalized_source', '=', normalized_text),
            ('source_lang', '=', source_lang),
            ('target_lang', '=', target_lang),
            ('translation_mode', '=', mode),
            ('active', '=', True),
        ], limit=1)

    @api.model
    def _store_cache(self, source_text, translated_text, source_lang, target_lang, mode, provider):
        """Persist a new cache entry safely with duplicate/concurrency protection."""
        Cache = self.env['hroof.translation.cache'].sudo().with_context(hroof_auto_cache=True)
        norm = normalize_translation_source(source_text)
        source_hash = compute_source_hash(norm)
        try:
            with self.env.cr.savepoint():
                existing = self._lookup_cache(source_hash, source_lang, target_lang, mode)
                if existing:
                    # Never overwrite an existing cache entry (manual or automatic):
                    # keeping the first stored translation guarantees that printed
                    # values stay stable between renders and across API responses.
                    return existing
                return Cache.create({
                    'source_text': norm,
                    'translated_text': translated_text,
                    'source_lang': source_lang,
                    'target_lang': target_lang,
                    'translation_mode': mode,
                    'provider': provider,
                    'is_manual': False,
                    'hit_count': 1,
                    'last_used_date': fields.Datetime.now(),
                })
        except IntegrityError:
            # Concurrent transaction inserted the same key first; reuse winner.
            _logger.debug('HROOF cache concurrent insert for hash %s; reusing existing entry.', source_hash)
            return self._lookup_cache(source_hash, source_lang, target_lang, mode)
        except Exception as exc:
            _logger.warning('HROOF cache write failed: %s', exc)
            return Cache.browse()

    # ------------------------------------------------------------------
    # Main Entry Point
    # ------------------------------------------------------------------
    @api.model
    def translate_text(self, value, mode='translate', source_lang='ar', target_lang='en'):
        """Translate or transliterate an Arabic dynamic string into English.

        Resolution priority:
        1. Bypass if empty, non-string, no Arabic letters, Arabic target lang, or disabled.
        2. Per-render in-memory memoization (deduplicates repeated strings in one print).
        3. Pinned manual override in hroof.translation.cache (is_manual=True).
        4. Exact match in local glossary (hroof.translation.glossary).
        5. Persistent automatic cache hit in hroof.translation.cache.
        6. Mode='transliterate': local deterministic Arabic name transliterator.
        7. Mode='translate': token-protected GoogleTranslator call with timeout,
           circuit breaker, numeric/token verification, and cache write.
        8. Fallback to original value on any error or verification rejection.
        """
        if not value or not isinstance(value, str):
            return value
        source_lang = (source_lang or 'ar').split('_')[0].lower()
        target_lang = (target_lang or 'en').split('_')[0].lower()
        if source_lang == target_lang:
            return value
        if not self._is_enabled():
            return value
        if not self.is_eligible_for_translation(value, source_lang=source_lang):
            return value

        mode = mode if mode in ('translate', 'transliterate') else 'translate'
        norm = normalize_translation_source(value)
        if not norm:
            return value
        source_hash = compute_source_hash(norm)

        # Per-render in-memory memoization
        memo = self.env.context.get('hroof_tr_memo')
        memo_key = (source_hash, source_lang, target_lang, mode)
        if isinstance(memo, dict) and memo_key in memo:
            return memo[memo_key]

        def _remember(result):
            if isinstance(memo, dict):
                memo[memo_key] = result
            return result

        # 1. Persistent cache lookup (covers both pinned manual overrides and automatic hits)
        cached = self._lookup_cache(source_hash, source_lang, target_lang, mode)
        if cached and cached.is_manual:
            return _remember(cached.translated_text)

        # 2. Local glossary check (takes precedence over non-manual auto cache)
        glossary = self._lookup_glossary(norm, source_lang, target_lang, mode)
        if glossary:
            if not cached:
                self._store_cache(norm, glossary.target_text, source_lang, target_lang, mode, 'glossary')
            return _remember(glossary.target_text)

        # 3. Automatic cache hit
        if cached:
            return _remember(cached.translated_text)

        # 4. Person-name transliteration mode (never semantically translated externally)
        if mode == 'transliterate':
            if source_lang == 'en' and target_lang == 'ar':
                translit = self._transliterate_english_name_to_arabic(norm)
            else:
                translit = self._transliterate_person_name(norm)
            if not translit:
                return _remember(value)
            self._store_cache(norm, translit, source_lang, target_lang, mode, 'transliterator')
            return _remember(translit)

        # 5. Circuit breaker & per-render external call budget
        if isinstance(memo, dict):
            if memo.get('__circuit_open__'):
                return _remember(value)
            max_calls = self._get_max_calls_per_render()
            if memo.get('__ext_calls__', 0) >= max_calls:
                _logger.warning('HROOF translation per-render call limit (%s) reached; falling back.', max_calls)
                return _remember(value)
            memo['__ext_calls__'] = memo.get('__ext_calls__', 0) + 1

        # 6. Token protection + MyMemory REST API (primary, works on Odoo.sh) + googletrans fallback
        masked, tokens = self._protect_tokens(norm)
        timeout = self._get_timeout()
        raw_translated = None
        used_provider = 'mymemory'

        mm_blocked = isinstance(memo, dict) and memo.get('__mymemory_blocked__')
        if not mm_blocked:
            try:
                candidate = self._call_mymemory_api(
                    masked, source_lang=source_lang, target_lang=target_lang, timeout=timeout,
                )
                if candidate and candidate.strip() != masked.strip():
                    raw_translated = candidate
            except Exception as exc:
                _logger.warning(
                    'HROOF MyMemory failed (%s); switching to googletrans fallback for this render.',
                    exc,
                )
                if isinstance(memo, dict):
                    memo['__mymemory_blocked__'] = True

        if not raw_translated:
            try:
                candidate = self._call_googletrans(
                    masked, source_lang=source_lang, target_lang=target_lang, timeout=timeout,
                )
                if candidate and candidate.strip() != masked.strip():
                    raw_translated = candidate
                    used_provider = 'googletrans'
            except Exception as exc:
                _logger.warning('HROOF googletrans fallback failed (%s); opening circuit for this render.', exc)
                if isinstance(memo, dict):
                    memo['__circuit_open__'] = True
                return _remember(value)

        if not raw_translated:
            return _remember(value)

        verified = self._restore_and_verify_tokens(norm, raw_translated, tokens)
        if not verified or verified == norm:
            return _remember(value)

        self._store_cache(norm, verified, source_lang, target_lang, mode, used_provider)
        return _remember(verified)

    @api.model
    def translate_contact(self, value, source_lang='ar', target_lang='en'):
        """Translate mixed contact strings like 'أحمد علي · 0501234567' or
        'Ahmed Ali · 0501234567' by transliterating only the name segments and
        preserving phone digits verbatim."""
        if not value or not isinstance(value, str):
            return value
        src = (source_lang or 'ar').split('_')[0].lower()
        has_src = self.contains_latin(value) if src == 'en' else self.contains_arabic(value)
        if not has_src:
            return value
        parts = _CONTACT_SPLIT_RE.split(value)
        out_parts = []
        for part in parts:
            part_has_src = self.contains_latin(part) if src == 'en' else self.contains_arabic(part)
            if part_has_src:
                out_parts.append(self.translate_text(part, mode='transliterate', source_lang=source_lang, target_lang=target_lang))
            else:
                out_parts.append(part)
        return ''.join(out_parts)
