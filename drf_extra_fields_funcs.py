"""مولّد تلقائياً — مكتبة drf_extra_fields لـ APL.

مكتبة drf_extra_fields للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية drf_extra_fields، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DRF_EXTRA_FIELDS_FUNCS = {
    "درف_يكسترا_فيلدس_ريلاتيونس_اقرأ_ساورك_ميكسين": "drf_extra_fields.relations.ReadSourceMixin",
    "درف_يكسترا_فيلدس_ريلاتيونس_اقرأ_ساورك_ميكسين_جلب_اتريبوت": "drf_extra_fields.relations.ReadSourceMixin.get_attribute",
    "درف_يكسترا_فيلدس_ريلاتيونس_اقرأ_ساورك_ميكسين_كثير_ينيت": "drf_extra_fields.relations.ReadSourceMixin.many_init",
    "درف_يكسترا_فيلدس_ريلاتيونس_بريسينتابل_بريماري_مفتاح_ريلاتيد_فيلد": "drf_extra_fields.relations.PresentablePrimaryKeyRelatedField",
    "درف_يكسترا_فيلدس_ريلاتيونس_بريسينتابل_ريلاتيد_فيلد_ميكسين": "drf_extra_fields.relations.PresentableRelatedFieldMixin",
    "درف_يكسترا_فيلدس_ريلاتيونس_بريسينتابل_ريلاتيد_فيلد_ميكسين_إلى_ريبريسينتاتيون": "drf_extra_fields.relations.PresentableRelatedFieldMixin.to_representation",
    "درف_يكسترا_فيلدس_ريلاتيونس_بريسينتابل_ريلاتيد_فيلد_ميكسين_جلب_تشويسيس": "drf_extra_fields.relations.PresentableRelatedFieldMixin.get_choices",
    "درف_يكسترا_فيلدس_ريلاتيونس_بريسينتابل_ريلاتيد_فيلد_ميكسين_وس_بك_فقط_وبتيميزاتيون": "drf_extra_fields.relations.PresentableRelatedFieldMixin.use_pk_only_optimization",
    "درف_يكسترا_فيلدس_ريلاتيونس_بريسينتابل_سلوج_ريلاتيد_فيلد": "drf_extra_fields.relations.PresentableSlugRelatedField",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_فيلد_ميكسين": "drf_extra_fields.fields.Base64FieldMixin",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_فيلد_ميكسين_إلى_ريبريسينتاتيون": "drf_extra_fields.fields.Base64FieldMixin.to_representation",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_فيلد_ميكسين_إلى_ينتيرنال_قيمة": "drf_extra_fields.fields.Base64FieldMixin.to_internal_value",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_فيلد_ميكسين_جلب_ملف_اسم": "drf_extra_fields.fields.Base64FieldMixin.get_file_name",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_فيلد_ميكسين_جلب_ملف_يكستينسيون": "drf_extra_fields.fields.Base64FieldMixin.get_file_extension",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_ملف_فيلد": "drf_extra_fields.fields.Base64FileField",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_ملف_فيلد_جلب_ملف_يكستينسيون": "drf_extra_fields.fields.Base64FileField.get_file_extension",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_يماج_فيلد": "drf_extra_fields.fields.Base64ImageField",
    "درف_يكسترا_فيلدس_فيلدس_أساس_64_يماج_فيلد_جلب_ملف_يكستينسيون": "drf_extra_fields.fields.Base64ImageField.get_file_extension",
    "درف_يكسترا_فيلدس_فيلدس_تاريخ_مدى_فيلد": "drf_extra_fields.fields.DateRangeField",
    "درف_يكسترا_فيلدس_فيلدس_تاريخ_وقت_مدى_فيلد": "drf_extra_fields.fields.DateTimeRangeField",
    "درف_يكسترا_فيلدس_فيلدس_ديسيمال_مدى_فيلد": "drf_extra_fields.fields.DecimalRangeField",
    "درف_يكسترا_فيلدس_فيلدس_عشري_مدى_فيلد": "drf_extra_fields.fields.FloatRangeField",
    "درف_يكسترا_فيلدس_فيلدس_لويركاس_يميل_فيلد": "drf_extra_fields.fields.LowercaseEmailField",
    "درف_يكسترا_فيلدس_فيلدس_لويركاس_يميل_فيلد_إلى_ريبريسينتاتيون": "drf_extra_fields.fields.LowercaseEmailField.to_representation",
    "درف_يكسترا_فيلدس_فيلدس_لويركاس_يميل_فيلد_إلى_ينتيرنال_قيمة": "drf_extra_fields.fields.LowercaseEmailField.to_internal_value",
    "درف_يكسترا_فيلدس_فيلدس_مدى_فيلد": "drf_extra_fields.fields.RangeField",
    "درف_يكسترا_فيلدس_فيلدس_مدى_فيلد_إلى_ريبريسينتاتيون": "drf_extra_fields.fields.RangeField.to_representation",
    "درف_يكسترا_فيلدس_فيلدس_مدى_فيلد_إلى_ينتيرنال_قيمة": "drf_extra_fields.fields.RangeField.to_internal_value",
    "درف_يكسترا_فيلدس_فيلدس_مدى_فيلد_جلب_ينيتيال": "drf_extra_fields.fields.RangeField.get_initial",
    "درف_يكسترا_فيلدس_فيلدس_هيبريد_يماج_فيلد": "drf_extra_fields.fields.HybridImageField",
    "درف_يكسترا_فيلدس_فيلدس_هيبريد_يماج_فيلد_إلى_ينتيرنال_قيمة": "drf_extra_fields.fields.HybridImageField.to_internal_value",
    "درف_يكسترا_فيلدس_فيلدس_ينتيجير_مدى_فيلد": "drf_extra_fields.fields.IntegerRangeField",
}

DRF_EXTRA_FIELDS_CONSTS = {
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_AUTH_USER_MODEL": "drf_extra_fields.runtests.settings.AUTH_USER_MODEL",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_DEBUG": "drf_extra_fields.runtests.settings.DEBUG",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_DEBUG_بروباجات_يكسيبتيونس": "drf_extra_fields.runtests.settings.DEBUG_PROPAGATE_EXCEPTIONS",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_MEDIA_ROOT": "drf_extra_fields.runtests.settings.MEDIA_ROOT",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_MEDIA_URL": "drf_extra_fields.runtests.settings.MEDIA_URL",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_ROOT_ورلكونف": "drf_extra_fields.runtests.settings.ROOT_URLCONF",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_SITE_ID": "drf_extra_fields.runtests.settings.SITE_ID",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_TIME_ZONE": "drf_extra_fields.runtests.settings.TIME_ZONE",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_USE_I18N": "drf_extra_fields.runtests.settings.USE_I18N",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_USE_L10N": "drf_extra_fields.runtests.settings.USE_L10N",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_تيمبلات_DEBUG": "drf_extra_fields.runtests.settings.TEMPLATE_DEBUG",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_ستاتيك_URL": "drf_extra_fields.runtests.settings.STATIC_URL",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_سيكريت_KEY": "drf_extra_fields.runtests.settings.SECRET_KEY",
    "درف_يكسترا_فيلدس_رونتيستس_سيتينجس_لانجواج_CODE": "drf_extra_fields.runtests.settings.LANGUAGE_CODE",
    "درف_يكسترا_فيلدس_فيلدس_افتراضي_كونتينت_TYPE": "drf_extra_fields.fields.DEFAULT_CONTENT_TYPE",
}

IMPORT_MODULES = ['drf_extra_fields', 'drf_extra_fields.fields', 'drf_extra_fields.relations', 'drf_extra_fields.runtests.settings']
IMPORT_CHECK = r"(?<![\w.])(?:drf_extra_fields)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DRF_EXTRA_FIELDS_HELP = [
    "# drf_extra_fields - مكتبة drf_extra_fields للغة APL",
]

_DRF_EXTRA_FIELDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _drf_extra_fields_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DRF_EXTRA_FIELDS_CONSTS:
        return DRF_EXTRA_FIELDS_CONSTS[word]
    if word in DRF_EXTRA_FIELDS_FUNCS:
        return DRF_EXTRA_FIELDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DRF_EXTRA_FIELDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DRF_EXTRA_FIELDS_TOKEN.sub(_drf_extra_fields_replace, text)
