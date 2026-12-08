"""مولّد تلقائياً — مكتبة clifspy لـ APL.

مكتبة clifspy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clifspy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLIFSPY_FUNCS = {
    "كليفسبي_استروميتري_جد_استروميتري_سولوتيون": "clifspy.astrometry.find_astrometry_solution",
    "كليفسبي_استروميتري_ساورك_كاتالوج": "clifspy.astrometry.source_catalog",
    "كليفسبي_استروميتري_سيجمينت_يماج": "clifspy.astrometry.segment_image",
    "كليفسبي_استروميتري_سينتير_كوردس": "clifspy.astrometry.center_coords",
    "كليفسبي_استروميتري_شغّل_استروميتري_دوت_نيت": "clifspy.astrometry.run_astrometry_dot_net",
    "كليفسبي_استروميتري_وهيت_يماج": "clifspy.astrometry.white_image",
    "كليفسبي_جالاكسي_جالاكسي": "clifspy.galaxy.Galaxy",
    "كليفسبي_جالاكسي_جالاكسي_جلب_سبيكتروم": "clifspy.galaxy.Galaxy.get_spectrum",
    "كليفسبي_جالاكسي_جالاكسي_جلب_سفر_طبّق": "clifspy.galaxy.Galaxy.get_sfr_map",
    "كليفسبي_جالاكسي_جالاكسي_جلب_سينجل_طبّق": "clifspy.galaxy.Galaxy.get_single_map",
    "كليفسبي_جالاكسي_جالاكسي_جلب_كوب": "clifspy.galaxy.Galaxy.get_cube",
    "كليفسبي_جالاكسي_جالاكسي_جلب_كوتاوت_يماج": "clifspy.galaxy.Galaxy.get_cutout_image",
    "كليفسبي_جالاكسي_جالاكسي_جلب_مابس": "clifspy.galaxy.Galaxy.get_maps",
    "كليفسبي_جالاكسي_جالاكسي_جلب_مستار_طبّق": "clifspy.galaxy.Galaxy.get_mstar_map",
    "كليفسبي_جالاكسي_جالاكسي_جلب_موديلكوب": "clifspy.galaxy.Galaxy.get_modelcube",
    "كليفسبي_جالاكسي_جالاكسي_جلب_يفو_إجمالي_سفر": "clifspy.galaxy.Galaxy.get_ifu_total_sfr",
    "كليفسبي_جالاكسي_جالاكسي_جلب_يفو_إجمالي_مستار": "clifspy.galaxy.Galaxy.get_ifu_total_mstar",
    "كليفسبي_جالاكسي_كونترول_جالاكسي": "clifspy.galaxy.ControlGalaxy",
    "كليفسبي_جالاكسي_كونترول_جالاكسي_جلب_سبيكتروم": "clifspy.galaxy.ControlGalaxy.get_spectrum",
    "كليفسبي_جالاكسي_كونترول_جالاكسي_جلب_سفر_طبّق": "clifspy.galaxy.ControlGalaxy.get_sfr_map",
    "كليفسبي_جالاكسي_كونترول_جالاكسي_جلب_سينجل_طبّق": "clifspy.galaxy.ControlGalaxy.get_single_map",
    "كليفسبي_جالاكسي_كونترول_جالاكسي_جلب_مابس": "clifspy.galaxy.ControlGalaxy.get_maps",
    "كليفسبي_جالاكسي_كونترول_جالاكسي_جلب_مستار_طبّق": "clifspy.galaxy.ControlGalaxy.get_mstar_map",
    "كليفسبي_جالاكسي_كونترول_جالاكسي_جلب_موديلكوب": "clifspy.galaxy.ControlGalaxy.get_modelcube",
    "كليفسبي_جالاكسي_كونترول_جالاكسي_جلب_يفو_إجمالي_سفر": "clifspy.galaxy.ControlGalaxy.get_ifu_total_sfr",
    "كليفسبي_جالاكسي_كونترول_جالاكسي_جلب_يفو_إجمالي_مستار": "clifspy.galaxy.ControlGalaxy.get_ifu_total_mstar",
    "كليفسبي_داب_WEAVE_بيانات_كوب": "clifspy.dap.WEAVEDataCube",
    "كليفسبي_داب_جيتفوهم": "clifspy.dap.getfwhm",
    "كليفسبي_داب_شغّل_مانجا_داب": "clifspy.dap.run_manga_dap",
    "كليفسبي_سبيكترال_ستاكينج_ستاك_سبيك_ري": "clifspy.spectral_stacking.stack_spec_re",
    "كليفسبي_سبيكترال_ستاكينج_فيت_سينجل_سبيك": "clifspy.spectral_stacking.FitSingleSpec",
    "كليفسبي_سبيكترال_ستاكينج_فيت_سينجل_سبيك_اكتب_اوتبوت_ملف": "clifspy.spectral_stacking.FitSingleSpec.write_output_file",
    "كليفسبي_سبيكترال_ستاكينج_فيت_سينجل_سبيك_ريسامبل_إلى_سجل": "clifspy.spectral_stacking.FitSingleSpec.resample_to_log",
    "كليفسبي_سبيكترال_ستاكينج_فيت_سينجل_سبيك_شغّل_فيت": "clifspy.spectral_stacking.FitSingleSpec.run_fit",
    "كليفسبي_كوب_اكتب_بريبروسيسيد_كوب": "clifspy.cube.write_preprocessed_cube",
    "كليفسبي_كوب_اكتب_فولكوب": "clifspy.cube.write_fullcube",
    "كليفسبي_كوب_بريبروسيس_كوب": "clifspy.cube.preprocess_cube",
    "كليفسبي_كوب_بكج_سوب": "clifspy.cube.bkg_sub",
    "كليفسبي_كوب_جالاكسي_ماسك": "clifspy.cube.galaxy_mask",
    "كليفسبي_كوب_جينيرات_كوب": "clifspy.cube.generate_cube",
    "كليفسبي_كوب_دونسامبل_كوب_سباتيال": "clifspy.cube.downsample_cube_spatial",
    "كليفسبي_كوب_دونسامبل_واف_اكسيس": "clifspy.cube.downsample_wav_axis",
    "كليفسبي_كوب_ريبروجيكت_سبيكترال_اكسيس": "clifspy.cube.reproject_spectral_axis",
    "كليفسبي_كوب_ستيتش_كوبيس": "clifspy.cube.stitch_cubes",
    "كليفسبي_كوب_سموث_كوب_سبيكترال": "clifspy.cube.smooth_cube_spectral",
    "كليفسبي_كوب_فورمات_بريبروسيس_اوتبوت_هيدير": "clifspy.cube.format_preprocess_output_header",
    "كليفسبي_كوب_فيبر_إلى_بيكسيل_فلوكس_كونفيرسيون": "clifspy.cube.fibre_to_pixel_flux_conversion",
    "كليفسبي_كوب_فيل_هوليس": "clifspy.cube.fill_holes",
    "كليفسبي_كوب_كروب_كوب": "clifspy.cube.crop_cube",
    "كليفسبي_كوب_ماسك_سبيكترال_ريجيون": "clifspy.cube.mask_spectral_region",
    "كليفسبي_مولتيواف_بين_اكا_سبيك": "clifspy.multiwav.bin_aca_spec",
    "كليفسبي_مولتيواف_جد_كفهت_فيلد": "clifspy.multiwav.find_cfht_field",
    "كليفسبي_مولتيواف_جد_لوفار_فيلد": "clifspy.multiwav.find_lofar_field",
    "كليفسبي_مولتيواف_جلب_ليجاسي_كوتاوت": "clifspy.multiwav.get_legacy_cutout",
    "كليفسبي_مولتيواف_ستاك_اكا_سبيكترا": "clifspy.multiwav.stack_aca_spectra",
    "كليفسبي_مولتيواف_سوبتراكت_باكجراوند_جاليكس": "clifspy.multiwav.subtract_background_galex",
    "كليفسبي_مولتيواف_فورمات_اوتبوت_هيدير": "clifspy.multiwav.format_output_header",
    "كليفسبي_مولتيواف_كوتاوت_فروم_يماج": "clifspy.multiwav.cutout_from_image",
    "كليفسبي_مولتيواف_ماك_مولتيواف_كوتاوتس": "clifspy.multiwav.make_multiwav_cutouts",
    "كليفسبي_مولتيواف_ونيتس_إلى_M_جيسر": "clifspy.multiwav.units_to_MJysr",
    "كليفسبي_وتيلس_ر_ماسك": "clifspy.utils.r_mask",
    "كليفسبي_وتيلس_سبيكترال_اكسيس_فروم_وكس": "clifspy.utils.spectral_axis_from_wcs",
    "كليفسبي_وتيلس_سكي_كوتاوت_فروم_يماج": "clifspy.utils.sky_cutout_from_image",
    "كليفسبي_وتيلس_صفّي_بيفوت": "clifspy.utils.filter_pivot",
    "كليفسبي_وتيلس_طابق_إلى_جالاكسي": "clifspy.utils.match_to_galaxy",
    "كليفسبي_وتيلس_فيلد_إعداد_ملف": "clifspy.utils.field_config_file",
    "كليفسبي_وتيلس_فيلد_إعداد_ملف_ماك": "clifspy.utils.field_config_file.make",
    "كليفسبي_وتيلس_كليفس_إعداد_ملف": "clifspy.utils.clifs_config_file",
    "كليفسبي_وتيلس_كليفس_إعداد_ملف_ماك": "clifspy.utils.clifs_config_file.make",
    "كليفسبي_وتيلس_مجيسر_إلى_بكس": "clifspy.utils.mjysr_to_px",
    "كليفسبي_وتيلس_يلين_لوكوب": "clifspy.utils.eline_lookup",
    "كليفسبي_وتيلس_يلين_ماسك": "clifspy.utils.eline_mask",
}

CLIFSPY_CONSTS = {
}

IMPORT_MODULES = ['clifspy', 'clifspy.astrometry', 'clifspy.cube', 'clifspy.dap', 'clifspy.galaxy', 'clifspy.multiwav', 'clifspy.spectral_stacking', 'clifspy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:clifspy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLIFSPY_HELP = [
    "# clifspy - مكتبة clifspy للغة APL",
]

_CLIFSPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clifspy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLIFSPY_CONSTS:
        return CLIFSPY_CONSTS[word]
    if word in CLIFSPY_FUNCS:
        return CLIFSPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLIFSPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLIFSPY_TOKEN.sub(_clifspy_replace, text)
