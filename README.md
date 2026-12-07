# مكتبة tokencost للغة APL

مكتبة tokencost للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tokencost`.

## التثبيت

```
عمار مكتبة تحميل tokencost
```

أو من داخل مشروعك:

```apl
استورد tokencost
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tokencost`، فلازم تكون متسطبة:

```
pip install tokencost
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 13، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `توكينكوست_كوستس_جلب_انثروبيك_توكين_عدد` | `tokencost.costs.get_anthropic_token_count` | دالة |
| `توكينكوست_كوستس_ريجيستير_موديل_باتيرن` | `tokencost.costs.register_model_pattern` | دالة |
| `توكينكوست_كوستس_ستريب_فت_موديل_اسم` | `tokencost.costs.strip_ft_model_name` | دالة |
| `توكينكوست_كوستس_عدد_ميساج_توكينس` | `tokencost.costs.count_message_tokens` | دالة |
| `توكينكوست_كوستس_عدد_نص_توكينس` | `tokencost.costs.count_string_tokens` | دالة |
| `توكينكوست_كوستس_كالكولات_برومبت_كوست` | `tokencost.costs.calculate_prompt_cost` | دالة |
| `توكينكوست_كوستس_كالكولات_كل_كوستس_اند_توكينس` | `tokencost.costs.calculate_all_costs_and_tokens` | دالة |
| `توكينكوست_كوستس_كالكولات_كوست_حسب_توكينس` | `tokencost.costs.calculate_cost_by_tokens` | دالة |
| `توكينكوست_كوستس_كالكولات_كومبليتيون_كوست` | `tokencost.costs.calculate_completion_cost` | دالة |
| `توكينكوست_كوستس_كونفيجور_موديل` | `tokencost.costs.configure_model` | دالة |
| `توكينكوست_كونستانتس_حدّث_توكين_كوستس` | `tokencost.constants.update_token_costs` | دالة |
| `توكينكوست_كونستانتس_ريفريش_بريسيس` | `tokencost.constants.refresh_prices` | دالة |
| `توكينكوست_كونستانتس_فيتش_كوستس` | `tokencost.constants.fetch_costs` | دالة |
| `توكينكوست_كونستانتس_بريسيس_URL` | `tokencost.constants.PRICES_URL` | ثابت |
