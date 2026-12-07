# مكتبة sopsy للغة APL

مكتبة sopsy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sopsy`.

## التثبيت

```
عمار مكتبة تحميل sopsy
```

أو من داخل مشروعك:

```apl
استورد sopsy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sopsy`، فلازم تكون متسطبة:

```
pip install sopsy
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوبسي_سوبسي_سوبس` | `sopsy.sopsy.Sops` | دالة |
| `سوبسي_سوبسي_سوبس_جلب` | `sopsy.sopsy.Sops.get` | دالة |
| `سوبسي_سوبسي_سوبس_دوّر` | `sopsy.sopsy.Sops.rotate` | دالة |
| `سوبسي_سوبسي_سوبس_ديكريبت` | `sopsy.sopsy.Sops.decrypt` | دالة |
| `سوبسي_سوبسي_سوبس_ينكريبت` | `sopsy.sopsy.Sops.encrypt` | دالة |
| `سوبسي_سوبسي_سوبسي_ين_اوت_نوع` | `sopsy.sopsy.SopsyInOutType` | دالة |
| `سوبسي_سوبسي_سوبسي_ينبوت_ساورك` | `sopsy.sopsy.SopsyInputSource` | دالة |
| `سوبسي_وتيلس_بويلد_إعداد` | `sopsy.utils.build_config` | دالة |
| `سوبسي_وتيلس_جد_سوبس_إعداد` | `sopsy.utils.find_sops_config` | دالة |
| `سوبسي_وتيلس_جلب_قاموس` | `sopsy.utils.get_dict` | دالة |
| `سوبسي_وتيلس_شغّل_كمد` | `sopsy.utils.run_cmd` | دالة |
| `سوبسي_يرورس_سوبسي_إعداد_نوت_فاوند_خطأ` | `sopsy.errors.SopsyConfigNotFoundError` | دالة |
| `سوبسي_يرورس_سوبسي_خطأ` | `sopsy.errors.SopsyError` | دالة |
| `سوبسي_يرورس_سوبسي_كوماند_فيليد_خطأ` | `sopsy.errors.SopsyCommandFailedError` | دالة |
| `سوبسي_يرورس_سوبسي_كوماند_نوت_فاوند_خطأ` | `sopsy.errors.SopsyCommandNotFoundError` | دالة |
| `سوبسي_يرورس_سوبسي_ونبارسابل_اوتباوت_نوع_خطأ` | `sopsy.errors.SopsyUnparsableOutpoutTypeError` | دالة |
