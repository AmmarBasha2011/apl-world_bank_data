# مكتبة world_bank_data للغة APL

مكتبة world_bank_data للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `world_bank_data`.

## التثبيت

```
عمار مكتبة تحميل world_bank_data
```

أو من داخل مشروعك:

```apl
استورد world_bank_data
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `world_bank_data`، فلازم تكون متسطبة:

```
pip install world-bank-data
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 18، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ورلد_بانك_بيانات_ريكويست_WB_ريكويست_خطأ` | `world_bank_data.request.WBRequestError` | دالة |
| `ورلد_بانك_بيانات_ريكويست_اطوِ` | `world_bank_data.request.collapse` | دالة |
| `ورلد_بانك_بيانات_ريكويست_وب_جلب` | `world_bank_data.request.wb_get` | دالة |
| `ورلد_بانك_بيانات_ريكويست_وب_جلب_تابل` | `world_bank_data.request.wb_get_table` | دالة |
| `ورلد_بانك_بيانات_ريكويست_يكستراكت_بريفيريد_فيلد` | `world_bank_data.request.extract_preferred_field` | دالة |
| `ورلد_بانك_بيانات_كاونتري_جلب_كاونتريس` | `world_bank_data.country.get_countries` | دالة |
| `ورلد_بانك_بيانات_كاونتري_سيرتش_كاونتريس` | `world_bank_data.country.search_countries` | دالة |
| `ورلد_بانك_بيانات_وثيرس_جلب_توبيكس` | `world_bank_data.others.get_topics` | دالة |
| `ورلد_بانك_بيانات_وثيرس_جلب_ريجيونس` | `world_bank_data.others.get_regions` | دالة |
| `ورلد_بانك_بيانات_وثيرس_جلب_ساورسيس` | `world_bank_data.others.get_sources` | دالة |
| `ورلد_بانك_بيانات_وثيرس_جلب_ليندينجتيبيس` | `world_bank_data.others.get_lendingtypes` | دالة |
| `ورلد_بانك_بيانات_وثيرس_جلب_ينكوميليفيلس` | `world_bank_data.others.get_incomelevels` | دالة |
| `ورلد_بانك_بيانات_وثيرس_سيرتش_توبيكس` | `world_bank_data.others.search_topics` | دالة |
| `ورلد_بانك_بيانات_وثيرس_سيرتش_ريجيونس` | `world_bank_data.others.search_regions` | دالة |
| `ورلد_بانك_بيانات_وثيرس_سيرتش_ساورسيس` | `world_bank_data.others.search_sources` | دالة |
| `ورلد_بانك_بيانات_ينديكاتور_جلب_سيريس` | `world_bank_data.indicator.get_series` | دالة |
| `ورلد_بانك_بيانات_ينديكاتور_جلب_ينديكاتورس` | `world_bank_data.indicator.get_indicators` | دالة |
| `ورلد_بانك_بيانات_ينديكاتور_سيرتش_ينديكاتورس` | `world_bank_data.indicator.search_indicators` | دالة |
| `ورلد_بانك_بيانات_ريكويست_WORLD_BANK_URL` | `world_bank_data.request.WORLD_BANK_URL` | ثابت |
