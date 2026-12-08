"""مولّد تلقائياً — مكتبة meson_vs_gen لـ APL.

مكتبة vsgen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vsgen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MESON_VS_GEN_FUNCS = {
    "فسجين_ابي_جينيراتور": "vsgen.api.Generator",
    "فسجين_ابي_جينيراتور_بروجيكت": "vsgen.api.Generator.project",
    "فسجين_ابي_جينيراتور_سولوتيون": "vsgen.api.Generator.solution",
    "فسجين_ابي_جينيراتور_ضبط_إعداد": "vsgen.api.Generator.set_config",
    "فسجين_ابي_جينيراتور_كل_تارجيتس": "vsgen.api.Generator.all_targets",
    "فسجين_رونسيتينجس_شغّل_سيتينجس_ملف": "vsgen.runsettings.RunSettingsFile",
    "فسجين_رونسيتينجس_شغّل_سيتينجس_ملف_أضف_بروجيكت_سيتينج": "vsgen.runsettings.RunSettingsFile.add_project_setting",
    "فسجين_رونسيتينجس_شغّل_سيتينجس_ملف_أضف_سولوتيون_سيتينج": "vsgen.runsettings.RunSettingsFile.add_solution_setting",
    "فسجين_رونسيتينجس_شغّل_سيتينجس_ملف_اكتب": "vsgen.runsettings.RunSettingsFile.write",
    "فسجين_سلن_بروجيكت_بيانات": "vsgen.sln.ProjectData",
    "فسجين_سلن_سولوتيون_ملف": "vsgen.sln.SolutionFile",
    "فسجين_سلن_سولوتيون_ملف_أضف_بروجيكت": "vsgen.sln.SolutionFile.add_project",
    "فسجين_سلن_سولوتيون_ملف_اكتب": "vsgen.sln.SolutionFile.write",
    "فسجين_سلن_سولوتيون_ملف_حمّل_كونفيجس": "vsgen.sln.SolutionFile.load_configs",
    "فسجين_فكسبروج_فكس_بروج": "vsgen.vcxproj.VcxProj",
    "فسجين_فكسبروج_فكس_بروج_أضف_إعداد": "vsgen.vcxproj.VcxProj.add_config",
    "فسجين_فكسبروج_فكس_بروج_أضف_بويلد_بارامس": "vsgen.vcxproj.VcxProj.add_build_params",
    "فسجين_فكسبروج_فكس_بروج_أضف_ساورسيس": "vsgen.vcxproj.VcxProj.add_sources",
    "فسجين_فكسبروج_فكس_بروج_أضف_هيديرس": "vsgen.vcxproj.VcxProj.add_headers",
    "فسجين_فكسبروج_فكس_بروج_أضف_يكسترا_فيليس": "vsgen.vcxproj.VcxProj.add_extra_files",
    "فسجين_فكسبروج_فكس_بروج_احذف_وسير_ملف": "vsgen.vcxproj.VcxProj.remove_user_file",
    "فسجين_فكسبروج_فكس_بروج_اكتب": "vsgen.vcxproj.VcxProj.write",
    "فسجين_فكسبروج_فكس_بروج_حمّل": "vsgen.vcxproj.VcxProj.load",
    "فسجين_كونفيجفيل_إعداد_ملف": "vsgen.configfile.ConfigFile",
    "فسجين_كونفيجفيل_إعداد_ملف_اناليس": "vsgen.configfile.ConfigFile.analyse",
    "فسجين_كونفيجفيل_إعداد_ملف_جينيرات": "vsgen.configfile.ConfigFile.generate",
    "فسجين_كونفيجفيل_إعداد_ملف_حمّل": "vsgen.configfile.ConfigFile.load",
    "فسجين_كونفيجفيل_بارس_بروجيكت_ستروتور": "vsgen.configfile.parse_project_struture",
    "فسجين_كونفيجوراتيون_أساس_إعداد": "vsgen.configuration.BaseConfig",
    "فسجين_كونفيجوراتيون_أساس_إعداد_فروم_نص": "vsgen.configuration.BaseConfig.from_str",
    "فسجين_كونفيجوراتيون_بويلد_بارامس": "vsgen.configuration.BuildParams",
    "فسجين_كونفيجوراتيون_كونفيجوراتيون": "vsgen.configuration.Configuration",
    "فسجين_ينتروسبيكتور_لمجيت": "vsgen.introspector.lmget",
    "فسجين_ينتروسبيكتور_لمفيند": "vsgen.introspector.lmfind",
    "فسجين_ينتروسبيكتور_ميسون_فيرسيون_خطأ": "vsgen.introspector.MesonVersionError",
    "فسجين_ينتروسبيكتور_هل_ريلاتيف_إلى": "vsgen.introspector.is_relative_to",
    "فسجين_ينتروسبيكتور_ونسوبورتيد_لانجواج_خطأ": "vsgen.introspector.UnsuportedLanguageError",
    "فسجين_ينتروسبيكتور_ونكونفيجوريد_بروجيكت": "vsgen.introspector.UnconfiguredProject",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور": "vsgen.introspector.Introspector",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_تولسيت": "vsgen.introspector.Introspector.toolset",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_بويلد_فيليس": "vsgen.introspector.Introspector.get_build_files",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_بارامس": "vsgen.introspector.Introspector.get_target_params",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_ساورسيس": "vsgen.introspector.Introspector.get_target_sources",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_فيلينام": "vsgen.introspector.Introspector.get_target_filename",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_هيديرس": "vsgen.introspector.Introspector.get_target_headers",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_يكسترا_باثس": "vsgen.introspector.Introspector.get_target_extra_paths",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_جلب_تارجيت_يكسترا_فيليس": "vsgen.introspector.Introspector.get_target_extra_files",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_كبو_فاميلي": "vsgen.introspector.Introspector.cpu_family",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_كل_تارجيتس": "vsgen.introspector.Introspector.all_targets",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_ميسونينف_باثس": "vsgen.introspector.Introspector.mesonenv_paths",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_هل_ديبوج": "vsgen.introspector.Introspector.is_debug",
}

MESON_VS_GEN_CONSTS = {
    "فسجين_ابي_TYPE_تشيكينج": "vsgen.api.TYPE_CHECKING",
    "فسجين_رونسيتينجس_شغّل_سيتينجس_ملف_تريتس_REGEX_سيباراتور": "vsgen.runsettings.RunSettingsFile.TRAITS_REGEX_SEPARATOR",
    "فسجين_سلن_سولوتيون_ملف_UUID_RE": "vsgen.sln.SolutionFile.UUID_RE",
    "فسجين_سلن_سولوتيون_ملف_سوبدير_UUID": "vsgen.sln.SolutionFile.SUBDIR_UUID",
    "فسجين_سلن_سولوتيون_ملف_فكسبروج_UUID": "vsgen.sln.SolutionFile.VCXPROJ_UUID",
    "فسجين_فكسبروج_فكس_بروج_EXT": "vsgen.vcxproj.VcxProj.EXT",
    "فسجين_فكسبروج_فكس_بروج_NS": "vsgen.vcxproj.VcxProj.NS",
    "فسجين_فكسبروج_فكس_بروج_USER_EXT": "vsgen.vcxproj.VcxProj.USER_EXT",
    "فسجين_فكسبروج_فكس_بروج_صفّي_EXT": "vsgen.vcxproj.VcxProj.FILTER_EXT",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_INFO_DIR": "vsgen.introspector.Introspector.INFO_DIR",
    "فسجين_ينتروسبيكتور_ينتروسبيكتور_INFO_FILE": "vsgen.introspector.Introspector.INFO_FILE",
}

IMPORT_MODULES = ['vsgen', 'vsgen.api', 'vsgen.configfile', 'vsgen.configuration', 'vsgen.introspector', 'vsgen.runsettings', 'vsgen.sln', 'vsgen.vcxproj']
IMPORT_CHECK = r"(?<![\w.])(?:vsgen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MESON_VS_GEN_HELP = [
    "# meson_vs_gen - مكتبة vsgen للغة APL",
]

_MESON_VS_GEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meson_vs_gen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MESON_VS_GEN_CONSTS:
        return MESON_VS_GEN_CONSTS[word]
    if word in MESON_VS_GEN_FUNCS:
        return MESON_VS_GEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MESON_VS_GEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MESON_VS_GEN_TOKEN.sub(_meson_vs_gen_replace, text)
