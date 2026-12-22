import hashlib
import re
import unicodedata

from odoo import api, fields, models


_MULTI_SPACE_RE = re.compile(r'[ \t]+')
_TATWEEL_RE = re.compile(r'\u0640+')


def normalize_translation_source(text):
    """Normalize source text deterministically for cache and glossary lookup.

    - NFC Unicode normalization
    - Removes Arabic tatweel/kashida elongation (U+0640)
    - Trims outer whitespace and collapses internal horizontal whitespace
      while preserving intentional line breaks
    """
    if not isinstance(text, str):
        return ''
    normalized = unicodedata.normalize('NFC', text)
    normalized = _TATWEEL_RE.sub('', normalized)
    lines = [_MULTI_SPACE_RE.sub(' ', ln).strip() for ln in normalized.splitlines()]
    return '\n'.join(ln for ln in lines if ln != '').strip()


def compute_source_hash(normalized_text):
    """Return SHA-256 hex digest of normalized source text."""
    return hashlib.sha256((normalized_text or '').encode('utf-8')).hexdigest()


class HroofTranslationCache(models.Model):
    _name = 'hroof.translation.cache'
    _description = 'HROOF Dynamic Report Translation Cache'
    _order = 'is_manual desc, write_date desc, id desc'
    _rec_name = 'source_text'

    source_text = fields.Text(
        string='Original Text',
        required=True,
    )
    normalized_source = fields.Text(
        string='Normalized Source',
        compute='_compute_normalized_and_hash',
        store=True,
        readonly=True,
    )
    source_hash = fields.Char(
        string='Source Hash',
        size=64,
        compute='_compute_normalized_and_hash',
        store=True,
        readonly=True,
        index=True,
    )
    translated_text = fields.Text(
        string='Translated Text',
        required=True,
    )
    source_lang = fields.Char(
        string='Source Language',
        default='ar',
        required=True,
        index=True,
    )
    target_lang = fields.Char(
        string='Target Language',
        default='en',
        required=True,
        index=True,
    )
    translation_mode = fields.Selection(
        selection=[
            ('translate', 'Translate'),
            ('transliterate', 'Transliterate'),
        ],
        string='Translation Mode',
        default='translate',
        required=True,
        index=True,
    )
    provider = fields.Selection(
        selection=[
            ('mymemory', 'MyMemory REST API'),
            ('googletrans', 'Google Translate (googletrans)'),
            ('glossary', 'Local Glossary'),
            ('transliterator', 'Local Transliterator'),
            ('manual', 'Manual Override'),
        ],
        string='Provider',
        default='mymemory',
        required=True,
    )
    is_manual = fields.Boolean(
        string='Manual Override (Pinned)',
        default=False,
        index=True,
        help='Pinned manual corrections are never overwritten by automatic translation or auto-cache cleanup.',
    )
    hit_count = fields.Integer(
        string='Cache Hits',
        default=0,
        readonly=True,
    )
    last_used_date = fields.Datetime(
        string='Last Used',
        readonly=True,
    )

    _unique_cache_key = models.Constraint(
        'unique(source_hash, source_lang, target_lang, translation_mode)',
        'A translation cache entry with the same normalized source, languages, and mode already exists.',
    )

    @api.depends('source_text')
    def _compute_normalized_and_hash(self):
        for rec in self:
            norm = normalize_translation_source(rec.source_text or '')
            rec.normalized_source = norm
            rec.source_hash = compute_source_hash(norm)

    @api.model_create_multi
    def create(self, vals_list):
        auto_cache = self.env.context.get('hroof_auto_cache', False)
        for vals in vals_list:
            if not auto_cache and 'is_manual' not in vals:
                vals['is_manual'] = True
                vals.setdefault('provider', 'manual')
        return super().create(vals_list)

    def write(self, vals):
        auto_cache = self.env.context.get('hroof_auto_cache', False)
        if not auto_cache and 'translated_text' in vals and 'is_manual' not in vals:
            vals = dict(vals, is_manual=True, provider='manual')
        if auto_cache and 'translated_text' in vals:
            # Hard safeguard: automatic updates must never overwrite pinned manual overrides.
            non_manual = self.filtered(lambda r: not r.is_manual)
            if not non_manual:
                return True
            return super(HroofTranslationCache, non_manual).write(vals)
        return super().write(vals)

    def action_pin_manual(self):
        self.write({'is_manual': True, 'provider': 'manual'})
        return True

    def action_unpin_manual(self):
        self.write({'is_manual': False})
        return True

    @api.model
    def action_clear_auto_cache(self):
        """Delete only automatic (non-pinned) cache entries."""
        auto_records = self.search([('is_manual', '=', False)])
        count = len(auto_records)
        if auto_records:
            auto_records.unlink()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': self.env._('Automatic Translation Cache Cleared'),
                'message': self.env._('Removed %s automatic cache entries. Pinned manual overrides were preserved.') % count,
                'type': 'success',
                'sticky': False,
            },
        }


class HroofTranslationGlossary(models.Model):
    _name = 'hroof.translation.glossary'
    _description = 'HROOF Local Arabic-to-English Translation Glossary'
    _order = 'category, source_text'
    _rec_name = 'source_text'

    source_text = fields.Char(
        string='Arabic Source Term',
        required=True,
        index=True,
    )
    normalized_source = fields.Char(
        string='Normalized Source',
        compute='_compute_normalized_source',
        store=True,
        readonly=True,
        index=True,
    )
    target_text = fields.Char(
        string='English Translation',
        required=True,
    )
    source_lang = fields.Char(
        string='Source Language',
        default='ar',
        required=True,
    )
    target_lang = fields.Char(
        string='Target Language',
        default='en',
        required=True,
    )
    translation_mode = fields.Selection(
        selection=[
            ('translate', 'Translate'),
            ('transliterate', 'Transliterate'),
        ],
        string='Mode',
        default='translate',
        required=True,
    )
    category = fields.Selection(
        selection=[
            ('company', 'Company / Brand'),
            ('accounting', 'Accounting / Finance'),
            ('location', 'City / Address'),
            ('product', 'Product / Service'),
            ('person', 'Person Name'),
            ('general', 'General'),
        ],
        string='Category',
        default='general',
        required=True,
    )
    active = fields.Boolean(default=True)

    _unique_glossary_key = models.Constraint(
        'unique(normalized_source, source_lang, target_lang, translation_mode)',
        'A glossary entry with the same normalized source term, languages, and mode already exists.',
    )

    @api.depends('source_text')
    def _compute_normalized_source(self):
        for rec in self:
            rec.normalized_source = normalize_translation_source(rec.source_text or '')
