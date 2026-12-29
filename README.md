Last updated: 2026-12-07

# مكتبة kaldi_decoder للغة APL

مكتبة kaldi_decoder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kaldi_decoder`.

## التثبيت

```
عمار مكتبة تحميل kaldi_decoder
```

أو من داخل مشروعك:

```apl
استورد kaldi_decoder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kaldi_decoder`، فلازم تكون متسطبة:

```
pip install kaldi_decoder
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 65، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كالدي_ديكودير_اليجن_إعداد` | `kaldi_decoder.AlignConfig` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون` | `kaldi_decoder.TransitionInformation` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يد_إلى_بدف` | `kaldi_decoder.TransitionInformation.transition_id_to_pdf` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يد_إلى_بدف_اري` | `kaldi_decoder.TransitionInformation.transition_id_to_pdf_array` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يد_إلى_فون` | `kaldi_decoder.TransitionInformation.transition_id_to_phone` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يد_هل_بدء_من_فون` | `kaldi_decoder.TransitionInformation.transition_id_is_start_of_phone` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_ترانسيتيون_يدس_يكويفالينت` | `kaldi_decoder.TransitionInformation.transition_ids_equivalent` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_نوم_بدفس` | `kaldi_decoder.TransitionInformation.num_pdfs` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_نوم_ترانسيتيون_يدس` | `kaldi_decoder.TransitionInformation.num_transition_ids` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_هل_سيلف_لوب` | `kaldi_decoder.TransitionInformation.is_self_loop` | دالة |
| `كالدي_ديكودير_ترانسيتيون_ينفورماتيون_هل_فينال` | `kaldi_decoder.TransitionInformation.is_final` | دالة |
| `كالدي_ديكودير_ديكودابل_كتك` | `kaldi_decoder.DecodableCtc` | دالة |
| `كالدي_ديكودير_ديكودابل_كتك_سجل_ليكيليهود` | `kaldi_decoder.DecodableCtc.log_likelihood` | دالة |
| `كالدي_ديكودير_ديكودابل_كتك_نوم_فراميس_ريدي` | `kaldi_decoder.DecodableCtc.num_frames_ready` | دالة |
| `كالدي_ديكودير_ديكودابل_كتك_نوم_ينديسيس` | `kaldi_decoder.DecodableCtc.num_indices` | دالة |
| `كالدي_ديكودير_ديكودابل_كتك_هل_آخر_فرام` | `kaldi_decoder.DecodableCtc.is_last_frame` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد` | `kaldi_decoder.DecodableMatrixScaledMapped` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد_سجل_ليكيليهود` | `kaldi_decoder.DecodableMatrixScaledMapped.log_likelihood` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد_نوم_فراميس_ريدي` | `kaldi_decoder.DecodableMatrixScaledMapped.num_frames_ready` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد_نوم_ينديسيس` | `kaldi_decoder.DecodableMatrixScaledMapped.num_indices` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_سكاليد_مابيد_هل_آخر_فرام` | `kaldi_decoder.DecodableMatrixScaledMapped.is_last_frame` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد` | `kaldi_decoder.DecodableMatrixMapped` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_سجل_ليكيليهود` | `kaldi_decoder.DecodableMatrixMapped.log_likelihood` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_نوم_فراميس_ريدي` | `kaldi_decoder.DecodableMatrixMapped.num_frames_ready` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_نوم_ينديسيس` | `kaldi_decoder.DecodableMatrixMapped.num_indices` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_هل_آخر_فرام` | `kaldi_decoder.DecodableMatrixMapped.is_last_frame` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت` | `kaldi_decoder.DecodableMatrixMappedOffset` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_أول_افيلابل_فرام` | `kaldi_decoder.DecodableMatrixMappedOffset.first_available_frame` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_اكسيبت_لوجليكيس` | `kaldi_decoder.DecodableMatrixMappedOffset.accept_loglikes` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_سجل_ليكيليهود` | `kaldi_decoder.DecodableMatrixMappedOffset.log_likelihood` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_نوم_فراميس_ريدي` | `kaldi_decoder.DecodableMatrixMappedOffset.num_frames_ready` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_نوم_ينديسيس` | `kaldi_decoder.DecodableMatrixMappedOffset.num_indices` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_هل_آخر_فرام` | `kaldi_decoder.DecodableMatrixMappedOffset.is_last_frame` | دالة |
| `كالدي_ديكودير_ديكودابل_ماتريكس_مابيد_وفسيت_ينبوت_هل_فينيشيد` | `kaldi_decoder.DecodableMatrixMappedOffset.input_is_finished` | دالة |
| `كالدي_ديكودير_ديكودابل_ينتيرفاك` | `kaldi_decoder.DecodableInterface` | دالة |
| `كالدي_ديكودير_ديكودابل_ينتيرفاك_سجل_ليكيليهود` | `kaldi_decoder.DecodableInterface.log_likelihood` | دالة |
| `كالدي_ديكودير_ديكودابل_ينتيرفاك_نوم_فراميس_ريدي` | `kaldi_decoder.DecodableInterface.num_frames_ready` | دالة |
| `كالدي_ديكودير_ديكودابل_ينتيرفاك_نوم_ينديسيس` | `kaldi_decoder.DecodableInterface.num_indices` | دالة |
| `كالدي_ديكودير_ديكودابل_ينتيرفاك_هل_آخر_فرام` | `kaldi_decoder.DecodableInterface.is_last_frame` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير` | `kaldi_decoder.LatticeFasterDecoder` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_ادفانك_ديكودينج` | `kaldi_decoder.LatticeFasterDecoder.advance_decoding` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_جلب_بيست_مسار` | `kaldi_decoder.LatticeFasterDecoder.get_best_path` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_جلب_خيارات` | `kaldi_decoder.LatticeFasterDecoder.get_options` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_جلب_راو_لاتيك` | `kaldi_decoder.LatticeFasterDecoder.get_raw_lattice` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_ديكود` | `kaldi_decoder.LatticeFasterDecoder.decode` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_ريتشيد_فينال` | `kaldi_decoder.LatticeFasterDecoder.reached_final` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_ضبط_خيارات` | `kaldi_decoder.LatticeFasterDecoder.set_options` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_فينال_ريلاتيف_كوست` | `kaldi_decoder.LatticeFasterDecoder.final_relative_cost` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_فيناليز_ديكودينج` | `kaldi_decoder.LatticeFasterDecoder.finalize_decoding` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_نوم_فراميس_ديكوديد` | `kaldi_decoder.LatticeFasterDecoder.num_frames_decoded` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ديكودير_ينيت_ديكودينج` | `kaldi_decoder.LatticeFasterDecoder.init_decoding` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير` | `kaldi_decoder.LatticeFasterOnlineDecoder` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ادفانك_ديكودينج` | `kaldi_decoder.LatticeFasterOnlineDecoder.advance_decoding` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_بيست_مسار` | `kaldi_decoder.LatticeFasterOnlineDecoder.get_best_path` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_بيست_مسار_ترانسيتيون_يدس` | `kaldi_decoder.LatticeFasterOnlineDecoder.get_best_path_transition_ids` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_خيارات` | `kaldi_decoder.LatticeFasterOnlineDecoder.get_options` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_راو_لاتيك` | `kaldi_decoder.LatticeFasterOnlineDecoder.get_raw_lattice` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_جلب_راو_لاتيك_برونيد` | `kaldi_decoder.LatticeFasterOnlineDecoder.get_raw_lattice_pruned` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ديكود` | `kaldi_decoder.LatticeFasterOnlineDecoder.decode` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ريتشيد_فينال` | `kaldi_decoder.LatticeFasterOnlineDecoder.reached_final` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ضبط_خيارات` | `kaldi_decoder.LatticeFasterOnlineDecoder.set_options` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_فينال_ريلاتيف_كوست` | `kaldi_decoder.LatticeFasterOnlineDecoder.final_relative_cost` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_فيناليز_ديكودينج` | `kaldi_decoder.LatticeFasterOnlineDecoder.finalize_decoding` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_نوم_فراميس_ديكوديد` | `kaldi_decoder.LatticeFasterOnlineDecoder.num_frames_decoded` | دالة |
| `كالدي_ديكودير_لاتيك_فاستير_ونلين_ديكودير_ينيت_ديكودينج` | `kaldi_decoder.LatticeFasterOnlineDecoder.init_decoding` | دالة |
