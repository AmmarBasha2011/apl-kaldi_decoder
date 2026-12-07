"""مولّد تلقائياً — مكتبة kaldi_decoder لـ APL.

مكتبة kaldi_decoder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kaldi_decoder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KALDI_DECODER_FUNCS = {
    "كالدي_ديكودير_اليجن_إعداد": "kaldi_decoder.AlignConfig",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون": "kaldi_decoder.TransitionInformation",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يد_إلى_بدف": "kaldi_decoder.TransitionInformation.transition_id_to_pdf",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يد_إلى_بدف_اري": "kaldi_decoder.TransitionInformation.transition_id_to_pdf_array",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يد_إلى_فون": "kaldi_decoder.TransitionInformation.transition_id_to_phone",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يد_هل_بدء_من_فون": "kaldi_decoder.TransitionInformation.transition_id_is_start_of_phone",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يدس_يكويفالينت": "kaldi_decoder.TransitionInformation.transition_ids_equivalent",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_نوم_بدفس": "kaldi_decoder.TransitionInformation.num_pdfs",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_نوم_ترانسيتيون_يدس": "kaldi_decoder.TransitionInformation.num_transition_ids",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_هل_سيلف_لوب": "kaldi_decoder.TransitionInformation.is_self_loop",
    "كالدي_ديكودير_ترانسيتيون_ينفورماتيون_هل_فينال": "kaldi_decoder.TransitionInformation.is_final",
    "كالدي_ديكودير_ديكودابل_كتك": "kaldi_decoder.DecodableCtc",
    "كالدي_ديكودير_ديكودابل_كتك_سجل_ليكيليهود": "kaldi_decoder.DecodableCtc.log_likelihood",
    "كالدي_ديكودير_ديكودابل_كتك_نوم_فراميس_ريدي": "kaldi_decoder.DecodableCtc.num_frames_ready",
    "كالدي_ديكودير_ديكودابل_كتك_نوم_ينديسيس": "kaldi_decoder.DecodableCtc.num_indices",
    "كالدي_ديكودير_ديكودابل_كتك_هل_آخر_فرام": "kaldi_decoder.DecodableCtc.is_last_frame",
    "كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد": "kaldi_decoder.DecodableMatrixScaledMapped",
    "كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد_سجل_ليكيليهود": "kaldi_decoder.DecodableMatrixScaledMapped.log_likelihood",
    "كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد_نوم_فراميس_ريدي": "kaldi_decoder.DecodableMatrixScaledMapped.num_frames_ready",
    "كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد_نوم_ينديسيس": "kaldi_decoder.DecodableMatrixScaledMapped.num_indices",
    "كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد_هل_آخر_فرام": "kaldi_decoder.DecodableMatrixScaledMapped.is_last_frame",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد": "kaldi_decoder.DecodableMatrixMapped",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_سجل_ليكيليهود": "kaldi_decoder.DecodableMatrixMapped.log_likelihood",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_نوم_فراميس_ريدي": "kaldi_decoder.DecodableMatrixMapped.num_frames_ready",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_نوم_ينديسيس": "kaldi_decoder.DecodableMatrixMapped.num_indices",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_هل_آخر_فرام": "kaldi_decoder.DecodableMatrixMapped.is_last_frame",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت": "kaldi_decoder.DecodableMatrixMappedOffset",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_أول_افيلابل_فرام": "kaldi_decoder.DecodableMatrixMappedOffset.first_available_frame",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_اكسيبت_لوجليكيس": "kaldi_decoder.DecodableMatrixMappedOffset.accept_loglikes",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_سجل_ليكيليهود": "kaldi_decoder.DecodableMatrixMappedOffset.log_likelihood",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_نوم_فراميس_ريدي": "kaldi_decoder.DecodableMatrixMappedOffset.num_frames_ready",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_نوم_ينديسيس": "kaldi_decoder.DecodableMatrixMappedOffset.num_indices",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_هل_آخر_فرام": "kaldi_decoder.DecodableMatrixMappedOffset.is_last_frame",
    "كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_ينبوت_هل_فينيشيد": "kaldi_decoder.DecodableMatrixMappedOffset.input_is_finished",
    "كالدي_ديكودير_ديكودابل_ينتيرفاك": "kaldi_decoder.DecodableInterface",
    "كالدي_ديكودير_ديكودابل_ينتيرفاك_سجل_ليكيليهود": "kaldi_decoder.DecodableInterface.log_likelihood",
    "كالدي_ديكودير_ديكودابل_ينتيرفاك_نوم_فراميس_ريدي": "kaldi_decoder.DecodableInterface.num_frames_ready",
    "كالدي_ديكودير_ديكودابل_ينتيرفاك_نوم_ينديسيس": "kaldi_decoder.DecodableInterface.num_indices",
    "كالدي_ديكودير_ديكودابل_ينتيرفاك_هل_آخر_فرام": "kaldi_decoder.DecodableInterface.is_last_frame",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير": "kaldi_decoder.LatticeFasterDecoder",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_ادفانك_ديكودينج": "kaldi_decoder.LatticeFasterDecoder.advance_decoding",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_جلب_بيست_مسار": "kaldi_decoder.LatticeFasterDecoder.get_best_path",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_جلب_خيارات": "kaldi_decoder.LatticeFasterDecoder.get_options",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_جلب_راو_لاتيك": "kaldi_decoder.LatticeFasterDecoder.get_raw_lattice",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_ديكود": "kaldi_decoder.LatticeFasterDecoder.decode",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_ريتشيد_فينال": "kaldi_decoder.LatticeFasterDecoder.reached_final",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_ضبط_خيارات": "kaldi_decoder.LatticeFasterDecoder.set_options",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_فينال_ريلاتيف_كوست": "kaldi_decoder.LatticeFasterDecoder.final_relative_cost",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_فيناليز_ديكودينج": "kaldi_decoder.LatticeFasterDecoder.finalize_decoding",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_نوم_فراميس_ديكوديد": "kaldi_decoder.LatticeFasterDecoder.num_frames_decoded",
    "كالدي_ديكودير_لاتيك_فاستير_ديكودير_ينيت_ديكودينج": "kaldi_decoder.LatticeFasterDecoder.init_decoding",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير": "kaldi_decoder.LatticeFasterOnlineDecoder",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ادفانك_ديكودينج": "kaldi_decoder.LatticeFasterOnlineDecoder.advance_decoding",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_بيست_مسار": "kaldi_decoder.LatticeFasterOnlineDecoder.get_best_path",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_بيست_مسار_ترانسيتيون_يدس": "kaldi_decoder.LatticeFasterOnlineDecoder.get_best_path_transition_ids",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_خيارات": "kaldi_decoder.LatticeFasterOnlineDecoder.get_options",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_راو_لاتيك": "kaldi_decoder.LatticeFasterOnlineDecoder.get_raw_lattice",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_راو_لاتيك_برونيد": "kaldi_decoder.LatticeFasterOnlineDecoder.get_raw_lattice_pruned",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ديكود": "kaldi_decoder.LatticeFasterOnlineDecoder.decode",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ريتشيد_فينال": "kaldi_decoder.LatticeFasterOnlineDecoder.reached_final",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ضبط_خيارات": "kaldi_decoder.LatticeFasterOnlineDecoder.set_options",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_فينال_ريلاتيف_كوست": "kaldi_decoder.LatticeFasterOnlineDecoder.final_relative_cost",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_فيناليز_ديكودينج": "kaldi_decoder.LatticeFasterOnlineDecoder.finalize_decoding",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_نوم_فراميس_ديكوديد": "kaldi_decoder.LatticeFasterOnlineDecoder.num_frames_decoded",
    "كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ينيت_ديكودينج": "kaldi_decoder.LatticeFasterOnlineDecoder.init_decoding",
}

KALDI_DECODER_CONSTS = {
}

IMPORT_MODULES = ['kaldi_decoder']
IMPORT_CHECK = r"(?<![\w.])(?:kaldi_decoder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KALDI_DECODER_HELP = [
    "# kaldi_decoder - مكتبة kaldi_decoder للغة APL",
]

_KALDI_DECODER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kaldi_decoder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KALDI_DECODER_CONSTS:
        return KALDI_DECODER_CONSTS[word]
    if word in KALDI_DECODER_FUNCS:
        return KALDI_DECODER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KALDI_DECODER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KALDI_DECODER_TOKEN.sub(_kaldi_decoder_replace, text)
