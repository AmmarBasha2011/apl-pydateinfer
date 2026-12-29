Last updated: 2026-12-11

# مكتبة pydateinfer للغة APL

مكتبة dateinfer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dateinfer`.

## التثبيت

```
عمار مكتبة تحميل pydateinfer
```

أو من داخل مشروعك:

```apl
استورد dateinfer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dateinfer`، فلازم تكون متسطبة:

```
pip install pydateinfer
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 74، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتينفير_تاريخ_يليمينتس_AMPM` | `dateinfer.date_elements.AMPM` | دالة |
| `داتينفير_تاريخ_يليمينتس_AMPM_هل_طابق` | `dateinfer.date_elements.AMPM.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_AMPM_هل_نوميريكال` | `dateinfer.date_elements.AMPM.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_UTC_وفسيت` | `dateinfer.date_elements.UTCOffset` | دالة |
| `داتينفير_تاريخ_يليمينتس_UTC_وفسيت_هل_طابق` | `dateinfer.date_elements.UTCOffset.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_UTC_وفسيت_هل_نوميريكال` | `dateinfer.date_elements.UTCOffset.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_تاريخ_يليمينت` | `dateinfer.date_elements.DateElement` | دالة |
| `داتينفير_تاريخ_يليمينتس_تاريخ_يليمينت_هل_نوميريكال` | `dateinfer.date_elements.DateElement.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_تيميزون` | `dateinfer.date_elements.Timezone` | دالة |
| `داتينفير_تاريخ_يليمينتس_تيميزون_هل_طابق` | `dateinfer.date_elements.Timezone.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_تيميزون_هل_نوميريكال` | `dateinfer.date_elements.Timezone.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_ثانية` | `dateinfer.date_elements.Second` | دالة |
| `داتينفير_تاريخ_يليمينتس_ثانية_هل_طابق` | `dateinfer.date_elements.Second.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_ثانية_هل_نوميريكال` | `dateinfer.date_elements.Second.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_دقيقة` | `dateinfer.date_elements.Minute` | دالة |
| `داتينفير_تاريخ_يليمينتس_دقيقة_هل_طابق` | `dateinfer.date_elements.Minute.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_دقيقة_هل_نوميريكال` | `dateinfer.date_elements.Minute.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_ساعة_12` | `dateinfer.date_elements.Hour12` | دالة |
| `داتينفير_تاريخ_يليمينتس_ساعة_12_هل_طابق` | `dateinfer.date_elements.Hour12.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_ساعة_12_هل_نوميريكال` | `dateinfer.date_elements.Hour12.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_ساعة_24` | `dateinfer.date_elements.Hour24` | دالة |
| `داتينفير_تاريخ_يليمينتس_ساعة_24_هل_طابق` | `dateinfer.date_elements.Hour24.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_ساعة_24_هل_نوميريكال` | `dateinfer.date_elements.Hour24.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_سنة_2` | `dateinfer.date_elements.Year2` | دالة |
| `داتينفير_تاريخ_يليمينتس_سنة_2_هل_طابق` | `dateinfer.date_elements.Year2.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_سنة_2_هل_نوميريكال` | `dateinfer.date_elements.Year2.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_سنة_4` | `dateinfer.date_elements.Year4` | دالة |
| `داتينفير_تاريخ_يليمينتس_سنة_4_هل_طابق` | `dateinfer.date_elements.Year4.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_سنة_4_هل_نوميريكال` | `dateinfer.date_elements.Year4.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نص_شورت` | `dateinfer.date_elements.MonthTextShort` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نص_شورت_هل_طابق` | `dateinfer.date_elements.MonthTextShort.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نص_شورت_هل_نوميريكال` | `dateinfer.date_elements.MonthTextShort.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نص_لونج` | `dateinfer.date_elements.MonthTextLong` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نص_لونج_هل_طابق` | `dateinfer.date_elements.MonthTextLong.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نص_لونج_هل_نوميريكال` | `dateinfer.date_elements.MonthTextLong.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نوم` | `dateinfer.date_elements.MonthNum` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نوم_هل_طابق` | `dateinfer.date_elements.MonthNum.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_شهر_نوم_هل_نوميريكال` | `dateinfer.date_elements.MonthNum.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_فيلير` | `dateinfer.date_elements.Filler` | دالة |
| `داتينفير_تاريخ_يليمينتس_فيلير_هل_طابق` | `dateinfer.date_elements.Filler.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_فيلير_هل_نوميريكال` | `dateinfer.date_elements.Filler.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_ويكدي_شورت` | `dateinfer.date_elements.WeekdayShort` | دالة |
| `داتينفير_تاريخ_يليمينتس_ويكدي_شورت_هل_طابق` | `dateinfer.date_elements.WeekdayShort.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_ويكدي_شورت_هل_نوميريكال` | `dateinfer.date_elements.WeekdayShort.is_numerical` | دالة |
| `داتينفير_تاريخ_يليمينتس_ويكدي_لونج` | `dateinfer.date_elements.WeekdayLong` | دالة |
| `داتينفير_تاريخ_يليمينتس_ويكدي_لونج_هل_طابق` | `dateinfer.date_elements.WeekdayLong.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_يوم_من_شهر` | `dateinfer.date_elements.DayOfMonth` | دالة |
| `داتينفير_تاريخ_يليمينتس_يوم_من_شهر_هل_طابق` | `dateinfer.date_elements.DayOfMonth.is_match` | دالة |
| `داتينفير_تاريخ_يليمينتس_يوم_من_شهر_هل_نوميريكال` | `dateinfer.date_elements.DayOfMonth.is_numerical` | دالة |
| `داتينفير_روليبروك_اكتيون_كلاوس` | `dateinfer.ruleproc.ActionClause` | دالة |
| `داتينفير_روليبروك_اكتيون_كلاوس_اكت` | `dateinfer.ruleproc.ActionClause.act` | دالة |
| `داتينفير_روليبروك_التالي` | `dateinfer.ruleproc.Next` | دالة |
| `داتينفير_روليبروك_التالي_هل_صحيح` | `dateinfer.ruleproc.Next.is_true` | دالة |
| `داتينفير_روليبروك_اند` | `dateinfer.ruleproc.And` | دالة |
| `داتينفير_روليبروك_اند_هل_صحيح` | `dateinfer.ruleproc.And.is_true` | دالة |
| `داتينفير_روليبروك_تسلسل` | `dateinfer.ruleproc.Sequence` | دالة |
| `داتينفير_روليبروك_تسلسل_جد` | `dateinfer.ruleproc.Sequence.find` | دالة |
| `داتينفير_روليبروك_تسلسل_طابق` | `dateinfer.ruleproc.Sequence.match` | دالة |
| `داتينفير_روليبروك_تسلسل_هل_صحيح` | `dateinfer.ruleproc.Sequence.is_true` | دالة |
| `داتينفير_روليبروك_دوبليكات` | `dateinfer.ruleproc.Duplicate` | دالة |
| `داتينفير_روليبروك_دوبليكات_هل_صحيح` | `dateinfer.ruleproc.Duplicate.is_true` | دالة |
| `داتينفير_روليبروك_سواب` | `dateinfer.ruleproc.Swap` | دالة |
| `داتينفير_روليبروك_سواب_اكت` | `dateinfer.ruleproc.Swap.act` | دالة |
| `داتينفير_روليبروك_سواب_تسلسل` | `dateinfer.ruleproc.SwapSequence` | دالة |
| `داتينفير_روليبروك_سواب_تسلسل_اكت` | `dateinfer.ruleproc.SwapSequence.act` | دالة |
| `داتينفير_روليبروك_سواب_دوبليكات_وهير_تسلسل_نوت` | `dateinfer.ruleproc.SwapDuplicateWhereSequenceNot` | دالة |
| `داتينفير_روليبروك_سواب_دوبليكات_وهير_تسلسل_نوت_اكت` | `dateinfer.ruleproc.SwapDuplicateWhereSequenceNot.act` | دالة |
| `داتينفير_روليبروك_شرط_كلاوس` | `dateinfer.ruleproc.ConditionClause` | دالة |
| `داتينفير_روليبروك_شرط_كلاوس_هل_صحيح` | `dateinfer.ruleproc.ConditionClause.is_true` | دالة |
| `داتينفير_روليبروك_كيب_وريجينال` | `dateinfer.ruleproc.KeepOriginal` | دالة |
| `داتينفير_روليبروك_يحتوي` | `dateinfer.ruleproc.Contains` | دالة |
| `داتينفير_روليبروك_يحتوي_هل_صحيح` | `dateinfer.ruleproc.Contains.is_true` | دالة |
| `داتينفير_روليبروك_يف` | `dateinfer.ruleproc.If` | دالة |
| `داتينفير_روليبروك_يف_يكسيكوت` | `dateinfer.ruleproc.If.execute` | دالة |
