"""مولّد تلقائياً — مكتبة ratinabox لـ APL.

مكتبة ratinabox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ratinabox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RATINABOX_FUNCS = {
    "راتينابوكس_ستيليز_بلوتس": "ratinabox.stylize_plots",
    "راتينابوكس_كونتريبس_سوب_اجينت_ثيتا_تسلسل_اجينت": "ratinabox.contribs.SubAgent.ThetaSequenceAgent",
    "راتينابوكس_كونتريبس_سوب_اجينت_ثيتا_تسلسل_اجينت_حدّث": "ratinabox.contribs.SubAgent.ThetaSequenceAgent.update",
    "راتينابوكس_كونتريبس_سوب_اجينت_دومب_اجينت": "ratinabox.contribs.SubAgent.DumbAgent",
    "راتينابوكس_كونتريبس_سوب_اجينت_دومب_اجينت_حدّث": "ratinabox.contribs.SubAgent.DumbAgent.update",
    "راتينابوكس_كونتريبس_سوب_اجينت_ريبلي_اجينت": "ratinabox.contribs.SubAgent.ReplayAgent",
    "راتينابوكس_كونتريبس_سوب_اجينت_ريبلي_اجينت_بلوت_تراجيكتوري": "ratinabox.contribs.SubAgent.ReplayAgent.plot_trajectory",
    "راتينابوكس_كونتريبس_سوب_اجينت_ريبلي_اجينت_حدّث": "ratinabox.contribs.SubAgent.ReplayAgent.update",
    "راتينابوكس_كونتريبس_سوب_اجينت_ريبلي_اجينت_ساف_إلى_هيستوري": "ratinabox.contribs.SubAgent.ReplayAgent.save_to_history",
    "راتينابوكس_كونتريبس_سوب_اجينت_سوب_اجينت": "ratinabox.contribs.SubAgent.SubAgent",
    "راتينابوكس_كونتريبس_سوب_اجينت_سوب_اجينت_بلوت_تراجيكتوري": "ratinabox.contribs.SubAgent.SubAgent.plot_trajectory",
    "راتينابوكس_كونتريبس_سوب_اجينت_سوب_اجينت_حدّث": "ratinabox.contribs.SubAgent.SubAgent.update",
    "راتينابوكس_كونتريبس_سوب_اجينت_شيفت_اجينت": "ratinabox.contribs.SubAgent.ShiftAgent",
    "راتينابوكس_كونتريبس_سوب_اجينت_شيفت_اجينت_حدّث": "ratinabox.contribs.SubAgent.ShiftAgent.update",
    "راتينابوكس_كونتريبس_سوب_اجينت_ونريلاتيد_اجينت": "ratinabox.contribs.SubAgent.UnrelatedAgent",
    "راتينابوكس_كونتريبس_سوب_اجينت_ونريلاتيد_اجينت_حدّث": "ratinabox.contribs.SubAgent.UnrelatedAgent.update",
    "راتينابوكس_كونتريبس_سوكسيسور_فيتوريس_سوكسيسور_فيتوريس": "ratinabox.contribs.SuccessorFeatures.SuccessorFeatures",
    "راتينابوكس_كونتريبس_سوكسيسور_فيتوريس_سوكسيسور_فيتوريس_حدّث_ويغتس": "ratinabox.contribs.SuccessorFeatures.SuccessorFeatures.update_weights",
    "راتينابوكس_كونتريبس_فيلد_من_عرض_نيورونس_فيلد_من_عرض_نيورونس": "ratinabox.contribs.FieldOfViewNeurons.FieldOfViewNeurons",
    "راتينابوكس_كونتريبس_فيلد_من_عرض_نيورونس_فيلد_من_عرض_نيورونس_جلب_حالة": "ratinabox.contribs.FieldOfViewNeurons.FieldOfViewNeurons.get_state",
    "راتينابوكس_كونتريبس_فيلد_من_عرض_نيورونس_فيلد_من_عرض_نيورونس_جلب_مانيفولد": "ratinabox.contribs.FieldOfViewNeurons.FieldOfViewNeurons.get_manifold",
    "راتينابوكس_كونتريبس_فيلد_من_عرض_نيورونس_فيلد_من_عرض_نيورونس_ديسبلي_مانيفولد": "ratinabox.contribs.FieldOfViewNeurons.FieldOfViewNeurons.display_manifold",
    "راتينابوكس_كونتريبس_نيورال_نيتورك_نيورونس_مولتي_لير_بيرسيبترون": "ratinabox.contribs.NeuralNetworkNeurons.MultiLayerPerceptron",
    "راتينابوكس_كونتريبس_نيورال_نيتورك_نيورونس_مولتي_لير_بيرسيبترون_فوروارد": "ratinabox.contribs.NeuralNetworkNeurons.MultiLayerPerceptron.forward",
    "راتينابوكس_كونتريبس_نيورال_نيتورك_نيورونس_نيورال_نيتورك_نيورونس": "ratinabox.contribs.NeuralNetworkNeurons.NeuralNetworkNeurons",
    "راتينابوكس_كونتريبس_نيورال_نيتورك_نيورونس_نيورال_نيتورك_نيورونس_جلب_حالة": "ratinabox.contribs.NeuralNetworkNeurons.NeuralNetworkNeurons.get_state",
    "راتينابوكس_كونتريبس_نيورال_نيتورك_نيورونس_نيورال_نيتورك_نيورونس_حدّث": "ratinabox.contribs.NeuralNetworkNeurons.NeuralNetworkNeurons.update",
    "راتينابوكس_وتيلس_إنشاء_ديفيرجينج_راديال_اسيمبلي": "ratinabox.utils.create_diverging_radial_assembly",
    "راتينابوكس_وتيلس_إنشاء_عشوائي_اسيمبلي": "ratinabox.utils.create_random_assembly",
    "راتينابوكس_وتيلس_إنشاء_ونيفورم_راديال_اسيمبلي": "ratinabox.utils.create_uniform_radial_assembly",
    "راتينابوكس_وتيلس_الأقصر_فيكتورس_فروم_بوينتس_إلى_أسطر": "ratinabox.utils.shortest_vectors_from_points_to_lines",
    "راتينابوكس_وتيلس_بي_دومين": "ratinabox.utils.pi_domain",
    "راتينابوكس_وتيلس_بين_بيانات_فور_هيستوجرامينج": "ratinabox.utils.bin_data_for_histogramming",
    "راتينابوكس_وتيلس_تشيك_بارامس": "ratinabox.utils.check_params",
    "راتينابوكس_وتيلس_جاوسيان": "ratinabox.utils.gaussian",
    "راتينابوكس_وتيلس_جلب_انجل": "ratinabox.utils.get_angle",
    "راتينابوكس_وتيلس_جلب_بيربينديكولار": "ratinabox.utils.get_perpendicular",
    "راتينابوكس_وتيلس_جلب_بيرينج": "ratinabox.utils.get_bearing",
    "راتينابوكس_وتيلس_جلب_ديستانسيس_بيتوين": "ratinabox.utils.get_distances_between",
    "راتينابوكس_وتيلس_جلب_ريليغ_سيجما": "ratinabox.utils.get_rayleigh_sigma",
    "راتينابوكس_وتيلس_جلب_ريليغ_متوسط": "ratinabox.utils.get_rayleigh_mean",
    "راتينابوكس_وتيلس_جلب_سطر_سيجمينتس_بيتوين": "ratinabox.utils.get_line_segments_between",
    "راتينابوكس_وتيلس_جلب_فيكتورس_بيتوين": "ratinabox.utils.get_vectors_between",
    "راتينابوكس_وتيلس_حدّث_كلاس_بارامس": "ratinabox.utils.update_class_params",
    "راتينابوكس_وتيلس_دوّر": "ratinabox.utils.rotate",
    "راتينابوكس_وتيلس_ديستريبوتيون_سامبلير": "ratinabox.utils.distribution_sampler",
    "راتينابوكس_وتيلس_ريليغ_إلى_نورمال": "ratinabox.utils.rayleigh_to_normal",
    "راتينابوكس_وتيلس_ساف_انيماتيون": "ratinabox.utils.save_animation",
    "راتينابوكس_وتيلس_ساف_فيجور": "ratinabox.utils.save_figure",
    "راتينابوكس_وتيلس_فعّل": "ratinabox.utils.activate",
    "راتينابوكس_وتيلس_فون_ميسيس": "ratinabox.utils.von_mises",
    "راتينابوكس_وتيلس_فيكتور_ينتيرسيبتس": "ratinabox.utils.vector_intercepts",
    "راتينابوكس_وتيلس_كوليكت_كل_بارامس": "ratinabox.utils.collect_all_params",
    "راتينابوكس_وتيلس_ماونتين_بلوت": "ratinabox.utils.mountain_plot",
    "راتينابوكس_وتيلس_نورمال_إلى_ريليغ": "ratinabox.utils.normal_to_rayleigh",
    "راتينابوكس_وتيلس_وال_باونك": "ratinabox.utils.wall_bounce",
    "راتينابوكس_وتيلس_ورنستين_وهلينبيك": "ratinabox.utils.ornstein_uhlenbeck",
    "راتينابوكس_وتيلس_ينتيربولات_اند_سموث": "ratinabox.utils.interpolate_and_smooth",
}

RATINABOX_CONSTS = {
    "راتينابوكس_فيجور_INCH_PER_ينفيرونمينت_METRE": "ratinabox.FIGURE_INCH_PER_ENVIRONMENT_METRE",
    "راتينابوكس_ماونتين_PLOT_SHIFT_MM": "ratinabox.MOUNTAIN_PLOT_SHIFT_MM",
    "راتينابوكس_ماونتين_PLOT_WIDTH_MM": "ratinabox.MOUNTAIN_PLOT_WIDTH_MM",
    "راتينابوكس_ماونتين_PLOT_وفيرلاب": "ratinabox.MOUNTAIN_PLOT_OVERLAP",
}

IMPORT_MODULES = ['ratinabox', 'ratinabox.Agent', 'ratinabox.Environment', 'ratinabox.Neurons', 'ratinabox.contribs.FieldOfViewNeurons', 'ratinabox.contribs.NeuralNetworkNeurons', 'ratinabox.contribs.PhasePrecessingPlaceCells', 'ratinabox.contribs.PlaneWaveNeurons', 'ratinabox.contribs.SubAgent', 'ratinabox.contribs.SuccessorFeatures', 'ratinabox.contribs.ThetaSequenceAgent', 'ratinabox.contribs.ValueNeuron', 'ratinabox.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ratinabox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RATINABOX_HELP = [
    "# ratinabox - مكتبة ratinabox للغة APL",
]

_RATINABOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ratinabox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RATINABOX_CONSTS:
        return RATINABOX_CONSTS[word]
    if word in RATINABOX_FUNCS:
        return RATINABOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RATINABOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RATINABOX_TOKEN.sub(_ratinabox_replace, text)
