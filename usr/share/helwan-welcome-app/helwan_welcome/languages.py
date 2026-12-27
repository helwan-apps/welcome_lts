# -*- coding: utf-8 -*-
"""Languages supported by the app interface and by the system locale switcher."""

LANGUAGES = {
    'en_US.UTF-8': 'English (US)',
    'ar_EG.UTF-8': 'العربية (مصر)',
    'es_ES.UTF-8': 'Español (España)',
    'pt_PT.UTF-8': 'Português (Portugal)',
    'de_DE.UTF-8': 'Deutsch (Deutschland)',
    'fr_FR.UTF-8': 'Français (France)',
    'ru_RU.UTF-8': 'Русский (Россия)',
    'zh_CN.UTF-8': '中文 (简体)',
    'ja_JP.UTF-8': '日本語',
    'it_IT.UTF-8': 'Italiano',
    'pl_PL.UTF-8': 'Polski',
    'ro_RO.UTF-8': 'Română',
    'ur_PK.UTF-8': 'اردو',
    'fa_IR.UTF-8': 'فارسی',
    'hu_HU.UTF-8': 'Magyar',
    'da_DK.UTF-8': 'Dansk (Danmark)',
    'sv_SE.UTF-8': 'Svenska (Sverige)',
    'hi_HI.UTF-8': 'हिन्दी (भारत)',
    'bn_BD.UTF-8': 'বাংলা (বাংলাদেশ)',
    'ta_IN.UTF-8': 'தமிழ் (இந்தியா)',
    'tr_TR.UTF-8': 'Türkçe (Türkiye)',
    'id_ID.UTF-8': 'Bahasa Indonesia',
    'ko_KR.UTF-8': '한국어 (대한민국)',
    'fil_PH.UTF-8': 'Filipino (Pilipinas)',
    'vi_VN.UTF-8': 'Tiếng Việt (Việt Nam)',
    'uk_UA.UTF-8': 'Українська (Україна)',
    'nl_NL.UTF-8': 'Nederlands (Nederland)',
    'nb_NO.UTF-8': 'Norsk (Norge)',
    'fi_FI.UTF-8': 'Suomi (Suomi)',
    'th_TH.UTF-8': 'ไทย (ประเทศไทย)',
    'bg_BG.UTF-8': 'Български (България)',
    'he_IL.UTF-8': 'עברית (ישראל)',
    'ca_ES.UTF-8': 'Català (Espanya)',
    'lv_LV.UTF-8': 'Latviešu (Latvija)',
    'sr_RS.UTF-8': 'Српски (Србија)',
    'sk_SK.UTF-8': 'Slovenčina (Slovensko)',
    'mt_MT.UTF-8': 'Malti (Malta)',
    'sq_AL.UTF-8': 'Shqip (Shqipëri)',
    'mn_MN.UTF-8': 'Монгол (Монгол)',
}

# Same list is used for the application UI and for the system locale.
APP_LANGUAGES = LANGUAGES
SYSTEM_LANGUAGES = LANGUAGES

# Languages written right-to-left
RTL_LANGUAGES = {'ar_EG.UTF-8', 'he_IL.UTF-8', 'fa_IR.UTF-8', 'ur_PK.UTF-8'}
