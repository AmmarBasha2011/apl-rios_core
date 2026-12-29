Last updated: 2026-12-07

# مكتبة rios_core للغة APL

مكتبة rios للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rios`.

## التثبيت

```
عمار مكتبة تحميل rios_core
```

أو من داخل مشروعك:

```apl
استورد rios
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rios`، فلازم تكون متسطبة:

```
pip install rios.core
```

## الكلمات اللي بتضيفها

**199 عنصراً عربياً** (الدوال: 195، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريوس_كور_اوتبوت_اسيسمينت_اسيسمينت` | `rios.core.output.assessment.Assessment` | دالة |
| `ريوس_كور_اوتبوت_اسيسمينت_قيمة` | `rios.core.output.assessment.Value` | دالة |
| `ريوس_كور_اوتبوت_اسيسمينت_قيمة_كوليكتيون` | `rios.core.output.assessment.ValueCollection` | دالة |
| `ريوس_كور_اوتبوت_اسيسمينت_قيمة_كوليكتيون_مابينج` | `rios.core.output.assessment.ValueCollectionMapping` | دالة |
| `ريوس_كور_اوتبوت_جلب_اسيسمينت_جسون` | `rios.core.output.get_assessment_json` | دالة |
| `ريوس_كور_اوتبوت_جلب_اسيسمينت_يامل` | `rios.core.output.get_assessment_yaml` | دالة |
| `ريوس_كور_اوتبوت_جلب_فورم_جسون` | `rios.core.output.get_form_json` | دالة |
| `ريوس_كور_اوتبوت_جلب_فورم_يامل` | `rios.core.output.get_form_yaml` | دالة |
| `ريوس_كور_اوتبوت_جلب_كالكولاتيونسيت_جسون` | `rios.core.output.get_calculationset_json` | دالة |
| `ريوس_كور_اوتبوت_جلب_كالكولاتيونسيت_يامل` | `rios.core.output.get_calculationset_yaml` | دالة |
| `ريوس_كور_اوتبوت_جلب_ينتيراكتيون_جسون` | `rios.core.output.get_interaction_json` | دالة |
| `ريوس_كور_اوتبوت_جلب_ينتيراكتيون_يامل` | `rios.core.output.get_interaction_yaml` | دالة |
| `ريوس_كور_اوتبوت_جلب_ينسترومينت_جسون` | `rios.core.output.get_instrument_json` | دالة |
| `ريوس_كور_اوتبوت_جلب_ينسترومينت_يامل` | `rios.core.output.get_instrument_yaml` | دالة |
| `ريوس_كور_اوتبوت_فورم_باج` | `rios.core.output.form.Page` | دالة |
| `ريوس_كور_اوتبوت_فورم_باراميتير` | `rios.core.output.form.Parameter` | دالة |
| `ريوس_كور_اوتبوت_فورم_باراميتير_كوليكتيون` | `rios.core.output.form.ParameterCollection` | دالة |
| `ريوس_كور_اوتبوت_فورم_فورم` | `rios.core.output.form.Form` | دالة |
| `ريوس_كور_اوتبوت_فورم_ويدجيت` | `rios.core.output.form.Widget` | دالة |
| `ريوس_كور_اوتبوت_فورم_يفينت` | `rios.core.output.form.Event` | دالة |
| `ريوس_كور_اوتبوت_فورم_يليمينت` | `rios.core.output.form.Element` | دالة |
| `ريوس_كور_اوتبوت_فورم_يليمينت_خيارات` | `rios.core.output.form.ElementOptions` | دالة |
| `ريوس_كور_اوتبوت_كالكولاتيونسيت_كالكولاتيون` | `rios.core.output.calculationset.Calculation` | دالة |
| `ريوس_كور_اوتبوت_كالكولاتيونسيت_كالكولاتيون_ضبط` | `rios.core.output.calculationset.CalculationSet` | دالة |
| `ريوس_كور_اوتبوت_كومون_تيبيد_ديفينيد_وردير_قاموس` | `rios.core.output.common.TypedDefinedOrderDict` | دالة |
| `ريوس_كور_اوتبوت_كومون_تيبيد_مرتب_قاموس` | `rios.core.output.common.TypedSortedDict` | دالة |
| `ريوس_كور_اوتبوت_كومون_جلب_جسون` | `rios.core.output.common.get_json` | دالة |
| `ريوس_كور_اوتبوت_كومون_جلب_يامل` | `rios.core.output.common.get_yaml` | دالة |
| `ريوس_كور_اوتبوت_كومون_ديسكريبتور` | `rios.core.output.common.Descriptor` | دالة |
| `ريوس_كور_اوتبوت_كومون_ديفينيد_وردير_قاموس` | `rios.core.output.common.DefinedOrderDict` | دالة |
| `ريوس_كور_اوتبوت_كومون_ديفينيد_وردير_قاموس_جلب_مفاتيح` | `rios.core.output.common.DefinedOrderDict.get_keys` | دالة |
| `ريوس_كور_اوتبوت_كومون_قاموس_ريبريسينتير` | `rios.core.output.common.dict_representer` | دالة |
| `ريوس_كور_اوتبوت_كومون_قاموس_مرتب` | `rios.core.output.common.SortedDict` | دالة |
| `ريوس_كور_اوتبوت_كومون_قاموس_مرتب_جلب_مفاتيح` | `rios.core.output.common.SortedDict.get_keys` | دالة |
| `ريوس_كور_اوتبوت_كومون_قاموس_مرتب_عناصر` | `rios.core.output.common.SortedDict.items` | دالة |
| `ريوس_كور_اوتبوت_كومون_قاموس_مرتب_مفاتيح` | `rios.core.output.common.SortedDict.keys` | دالة |
| `ريوس_كور_اوتبوت_كومون_قاموس_مرتب_يتيريتيمس` | `rios.core.output.common.SortedDict.iteritems` | دالة |
| `ريوس_كور_اوتبوت_كومون_ورديريد_دومبير` | `rios.core.output.common.OrderedDumper` | دالة |
| `ريوس_كور_اوتبوت_كومون_ورديريد_دومبير_ميتاكلاس` | `rios.core.output.common.OrderedDumperMetaclass` | دالة |
| `ريوس_كور_اوتبوت_كومون_ورديريد_قاموس` | `rios.core.output.common.OrderedDict` | دالة |
| `ريوس_كور_اوتبوت_كومون_ونيكود_ريبريسينتير` | `rios.core.output.common.unicode_representer` | دالة |
| `ريوس_كور_اوتبوت_كومون_ينسترومينت_ريفيرينك` | `rios.core.output.common.InstrumentReference` | دالة |
| `ريوس_كور_اوتبوت_ينتيراكتيون_ستيب` | `rios.core.output.interaction.Step` | دالة |
| `ريوس_كور_اوتبوت_ينتيراكتيون_ستيب_خيارات` | `rios.core.output.interaction.StepOptions` | دالة |
| `ريوس_كور_اوتبوت_ينتيراكتيون_مهلة` | `rios.core.output.interaction.Timeout` | دالة |
| `ريوس_كور_اوتبوت_ينتيراكتيون_مهلة_ديتيلس` | `rios.core.output.interaction.TimeoutDetails` | دالة |
| `ريوس_كور_اوتبوت_ينتيراكتيون_ينتيراكتيون` | `rios.core.output.interaction.Interaction` | دالة |
| `ريوس_كور_اوتبوت_ينسترومينت_باوند_كونسترينت` | `rios.core.output.instrument.BoundConstraint` | دالة |
| `ريوس_كور_اوتبوت_ينسترومينت_ماتريكس_رو` | `rios.core.output.instrument.MatrixRow` | دالة |
| `ريوس_كور_اوتبوت_ينسترومينت_ينسترومينت` | `rios.core.output.instrument.Instrument` | دالة |
| `ريوس_كور_اوتبوت_ينسترومينت_ينسترومينت_فيلد` | `rios.core.output.instrument.InstrumentField` | دالة |
| `ريوس_كور_اوتبوت_ينسترومينت_ينسترومينت_نوع` | `rios.core.output.instrument.InstrumentType` | دالة |
| `ريوس_كور_اوتبوت_ينسترومينت_ينسترومينت_نوع_كوليكتيون` | `rios.core.output.instrument.InstrumentTypeCollection` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_اسيسمينت` | `rios.core.validation.assessment.Assessment` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_اسيسمينت_تشيك_يملك_كل_فيلدس` | `rios.core.validation.assessment.Assessment.check_has_all_fields` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_اسيسمينت_فاليداتور` | `rios.core.validation.assessment.Assessment.validator` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_قيمة` | `rios.core.validation.assessment.Value` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_قيمة_فاليداتور` | `rios.core.validation.assessment.Value.validator` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_قيمة_كوليكتيون` | `rios.core.validation.assessment.ValueCollection` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_قيمة_كوليكتيون_فاليداتور` | `rios.core.validation.assessment.ValueCollection.validator` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_قيمة_كوليكتيون_مابينج` | `rios.core.validation.assessment.ValueCollectionMapping` | دالة |
| `ريوس_كور_فاليداتيون_اسيسمينت_قيمة_كوليكتيون_مابينج_فاليداتور` | `rios.core.validation.assessment.ValueCollectionMapping.validator` | دالة |
| `ريوس_كور_فاليداتيون_فاليدات_اسيسمينت` | `rios.core.validation.validate_assessment` | دالة |
| `ريوس_كور_فاليداتيون_فاليدات_فورم` | `rios.core.validation.validate_form` | دالة |
| `ريوس_كور_فاليداتيون_فاليدات_كالكولاتيونسيت` | `rios.core.validation.validate_calculationset` | دالة |
| `ريوس_كور_فاليداتيون_فاليدات_ينتيراكتيون` | `rios.core.validation.validate_interaction` | دالة |
| `ريوس_كور_فاليداتيون_فاليدات_ينسترومينت` | `rios.core.validation.validate_instrument` | دالة |
| `ريوس_كور_فاليداتيون_فورم_اوديو_ساورك` | `rios.core.validation.form.AudioSource` | دالة |
| `ريوس_كور_فاليداتيون_فورم_اوديو_يليمينت_خيارات` | `rios.core.validation.form.AudioElementOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_باج` | `rios.core.validation.form.Page` | دالة |
| `ريوس_كور_فاليداتيون_فورم_باج_قائمة` | `rios.core.validation.form.PageList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_باج_قائمة_فاليداتور` | `rios.core.validation.form.PageList.validator` | دالة |
| `ريوس_كور_فاليداتيون_فورم_باراميتير_خيارات` | `rios.core.validation.form.ParameterOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_باراميتير_كوليكتيون` | `rios.core.validation.form.ParameterCollection` | دالة |
| `ريوس_كور_فاليداتيون_فورم_باراميتير_كوليكتيون_فاليداتور` | `rios.core.validation.form.ParameterCollection.validator` | دالة |
| `ريوس_كور_فاليداتيون_فورم_باراميتير_نوع` | `rios.core.validation.form.ParameterType` | دالة |
| `ريوس_كور_فاليداتيون_فورم_تاج_قائمة` | `rios.core.validation.form.TagList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ديسكريبتور` | `rios.core.validation.form.Descriptor` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ديسكريبتور_قائمة` | `rios.core.validation.form.DescriptorList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ريكورد_قائمة_ويدجيت_خيارات` | `rios.core.validation.form.RecordListWidgetOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_فورم` | `rios.core.validation.form.Form` | دالة |
| `ريوس_كور_فاليداتيون_فورم_فورم_فاليداتور` | `rios.core.validation.form.Form.validator` | دالة |
| `ريوس_كور_فاليداتيون_فورم_فيل_يفينت_خيارات` | `rios.core.validation.form.FailEventOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_كويستيون_قائمة` | `rios.core.validation.form.QuestionList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_كويستيون_يليمينت_خيارات` | `rios.core.validation.form.QuestionElementOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_نص_اري_ويدجيت_خيارات` | `rios.core.validation.form.TextAreaWidgetOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_نص_ويدجيت_خيارات` | `rios.core.validation.form.TextWidgetOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_نص_يليمينت_خيارات` | `rios.core.validation.form.TextElementOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_هوتكي` | `rios.core.validation.form.Hotkey` | دالة |
| `ريوس_كور_فاليداتيون_فورم_هوتكي_كوليكتيون` | `rios.core.validation.form.HotkeyCollection` | دالة |
| `ريوس_كور_فاليداتيون_فورم_هوتكي_كوليكتيون_فاليداتور` | `rios.core.validation.form.HotkeyCollection.validator` | دالة |
| `ريوس_كور_فاليداتيون_فورم_هيد_ينوميراتيون_يفينت_خيارات` | `rios.core.validation.form.HideEnumerationEventOptions` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ورل_قائمة` | `rios.core.validation.form.UrlList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ويدجيت` | `rios.core.validation.form.Widget` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ويدجيت_حجم` | `rios.core.validation.form.WidgetSize` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ويدجيت_فاليداتور` | `rios.core.validation.form.Widget.validator` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ويدجيت_ورينتاتيون` | `rios.core.validation.form.WidgetOrientation` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يفينت` | `rios.core.validation.form.Event` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يفينت_اكتيون` | `rios.core.validation.form.EventAction` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يفينت_تارجيت_قائمة` | `rios.core.validation.form.EventTargetList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يفينت_فاليداتور` | `rios.core.validation.form.Event.validator` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يفينت_قائمة` | `rios.core.validation.form.EventList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يكسبريسيون` | `rios.core.validation.form.Expression` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يليمينت` | `rios.core.validation.form.Element` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يليمينت_فاليداتور` | `rios.core.validation.form.Element.validator` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يليمينت_قائمة` | `rios.core.validation.form.ElementList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_يليمينت_نوع` | `rios.core.validation.form.ElementType` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ينوميراتيون_قائمة` | `rios.core.validation.form.EnumerationList` | دالة |
| `ريوس_كور_فاليداتيون_فورم_ينوميراتيون_ويدجيت_خيارات` | `rios.core.validation.form.EnumerationWidgetOptions` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_بيثون_خيارات` | `rios.core.validation.calculationset.PythonOptions` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_بيثون_خيارات_فاليداتور` | `rios.core.validation.calculationset.PythonOptions.validator` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_جلب_هتسقل` | `rios.core.validation.calculationset.get_htsql` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون` | `rios.core.validation.calculationset.Calculation` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_ضبط` | `rios.core.validation.calculationset.CalculationSet` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_ضبط_فاليداتور` | `rios.core.validation.calculationset.CalculationSet.validator` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_فاليداتور` | `rios.core.validation.calculationset.Calculation.validator` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_قائمة` | `rios.core.validation.calculationset.CalculationList` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_قائمة_فاليداتور` | `rios.core.validation.calculationset.CalculationList.validator` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_ميثود` | `rios.core.validation.calculationset.CalculationMethod` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_نتيجة_نوع` | `rios.core.validation.calculationset.CalculationResultType` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_هتسقل_خيارات` | `rios.core.validation.calculationset.HtsqlOptions` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_هتسقل_خيارات_فاليداتور` | `rios.core.validation.calculationset.HtsqlOptions.validator` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_يكسبريسيون` | `rios.core.validation.calculationset.Expression` | دالة |
| `ريوس_كور_فاليداتيون_كومون_أي_نوع` | `rios.core.validation.common.AnyType` | دالة |
| `ريوس_كور_فاليداتيون_كومون_أي_نوع_ديسيرياليز` | `rios.core.validation.common.AnyType.deserialize` | دالة |
| `ريوس_كور_فاليداتيون_كومون_جوارد` | `rios.core.validation.common.guard` | دالة |
| `ريوس_كور_فاليداتيون_كومون_جوارد_تسلسل` | `rios.core.validation.common.guard_sequence` | دالة |
| `ريوس_كور_فاليداتيون_كومون_خيارات` | `rios.core.validation.common.Options` | دالة |
| `ريوس_كور_فاليداتيون_كومون_خيارات_فاليداتور` | `rios.core.validation.common.Options.validator` | دالة |
| `ريوس_كور_فاليداتيون_كومون_ديسكريبتور` | `rios.core.validation.common.Descriptor` | دالة |
| `ريوس_كور_فاليداتيون_كومون_ديسكريبتور_قائمة` | `rios.core.validation.common.DescriptorList` | دالة |
| `ريوس_كور_فاليداتيون_كومون_سوب_ستشيما` | `rios.core.validation.common.sub_schema` | دالة |
| `ريوس_كور_فاليداتيون_كومون_صارم_بولين_نوع` | `rios.core.validation.common.StrictBooleanType` | دالة |
| `ريوس_كور_فاليداتيون_كومون_صارم_بولين_نوع_ديسيرياليز` | `rios.core.validation.common.StrictBooleanType.deserialize` | دالة |
| `ريوس_كور_فاليداتيون_كومون_فاليدات_ينسترومينت_فيرسيون` | `rios.core.validation.common.validate_instrument_version` | دالة |
| `ريوس_كور_فاليداتيون_كومون_كومباوند_يدينتيفير_نص` | `rios.core.validation.common.CompoundIdentifierString` | دالة |
| `ريوس_كور_فاليداتيون_كومون_لانجواج_تاج` | `rios.core.validation.common.LanguageTag` | دالة |
| `ريوس_كور_فاليداتيون_كومون_لوكاليزاتيون_تشيكير` | `rios.core.validation.common.LocalizationChecker` | دالة |
| `ريوس_كور_فاليداتيون_كومون_لوكاليزاتيون_تشيكير_ينسور` | `rios.core.validation.common.LocalizationChecker.ensure` | دالة |
| `ريوس_كور_فاليداتيون_كومون_لوكاليزاتيون_تشيكير_ينسور_ديسكريبتور` | `rios.core.validation.common.LocalizationChecker.ensure_descriptor` | دالة |
| `ريوس_كور_فاليداتيون_كومون_لوكاليزيد_مابينج` | `rios.core.validation.common.LocalizedMapping` | دالة |
| `ريوس_كور_فاليداتيون_كومون_لوكاليزيد_مابينج_فاليداتور` | `rios.core.validation.common.LocalizedMapping.validator` | دالة |
| `ريوس_كور_فاليداتيون_كومون_لوكاليزيد_نص` | `rios.core.validation.common.LocalizedString` | دالة |
| `ريوس_كور_فاليداتيون_كومون_ميتاداتا_كوليكتيون` | `rios.core.validation.common.MetadataCollection` | دالة |
| `ريوس_كور_فاليداتيون_كومون_ميتاداتا_كوليكتيون_فاليداتور` | `rios.core.validation.common.MetadataCollection.validator` | دالة |
| `ريوس_كور_فاليداتيون_كومون_واحد_من_نوع` | `rios.core.validation.common.OneOfType` | دالة |
| `ريوس_كور_فاليداتيون_كومون_واحد_من_نوع_ديسيرياليز` | `rios.core.validation.common.OneOfType.deserialize` | دالة |
| `ريوس_كور_فاليداتيون_كومون_وبتيونال_نص_نوع` | `rios.core.validation.common.OptionalStringType` | دالة |
| `ريوس_كور_فاليداتيون_كومون_وبتيونال_نص_نوع_ديسيرياليز` | `rios.core.validation.common.OptionalStringType.deserialize` | دالة |
| `ريوس_كور_فاليداتيون_كومون_يدينتيفير_نص` | `rios.core.validation.common.IdentifierString` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_ثريشولد` | `rios.core.validation.interaction.Threshold` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_ستيب` | `rios.core.validation.interaction.Step` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_ستيب_فاليداتور` | `rios.core.validation.interaction.Step.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_ستيب_قائمة` | `rios.core.validation.interaction.StepList` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_ستيب_نوع` | `rios.core.validation.interaction.StepType` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_كويستيون_ستيب_خيارات` | `rios.core.validation.interaction.QuestionStepOptions` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_مهلة` | `rios.core.validation.interaction.Timeout` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_مهلة_ديتيلس` | `rios.core.validation.interaction.TimeoutDetails` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_مهلة_فاليداتور` | `rios.core.validation.interaction.Timeout.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_نص_ستيب_خيارات` | `rios.core.validation.interaction.TextStepOptions` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_ينتيراكتيون` | `rios.core.validation.interaction.Interaction` | دالة |
| `ريوس_كور_فاليداتيون_ينتيراكتيون_ينتيراكتيون_فاليداتور` | `rios.core.validation.interaction.Interaction.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_باوند_كونسترينت` | `rios.core.validation.instrument.BoundConstraint` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_باوند_كونسترينت_فاليداتور` | `rios.core.validation.instrument.BoundConstraint.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_جلب_فول_نوع_ديفينيتيون` | `rios.core.validation.instrument.get_full_type_definition` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ديسكريبتيون` | `rios.core.validation.instrument.Description` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_رو` | `rios.core.validation.instrument.Row` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_رو_كوليكتيون` | `rios.core.validation.instrument.RowCollection` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_رو_كوليكتيون_فاليداتور` | `rios.core.validation.instrument.RowCollection.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ريكورد` | `rios.core.validation.instrument.Record` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ريكورد_فاليداتور` | `rios.core.validation.instrument.Record.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ريكويريد_وبتيونال_فيلد` | `rios.core.validation.instrument.RequiredOptionalField` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_فيرسيون` | `rios.core.validation.instrument.Version` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_فيلد` | `rios.core.validation.instrument.Field` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_فيلد_فاليداتور` | `rios.core.validation.instrument.Field.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_فيلد_نوع` | `rios.core.validation.instrument.FieldType` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_فيلد_نوع_فاليداتور` | `rios.core.validation.instrument.FieldType.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_كولومن` | `rios.core.validation.instrument.Column` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_كولومن_كوليكتيون` | `rios.core.validation.instrument.ColumnCollection` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_كولومن_كوليكتيون_فاليداتور` | `rios.core.validation.instrument.ColumnCollection.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_مدى_كونسترينت` | `rios.core.validation.instrument.RangeConstraint` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_نوع_ديفينيتيون` | `rios.core.validation.instrument.TypeDefinition` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_وري` | `rios.core.validation.instrument.Uri` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينتيجير_باوند_كونسترينت` | `rios.core.validation.instrument.IntegerBoundConstraint` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت` | `rios.core.validation.instrument.Instrument` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_أنواع` | `rios.core.validation.instrument.InstrumentTypes` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_أنواع_فاليداتور` | `rios.core.validation.instrument.InstrumentTypes.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_تشيك_نوع` | `rios.core.validation.instrument.Instrument.check_type` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_ريفيرينك` | `rios.core.validation.instrument.InstrumentReference` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_فاليداتور` | `rios.core.validation.instrument.Instrument.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_يدينتيفير` | `rios.core.validation.instrument.InstrumentIdentifier` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينوميراتيون` | `rios.core.validation.instrument.Enumeration` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينوميراتيون_كوليكتيون` | `rios.core.validation.instrument.EnumerationCollection` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينوميراتيون_كوليكتيون_فاليداتور` | `rios.core.validation.instrument.EnumerationCollection.validator` | دالة |
| `ريوس_كور_فاليداتيون_ينسترومينت_ينوميراتيون_يدينتيفير` | `rios.core.validation.instrument.EnumerationIdentifier` | دالة |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_CAN_CHECK_HTSQL` | `rios.core.validation.calculationset.CAN_CHECK_HTSQL` | ثابت |
| `ريوس_كور_فاليداتيون_كالكولاتيونسيت_PY3` | `rios.core.validation.calculationset.PY3` | ثابت |
| `ريوس_كور_فاليداتيون_كومون_BASE_ضرب_RESTR` | `rios.core.validation.common.BASE_PRODUCT_RESTR` | ثابت |
| `ريوس_كور_فاليداتيون_كومون_BASE_يدينتيفير_RESTR` | `rios.core.validation.common.BASE_IDENTIFIER_RESTR` | ثابت |
