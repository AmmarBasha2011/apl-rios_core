"""مولّد تلقائياً — مكتبة rios_core لـ APL.

مكتبة rios للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rios، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RIOS_CORE_FUNCS = {
    "ريوس_كور_اوتبوت_اسيسمينت_اسيسمينت": "rios.core.output.assessment.Assessment",
    "ريوس_كور_اوتبوت_اسيسمينت_قيمة": "rios.core.output.assessment.Value",
    "ريوس_كور_اوتبوت_اسيسمينت_قيمة_كوليكتيون": "rios.core.output.assessment.ValueCollection",
    "ريوس_كور_اوتبوت_اسيسمينت_قيمة_كوليكتيون_مابينج": "rios.core.output.assessment.ValueCollectionMapping",
    "ريوس_كور_اوتبوت_جلب_اسيسمينت_جسون": "rios.core.output.get_assessment_json",
    "ريوس_كور_اوتبوت_جلب_اسيسمينت_يامل": "rios.core.output.get_assessment_yaml",
    "ريوس_كور_اوتبوت_جلب_فورم_جسون": "rios.core.output.get_form_json",
    "ريوس_كور_اوتبوت_جلب_فورم_يامل": "rios.core.output.get_form_yaml",
    "ريوس_كور_اوتبوت_جلب_كالكولاتيونسيت_جسون": "rios.core.output.get_calculationset_json",
    "ريوس_كور_اوتبوت_جلب_كالكولاتيونسيت_يامل": "rios.core.output.get_calculationset_yaml",
    "ريوس_كور_اوتبوت_جلب_ينتيراكتيون_جسون": "rios.core.output.get_interaction_json",
    "ريوس_كور_اوتبوت_جلب_ينتيراكتيون_يامل": "rios.core.output.get_interaction_yaml",
    "ريوس_كور_اوتبوت_جلب_ينسترومينت_جسون": "rios.core.output.get_instrument_json",
    "ريوس_كور_اوتبوت_جلب_ينسترومينت_يامل": "rios.core.output.get_instrument_yaml",
    "ريوس_كور_اوتبوت_فورم_باج": "rios.core.output.form.Page",
    "ريوس_كور_اوتبوت_فورم_باراميتير": "rios.core.output.form.Parameter",
    "ريوس_كور_اوتبوت_فورم_باراميتير_كوليكتيون": "rios.core.output.form.ParameterCollection",
    "ريوس_كور_اوتبوت_فورم_فورم": "rios.core.output.form.Form",
    "ريوس_كور_اوتبوت_فورم_ويدجيت": "rios.core.output.form.Widget",
    "ريوس_كور_اوتبوت_فورم_يفينت": "rios.core.output.form.Event",
    "ريوس_كور_اوتبوت_فورم_يليمينت": "rios.core.output.form.Element",
    "ريوس_كور_اوتبوت_فورم_يليمينت_خيارات": "rios.core.output.form.ElementOptions",
    "ريوس_كور_اوتبوت_كالكولاتيونسيت_كالكولاتيون": "rios.core.output.calculationset.Calculation",
    "ريوس_كور_اوتبوت_كالكولاتيونسيت_كالكولاتيون_ضبط": "rios.core.output.calculationset.CalculationSet",
    "ريوس_كور_اوتبوت_كومون_تيبيد_ديفينيد_وردير_قاموس": "rios.core.output.common.TypedDefinedOrderDict",
    "ريوس_كور_اوتبوت_كومون_تيبيد_مرتب_قاموس": "rios.core.output.common.TypedSortedDict",
    "ريوس_كور_اوتبوت_كومون_جلب_جسون": "rios.core.output.common.get_json",
    "ريوس_كور_اوتبوت_كومون_جلب_يامل": "rios.core.output.common.get_yaml",
    "ريوس_كور_اوتبوت_كومون_ديسكريبتور": "rios.core.output.common.Descriptor",
    "ريوس_كور_اوتبوت_كومون_ديفينيد_وردير_قاموس": "rios.core.output.common.DefinedOrderDict",
    "ريوس_كور_اوتبوت_كومون_ديفينيد_وردير_قاموس_جلب_مفاتيح": "rios.core.output.common.DefinedOrderDict.get_keys",
    "ريوس_كور_اوتبوت_كومون_قاموس_ريبريسينتير": "rios.core.output.common.dict_representer",
    "ريوس_كور_اوتبوت_كومون_قاموس_مرتب": "rios.core.output.common.SortedDict",
    "ريوس_كور_اوتبوت_كومون_قاموس_مرتب_جلب_مفاتيح": "rios.core.output.common.SortedDict.get_keys",
    "ريوس_كور_اوتبوت_كومون_قاموس_مرتب_عناصر": "rios.core.output.common.SortedDict.items",
    "ريوس_كور_اوتبوت_كومون_قاموس_مرتب_مفاتيح": "rios.core.output.common.SortedDict.keys",
    "ريوس_كور_اوتبوت_كومون_قاموس_مرتب_يتيريتيمس": "rios.core.output.common.SortedDict.iteritems",
    "ريوس_كور_اوتبوت_كومون_ورديريد_دومبير": "rios.core.output.common.OrderedDumper",
    "ريوس_كور_اوتبوت_كومون_ورديريد_دومبير_ميتاكلاس": "rios.core.output.common.OrderedDumperMetaclass",
    "ريوس_كور_اوتبوت_كومون_ورديريد_قاموس": "rios.core.output.common.OrderedDict",
    "ريوس_كور_اوتبوت_كومون_ونيكود_ريبريسينتير": "rios.core.output.common.unicode_representer",
    "ريوس_كور_اوتبوت_كومون_ينسترومينت_ريفيرينك": "rios.core.output.common.InstrumentReference",
    "ريوس_كور_اوتبوت_ينتيراكتيون_ستيب": "rios.core.output.interaction.Step",
    "ريوس_كور_اوتبوت_ينتيراكتيون_ستيب_خيارات": "rios.core.output.interaction.StepOptions",
    "ريوس_كور_اوتبوت_ينتيراكتيون_مهلة": "rios.core.output.interaction.Timeout",
    "ريوس_كور_اوتبوت_ينتيراكتيون_مهلة_ديتيلس": "rios.core.output.interaction.TimeoutDetails",
    "ريوس_كور_اوتبوت_ينتيراكتيون_ينتيراكتيون": "rios.core.output.interaction.Interaction",
    "ريوس_كور_اوتبوت_ينسترومينت_باوند_كونسترينت": "rios.core.output.instrument.BoundConstraint",
    "ريوس_كور_اوتبوت_ينسترومينت_ماتريكس_رو": "rios.core.output.instrument.MatrixRow",
    "ريوس_كور_اوتبوت_ينسترومينت_ينسترومينت": "rios.core.output.instrument.Instrument",
    "ريوس_كور_اوتبوت_ينسترومينت_ينسترومينت_فيلد": "rios.core.output.instrument.InstrumentField",
    "ريوس_كور_اوتبوت_ينسترومينت_ينسترومينت_نوع": "rios.core.output.instrument.InstrumentType",
    "ريوس_كور_اوتبوت_ينسترومينت_ينسترومينت_نوع_كوليكتيون": "rios.core.output.instrument.InstrumentTypeCollection",
    "ريوس_كور_فاليداتيون_اسيسمينت_اسيسمينت": "rios.core.validation.assessment.Assessment",
    "ريوس_كور_فاليداتيون_اسيسمينت_اسيسمينت_تشيك_يملك_كل_فيلدس": "rios.core.validation.assessment.Assessment.check_has_all_fields",
    "ريوس_كور_فاليداتيون_اسيسمينت_اسيسمينت_فاليداتور": "rios.core.validation.assessment.Assessment.validator",
    "ريوس_كور_فاليداتيون_اسيسمينت_قيمة": "rios.core.validation.assessment.Value",
    "ريوس_كور_فاليداتيون_اسيسمينت_قيمة_فاليداتور": "rios.core.validation.assessment.Value.validator",
    "ريوس_كور_فاليداتيون_اسيسمينت_قيمة_كوليكتيون": "rios.core.validation.assessment.ValueCollection",
    "ريوس_كور_فاليداتيون_اسيسمينت_قيمة_كوليكتيون_فاليداتور": "rios.core.validation.assessment.ValueCollection.validator",
    "ريوس_كور_فاليداتيون_اسيسمينت_قيمة_كوليكتيون_مابينج": "rios.core.validation.assessment.ValueCollectionMapping",
    "ريوس_كور_فاليداتيون_اسيسمينت_قيمة_كوليكتيون_مابينج_فاليداتور": "rios.core.validation.assessment.ValueCollectionMapping.validator",
    "ريوس_كور_فاليداتيون_فاليدات_اسيسمينت": "rios.core.validation.validate_assessment",
    "ريوس_كور_فاليداتيون_فاليدات_فورم": "rios.core.validation.validate_form",
    "ريوس_كور_فاليداتيون_فاليدات_كالكولاتيونسيت": "rios.core.validation.validate_calculationset",
    "ريوس_كور_فاليداتيون_فاليدات_ينتيراكتيون": "rios.core.validation.validate_interaction",
    "ريوس_كور_فاليداتيون_فاليدات_ينسترومينت": "rios.core.validation.validate_instrument",
    "ريوس_كور_فاليداتيون_فورم_اوديو_ساورك": "rios.core.validation.form.AudioSource",
    "ريوس_كور_فاليداتيون_فورم_اوديو_يليمينت_خيارات": "rios.core.validation.form.AudioElementOptions",
    "ريوس_كور_فاليداتيون_فورم_باج": "rios.core.validation.form.Page",
    "ريوس_كور_فاليداتيون_فورم_باج_قائمة": "rios.core.validation.form.PageList",
    "ريوس_كور_فاليداتيون_فورم_باج_قائمة_فاليداتور": "rios.core.validation.form.PageList.validator",
    "ريوس_كور_فاليداتيون_فورم_باراميتير_خيارات": "rios.core.validation.form.ParameterOptions",
    "ريوس_كور_فاليداتيون_فورم_باراميتير_كوليكتيون": "rios.core.validation.form.ParameterCollection",
    "ريوس_كور_فاليداتيون_فورم_باراميتير_كوليكتيون_فاليداتور": "rios.core.validation.form.ParameterCollection.validator",
    "ريوس_كور_فاليداتيون_فورم_باراميتير_نوع": "rios.core.validation.form.ParameterType",
    "ريوس_كور_فاليداتيون_فورم_تاج_قائمة": "rios.core.validation.form.TagList",
    "ريوس_كور_فاليداتيون_فورم_ديسكريبتور": "rios.core.validation.form.Descriptor",
    "ريوس_كور_فاليداتيون_فورم_ديسكريبتور_قائمة": "rios.core.validation.form.DescriptorList",
    "ريوس_كور_فاليداتيون_فورم_ريكورد_قائمة_ويدجيت_خيارات": "rios.core.validation.form.RecordListWidgetOptions",
    "ريوس_كور_فاليداتيون_فورم_فورم": "rios.core.validation.form.Form",
    "ريوس_كور_فاليداتيون_فورم_فورم_فاليداتور": "rios.core.validation.form.Form.validator",
    "ريوس_كور_فاليداتيون_فورم_فيل_يفينت_خيارات": "rios.core.validation.form.FailEventOptions",
    "ريوس_كور_فاليداتيون_فورم_كويستيون_قائمة": "rios.core.validation.form.QuestionList",
    "ريوس_كور_فاليداتيون_فورم_كويستيون_يليمينت_خيارات": "rios.core.validation.form.QuestionElementOptions",
    "ريوس_كور_فاليداتيون_فورم_نص_اري_ويدجيت_خيارات": "rios.core.validation.form.TextAreaWidgetOptions",
    "ريوس_كور_فاليداتيون_فورم_نص_ويدجيت_خيارات": "rios.core.validation.form.TextWidgetOptions",
    "ريوس_كور_فاليداتيون_فورم_نص_يليمينت_خيارات": "rios.core.validation.form.TextElementOptions",
    "ريوس_كور_فاليداتيون_فورم_هوتكي": "rios.core.validation.form.Hotkey",
    "ريوس_كور_فاليداتيون_فورم_هوتكي_كوليكتيون": "rios.core.validation.form.HotkeyCollection",
    "ريوس_كور_فاليداتيون_فورم_هوتكي_كوليكتيون_فاليداتور": "rios.core.validation.form.HotkeyCollection.validator",
    "ريوس_كور_فاليداتيون_فورم_هيد_ينوميراتيون_يفينت_خيارات": "rios.core.validation.form.HideEnumerationEventOptions",
    "ريوس_كور_فاليداتيون_فورم_ورل_قائمة": "rios.core.validation.form.UrlList",
    "ريوس_كور_فاليداتيون_فورم_ويدجيت": "rios.core.validation.form.Widget",
    "ريوس_كور_فاليداتيون_فورم_ويدجيت_حجم": "rios.core.validation.form.WidgetSize",
    "ريوس_كور_فاليداتيون_فورم_ويدجيت_فاليداتور": "rios.core.validation.form.Widget.validator",
    "ريوس_كور_فاليداتيون_فورم_ويدجيت_ورينتاتيون": "rios.core.validation.form.WidgetOrientation",
    "ريوس_كور_فاليداتيون_فورم_يفينت": "rios.core.validation.form.Event",
    "ريوس_كور_فاليداتيون_فورم_يفينت_اكتيون": "rios.core.validation.form.EventAction",
    "ريوس_كور_فاليداتيون_فورم_يفينت_تارجيت_قائمة": "rios.core.validation.form.EventTargetList",
    "ريوس_كور_فاليداتيون_فورم_يفينت_فاليداتور": "rios.core.validation.form.Event.validator",
    "ريوس_كور_فاليداتيون_فورم_يفينت_قائمة": "rios.core.validation.form.EventList",
    "ريوس_كور_فاليداتيون_فورم_يكسبريسيون": "rios.core.validation.form.Expression",
    "ريوس_كور_فاليداتيون_فورم_يليمينت": "rios.core.validation.form.Element",
    "ريوس_كور_فاليداتيون_فورم_يليمينت_فاليداتور": "rios.core.validation.form.Element.validator",
    "ريوس_كور_فاليداتيون_فورم_يليمينت_قائمة": "rios.core.validation.form.ElementList",
    "ريوس_كور_فاليداتيون_فورم_يليمينت_نوع": "rios.core.validation.form.ElementType",
    "ريوس_كور_فاليداتيون_فورم_ينوميراتيون_قائمة": "rios.core.validation.form.EnumerationList",
    "ريوس_كور_فاليداتيون_فورم_ينوميراتيون_ويدجيت_خيارات": "rios.core.validation.form.EnumerationWidgetOptions",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_بيثون_خيارات": "rios.core.validation.calculationset.PythonOptions",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_بيثون_خيارات_فاليداتور": "rios.core.validation.calculationset.PythonOptions.validator",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_جلب_هتسقل": "rios.core.validation.calculationset.get_htsql",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون": "rios.core.validation.calculationset.Calculation",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_ضبط": "rios.core.validation.calculationset.CalculationSet",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_ضبط_فاليداتور": "rios.core.validation.calculationset.CalculationSet.validator",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_فاليداتور": "rios.core.validation.calculationset.Calculation.validator",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_قائمة": "rios.core.validation.calculationset.CalculationList",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_قائمة_فاليداتور": "rios.core.validation.calculationset.CalculationList.validator",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_ميثود": "rios.core.validation.calculationset.CalculationMethod",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_كالكولاتيون_نتيجة_نوع": "rios.core.validation.calculationset.CalculationResultType",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_هتسقل_خيارات": "rios.core.validation.calculationset.HtsqlOptions",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_هتسقل_خيارات_فاليداتور": "rios.core.validation.calculationset.HtsqlOptions.validator",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_يكسبريسيون": "rios.core.validation.calculationset.Expression",
    "ريوس_كور_فاليداتيون_كومون_أي_نوع": "rios.core.validation.common.AnyType",
    "ريوس_كور_فاليداتيون_كومون_أي_نوع_ديسيرياليز": "rios.core.validation.common.AnyType.deserialize",
    "ريوس_كور_فاليداتيون_كومون_جوارد": "rios.core.validation.common.guard",
    "ريوس_كور_فاليداتيون_كومون_جوارد_تسلسل": "rios.core.validation.common.guard_sequence",
    "ريوس_كور_فاليداتيون_كومون_خيارات": "rios.core.validation.common.Options",
    "ريوس_كور_فاليداتيون_كومون_خيارات_فاليداتور": "rios.core.validation.common.Options.validator",
    "ريوس_كور_فاليداتيون_كومون_ديسكريبتور": "rios.core.validation.common.Descriptor",
    "ريوس_كور_فاليداتيون_كومون_ديسكريبتور_قائمة": "rios.core.validation.common.DescriptorList",
    "ريوس_كور_فاليداتيون_كومون_سوب_ستشيما": "rios.core.validation.common.sub_schema",
    "ريوس_كور_فاليداتيون_كومون_صارم_بولين_نوع": "rios.core.validation.common.StrictBooleanType",
    "ريوس_كور_فاليداتيون_كومون_صارم_بولين_نوع_ديسيرياليز": "rios.core.validation.common.StrictBooleanType.deserialize",
    "ريوس_كور_فاليداتيون_كومون_فاليدات_ينسترومينت_فيرسيون": "rios.core.validation.common.validate_instrument_version",
    "ريوس_كور_فاليداتيون_كومون_كومباوند_يدينتيفير_نص": "rios.core.validation.common.CompoundIdentifierString",
    "ريوس_كور_فاليداتيون_كومون_لانجواج_تاج": "rios.core.validation.common.LanguageTag",
    "ريوس_كور_فاليداتيون_كومون_لوكاليزاتيون_تشيكير": "rios.core.validation.common.LocalizationChecker",
    "ريوس_كور_فاليداتيون_كومون_لوكاليزاتيون_تشيكير_ينسور": "rios.core.validation.common.LocalizationChecker.ensure",
    "ريوس_كور_فاليداتيون_كومون_لوكاليزاتيون_تشيكير_ينسور_ديسكريبتور": "rios.core.validation.common.LocalizationChecker.ensure_descriptor",
    "ريوس_كور_فاليداتيون_كومون_لوكاليزيد_مابينج": "rios.core.validation.common.LocalizedMapping",
    "ريوس_كور_فاليداتيون_كومون_لوكاليزيد_مابينج_فاليداتور": "rios.core.validation.common.LocalizedMapping.validator",
    "ريوس_كور_فاليداتيون_كومون_لوكاليزيد_نص": "rios.core.validation.common.LocalizedString",
    "ريوس_كور_فاليداتيون_كومون_ميتاداتا_كوليكتيون": "rios.core.validation.common.MetadataCollection",
    "ريوس_كور_فاليداتيون_كومون_ميتاداتا_كوليكتيون_فاليداتور": "rios.core.validation.common.MetadataCollection.validator",
    "ريوس_كور_فاليداتيون_كومون_واحد_من_نوع": "rios.core.validation.common.OneOfType",
    "ريوس_كور_فاليداتيون_كومون_واحد_من_نوع_ديسيرياليز": "rios.core.validation.common.OneOfType.deserialize",
    "ريوس_كور_فاليداتيون_كومون_وبتيونال_نص_نوع": "rios.core.validation.common.OptionalStringType",
    "ريوس_كور_فاليداتيون_كومون_وبتيونال_نص_نوع_ديسيرياليز": "rios.core.validation.common.OptionalStringType.deserialize",
    "ريوس_كور_فاليداتيون_كومون_يدينتيفير_نص": "rios.core.validation.common.IdentifierString",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_ثريشولد": "rios.core.validation.interaction.Threshold",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_ستيب": "rios.core.validation.interaction.Step",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_ستيب_فاليداتور": "rios.core.validation.interaction.Step.validator",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_ستيب_قائمة": "rios.core.validation.interaction.StepList",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_ستيب_نوع": "rios.core.validation.interaction.StepType",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_كويستيون_ستيب_خيارات": "rios.core.validation.interaction.QuestionStepOptions",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_مهلة": "rios.core.validation.interaction.Timeout",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_مهلة_ديتيلس": "rios.core.validation.interaction.TimeoutDetails",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_مهلة_فاليداتور": "rios.core.validation.interaction.Timeout.validator",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_نص_ستيب_خيارات": "rios.core.validation.interaction.TextStepOptions",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_ينتيراكتيون": "rios.core.validation.interaction.Interaction",
    "ريوس_كور_فاليداتيون_ينتيراكتيون_ينتيراكتيون_فاليداتور": "rios.core.validation.interaction.Interaction.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_باوند_كونسترينت": "rios.core.validation.instrument.BoundConstraint",
    "ريوس_كور_فاليداتيون_ينسترومينت_باوند_كونسترينت_فاليداتور": "rios.core.validation.instrument.BoundConstraint.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_جلب_فول_نوع_ديفينيتيون": "rios.core.validation.instrument.get_full_type_definition",
    "ريوس_كور_فاليداتيون_ينسترومينت_ديسكريبتيون": "rios.core.validation.instrument.Description",
    "ريوس_كور_فاليداتيون_ينسترومينت_رو": "rios.core.validation.instrument.Row",
    "ريوس_كور_فاليداتيون_ينسترومينت_رو_كوليكتيون": "rios.core.validation.instrument.RowCollection",
    "ريوس_كور_فاليداتيون_ينسترومينت_رو_كوليكتيون_فاليداتور": "rios.core.validation.instrument.RowCollection.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_ريكورد": "rios.core.validation.instrument.Record",
    "ريوس_كور_فاليداتيون_ينسترومينت_ريكورد_فاليداتور": "rios.core.validation.instrument.Record.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_ريكويريد_وبتيونال_فيلد": "rios.core.validation.instrument.RequiredOptionalField",
    "ريوس_كور_فاليداتيون_ينسترومينت_فيرسيون": "rios.core.validation.instrument.Version",
    "ريوس_كور_فاليداتيون_ينسترومينت_فيلد": "rios.core.validation.instrument.Field",
    "ريوس_كور_فاليداتيون_ينسترومينت_فيلد_فاليداتور": "rios.core.validation.instrument.Field.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_فيلد_نوع": "rios.core.validation.instrument.FieldType",
    "ريوس_كور_فاليداتيون_ينسترومينت_فيلد_نوع_فاليداتور": "rios.core.validation.instrument.FieldType.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_كولومن": "rios.core.validation.instrument.Column",
    "ريوس_كور_فاليداتيون_ينسترومينت_كولومن_كوليكتيون": "rios.core.validation.instrument.ColumnCollection",
    "ريوس_كور_فاليداتيون_ينسترومينت_كولومن_كوليكتيون_فاليداتور": "rios.core.validation.instrument.ColumnCollection.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_مدى_كونسترينت": "rios.core.validation.instrument.RangeConstraint",
    "ريوس_كور_فاليداتيون_ينسترومينت_نوع_ديفينيتيون": "rios.core.validation.instrument.TypeDefinition",
    "ريوس_كور_فاليداتيون_ينسترومينت_وري": "rios.core.validation.instrument.Uri",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينتيجير_باوند_كونسترينت": "rios.core.validation.instrument.IntegerBoundConstraint",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت": "rios.core.validation.instrument.Instrument",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_أنواع": "rios.core.validation.instrument.InstrumentTypes",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_أنواع_فاليداتور": "rios.core.validation.instrument.InstrumentTypes.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_تشيك_نوع": "rios.core.validation.instrument.Instrument.check_type",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_ريفيرينك": "rios.core.validation.instrument.InstrumentReference",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_فاليداتور": "rios.core.validation.instrument.Instrument.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينسترومينت_يدينتيفير": "rios.core.validation.instrument.InstrumentIdentifier",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينوميراتيون": "rios.core.validation.instrument.Enumeration",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينوميراتيون_كوليكتيون": "rios.core.validation.instrument.EnumerationCollection",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينوميراتيون_كوليكتيون_فاليداتور": "rios.core.validation.instrument.EnumerationCollection.validator",
    "ريوس_كور_فاليداتيون_ينسترومينت_ينوميراتيون_يدينتيفير": "rios.core.validation.instrument.EnumerationIdentifier",
}

RIOS_CORE_CONSTS = {
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_CAN_CHECK_HTSQL": "rios.core.validation.calculationset.CAN_CHECK_HTSQL",
    "ريوس_كور_فاليداتيون_كالكولاتيونسيت_PY3": "rios.core.validation.calculationset.PY3",
    "ريوس_كور_فاليداتيون_كومون_BASE_ضرب_RESTR": "rios.core.validation.common.BASE_PRODUCT_RESTR",
    "ريوس_كور_فاليداتيون_كومون_BASE_يدينتيفير_RESTR": "rios.core.validation.common.BASE_IDENTIFIER_RESTR",
}

IMPORT_MODULES = ['rios', 'rios.core.output', 'rios.core.output.assessment', 'rios.core.output.calculationset', 'rios.core.output.common', 'rios.core.output.form', 'rios.core.output.instrument', 'rios.core.output.interaction', 'rios.core.validation', 'rios.core.validation.assessment', 'rios.core.validation.calculationset', 'rios.core.validation.common', 'rios.core.validation.form', 'rios.core.validation.instrument', 'rios.core.validation.interaction']
IMPORT_CHECK = r"(?<![\w.])(?:rios)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RIOS_CORE_HELP = [
    "# rios_core - مكتبة rios للغة APL",
]

_RIOS_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rios_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RIOS_CORE_CONSTS:
        return RIOS_CORE_CONSTS[word]
    if word in RIOS_CORE_FUNCS:
        return RIOS_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RIOS_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RIOS_CORE_TOKEN.sub(_rios_core_replace, text)
