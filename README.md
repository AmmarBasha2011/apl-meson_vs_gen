# مكتبة meson_vs_gen للغة APL

مكتبة vsgen للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vsgen`.

## التثبيت

```
عمار مكتبة تحميل meson_vs_gen
```

أو من داخل مشروعك:

```apl
استورد vsgen
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vsgen`، فلازم تكون متسطبة:

```
pip install meson-vs-gen
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 51، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فسجين_ابي_جينيراتور` | `vsgen.api.Generator` | دالة |
| `فسجين_ابي_جينيراتور_بروجيكت` | `vsgen.api.Generator.project` | دالة |
| `فسجين_ابي_جينيراتور_سولوتيون` | `vsgen.api.Generator.solution` | دالة |
| `فسجين_ابي_جينيراتور_ضبط_إعداد` | `vsgen.api.Generator.set_config` | دالة |
| `فسجين_ابي_جينيراتور_كل_تارجيتس` | `vsgen.api.Generator.all_targets` | دالة |
| `فسجين_رونسيتينجس_شغّل_سيتينجس_ملف` | `vsgen.runsettings.RunSettingsFile` | دالة |
| `فسجين_رونسيتينجس_شغّل_سيتينجس_ملف_أضف_بروجيكت_سيتينج` | `vsgen.runsettings.RunSettingsFile.add_project_setting` | دالة |
| `فسجين_رونسيتينجس_شغّل_سيتينجس_ملف_أضف_سولوتيون_سيتينج` | `vsgen.runsettings.RunSettingsFile.add_solution_setting` | دالة |
| `فسجين_رونسيتينجس_شغّل_سيتينجس_ملف_اكتب` | `vsgen.runsettings.RunSettingsFile.write` | دالة |
| `فسجين_سلن_بروجيكت_بيانات` | `vsgen.sln.ProjectData` | دالة |
| `فسجين_سلن_سولوتيون_ملف` | `vsgen.sln.SolutionFile` | دالة |
| `فسجين_سلن_سولوتيون_ملف_أضف_بروجيكت` | `vsgen.sln.SolutionFile.add_project` | دالة |
| `فسجين_سلن_سولوتيون_ملف_اكتب` | `vsgen.sln.SolutionFile.write` | دالة |
| `فسجين_سلن_سولوتيون_ملف_حمّل_كونفيجس` | `vsgen.sln.SolutionFile.load_configs` | دالة |
| `فسجين_فكسبروج_فكس_بروج` | `vsgen.vcxproj.VcxProj` | دالة |
| `فسجين_فكسبروج_فكس_بروج_أضف_إعداد` | `vsgen.vcxproj.VcxProj.add_config` | دالة |
| `فسجين_فكسبروج_فكس_بروج_أضف_بويلد_بارامس` | `vsgen.vcxproj.VcxProj.add_build_params` | دالة |
| `فسجين_فكسبروج_فكس_بروج_أضف_ساورسيس` | `vsgen.vcxproj.VcxProj.add_sources` | دالة |
| `فسجين_فكسبروج_فكس_بروج_أضف_هيديرس` | `vsgen.vcxproj.VcxProj.add_headers` | دالة |
| `فسجين_فكسبروج_فكس_بروج_أضف_يكسترا_فيليس` | `vsgen.vcxproj.VcxProj.add_extra_files` | دالة |
| `فسجين_فكسبروج_فكس_بروج_احذف_وسير_ملف` | `vsgen.vcxproj.VcxProj.remove_user_file` | دالة |
| `فسجين_فكسبروج_فكس_بروج_اكتب` | `vsgen.vcxproj.VcxProj.write` | دالة |
| `فسجين_فكسبروج_فكس_بروج_حمّل` | `vsgen.vcxproj.VcxProj.load` | دالة |
| `فسجين_كونفيجفيل_إعداد_ملف` | `vsgen.configfile.ConfigFile` | دالة |
| `فسجين_كونفيجفيل_إعداد_ملف_اناليس` | `vsgen.configfile.ConfigFile.analyse` | دالة |
| `فسجين_كونفيجفيل_إعداد_ملف_جينيرات` | `vsgen.configfile.ConfigFile.generate` | دالة |
| `فسجين_كونفيجفيل_إعداد_ملف_حمّل` | `vsgen.configfile.ConfigFile.load` | دالة |
| `فسجين_كونفيجفيل_بارس_بروجيكت_ستروتور` | `vsgen.configfile.parse_project_struture` | دالة |
| `فسجين_كونفيجوراتيون_أساس_إعداد` | `vsgen.configuration.BaseConfig` | دالة |
| `فسجين_كونفيجوراتيون_أساس_إعداد_فروم_نص` | `vsgen.configuration.BaseConfig.from_str` | دالة |
| `فسجين_كونفيجوراتيون_بويلد_بارامس` | `vsgen.configuration.BuildParams` | دالة |
| `فسجين_كونفيجوراتيون_كونفيجوراتيون` | `vsgen.configuration.Configuration` | دالة |
| `فسجين_ينتروسبيكتور_لمجيت` | `vsgen.introspector.lmget` | دالة |
| `فسجين_ينتروسبيكتور_لمفيند` | `vsgen.introspector.lmfind` | دالة |
| `فسجين_ينتروسبيكتور_ميسون_فيرسيون_خطأ` | `vsgen.introspector.MesonVersionError` | دالة |
| `فسجين_ينتروسبيكتور_هل_ريلاتيف_إلى` | `vsgen.introspector.is_relative_to` | دالة |
| `فسجين_ينتروسبيكتور_ونسوبورتيد_لانجواج_خطأ` | `vsgen.introspector.UnsuportedLanguageError` | دالة |
| `فسجين_ينتروسبيكتور_ونكونفيجوريد_بروجيكت` | `vsgen.introspector.UnconfiguredProject` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور` | `vsgen.introspector.Introspector` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_تولسيت` | `vsgen.introspector.Introspector.toolset` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_بويلد_فيليس` | `vsgen.introspector.Introspector.get_build_files` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_بارامس` | `vsgen.introspector.Introspector.get_target_params` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_ساورسيس` | `vsgen.introspector.Introspector.get_target_sources` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_فيلينام` | `vsgen.introspector.Introspector.get_target_filename` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_هيديرس` | `vsgen.introspector.Introspector.get_target_headers` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_يكسترا_باثس` | `vsgen.introspector.Introspector.get_target_extra_paths` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_يكسترا_فيليس` | `vsgen.introspector.Introspector.get_target_extra_files` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_كبو_فاميلي` | `vsgen.introspector.Introspector.cpu_family` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_كل_تارجيتس` | `vsgen.introspector.Introspector.all_targets` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_ميسونينف_باثس` | `vsgen.introspector.Introspector.mesonenv_paths` | دالة |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_هل_ديبوج` | `vsgen.introspector.Introspector.is_debug` | دالة |
| `فسجين_ابي_TYPE_تشيكينج` | `vsgen.api.TYPE_CHECKING` | ثابت |
| `فسجين_رونسيتينجس_شغّل_سيتينجس_ملف_تريتس_REGEX_سيباراتور` | `vsgen.runsettings.RunSettingsFile.TRAITS_REGEX_SEPARATOR` | ثابت |
| `فسجين_سلن_سولوتيون_ملف_UUID_RE` | `vsgen.sln.SolutionFile.UUID_RE` | ثابت |
| `فسجين_سلن_سولوتيون_ملف_سوبدير_UUID` | `vsgen.sln.SolutionFile.SUBDIR_UUID` | ثابت |
| `فسجين_سلن_سولوتيون_ملف_فكسبروج_UUID` | `vsgen.sln.SolutionFile.VCXPROJ_UUID` | ثابت |
| `فسجين_فكسبروج_فكس_بروج_EXT` | `vsgen.vcxproj.VcxProj.EXT` | ثابت |
| `فسجين_فكسبروج_فكس_بروج_NS` | `vsgen.vcxproj.VcxProj.NS` | ثابت |
| `فسجين_فكسبروج_فكس_بروج_USER_EXT` | `vsgen.vcxproj.VcxProj.USER_EXT` | ثابت |
| `فسجين_فكسبروج_فكس_بروج_صفّي_EXT` | `vsgen.vcxproj.VcxProj.FILTER_EXT` | ثابت |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_INFO_DIR` | `vsgen.introspector.Introspector.INFO_DIR` | ثابت |
| `فسجين_ينتروسبيكتور_ينتروسبيكتور_INFO_FILE` | `vsgen.introspector.Introspector.INFO_FILE` | ثابت |
