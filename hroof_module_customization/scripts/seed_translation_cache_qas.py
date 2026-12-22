"""Idempotent QAS / Production Seed Script for hroof.translation.cache.

Generated from hroof_a7eh dynamic report strings (token-protected & verified).
- Never modifies any business records.
- Never overwrites existing cache entries or pinned manual overrides (is_manual=True).
- Safe to run multiple times (100% idempotent).

Run on Odoo.sh QAS shell:
    odoo-bin shell < ~/src/user/hroof_module_customization/scripts/seed_translation_cache_qas.py
"""

from odoo.addons.hroof_module_customization.models.hroof_translation_cache import (
    compute_source_hash,
    normalize_translation_source,
)

SEED_ENTRIES = [
  [
    "stc السعودية",
    "stc Al-Sawdya",
    "transliterate",
    "transliterator"
  ],
  [
    "آحمد",
    "Aahmd",
    "transliterate",
    "transliterator"
  ],
  [
    "آليسار",
    "Aalysar",
    "transliterate",
    "transliterator"
  ],
  [
    "آمنه الزبيدي",
    "Aamnh Al-Zbydy",
    "transliterate",
    "transliterator"
  ],
  [
    "أحمد زكريا",
    "Ahmed Zakaria",
    "transliterate",
    "transliterator"
  ],
  [
    "أروى محمد",
    "Arwa Mohamed",
    "transliterate",
    "transliterator"
  ],
  [
    "أسلوب الرفاهية للدعاية والاعلان",
    "Aslwb Al-Rfahya Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "أسيد فيصل حسن الشامي",
    "Asyd Faisal Hassan Al-Shamy",
    "transliterate",
    "transliterator"
  ],
  [
    "ألبيرت سخابو دينوف",
    "Albyrt Skhabw Dynwf",
    "transliterate",
    "transliterator"
  ],
  [
    "أنوار العجمي",
    "Anwar Al-Agmy",
    "transliterate",
    "transliterator"
  ],
  [
    "ابتهال النجيدي",
    "Abthal Al-Ngydy",
    "transliterate",
    "transliterator"
  ],
  [
    "ابراهيم الحمود",
    "Ibrahim Al-Hmwd",
    "transliterate",
    "transliterator"
  ],
  [
    "ابراهيم الطلالي مستشفى الحمادي",
    "Ibrahim Al-Tlaly Mstshfa Al-Hmady",
    "transliterate",
    "transliterator"
  ],
  [
    "ابن راشد للتمور الفاخرة",
    "Abn Rashed Lltmwr Al-Fakhra",
    "transliterate",
    "transliterator"
  ],
  [
    "ابو طاهر",
    "Abw Tahr",
    "transliterate",
    "transliterator"
  ],
  [
    "اثير العوفي",
    "Athyr Al-Awfy",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد",
    "Ahmed",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد الحارثي",
    "Ahmed Al-Harthy",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد العمري",
    "Ahmed Al-Amry",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد الغامدي",
    "Ahmed Al-Ghamdy",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد المسيند",
    "Ahmed Al-Msynd",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد الموسى",
    "Ahmed Al-Moussa",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد تركي",
    "Ahmed Turki",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد حلمي",
    "Ahmed Hlmy",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد خطيب",
    "Ahmed Khtyb",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد عبدالفتاح",
    "Ahmed Abdalftah",
    "transliterate",
    "transliterator"
  ],
  [
    "احمد عناب",
    "Ahmed Anab",
    "transliterate",
    "transliterator"
  ],
  [
    "اديب جروس",
    "Adyb Grws",
    "transliterate",
    "transliterator"
  ],
  [
    "اسامة",
    "Osama",
    "transliterate",
    "transliterator"
  ],
  [
    "اسامة الدرفاوي",
    "Osama Al-Drfawy",
    "transliterate",
    "transliterator"
  ],
  [
    "اسامة درفاوي مدير العلاقات والشراكات",
    "Osama Drfawy Mdyr Al-Alaqat Walshrakat",
    "transliterate",
    "transliterator"
  ],
  [
    "اسامه ضيف الله فهد الحربي",
    "Asamh Dyf Allah Fahad Al-Hrby",
    "transliterate",
    "transliterator"
  ],
  [
    "استيديو واحة",
    "Astydyw Waha",
    "transliterate",
    "transliterator"
  ],
  [
    "اسس التنفيذ للسلامة",
    "Ass Al-Tnfydh Llslama",
    "transliterate",
    "transliterator"
  ],
  [
    "اعتماد",
    "Aatmad",
    "transliterate",
    "transliterator"
  ],
  [
    "افنان",
    "Afnan",
    "transliterate",
    "transliterator"
  ],
  [
    "اكرم خالد",
    "Akrm Khaled",
    "transliterate",
    "transliterator"
  ],
  [
    "الأمانة العامة للجان الفصل في المنازعات والمخالفات التأمينية",
    "Al-Amana Al-Aama Llgan Al-Fsl Fy Al-Mnazaat Walmkhalfat Al-Tamynya",
    "transliterate",
    "transliterator"
  ],
  [
    "الإمكانات المتقدمة",
    "Al-Emkanat Al-Mtqdma",
    "transliterate",
    "transliterator"
  ],
  [
    "الاستقبال",
    "Al-Astqbal",
    "transliterate",
    "transliterator"
  ],
  [
    "الاماني للحلول الدولية",
    "Al-Amany Llhlwl Al-Dwlya",
    "transliterate",
    "transliterator"
  ],
  [
    "الامداد العصري للتجارة",
    "Al-Amdad Al-Asry Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "البنك العربي الوطني",
    "Al-Bnk Al-Arby Al-Wtny",
    "transliterate",
    "transliterator"
  ],
  [
    "التعاونية",
    "Al-Taawnya",
    "transliterate",
    "transliterator"
  ],
  [
    "الجمعية السعودية المراجعين الداخلين",
    "Al-Gmaya Al-Sawdya Al-Mragayn Al-Dakhlyn",
    "transliterate",
    "transliterator"
  ],
  [
    "الجهوزية التامة لاقامة المعارض",
    "Al-Ghwzya Al-Tama Laqama Al-Maard",
    "transliterate",
    "transliterator"
  ],
  [
    "الشركة السعودية لحلول التأشيرات والسفر شركة شخص واحد",
    "Al-Shrka Al-Sawdya Lhlwl Al-Tashyrat Walsfr Shrka Shkhs Wahd",
    "transliterate",
    "transliterator"
  ],
  [
    "الشركة السعودية للكهرباء",
    "Al-Shrka Al-Sawdya Llkhrba",
    "transliterate",
    "transliterator"
  ],
  [
    "العن،د العريعر",
    "Al-And Al-Aryar",
    "transliterate",
    "transliterator"
  ],
  [
    "الغرفة التجارية الصناعية بالمنظقة الشرقية",
    "Al-Ghrfa Al-Tgarya Al-Snaaya Balmnzqa Al-Shrqya",
    "transliterate",
    "transliterator"
  ],
  [
    "المركز السعودي للأعمال الاقتصادية",
    "Al-Mrkz Al-Sawdy Llaamal Al-Aqtsadya",
    "transliterate",
    "transliterator"
  ],
  [
    "المركز الوطني للدرسات والبحوث الإجتماعية",
    "Al-Mrkz Al-Wtny Lldrsat Walbhwth Al-Egtmaaya",
    "transliterate",
    "transliterator"
  ],
  [
    "المركز الوطني للوثائق والمحفوطات",
    "Al-Mrkz Al-Wtny Llwthaeq Walmhfwtat",
    "transliterate",
    "transliterator"
  ],
  [
    "المعهد الملكي للفنون التقليدية",
    "Al-Mahd Al-Mlky Llfnwn Al-Tqlydya",
    "transliterate",
    "transliterator"
  ],
  [
    "الهيئة السعودية للسياحة",
    "Al-Hyea Al-Sawdya Llsyaha",
    "transliterate",
    "transliterator"
  ],
  [
    "الهيئة السعودية للمراجعين الداخليين",
    "Al-Hyea Al-Sawdya Llmragayn Al-Dakhlyyn",
    "transliterate",
    "transliterator"
  ],
  [
    "الهيئة العامة للزكاة والدخل",
    "Al-Hyea Al-Aama Llzkaa Waldkhl",
    "transliterate",
    "transliterator"
  ],
  [
    "الهيئة العامة للطيران المدني",
    "Al-Hyea Al-Aama Lltyran Al-Mdny",
    "transliterate",
    "transliterator"
  ],
  [
    "الهيئة العامة للعناية بشؤون المسجد الحرام والمسجد النبوي",
    "Al-Hyea Al-Aama Llanaya Bshown Al-Msgd Al-Hram Walmsgd Al-Nbwy",
    "transliterate",
    "transliterator"
  ],
  [
    "الياس الغامدي",
    "Al-Yas Al-Ghamdy",
    "transliterate",
    "transliterator"
  ],
  [
    "الياس هاشم",
    "Al-Yas Hashm",
    "transliterate",
    "transliterator"
  ],
  [
    "امجد",
    "Amgd",
    "transliterate",
    "transliterator"
  ],
  [
    "امنه الزبيدي",
    "Amnh Al-Zbydy",
    "transliterate",
    "transliterator"
  ],
  [
    "امير",
    "Amyr",
    "transliterate",
    "transliterator"
  ],
  [
    "اميرة الالمانية",
    "Amyra Al-Almanya",
    "transliterate",
    "transliterator"
  ],
  [
    "ايمان الصعيدي",
    "Ayman Al-Saydy",
    "transliterate",
    "transliterator"
  ],
  [
    "ايمان حجازي",
    "Ayman Hgazy",
    "transliterate",
    "transliterator"
  ],
  [
    "ايمن ابراهيم",
    "Ayman Ibrahim",
    "transliterate",
    "transliterator"
  ],
  [
    "ايمن الجهني",
    "Ayman Al-Ghny",
    "transliterate",
    "transliterator"
  ],
  [
    "ايمن طالب",
    "Ayman Talb",
    "transliterate",
    "transliterator"
  ],
  [
    "بدور الحميدي",
    "Bdwr Al-Hmydy",
    "transliterate",
    "transliterator"
  ],
  [
    "بدور العبدلله",
    "Bdwr Al-Abdllh",
    "transliterate",
    "transliterator"
  ],
  [
    "بديع شمه",
    "Bdya Shmh",
    "transliterate",
    "transliterator"
  ],
  [
    "برنامج خدمة ضيوف الرحمن",
    "Brnamg Khdma Dywf Rahman",
    "transliterate",
    "transliterator"
  ],
  [
    "بريق الابداع للطباعة",
    "Bryq Al-Abdaa Lltbaa",
    "transliterate",
    "transliterator"
  ],
  [
    "بشاير البراك",
    "Bshayr Al-Brak",
    "transliterate",
    "transliterator"
  ],
  [
    "بندر",
    "Bndr",
    "transliterate",
    "transliterator"
  ],
  [
    "بنك اس تي سي شركة مساهمة مختلطة",
    "Bnk As Ty Sy Shrka Msahma Mkhtlta",
    "transliterate",
    "transliterator"
  ],
  [
    "تركي السلمان",
    "Turki Al-Salman",
    "transliterate",
    "transliterator"
  ],
  [
    "تركي العتيبي",
    "Turki Al-Otaibi",
    "transliterate",
    "transliterator"
  ],
  [
    "ثامر العروان",
    "Thamr Al-Arwan",
    "transliterate",
    "transliterator"
  ],
  [
    "جابر الشهري",
    "Gabr Al-Shhry",
    "transliterate",
    "transliterator"
  ],
  [
    "جاد",
    "Gad",
    "transliterate",
    "transliterator"
  ],
  [
    "جامعة القصيم",
    "Gamaa Al-Qsym",
    "transliterate",
    "transliterator"
  ],
  [
    "جمال بهجت",
    "Gamal Bhgt",
    "transliterate",
    "transliterator"
  ],
  [
    "جود الحويدي",
    "Gwd Al-Hwydy",
    "transliterate",
    "transliterator"
  ],
  [
    "جودي الجهني",
    "Gwdy Al-Ghny",
    "transliterate",
    "transliterator"
  ],
  [
    "جورج",
    "Gwrg",
    "transliterate",
    "transliterator"
  ],
  [
    "حسين الجهني",
    "Hussein Al-Ghny",
    "transliterate",
    "transliterator"
  ],
  [
    "حسين بدوي",
    "Hussein Bdwy",
    "transliterate",
    "transliterator"
  ],
  [
    "حسين جمعه",
    "Hussein Gmah",
    "transliterate",
    "transliterator"
  ],
  [
    "حصة العواد",
    "Hsa Al-Awad",
    "transliterate",
    "transliterator"
  ],
  [
    "حمدي",
    "Hmdy",
    "transliterate",
    "transliterator"
  ],
  [
    "حنان القويحص",
    "Hnan Al-Qwyhs",
    "transliterate",
    "transliterator"
  ],
  [
    "حنين بكار",
    "Hnyn Bkar",
    "transliterate",
    "transliterator"
  ],
  [
    "حياة",
    "Hyaa",
    "transliterate",
    "transliterator"
  ],
  [
    "خالد الغازي",
    "Khaled Al-Ghazy",
    "transliterate",
    "transliterator"
  ],
  [
    "خالد الفرحان",
    "Khaled Al-Frhan",
    "transliterate",
    "transliterator"
  ],
  [
    "خالد سعاده طبيخ",
    "Khaled Saadh Tbykh",
    "transliterate",
    "transliterator"
  ],
  [
    "خالد سيدي",
    "Khaled Sydy",
    "transliterate",
    "transliterator"
  ],
  [
    "خالد فهمي",
    "Khaled Fhmy",
    "transliterate",
    "transliterator"
  ],
  [
    "خدمة العملاء",
    "Khdma Al-Amla",
    "transliterate",
    "transliterator"
  ],
  [
    "خلود الرويعي",
    "Khlwd Al-Rwyay",
    "transliterate",
    "transliterator"
  ],
  [
    "خلود العنزي",
    "Khlwd Al-Anzy",
    "transliterate",
    "transliterator"
  ],
  [
    "خولة الشاهد",
    "Khwla Al-Shahd",
    "transliterate",
    "transliterator"
  ],
  [
    "د. صبحي سليمان آغا",
    "D. Sbhy Soliman Aagha",
    "transliterate",
    "transliterator"
  ],
  [
    "د.محمد الحارثي",
    "D.mhmd Al-Harthy",
    "transliterate",
    "transliterator"
  ],
  [
    "د،امين",
    "Damyn",
    "transliterate",
    "transliterator"
  ],
  [
    "دلال الجوفي",
    "Dlal Al-Gwfy",
    "transliterate",
    "transliterator"
  ],
  [
    "دلال الدوسري",
    "Dlal Al-Dwsry",
    "transliterate",
    "transliterator"
  ],
  [
    "رؤي رافت",
    "Roy Raft",
    "transliterate",
    "transliterator"
  ],
  [
    "رؤية سينمائية للإنتاج المرئي و المسموع",
    "Roya Synmaeya Llentag Al-Mrey W Al-Msmwa",
    "transliterate",
    "transliterator"
  ],
  [
    "راشد الدبيان",
    "Rashed Al-Dbyan",
    "transliterate",
    "transliterator"
  ],
  [
    "راندا باعقيل",
    "Randa Baaqyl",
    "transliterate",
    "transliterator"
  ],
  [
    "ربيع سعد الدين سوبرة",
    "Rbya Sad El-Din Swbra",
    "transliterate",
    "transliterator"
  ],
  [
    "رفعت ملايف",
    "Rfat Mlayf",
    "transliterate",
    "transliterator"
  ],
  [
    "رنا",
    "Rna",
    "transliterate",
    "transliterator"
  ],
  [
    "رنا الزهراني",
    "Rna Al-Zhrany",
    "transliterate",
    "transliterator"
  ],
  [
    "روابي الدوسري",
    "Rwaby Al-Dwsry",
    "transliterate",
    "transliterator"
  ],
  [
    "روفيدة",
    "Rwfyda",
    "transliterate",
    "transliterator"
  ],
  [
    "رياض الحربي",
    "Ryad Al-Hrby",
    "transliterate",
    "transliterator"
  ],
  [
    "ريم القحطاني",
    "Rym Al-Qhtany",
    "transliterate",
    "transliterator"
  ],
  [
    "ريمى الشهراني",
    "Ryma Al-Shhrany",
    "transliterate",
    "transliterator"
  ],
  [
    "سارة العليان",
    "Sara Al-Alyan",
    "transliterate",
    "transliterator"
  ],
  [
    "سارة بدوي",
    "Sara Bdwy",
    "transliterate",
    "transliterator"
  ],
  [
    "ساره",
    "Sara",
    "transliterate",
    "transliterator"
  ],
  [
    "سامي",
    "Sami",
    "transliterate",
    "transliterator"
  ],
  [
    "سامي الشهري",
    "Sami Al-Shhry",
    "transliterate",
    "transliterator"
  ],
  [
    "سامي العمري",
    "Sami Al-Amry",
    "transliterate",
    "transliterator"
  ],
  [
    "سسلمي",
    "Sslmy",
    "transliterate",
    "transliterator"
  ],
  [
    "سعدا سعود فالح الرشيدي",
    "Sada Saud Falh Al-Rshydy",
    "transliterate",
    "transliterator"
  ],
  [
    "سعداء",
    "Sada",
    "transliterate",
    "transliterator"
  ],
  [
    "سعداء العنزي",
    "Sada Al-Anzy",
    "transliterate",
    "transliterator"
  ],
  [
    "سعود السهلي",
    "Saud Al-Shly",
    "transliterate",
    "transliterator"
  ],
  [
    "سعود القريني",
    "Saud Al-Qryny",
    "transliterate",
    "transliterator"
  ],
  [
    "سفيان محمد شاهر",
    "Sfyan Mohamed Shahr",
    "transliterate",
    "transliterator"
  ],
  [
    "سلطان الأسمري",
    "Sultan Al-Asmry",
    "transliterate",
    "transliterator"
  ],
  [
    "سلطان الربيعي",
    "Sultan Al-Rbyay",
    "transliterate",
    "transliterator"
  ],
  [
    "سلطان السديس",
    "Sultan Al-Sdys",
    "transliterate",
    "transliterator"
  ],
  [
    "سلطان الشهري",
    "Sultan Al-Shhry",
    "transliterate",
    "transliterator"
  ],
  [
    "سلمان",
    "Salman",
    "transliterate",
    "transliterator"
  ],
  [
    "سليمان الخميس",
    "Soliman Al-Khmys",
    "transliterate",
    "transliterator"
  ],
  [
    "سمية موسئ",
    "Smya Mwse",
    "transliterate",
    "transliterator"
  ],
  [
    "سيكشنال",
    "Sykshnal",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة أرماح الرياضية",
    "Shrka Armah Al-Ryadya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة أزمان الرمال التجارية",
    "Shrka Azman Al-Rmal Al-Tgarya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة أصول وايرادات العقارية",
    "Shrka Aswl Wayradat Al-Aqarya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة أفكار الغذاء للمنتجات الغذائية",
    "Shrka Afkar Al-Ghdha Llmntgat Al-Ghdhaeya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة أكاديمية الحوكمة العالي للتدريب",
    "Shrka Akadymya Al-Hwkma Al-Aaly Lltdryb",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة أكوا باور مساهمة سعودية مدرجة",
    "Shrka Akwa Bawr Msahma Sawdya Mdrga",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة أماكن الأعمال المحدودة",
    "Shrka Amakn Al-Aamal Al-Mhdwda",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة إبداع الفن والإضاءة",
    "Shrka Ebdaa Al-Fn Waledaa",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة إسكلة للخدمات التسويقية",
    "Shrka Eskla Llkhdmat Al-Tswyqya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة ابريز الهدايا للتجارة",
    "Shrka Abryz Al-Hdaya Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة اختراع الحلول لتقنية المعلومات",
    "Shrka Akhtraa Al-Hlwl Ltqnya Al-Malwmat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة اخطبوط انك العربية لتقنية المعلومات",
    "Shrka Akhtbwt Ank Al-Arbya Ltqnya Al-Malwmat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة ارتقاء للدعاية والاعلان",
    "Shrka Artqa Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة اكيد للسفر والسياحة",
    "Shrka Akyd Llsfr Walsyaha",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة التكنولوجيا الذهبية للتجارة",
    "Shrka Al-Tknwlwgya Al-Dhhbya Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الحرفية للمواقع الاثرية",
    "Shrka Al-Hrfya Llmwaqa Al-Athrya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الخبرات الإبداعية",
    "Shrka Al-Khbrat Al-Ebdaaya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الخدمات الموثوقة",
    "Shrka Al-Khdmat Al-Mwthwqa",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الخزامى التجارية",
    "Shrka Al-Khzama Al-Tgarya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الرياض القابضة",
    "Shrka Al-Ryad Al-Qabda",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة السحابة الآلية للاتصالات وتقنية المعومات",
    "Shrka Al-Shaba Al-Aalya Llatsalat Wtqnya Al-Mawmat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الطبعة الخامسة للطباعة",
    "Shrka Al-Tbaa Al-Khamsa Lltbaa",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة العجلان القابضة مساهمة مقفله",
    "Shrka Al-Aglan Al-Qabda Msahma Mqflh",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الفنار مساهمة مقفلة",
    "Shrka Al-Fnar Msahma Mqfla",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة القصواء للحج والعمره",
    "Shrka Al-Qswa Llhg Walamrh",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الكترون التجارية",
    "Shrka Al-Ktrwn Al-Tgarya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة اللحظة للإنتاج الاعلامي المرئي المسموع",
    "Shrka Al-Lhza Llentag Al-Aalamy Al-Mrey Al-Msmwa",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة المساحة البيضاء لحاضنات",
    "Shrka Al-Msaha Al-Byda Lhadnat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الموجة الإبداعية لتقنية المعلومات",
    "Shrka Al-Mwga Al-Ebdaaya Ltqnya Al-Malwmat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة الوسطي الثانية للتشغيل",
    "Shrka Al-Wsty Al-Thanya Lltshghyl",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة بريدفاست للتجارة",
    "Shrka Brydfast Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة بيت الفراشة للتكييف المركزي",
    "Shrka Byt Al-Frasha Lltkyyf Al-Mrkzy",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة تام المالية",
    "Shrka Tam Al-Malya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة تجربة حية لتنظيم المعارض والمؤتمرات",
    "Shrka Tgrba Hya Ltnzym Al-Maard Walmotmrat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة تراث المدينة",
    "Shrka Trath Al-Mdyna",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة تسامي خدمات الأعمال",
    "Shrka Tsamy Khdmat Al-Aamal",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة تفاصيل نوفا",
    "Shrka Tfasyl Nwfa",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة تمرة المالية",
    "Shrka Tmra Al-Malya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة تنشيط لتنظيم المعارض والمؤتمرات",
    "Shrka Tnshyt Ltnzym Al-Maard Walmotmrat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة تنفس لخدمات الاعاشة",
    "Shrka Tnfs Lkhdmat Al-Aasha",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة جذور رسيل",
    "Shrka Gdhwr Rsyl",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة جرير للتسويق",
    "Shrka Gryr Lltswyq",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة خطة ذكية لخدمات الأعمال شركة شخص واحد",
    "Shrka Khta Dhkya Lkhdmat Al-Aamal Shrka Shkhs Wahd",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة رسيل للهدايا",
    "Shrka Rsyl Llhdaya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة روح للدعاية والاعلان",
    "Shrka Rwh Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة سلسال لخدمات الاعاشة",
    "Shrka Slsal Lkhdmat Al-Aasha",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة سماديم للدعية والإعلان",
    "Shrka Smadym Lldaya Walealan",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة سواعد فهد الغيث",
    "Shrka Swaad Fahad Al-Ghyth",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة سوفيال للدعاية والاعلان",
    "Shrka Swfyal Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة سي الفعاليات الترفيهية",
    "Shrka Sy Al-Faalyat Al-Trfyhya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة سي الفعالیات الترفیھیه",
    "Shrka Sy Al-Faalat Al-Trfh",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة شغف الطعام لخدمات الأعاشة",
    "Shrka Shghf Al-Taam Lkhdmat Al-Aasha",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة صادق لتقنية المعلومات",
    "Shrka Sadq Ltqnya Al-Malwmat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة صلة",
    "Shrka Sla",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة طريق الفنون المحدودة",
    "Shrka Tryq Al-Fnwn Al-Mhdwda",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة عرب غرافيكس للتجارة",
    "Shrka Arb Ghrafyks Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة عزم السعودية للاتصالات وتقنية المعلومات",
    "Shrka Azm Al-Sawdya Llatsalat Wtqnya Al-Malwmat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة عين خبير,عيد الجعيد",
    "Shrka Ayn Khbyr,ayd Al-Gayd",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة فاي نال لمعدات التصوير",
    "Shrka Fay Nal Lmadat Al-Tswyr",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة فطيرة الفندير لتقدير الوجبات",
    "Shrka Ftyra Al-Fndyr Ltqdyr Al-Wgbat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة فطيرة الفندير لتقديم الوجبات",
    "Shrka Ftyra Al-Fndyr Ltqdym Al-Wgbat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة فن التسجيل للتصوير الفوتوغرافي",
    "Shrka Fn Al-Tsgyl Lltswyr Al-Fwtwghrafy",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة قصة محلية للانتاج الاعلامي المرئي والمسموع",
    "Shrka Qsa Mhlya Llantag Al-Aalamy Al-Mrey Walmsmwa",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة قصر البرودة",
    "Shrka Qsr Al-Brwda",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة قطنة المنزل",
    "Shrka Qtna Al-Mnzl",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة كادر للإنتاج الإعلامي المرئي والمسموع",
    "Shrka Kadr Llentag Al-Ealamy Al-Mrey Walmsmwa",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة كونكت ادز السعودية المحدودة",
    "Shrka Kwnkt Adz Al-Sawdya Al-Mhdwda",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة لجام الرياضية",
    "Shrka Lgam Al-Ryadya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة ليفريدج الاستشارية لادراة الاعمال",
    "Shrka Lyfrydg Al-Astsharya Ladraa Al-Aamal",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة مجرة الدولية لخدمات الأعمال",
    "Shrka Mgra Al-Dwlya Lkhdmat Al-Aamal",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة محور الإرادة للخدمات التجارية",
    "Shrka Mhwr Al-Erada Llkhdmat Al-Tgarya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة مخلص للدعاية والاعلان شركة شخص واحد",
    "Shrka Mkhls Lldaaya Walaalan Shrka Shkhs Wahd",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة مراكي لتنظيم المعارض والمؤتمرات",
    "Shrka Mraky Ltnzym Al-Maard Walmotmrat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة مسلة لخدمات الاعاشة",
    "Shrka Msla Lkhdmat Al-Aasha",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة ميلا الذكية للاتصالات و تقنية المعلومات",
    "Shrka Myla Al-Dhkya Llatsalat W Tqnya Al-Malwmat",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة ميني برجر",
    "Shrka Myny Brgr",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة نابكو الوطنية",
    "Shrka Nabkw Al-Wtnya",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة نقوا للاغذية, محمد",
    "Shrka Nqwa Llaghdhya, Mohamed",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة نماء المنورة",
    "Shrka Nma Al-Mnwra",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة نوفا للفنادق",
    "Shrka Nwfa Llfnadq",
    "transliterate",
    "transliterator"
  ],
  [
    "شركة هامات الرائدة لتنظيم المعارض والمؤتمرات",
    "Shrka Hamat Al-Raeda Ltnzym Al-Maard Walmotmrat",
    "transliterate",
    "transliterator"
  ],
  [
    "شروق العطاس",
    "Shrwq Al-Atas",
    "transliterate",
    "transliterator"
  ],
  [
    "شريفة الشهري",
    "Shryfa Al-Shhry",
    "transliterate",
    "transliterator"
  ],
  [
    "شهد مجدى عزالدي",
    "Shhd Mgda Azaldy",
    "transliterate",
    "transliterator"
  ],
  [
    "شور لتنظيم الرحلات",
    "Shwr Ltnzym Al-Rhlat",
    "transliterate",
    "transliterator"
  ],
  [
    "صالح",
    "Salh",
    "transliterate",
    "transliterator"
  ],
  [
    "صالح العنزي",
    "Salh Al-Anzy",
    "transliterate",
    "transliterator"
  ],
  [
    "صالح المقبل",
    "Salh Al-Mqbl",
    "transliterate",
    "transliterator"
  ],
  [
    "صالح جارالله",
    "Salh Garallh",
    "transliterate",
    "transliterator"
  ],
  [
    "صفا الحميد",
    "Sfa Al-Hmyd",
    "transliterate",
    "transliterator"
  ],
  [
    "صلاح",
    "Salah",
    "transliterate",
    "transliterator"
  ],
  [
    "صندوق التنمية الصناعي",
    "Sndwq Al-Tnmya Al-Snaay",
    "transliterate",
    "transliterator"
  ],
  [
    "طارق محمد السيد محمد",
    "Tarek Mohamed El-Sayed Mohamed",
    "transliterate",
    "transliterator"
  ],
  [
    "طاهر",
    "Tahr",
    "transliterate",
    "transliterator"
  ],
  [
    "طلال الغامدي",
    "Tlal Al-Ghamdy",
    "transliterate",
    "transliterator"
  ],
  [
    "عائشة المطيري",
    "Aaesha Al-Mtyry",
    "transliterate",
    "transliterator"
  ],
  [
    "عائشة عناني",
    "Aaesha Anany",
    "transliterate",
    "transliterator"
  ],
  [
    "عابد",
    "Aabd",
    "transliterate",
    "transliterator"
  ],
  [
    "عادل الزهراني",
    "Adel Al-Zhrany",
    "transliterate",
    "transliterator"
  ],
  [
    "عالية رضا",
    "Aalya Rda",
    "transliterate",
    "transliterator"
  ],
  [
    "عبد المعين عبدالله",
    "Abdel Al-Mayn Abdullah",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالجعيد",
    "Abdalgayd",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرؤوف",
    "Abdalrowf",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرحمن",
    "Abdalrhmn",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرحمن الخليفه",
    "Abdalrhmn Al-Khlyfh",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرحمن الزامل",
    "Abdalrhmn Al-Zaml",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرحمن الشلهوب",
    "Abdalrhmn Al-Shlhwb",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرحمن العابسي",
    "Abdalrhmn Al-Aabsy",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرحمن العمري",
    "Abdalrhmn Al-Amry",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرحمن الفيفي",
    "Abdalrhmn Al-Fyfy",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالرحمن مشرعي",
    "Abdalrhmn Mshray",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز",
    "Abdalazyz",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز الرميح",
    "Abdalazyz Al-Rmyh",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز السلمان",
    "Abdalazyz Al-Salman",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز العشير",
    "Abdalazyz Al-Ashyr",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز الفريان",
    "Abdalazyz Al-Fryan",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز المعيرفي",
    "Abdalazyz Al-Mayrfy",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز النهيل",
    "Abdalazyz Al-Nhyl",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز الوصيفر",
    "Abdalazyz Al-Wsyfr",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيز شرحيلي",
    "Abdalazyz Shrhyly",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالعزيزغدران",
    "Abdalazyzghdran",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالغني الشمري",
    "Abdalghny Al-Shmry",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالكريم عسيري",
    "Abdalkrym Asyry",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالله",
    "Abdullah",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالله التميمي",
    "Abdullah Al-Tmymy",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالله الحيزان",
    "Abdullah Al-Hyzan",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالله الزير",
    "Abdullah Al-Zyr",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالله بامنيف",
    "Abdullah Bamnyf",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالله زيدان",
    "Abdullah Zydan",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالمجيد الباتل",
    "Abdalmgyd Al-Batl",
    "transliterate",
    "transliterator"
  ],
  [
    "عبدالملك",
    "Abdalmlk",
    "transliterate",
    "transliterator"
  ],
  [
    "عبير القرني",
    "Abyr Al-Qrny",
    "transliterate",
    "transliterator"
  ],
  [
    "علاء",
    "Alaa",
    "transliterate",
    "transliterator"
  ],
  [
    "علي احمد الزهراني",
    "Ali Ahmed Al-Zhrany",
    "transliterate",
    "transliterator"
  ],
  [
    "علي الصقير",
    "Ali Al-Sqyr",
    "transliterate",
    "transliterator"
  ],
  [
    "عماد علي غروري",
    "Amad Ali Ghrwry",
    "transliterate",
    "transliterator"
  ],
  [
    "عمار النهدي",
    "Amar Al-Nhdy",
    "transliterate",
    "transliterator"
  ],
  [
    "عمر هوساوي",
    "Omar Hwsawy",
    "transliterate",
    "transliterator"
  ],
  [
    "عواد الاحمر",
    "Awad Al-Ahmr",
    "transliterate",
    "transliterator"
  ],
  [
    "غدير آل قاسم",
    "Ghdyr Aal Qasm",
    "transliterate",
    "transliterator"
  ],
  [
    "غرفة الرياض",
    "Ghrfa Al-Ryad",
    "transliterate",
    "transliterator"
  ],
  [
    "غيدا",
    "Ghyda",
    "transliterate",
    "transliterator"
  ],
  [
    "غيدا العمري",
    "Ghyda Al-Amry",
    "transliterate",
    "transliterator"
  ],
  [
    "غيدا اللحيدان",
    "Ghyda Al-Lhydan",
    "transliterate",
    "transliterator"
  ],
  [
    "فاتن",
    "Fatn",
    "transliterate",
    "transliterator"
  ],
  [
    "فارس الزهراني",
    "Fares Al-Zhrany",
    "transliterate",
    "transliterator"
  ],
  [
    "فارس السلامة",
    "Fares Al-Slama",
    "transliterate",
    "transliterator"
  ],
  [
    "فارس المكران",
    "Fares Al-Mkran",
    "transliterate",
    "transliterator"
  ],
  [
    "فاطمة العصيمي",
    "Fatima Al-Asymy",
    "transliterate",
    "transliterator"
  ],
  [
    "فاطمة صالح",
    "Fatima Salh",
    "transliterate",
    "transliterator"
  ],
  [
    "فاطمة مرشود",
    "Fatima Mrshwd",
    "transliterate",
    "transliterator"
  ],
  [
    "فاطمه ذاكر البحيري",
    "Fatima Dhakr Al-Bhyry",
    "transliterate",
    "transliterator"
  ],
  [
    "فراس",
    "Fras",
    "transliterate",
    "transliterator"
  ],
  [
    "فراس حرز",
    "Fras Hrz",
    "transliterate",
    "transliterator"
  ],
  [
    "فرسان نجد للضيافة والفنون الشعبية",
    "Frsan Ngd Lldyafa Walfnwn Al-Shabya",
    "transliterate",
    "transliterator"
  ],
  [
    "فريحة فارون",
    "Fryha Farwn",
    "transliterate",
    "transliterator"
  ],
  [
    "فلاح العتيبي",
    "Flah Al-Otaibi",
    "transliterate",
    "transliterator"
  ],
  [
    "فلاقة سالم الناجي",
    "Flaqa Salm Al-Nagy",
    "transliterate",
    "transliterator"
  ],
  [
    "فهد الجار الله",
    "Fahad Al-Gar Allah",
    "transliterate",
    "transliterator"
  ],
  [
    "فهد الدسم",
    "Fahad Al-Dsm",
    "transliterate",
    "transliterator"
  ],
  [
    "فهد الغيث",
    "Fahad Al-Ghyth",
    "transliterate",
    "transliterator"
  ],
  [
    "فهد الغيث شركة سواعد",
    "Fahad Al-Ghyth Shrka Swaad",
    "transliterate",
    "transliterator"
  ],
  [
    "فهدة الدوسري",
    "Fhda Al-Dwsry",
    "transliterate",
    "transliterator"
  ],
  [
    "فهر",
    "Fhr",
    "transliterate",
    "transliterator"
  ],
  [
    "فوزية",
    "Fwzya",
    "transliterate",
    "transliterator"
  ],
  [
    "فيصل التويجري",
    "Faisal Al-Twygry",
    "transliterate",
    "transliterator"
  ],
  [
    "فيصل الدخيل",
    "Faisal Al-Dkhyl",
    "transliterate",
    "transliterator"
  ],
  [
    "فيصل العازمي",
    "Faisal Al-Aazmy",
    "transliterate",
    "transliterator"
  ],
  [
    "فيصل العيسى",
    "Faisal Al-Issa",
    "transliterate",
    "transliterator"
  ],
  [
    "فيصل القحطاني",
    "Faisal Al-Qhtany",
    "transliterate",
    "transliterator"
  ],
  [
    "فيصل الهزاع",
    "Faisal Al-Hzaa",
    "transliterate",
    "transliterator"
  ],
  [
    "فيصل عبدالعزيز بن احمد الثقفي",
    "Faisal Abdalazyz Bin Ahmed Al-Thqfy",
    "transliterate",
    "transliterator"
  ],
  [
    "كريم فاروق",
    "Karim Farwq",
    "transliterate",
    "transliterator"
  ],
  [
    "لام لتأجير آلة أيس كريم",
    "Lam Ltagyr Aala Ays Karim",
    "transliterate",
    "transliterator"
  ],
  [
    "لامارا للاحتفالات والمؤتمرات والمعارض",
    "Lamara Llahtfalat Walmotmrat Walmaard",
    "transliterate",
    "transliterator"
  ],
  [
    "ليان الحربي",
    "Lyan Al-Hrby",
    "transliterate",
    "transliterator"
  ],
  [
    "ليلى",
    "Layla",
    "transliterate",
    "transliterator"
  ],
  [
    "لين مهنا",
    "Lyn Mhna",
    "transliterate",
    "transliterator"
  ],
  [
    "لينا",
    "Lyna",
    "transliterate",
    "transliterator"
  ],
  [
    "مأآب",
    "Maab",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة آرت شوت للدعاية والاعلان",
    "Mossa Aart Shwt Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة أصالة الضيافة للمناسبات",
    "Mossa Asala Al-Dyafa Llmnasbat",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة أصالة الضیافة للمناسبات",
    "Mossa Asala Al-Dafa Llmnasbat",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة أضواء الفن للفعاليات الترفيهية",
    "Mossa Adwa Al-Fn Llfaalyat Al-Trfyhya",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة أنتاج التجريد للانتاج الاعلاني",
    "Mossa Antag Al-Tgryd Llantag Al-Aalany",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة اربع الوان",
    "Mossa Arba Al-Wan",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة اركان لامعة",
    "Mossa Arkan Lamaa",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة اسرار الاحتراف للفعاليات الترفيهية",
    "Mossa Asrar Al-Ahtraf Llfaalyat Al-Trfyhya",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة البارحة للتجارة",
    "Mossa Al-Barha Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة البنفسجي المبدع",
    "Mossa Al-Bnfsgy Al-Mbda",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة التركيز الحقيقي لخدمات الاعمال",
    "Mossa Al-Trkyz Al-Hqyqy Lkhdmat Al-Aamal",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة الترويج الفني للدعاية والإعلان",
    "Mossa Al-Trwyg Al-Fny Lldaaya Walealan",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة الترويج الفني للدعاية والاعلان",
    "Mossa Al-Trwyg Al-Fny Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة التكييف الاقتصادي للتبريد والتكييف",
    "Mossa Al-Tkyyf Al-Aqtsady Lltbryd Waltkyyf",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة السلسلة",
    "Mossa Al-Slsla",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة العناية بالمنتج للتجارة",
    "Mossa Al-Anaya Balmntg Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة الملك خالد",
    "Mossa Al-Mlk Khaled",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة الناسخ العربي للدعاية والإعلان",
    "Mossa Al-Naskh Al-Arby Lldaaya Walealan",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة الهدايا الدعائية للتجارة",
    "Mossa Al-Hdaya Al-Daaeya Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة بدائل الإعمار للمقاولات",
    "Mossa Bdael Al-Eamar Llmqawlat",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة بلاي للترفيه",
    "Mossa Blay Lltrfyh",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة بندر حسين محمد عطافي",
    "Mossa Bndr Hussein Mohamed Atafy",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة تمور قوت للتجارة",
    "Mossa Tmwr Qwt Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة جاد الفن التجارية",
    "Mossa Gad Al-Fn Al-Tgarya",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة جهينة للديكور",
    "Mossa Ghyna Lldykwr",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة حزة طعام لتقديم الوجبات",
    "Mossa Hza Taam Ltqdym Al-Wgbat",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة درر اروي للحفلات",
    "Mossa Drr Arwy Llhflat",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة رباب علي محمد هزازي للدعاية",
    "Mossa Rbab Ali Mohamed Hzazy Lldaaya",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة ركن الشموخ للافراح والمناسبات",
    "Mossa Rkn Al-Shmwkh Llafrah Walmnasbat",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة زاوية الأعمال للزجاج",
    "Mossa Zawya Al-Aamal Llzgag",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة سعيد محمد بن صالح",
    "Mossa Saeed Mohamed Bin Salh",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة سفن آرت للإنتاج الإعلامي المرئي المسموع",
    "Mossa Sfn Aart Llentag Al-Ealamy Al-Mrey Al-Msmwa",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة سلطان عيسي السبيعي",
    "Mossa Sultan Aysy Al-Sbyay",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة سليمان الضبيعي",
    "Mossa Soliman Al-Dbyay",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة شامة للدعاية والاعلان",
    "Mossa Shama Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة عاصم عبدالكريم بن عبدالله الخضير التجارية",
    "Mossa Aasm Abdalkrym Bin Abdullah Al-Khdyr Al-Tgarya",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة عالم الاستراد للتجارة",
    "Mossa Aalm Al-Astrad Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة عالم الاستيراد للتجارة",
    "Mossa Aalm Al-Astyrad Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة علم الغذاء التجارية",
    "Mossa Alm Al-Ghdha Al-Tgarya",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة عنصر مضئ",
    "Mossa Ansr Mde",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة فكرة اولي ابيع المواد الغذائية",
    "Mossa Fkra Awly Abya Al-Mwad Al-Ghdhaeya",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة فن وضوء للإنتاج الإعلامي المرئي والمسموع",
    "Mossa Fn Wdw Llentag Al-Ealamy Al-Mrey Walmsmwa",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة قمة الجوهرة للتجارة",
    "Mossa Qma Al-Gwhra Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة مزلاج للانتاج الاعلامي المرئي والمسموع",
    "Mossa Mzlag Llantag Al-Aalamy Al-Mrey Walmsmwa",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة مسك",
    "Mossa Msk",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة مصطفي جميل للدعاية والاعلان",
    "Mossa Mostafa Gmyl Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة مي جمال الوكيل للتجارة",
    "Mossa My Gamal Al-Wkyl Lltgara",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة ناصر محمد السبيعي",
    "Mossa Nasser Mohamed Al-Sbyay",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة نجومنا للفنون",
    "Mossa Ngwmna Llfnwn",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة نقاء الاعلام للانتاج الفني",
    "Mossa Nqa Al-Aalam Llantag Al-Fny",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة نقاط الثلاث للتصوير الفوتغرافي",
    "Mossa Nqat Al-Thlath Lltswyr Al-Fwtghrafy",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسة نقلاء عبدالله للمياه والمشروبات",
    "Mossa Nqla Abdullah Llmyah Walmshrwbat",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤسسةرتيب لتنظيم الفعاليات",
    "Mossartyb Ltnzym Al-Faalyat",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤيد آل خاطر",
    "Moyd Aal Khatr",
    "transliterate",
    "transliterator"
  ],
  [
    "مؤيد عامر",
    "Moyd Aamr",
    "transliterate",
    "transliterator"
  ],
  [
    "ماجد الحجي",
    "Majed Al-Hgy",
    "transliterate",
    "transliterator"
  ],
  [
    "ماجد الحربي",
    "Majed Al-Hrby",
    "transliterate",
    "transliterator"
  ],
  [
    "مارس للإبداع",
    "Mars Llebdaa",
    "transliterate",
    "transliterator"
  ],
  [
    "ماريه قاسم",
    "Maryh Qasm",
    "transliterate",
    "transliterator"
  ],
  [
    "مازن",
    "Mazen",
    "transliterate",
    "transliterator"
  ],
  [
    "مازن العسرج",
    "Mazen Al-Asrg",
    "transliterate",
    "transliterator"
  ],
  [
    "مازن المسرج",
    "Mazen Al-Msrg",
    "transliterate",
    "transliterator"
  ],
  [
    "متعب الشمري",
    "Mtab Al-Shmry",
    "transliterate",
    "transliterator"
  ],
  [
    "متعب العقيلي",
    "Mtab Al-Aqyly",
    "transliterate",
    "transliterator"
  ],
  [
    "مجموعة الاصرار للعلاقات العامة و الاتصال",
    "Mgmwaa Al-Asrar Llalaqat Al-Aama W Al-Atsal",
    "transliterate",
    "transliterator"
  ],
  [
    "محزم",
    "Mhzm",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد",
    "Mohamed",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد الحربي",
    "Mohamed Al-Hrby",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد الحميضي",
    "Mohamed Al-Hmydy",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد الخليفه",
    "Mohamed Al-Khlyfh",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد الرقراق",
    "Mohamed Al-Rqraq",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد السعيد",
    "Mohamed El-Saeed",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد السماوي",
    "Mohamed Al-Smawy",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد الشعلان",
    "Mohamed Al-Shalan",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد الشهري",
    "Mohamed Al-Shhry",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد العبيكان",
    "Mohamed Al-Abykan",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد العمرو",
    "Mohamed Al-Amr",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد القحطاني",
    "Mohamed Al-Qhtany",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد المريبض",
    "Mohamed Al-Mrybd",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد المشيقحي",
    "Mohamed Al-Mshyqhy",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد المعوض",
    "Mohamed Al-Mawd",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد النجيم",
    "Mohamed Al-Ngym",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد الهويميل",
    "Mohamed Al-Hwymyl",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد جالول",
    "Mohamed Galwl",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد صالح عبدالقادر",
    "Mohamed Salh Abdalqadr",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد صلاح",
    "Mohamed Salah",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد عالالله",
    "Mohamed Aalallh",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد فرحان",
    "Mohamed Frhan",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد فهد بن هويمل",
    "Mohamed Fahad Bin Hwyml",
    "transliterate",
    "transliterator"
  ],
  [
    "محمد ناصر",
    "Mohamed Nasser",
    "transliterate",
    "transliterator"
  ],
  [
    "محمود",
    "Mahmoud",
    "transliterate",
    "transliterator"
  ],
  [
    "مذهلة",
    "Mdhhla",
    "transliterate",
    "transliterator"
  ],
  [
    "مرام الشاوي",
    "Mram Al-Shawy",
    "transliterate",
    "transliterator"
  ],
  [
    "مرام الصنيع",
    "Mram Al-Snya",
    "transliterate",
    "transliterator"
  ],
  [
    "مركز الملك سلمان لأبحاث الإعاقة",
    "Mrkz Al-Mlk Salman Labhath Al-Eaaqa",
    "transliterate",
    "transliterator"
  ],
  [
    "مروان",
    "Marwan",
    "transliterate",
    "transliterator"
  ],
  [
    "مصطفى الجنازي",
    "Mostafa Al-Gnazy",
    "transliterate",
    "transliterator"
  ],
  [
    "مصطفى الصالح",
    "Mostafa Al-Salh",
    "transliterate",
    "transliterator"
  ],
  [
    "مصعب",
    "Msab",
    "transliterate",
    "transliterator"
  ],
  [
    "مضاوي الأحمد",
    "Mdawy Al-Ahmed",
    "transliterate",
    "transliterator"
  ],
  [
    "مطارات الدمام",
    "Mtarat Al-Dmam",
    "transliterate",
    "transliterator"
  ],
  [
    "مطعم توباز لصاحبه سمير عبد العزيز ابراهيم المحيش",
    "Mtam Twbaz Lsahbh Samir Abdel Aziz Ibrahim Al-Mhysh",
    "transliterate",
    "transliterator"
  ],
  [
    "مطعم ليست لتقديم الوجبات",
    "Mtam Lyst Ltqdym Al-Wgbat",
    "transliterate",
    "transliterator"
  ],
  [
    "معاذ القصير",
    "Maadh Al-Qsyr",
    "transliterate",
    "transliterator"
  ],
  [
    "معين عبد الحميد",
    "Mayn Abdel Al-Hmyd",
    "transliterate",
    "transliterator"
  ],
  [
    "معين عبدالحميد الدين",
    "Mayn Abdalhmyd El-Din",
    "transliterate",
    "transliterator"
  ],
  [
    "مكتب التصنيف للخدمات التجارية",
    "Mktb Al-Tsnyf Llkhdmat Al-Tgarya",
    "transliterate",
    "transliterator"
  ],
  [
    "مكتب عبدالرحمن الشدوخي محاسبون ومراجعون قانونيون",
    "Mktb Abdalrhmn Al-Shdwkhy Mhasbwn Wmragawn Qanwnywn",
    "transliterate",
    "transliterator"
  ],
  [
    "مكتب محمد اليزيدي للمحاماة",
    "Mktb Mohamed Al-Yzydy Llmhamaa",
    "transliterate",
    "transliterator"
  ],
  [
    "ممدوح الشمري",
    "Mmdwh Al-Shmry",
    "transliterate",
    "transliterator"
  ],
  [
    "منال الحميدان",
    "Mnal Al-Hmydan",
    "transliterate",
    "transliterator"
  ],
  [
    "منال القاسم",
    "Mnal Al-Qasm",
    "transliterate",
    "transliterator"
  ],
  [
    "منال بن دايل",
    "Mnal Bin Dayl",
    "transliterate",
    "transliterator"
  ],
  [
    "منصور الحميد",
    "Mansour Al-Hmyd",
    "transliterate",
    "transliterator"
  ],
  [
    "منير الديجاني",
    "Mounir Al-Dygany",
    "transliterate",
    "transliterator"
  ],
  [
    "منيرة الجابر",
    "Mnyra Al-Gabr",
    "transliterate",
    "transliterator"
  ],
  [
    "منيرة الفارس",
    "Mnyra Al-Fares",
    "transliterate",
    "transliterator"
  ],
  [
    "موسئ العتيبي",
    "Mwse Al-Otaibi",
    "transliterate",
    "transliterator"
  ],
  [
    "موهد إقبال موهد ياسين",
    "Mwhd Eqbal Mwhd Yasyn",
    "transliterate",
    "transliterator"
  ],
  [
    "مي الريس",
    "My Al-Rys",
    "transliterate",
    "transliterator"
  ],
  [
    "نايف باسيوني",
    "Nayf Basywny",
    "transliterate",
    "transliterator"
  ],
  [
    "نجلا الرشيدي",
    "Ngla Al-Rshydy",
    "transliterate",
    "transliterator"
  ],
  [
    "نجلا العتيبي",
    "Ngla Al-Otaibi",
    "transliterate",
    "transliterator"
  ],
  [
    "نجلا الفهيد",
    "Ngla Al-Fhyd",
    "transliterate",
    "transliterator"
  ],
  [
    "نجلاء",
    "Ngla",
    "transliterate",
    "transliterator"
  ],
  [
    "نجلاء الشلهوب",
    "Ngla Al-Shlhwb",
    "transliterate",
    "transliterator"
  ],
  [
    "نجود السويط",
    "Ngwd Al-Swyt",
    "transliterate",
    "transliterator"
  ],
  [
    "ندي السبيعي",
    "Ndy Al-Sbyay",
    "transliterate",
    "transliterator"
  ],
  [
    "نواف الجريوي",
    "Nwaf Al-Grywy",
    "transliterate",
    "transliterator"
  ],
  [
    "نواف باوزير",
    "Nwaf Bawzyr",
    "transliterate",
    "transliterator"
  ],
  [
    "نورة البوي",
    "Nwra Al-Bwy",
    "transliterate",
    "transliterator"
  ],
  [
    "نورة الشيباني",
    "Nwra Al-Shybany",
    "transliterate",
    "transliterator"
  ],
  [
    "نورة العجمي",
    "Nwra Al-Agmy",
    "transliterate",
    "transliterator"
  ],
  [
    "نورة المسلم",
    "Nwra Al-Mslm",
    "transliterate",
    "transliterator"
  ],
  [
    "نورة بنجابي",
    "Nwra Bngaby",
    "transliterate",
    "transliterator"
  ],
  [
    "نوسى نصار",
    "Nwsa Nsar",
    "transliterate",
    "transliterator"
  ],
  [
    "نوف العصيمي",
    "Nwf Al-Asymy",
    "transliterate",
    "transliterator"
  ],
  [
    "هادي",
    "Hady",
    "transliterate",
    "transliterator"
  ],
  [
    "هاني جمعه",
    "Hani Gmah",
    "transliterate",
    "transliterator"
  ],
  [
    "هديل ابو عوف",
    "Hdyl Abw Awf",
    "transliterate",
    "transliterator"
  ],
  [
    "همام",
    "Hmam",
    "transliterate",
    "transliterator"
  ],
  [
    "هيفاء",
    "Hyfa",
    "transliterate",
    "transliterator"
  ],
  [
    "هيلة العويرضي",
    "Hyla Al-Awyrdy",
    "transliterate",
    "transliterator"
  ],
  [
    "وائل عبد الخالق",
    "Wael Abdel Al-Khalq",
    "transliterate",
    "transliterator"
  ],
  [
    "وجدان",
    "Wgdan",
    "transliterate",
    "transliterator"
  ],
  [
    "وديع شمه",
    "Wdya Shmh",
    "transliterate",
    "transliterator"
  ],
  [
    "ورشة عبد الكريم ابراهيم عبدالله الثميري",
    "Wrsha Abdel Karim Ibrahim Abdullah Al-Thmyry",
    "transliterate",
    "transliterator"
  ],
  [
    "وزارة الاتصالات وتقنية المعلومات",
    "Wzara Al-Atsalat Wtqnya Al-Malwmat",
    "transliterate",
    "transliterator"
  ],
  [
    "وزارة الاستثمار",
    "Wzara Al-Astthmar",
    "transliterate",
    "transliterator"
  ],
  [
    "وزارة البلديات والإسكان",
    "Wzara Al-Bldyat Waleskan",
    "transliterate",
    "transliterator"
  ],
  [
    "وزارة الثقافة",
    "Wzara Al-Thqafa",
    "transliterate",
    "transliterator"
  ],
  [
    "وزارة الموارد البشرية والتنمية الاجتماعية",
    "Wzara Al-Mward Al-Bshrya Waltnmya Al-Agtmaaya",
    "transliterate",
    "transliterator"
  ],
  [
    "وسيم",
    "Wsym",
    "transliterate",
    "transliterator"
  ],
  [
    "وسيم فياض",
    "Wsym Fyad",
    "transliterate",
    "transliterator"
  ],
  [
    "وعد المبايع",
    "Wad Al-Mbaya",
    "transliterate",
    "transliterator"
  ],
  [
    "وكالة",
    "Wkala",
    "transliterate",
    "transliterator"
  ],
  [
    "وكالة صيت كوم للدعاية والاعلان",
    "Wkala Syt Kwm Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "وكاله سواحل الغربيه للدعاية والاعلان",
    "Wkalh Swahl Al-Ghrbyh Lldaaya Walaalan",
    "transliterate",
    "transliterator"
  ],
  [
    "وليد",
    "Walid",
    "transliterate",
    "transliterator"
  ],
  [
    "وليد بركات",
    "Walid Brkat",
    "transliterate",
    "transliterator"
  ],
  [
    "يحيى حميد الدين",
    "Yehia Hmyd El-Din",
    "transliterate",
    "transliterator"
  ],
  [
    "‏مكتب بسام علي الظبي محاسبون قانونين",
    "Mktb Bsam Ali Al-Zby Mhasbwn Qanwnyn",
    "transliterate",
    "transliterator"
  ],
  [
    "الرياض",
    "Riyadh",
    "translate",
    "glossary"
  ],
  [
    "جدة",
    "Jeddah",
    "translate",
    "glossary"
  ],
  [
    "شركة حواس المعرفة للتجارة المحدودة",
    "Hawas Al Ma'rifa Trading Co. Ltd.",
    "translate",
    "glossary"
  ],
  [
    "(تفعيل كود ديمو دي في معمل الاحساء)",
    "(Activate the demo code in Al-Ahsa laboratory)",
    "translate",
    "googletrans"
  ],
  [
    "(شركة التوكيل ساسا (الملح",
    "Sassa agency company (salt).",
    "translate",
    "googletrans"
  ],
  [
    ",6944 ميسره العبسي, المصيف 2503",
    ",6944 Maysara Al-Absi, Al-Masif 2503",
    "translate",
    "googletrans"
  ],
  [
    "1/2 مليون",
    "1/2 million",
    "translate",
    "googletrans"
  ],
  [
    "24أخبار",
    "24News",
    "translate",
    "googletrans"
  ],
  [
    "24أخبار\nمنشور على منصه X",
    "24 News\nPublished on X platform",
    "translate",
    "googletrans"
  ],
  [
    "7035 العليا - حي الياسمين رقم الوحدة: 2 الرياض 13325 - 2825",
    "7035 Olaya - Al Yasmeen District Unit Number: 2 Riyadh 13325 - 2825",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC | حروف اشتراكات *1791 | USD 10 | Txn 31101683",
    "ANTHROPIC | Subscription letters *1791 | USD 10 | Txn 31101683",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC | حروف اشتراكات *1791 | USD 20 | Txn 31097632",
    "ANTHROPIC | Subscription letters *1791 | USD 20 | Txn 31097632",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | حروف اشتراكات *1791 | USD 115 | Txn 31176227",
    "ANTHROPIC* CLAUDE SUB | Subscription letters *1791 | USD 115 | Txn 31176227",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 133.6 | Txn 31253507",
    "ANTHROPIC* CLAUDE TEAM | Subscription letters *1791 | USD 133.6 | Txn 31253507",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 148.71 | Txn 31136783",
    "ANTHROPIC* CLAUDE TEAM | Subscription letters *1791 | USD 148.71 | Txn 31136783",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 152.07 | Txn 31114735",
    "ANTHROPIC* CLAUDE TEAM | Subscription letters *1791 | USD 152.07 | Txn 31114735",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 153.89 | Txn 31101684",
    "ANTHROPIC* CLAUDE TEAM | Subscription letters *1791 | USD 153.89 | Txn 31101684",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 160.39 | Txn 31060003",
    "ANTHROPIC* CLAUDE TEAM | Subscription letters *1791 | USD 160.39 | Txn 31060003",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 160.39 | Txn 31060004",
    "ANTHROPIC* CLAUDE TEAM | Subscription letters *1791 | USD 160.39 | Txn 31060004",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 269.61 | Txn 31243279",
    "ANTHROPIC* CLAUDE TEAM | Subscription letters *1791 | USD 269.61 | Txn 31243279",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 343.42 | Txn 30985050",
    "ANTHROPIC* CLAUDE TEAM | Subscription letters *1791 | USD 343.42 | Txn 30985050",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC: CLAUDE TEAM | حروف اشتراكات *1791 | USD 1200 | Txn 30510923",
    "ANTHROPIC: CLAUDE TEAM | Subscription letters *1791 | USD 1200 | Txn 30510923",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nالدعم الفني لإدارة الحساب وإعداد الخطط\nوالتقارير لمدة عام",
    "Account Management\nTechnical support for account management and plan preparation\nAnd reports for a year",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nتوثيق حساب لينكدين",
    "Account Management\nLinkedIn account verification",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nدليل رقمي شامل متعدد اللغات",
    "Account Management\nA comprehensive multilingual digital guide",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nعمولة بيع ترسية مشروع المركزالوطني",
    "Account Management\nCommission for the sale of the award of the National Center project",
    "translate",
    "googletrans"
  ],
  [
    "Airline & Hotel\nغرفة ديلوكس 5 أيام",
    "Airline & Hotel\nDeluxe Room 5 days",
    "translate",
    "googletrans"
  ],
  [
    "Biban24 | بيبان24 & CODE MEET AND GREET",
    "Biban24 | Biban24 & CODE MEET AND GREET",
    "translate",
    "googletrans"
  ],
  [
    "Both\nغرامة علي bouth",
    "Both\nFine for both",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nفطور رمضان",
    "Buffet Expenses\nRamadan breakfast",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nمشتريات بوفية للمكتب",
    "Buffet Expenses\nBuffet purchases for the office",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nمصاريف بوفيه للمكتب",
    "Buffet Expenses\nBuffet expenses for the office",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nمصاريف للبوفية",
    "Buffet Expenses\nBuffet expenses",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nهدايا رمضان",
    "Buffet Expenses\nRamadan gifts",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nوجبات ترفيه",
    "Buffet Expenses\nEntertainment meals",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nالبتول",
    "Business Trip\nThe virgin",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nتذاكر طيران",
    "Business Trip\nAirline tickets",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nحجز طيران هادي زيدان من جده الي الرياض",
    "Business Trip\nHadi Zidane flight reservation from Jeddah to Riyadh",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nرحلة سفر البتول لسنغافورة",
    "Business Trip\nBatoul's travel trip to Singapore",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nرحلة سفر فارس الي البحرين",
    "Business Trip\nFares travel trip to Bahrain",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nرحلة سفر لضيوف الرحمن في جدة لمؤتمر الحج",
    "Business Trip\nA travel trip for the guests of God in Jeddah for the Hajj conference",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nرحلة سفر للمغرب لسلطان وفارس",
    "Business Trip\nA travel trip to Morocco for a sultan and a knight",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nعبير",
    "Business Trip\nAbeer",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nنفقات السفر ومهمات العمل",
    "Business Trip\nTravel expenses and work errands",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nيوسف المطيري",
    "Business Trip\nYoussef Al-Mutairi",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 10.42 | Txn 31253508",
    "CLICKUP | Subscription letters *1791 | USD 10.42 | Txn 31253508",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 10.65 | Txn 30994438",
    "CLICKUP | Subscription letters *1791 | USD 10.65 | Txn 30994438",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 11.65 | Txn 30964542",
    "CLICKUP | Subscription letters *1791 | USD 11.65 | Txn 30964542",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 12.57 | Txn 30985051",
    "CLICKUP | Subscription letters *1791 | USD 12.57 | Txn 30985051",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 14.57 | Txn 31075697",
    "CLICKUP | Subscription letters *1791 | USD 14.57 | Txn 31075697",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 14.71 | Txn 30795302",
    "CLICKUP | Subscription letters *1791 | USD 14.71 | Txn 30795302",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 15.94 | Txn 30934620",
    "CLICKUP | Subscription letters *1791 | USD 15.94 | Txn 30934620",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 17.77 | Txn 30919498",
    "CLICKUP | Subscription letters *1791 | USD 17.77 | Txn 30919498",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 18.66 | Txn 31049800",
    "CLICKUP | Subscription letters *1791 | USD 18.66 | Txn 31049800",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 2.9 | Txn 31006079",
    "CLICKUP | Subscription letters *1791 | USD 2.9 | Txn 31006079",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 22.8 | Txn 30675393",
    "CLICKUP | Subscription letters *1791 | USD 22.8 | Txn 30675393",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 24 | Txn 30697809",
    "CLICKUP | Subscription letters *1791 | USD 24 | Txn 30697809",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 3.17 | Txn 30736110",
    "CLICKUP | Subscription letters *1791 | USD 3.17 | Txn 30736110",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 5.33 | Txn 31105821",
    "CLICKUP | Subscription letters *1791 | USD 5.33 | Txn 31105821",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 6.13 | Txn 30964543",
    "CLICKUP | Subscription letters *1791 | USD 6.13 | Txn 30964543",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 817 | Txn 31049799",
    "CLICKUP | Subscription letters *1791 | USD 817 | Txn 31049799",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 838 | Txn 30627955",
    "CLICKUP | Subscription letters *1791 | USD 838 | Txn 30627955",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 876 | Txn 30483718",
    "CLICKUP | Subscription letters *1791 | USD 876 | Txn 30483718",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 90 | Txn 31054744",
    "CLICKUP | Subscription letters *1791 | USD 90 | Txn 31054744",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 947 | Txn 31177750",
    "CLICKUP | Subscription letters *1791 | USD 947 | Txn 31177750",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 955 | Txn 30755281",
    "CLICKUP | Subscription letters *1791 | USD 955 | Txn 30755281",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 955 | Txn 30911514",
    "CLICKUP | Subscription letters *1791 | USD 955 | Txn 30911514",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 60.843 | Txn 31269172",
    "CONTABO* PAYMENT | Guests of the Most Merciful *7783 | SAR 60.843 | Txn 31269172",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 62.052 | Txn 30844808",
    "CONTABO* PAYMENT | Guests of the Most Merciful *7783 | SAR 62.052 | Txn 30844808",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 62.173 | Txn 30699047",
    "CONTABO* PAYMENT | Guests of the Most Merciful *7783 | SAR 62.173 | Txn 30699047",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 62.29 | Txn 31121334",
    "CONTABO* PAYMENT | Guests of the Most Merciful *7783 | SAR 62.29 | Txn 31121334",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 63.267 | Txn 30986192",
    "CONTABO* PAYMENT | Guests of the Most Merciful *7783 | SAR 63.267 | Txn 30986192",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\n- إعداد الفكرة الإبداعية للحملة بما يتناسب مع هوية العميل واليوم الوطني.\n- تطوير الشعارات والرسائل الإعلانية (Slogans, Taglines).\n- إدارة المشروع بشكل متكامل من خلال جدولة المهام ومتابعة مراحل التنفيذ.\n- التنسيق المباشر بين فريق الإبداع، الترويج، والعميل لضمان انسجام الجهود.\n- إنشاء رقم واتساب مخصص للحملة وإدارته ليكون قناة رئيسية للتفاعل مع الجمهور (استقبال الرسائل، الردود، المتابعة، والربط مع باقي أنشطة الحملة).",
    "CampaignManagement\n- Preparing the creative idea for the campaign in accordance with the client’s identity and the National Day.\n- Developing slogans and advertising messages (Slogans, Taglines).\n- Integrated project management through scheduling tasks and following up on implementation stages.\n- Direct coordination between the creative, merchandising, and client teams to ensure consistent efforts.\n- Create a dedicated WhatsApp number for the campaign and manage it to be a main channel for interaction with the audience (receiving messages, responses, following up, and linking with the rest of the campaign activities).",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nإدارة وتنفيذ الحملات الإعلامية",
    "CampaignManagement\nManaging and implementing media campaigns",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nادارة الحملات الترويجية",
    "Campaign Management\nManaging promotional campaigns",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nادارة حملات اعلانية شهريا",
    "Campaign Management\nManaging monthly advertising campaigns",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nادارة حملة اعلانية علي موقع التواصل الاجتماعي عدد 1 شهر",
    "Campaign Management\nManaging an advertising campaign on social media sites 1 per month",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nتقديم وتنفيذ أفكار إبداعية للحملات التسويقية",
    "Campaign Management\nProviding and implementing creative ideas for marketing campaigns",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report\nاشتراك اداه رصد لاعلانات لمدة شهرين من تاريخ 15 سبتمير 2025 الي 15 نوفمبر 2025",
    "Campaign Report/ Final Report\nSubscription to a monitoring tool for advertisements for two months from the date 15 September 2025 to 15 November 2025",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report\nاصدار نسخة من التقرير باللغة الانجليزية\n- ترجمة محتوى التقرير من اللغة العربية\n- تحرير وتصميم تقرير شامل عن الفعالية\n- مقاس (20*26) وبما لا يتجاوز 300 صفحة.",
    "Campaign Report/ Final Report\nIssuing a copy of the report in English\n- Translating the report content from Arabic\n- Editing and designing a comprehensive report on the event\n- Size (20*26) and not exceeding 300 pages.",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report\nتقرير تحليل الفجوات المعرفية لدى الزوار",
    "Campaign Report/ Final Report\nVisitors’ knowledge gap analysis report",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report\nتقرير تحليلي شامل لقياس أداء الحملة من حيث الوصول، التفاعل، والمخرجات الرقمية مع إبراز نقاط القوة وفرص التحسين",
    "Campaign Report/ Final Report\nA comprehensive analytical report to measure the campaign’s performance in terms of reach, interaction, and digital outputs, highlighting strengths and opportunities for improvement",
    "translate",
    "googletrans"
  ],
  [
    "Catreing (saudi coffee, chocolate,water,dates)\nBiban24 | بيبان24",
    "Catering (saudi coffee, chocolate, water, dates)\nBiban24 | Biban 24",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nأعاشة",
    "Catering\nSubsistence",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nتحدي التقنية اللوجستية",
    "Catering\nLogistics technology challenge",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nزيارة رئيس جامعة الملك فهد للبترول والمعادن",
    "Catering\nVisit of the President of King Fahd University of Petroleum and Minerals",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nضيافة",
    "Catering\nHospitality",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nضيافة الفعاليات",
    "Catering\nEvent hosting",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nمتصاريف ضيافة",
    "Catering\nHospitality expenses",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nهاكثون حائل",
    "Catering\nHail Hackathon",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nيوم العروض تحدي التقنية اللوجستية",
    "Catering\nDemo Day Logistics Technology Challenge",
    "translate",
    "googletrans"
  ],
  [
    "Catreng ديوانية كود\nضيافة 40 شخص",
    "Catering Diwaniyah Code\nHospitality 40 person",
    "translate",
    "googletrans"
  ],
  [
    "Catreng ضيافه 100 شخص رواد الألعاب السعودية",
    "Catering Hospitality 100 Person Pioneers of Saudi Games",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nقهوجي",
    "Coffee Guest\nMy coffee",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nقهوجي( تمر، شوكلاته)",
    "Coffee Guest\nQahwaji (dates, chocolate)",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nكوفي بريك وغداء لعدد 35 شخص",
    "Coffee Guest\nCoffee break and lunch for 35 people",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nكوفي بريك وغداء لعدد 70 شخص",
    "Coffee Guest\nCoffee break and lunch for 70 people",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest قهوجي وتمر\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة",
    "Coffee Guest My coffee and dates\nOpening ceremony of the expansion project at the Code Center with the meeting\nof the agency",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest قهوجي وتمر\nديوانية كود",
    "Coffee Guest My coffee and dates\nDiwaniyah Code",
    "translate",
    "googletrans"
  ],
  [
    "Commission Sales\nعمولة مبيعات مشروع مركز الاعمال",
    "Commission Sales\nBusiness center project sales commission",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\n\"كتابة محتوى بلوق لشهر يناير عربي وانقليزي بمعدل ٠.٥٠ ريال للكلمة + كتابة اختبار شهر يناير\nقيمة الفاتورة 837 ريال\"",
    "Content Social Media\n“Writing blog content for the month of January in Arabic and English at a rate of ٠.٥٠ riyals per word + writing a test for the month of January.”\nInvoice value 837 SAR",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nالشهر الاول من انشاء المحتوي الفني (Sep)",
    "Content Social Media\nThe first month of creating the technical content (Sep)",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nالشهر الرابع من انشاء المحتوي الفني",
    "Content Social Media\nThe fourth month of creating artistic content",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nبناء وتطوير المحتوي لجميع قنوات ومنصات التواصل الاجتماعي الخاصة بالبرنامج ونشرها ب8 لغات رئيسية",
    "Content Social Media\nBuilding and developing content for all of the program’s social media channels and platforms and publishing it in 8 major languages",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nتطوير خطة محتوى شهرية متنوعة ومصممة خصيصًا لمنصة لينكدإن.",
    "Content Social Media\nDevelop a diverse monthly content plan tailored to the LinkedIn platform.",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nمحتوى مواقع التواصل الاجتماعي",
    "Content Social Media\nSocial media content",
    "translate",
    "googletrans"
  ],
  [
    "Content writting\nكتابة محتوي +تصاميم ابداعية\nفاتورة July",
    "Contentwriting\nContent writing + creative designs\nJuly invoice",
    "translate",
    "googletrans"
  ],
  [
    "Copywriters\nكتابة محتوى",
    "Copywriters\nWriting content",
    "translate",
    "googletrans"
  ],
  [
    "Copywriters\nكتابة محتوي",
    "Copywriters\nWriting content",
    "translate",
    "googletrans"
  ],
  [
    "Copywriters\nكتابة محتوي لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "Copywriters\nWriting content for projects in the year 2023\nAnd the shot is from the era of Fares in 2025",
    "translate",
    "googletrans"
  ],
  [
    "Coupons\nفاعليات ليوم المراه",
    "Coupons\nWomen's Day activities",
    "translate",
    "googletrans"
  ],
  [
    "Creative Implemented\nرسم تسوري بورد لحملة منصة الأعمال للتوجه الإبداعي المعتمد، بتكلفة ٣٠٠ دولار وهي ١٥ فريم كل فريم ٢٠ دولار",
    "Creative Implemented\nBoard fee for the business platform campaign for the approved creative direction, at a cost of $٣٠٠, which is $١٥ frame, each frame is $٢٠",
    "translate",
    "googletrans"
  ],
  [
    "Creative Implemented\nفني ابداع لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "Creative Implemented\nCreativity technician for projects in the year 2023\nAnd the shot is from the era of Fares in 2025",
    "translate",
    "googletrans"
  ],
  [
    "Creative Implemented\nكتابة محتوى + تصاميم منشورات مواقع",
    "Creative Implemented\nContent writing + website publication designs",
    "translate",
    "googletrans"
  ],
  [
    "DASHLANE U* DASHLANE P | حروف اشتراكات *1791 | USD 37.49 | Txn 30633117",
    "DASHLANE U* DASHLANE P | Subscription letters *1791 | USD 37.49 | Txn 30633117",
    "translate",
    "googletrans"
  ],
  [
    "DASHLANE U* DASHLANE P | حروف اشتراكات *1791 | USD 64.99 | Txn 30595182",
    "DASHLANE U* DASHLANE P | Subscription letters *1791 | USD 64.99 | Txn 30595182",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 65.2 | Txn 31152260",
    "DIGITALOCEAN.COM | Subscription letters *1791 | USD 65.2 | Txn 31152260",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 74.98 | Txn 30599374",
    "DIGITALOCEAN.COM | Subscription letters *1791 | USD 74.98 | Txn 30599374",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 74.98 | Txn 30730246",
    "DIGITALOCEAN.COM | Subscription letters *1791 | USD 74.98 | Txn 30730246",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 74.98 | Txn 30882547",
    "DIGITALOCEAN.COM | Subscription letters *1791 | USD 74.98 | Txn 30882547",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 74.98 | Txn 31049798",
    "DIGITALOCEAN.COM | Subscription letters *1791 | USD 74.98 | Txn 31049798",
    "translate",
    "googletrans"
  ],
  [
    "Daily Monitoring Report\nتقارير رصد يومية عبر منصة اكس تتضمن متابعة وتحليل المحتوى المنشور وقياس التفاعل المرتبط بالحسابات والمواضيع ذات الصلة.",
    "Daily Monitoring Report\nDaily monitoring reports via the X platform include monitoring and analyzing published content and measuring interaction related to relevant accounts and topics.",
    "translate",
    "googletrans"
  ],
  [
    "Delivery\nرواد الألعاب نوفمبر",
    "Delivery\nGaming Pioneers November",
    "translate",
    "googletrans"
  ],
  [
    "Design\nمودرد ديكوارات للمكتب",
    "Design\nModern decorations for the office",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\nإعداد المحتوى من الملفات الخاصة بالمشروع وتصميم التقرير\nيشمل التقرير\nملخص المبادرة والبرامج\nبرنامج حاضنة محطتك\nبرنامج سفراء النقل\nالحفل الختامي",
    "Design Implement\nPreparing content from project files and designing the report\nIncludes report\nSummary of the initiative and programs\nYour station incubator program\nTransportation Ambassadors Program\nClosing ceremony",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\nإعداد وتصميم ملخص تنفيذي\n- مقاس (20*20) وبما لا يتجاوز 20 صفحة باللغة العربية و اللغة الانجليزية",
    "Design Implement\nPreparing and designing an executive summary\n- Size (20*20) and not exceeding 20 page in Arabic and English",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\nتكلفة تصميم 3D لمشروع تقديم العروض الحكومية الخاصة بوزارة الإستثمار",
    "Design Implement\nThe cost of 3D design for the Ministry of Investment’s government bidding project",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\nتنصيص وتحرير وتصميم تقرير الفعالية\n- تنصيص وصياغة جميع محتوى المنتدى\n- تحرير وتصميم تقرير شامل عن المنتدى باللغة العربية\n- مقاس (20*26) وبما لا يتجاوز 300 صفحة.",
    "Design Implement\nText, editing and design of the event report\n- Text and drafting of all forum content\n- Editing and designing a comprehensive report on the forum in Arabic\n- Size (20*26) and not exceeding 300 pages.",
    "translate",
    "googletrans"
  ],
  [
    "Design Social Media\nDesign لمشاريع في سنة 2023",
    "Design Social Media\nDesign for projects in the year 2023",
    "translate",
    "googletrans"
  ],
  [
    "Design Social Media\nمحتوي وتصميم مواقع التواصل الاجتماعي شهري",
    "Design Social Media\nMonthly social media content and design",
    "translate",
    "googletrans"
  ],
  [
    "Design and execution of the Booth\nBiban24 | بيبان24",
    "Design and execution of the Booth\nBiban24 | Biban24",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nأعمال الشراء الخاصة بالمساحات الإعلانية في وسائل التواصل الإجتماعي والمنشورات المدفوعة لمدة 12 شهر (الترويج)",
    "Digital Marketing\nProcurement work for social media advertising space and paid posts for 12 month (promotion)",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nإعداد وتنفيذ الإعلانات الخارجية",
    "Digital Marketing\nPreparing and implementing external advertisements",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالترويج",
    "Digital Marketing\nPromotion",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالترويج لاثر رؤية المملكة في منظومة خدمة ضيوف الرحمن والمشاريع والمبادرات",
    "Digital Marketing\nPromoting the impact of the Kingdom’s vision on the system of serving the guests of God, projects and initiatives",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز اثر رؤية 2030",
    "Digital Marketing\nPromoting campaigns and communication products to reach the target international audience to highlight the impact of the 2030 vision",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالنشر عبر مؤسسة اعلامية دولية",
    "Digital Marketing\nPublishing through an international media organization",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالنشرعن طريق الحسابات المؤثرة في منصات التواصل الاجتماعي",
    "Digital Marketing\nPublishing through influential accounts on social media platforms",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nشحت الحسابات",
    "Digital Marketing\nAccounts are scarce",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nشحن حسابات الترويج",
    "Digital Marketing\nRecharge promotion accounts",
    "translate",
    "googletrans"
  ],
  [
    "Dues & Subscriptions\nالاشتراك والإدارة لأداة الرصد والتحليل ترصد عن أهم الأخبار المتداول في المنظومة",
    "Dues & Subscriptions\nSubscription and management of the monitoring and analysis tool that monitors the most important news circulating in the system",
    "translate",
    "googletrans"
  ],
  [
    "E-invoice\nالربط مع هيئة الزكاة والدخل (ZATCA)",
    "E-invoice\nLinkage with the Zakat and Tax Authority (ZATCA)",
    "translate",
    "googletrans"
  ],
  [
    "ENVATO | مؤتمر الابتكار *6502 | USD 33 | Txn 31030058",
    "ENVATO | Innovation Conference *6502 | USD 33 | Txn 31030058",
    "translate",
    "googletrans"
  ],
  [
    "ENVATO | مؤتمر الابتكار *6502 | USD 33 | Txn 31161395",
    "ENVATO | Innovation Conference *6502 | USD 33 | Txn 31161395",
    "translate",
    "googletrans"
  ],
  [
    "Equipment\nعصارة براون",
    "Equipment\nBrown juicer",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\n.)الخدمات اللوجستية و تشمل: (شحن-تغليف-رسوم-جمارك-توصيل",
    "Event organization\n.) Logistics services include: (shipping - packaging - fees - customs - delivery.)",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nإدارة وتنفيذ الفعاليات الخاصة بالبرامج والمشاريع بعدد زوار 150 زائر لمدة ما بين 1 إلى 3 أيام",
    "Event organization\nManaging and implementing events for programs and projects with the number of visitors 150 visitors for a period between 1 to 3 days",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nإدارة وتنفيذ الفعاليات الخاصة بالبرامج والمشاريع بعدد زوار 150 زائر لمدة ما بين 1 إلى 3 أيام فعالية",
    "Event organization\nManaging and implementing events for programs and projects with the number of 150 visitors for a period between 1 to 3 event days.",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاختام",
    "Event organization\nSeals",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاستئجار حافلة ليوم واحد",
    "Event organization\nRent a bus for a day",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاضاءات الاطلاق للمسرح",
    "Event organization\nStage lighting",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاضاءات المتحدثين للمسرح",
    "Event organization\nSpeaker lighting for the stage",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاضافة الايقونات بقوائم المطاعم وتعديلها",
    "Event organization\nAdding and modifying icons in restaurant menus",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاعلام ريشة",
    "Event organization\nFeather flags",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاعلام صغيرة",
    "Event organization\nSmall flags",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاعلان ترويجي لمؤتمر مستقبل الطيران اعلان في شاشات معرض دبيلمؤتمر مستقبل الطيران",
    "Event organization\nA promotional advertisement for the Future of Aviation Conference. An advertisement on the screens of the Dubai Exhibition, the Future of Aviation Conference",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nباجات تسجيل لدخول المعرض",
    "Event organization\nRegistration cards to enter the exhibition",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبطاقات تعريف",
    "Event organization\nIdentification cards",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبناء جناح الشركات الناشئة",
    "Event organization\nBuilding a startup pavilion",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبناء جناح باب التمكين",
    "Event organization\nBuilding the Bab Al-Tamkeen pavilion",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبوث الشركات الناشئة: مكون من طابق واحد مقاسكلي 11* 3 متر مع شاشات\n.تليفزيون",
    "Event organization\nStart-up Booth: One-storey full size 11* 3 meters with screens\nTV",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبوث باب التمكين: مقاسكلي 5 * 3 متر مع شاشات كبيرة وشاشة تفاعلية",
    "Event organization\nEnablement Door Booth: Full Size 5 * 3 Meter with Large Screens and Interactive Screen",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبوكس جلدي\n.حسب التصاميم المعتمدة",
    "Event organization\nLeather box\nAccording to approved designs",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتاشيرة للبتول للسفر",
    "Event organization\nVisa for Batoul to travel",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم\nوتذكارية تعريفية مواد\nفي المدني للطيران ترمز\nVIP",
    "Event organization\nDesign\nAnd souvenir induction materials\nIn civil aviation symbol\nVIP",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم وتنفيذ ملفات لحفظ المذكرات والاتفاقيات",
    "Event organization\nDesign and implement files to store memos and agreements",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم وتنفيذ ملفات لحفظ المذكرات والاتفاقيات وتصميم وتنفيذ ملفات فاخرة مصنوعة من الجلد بشعار الهيئة لحفظ المذكرات والاتفاقيات بعدد 50 ملف",
    "Event organization\nDesign and implementation of files to store memos and agreements. Design and implementation of luxurious files made of leather with the Authority’s logo to store memorandums and agreements, with the number of 50 files.",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم وتنفيذ وتوريد مواد تعريفية ورمزية ترمز لصناعه الطيران بالمملكة",
    "Event organization\nDesign, implementation and supply of introductory and symbolic materials that symbolize the aviation industry in the Kingdom",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم وتنفيذ وتوريد مواد تعلايفية وتذكارية ترمز للطيران المدني في المملكة",
    "Event organization\nDesign, implementation and supply of educational and souvenir materials that symbolize civil aviation in the Kingdom",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتعديل ديكور الخشب سي ان سي",
    "Event organization\nCNC wood decoration modification",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتقديم 9 من الاصناف للمخبوزات المنوعة من ساندوتشات وكروسون محشي وفطائر بالاضافة للقهوة السوداء والشاي والعصيرات الطازجة تقدم مع طاولة بوفيه",
    "Event organization\n9 offers a variety of baked goods, including sandwiches, stuffed croissants, and pies, in addition to black coffee, tea, and fresh juices, served with a buffet table.",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتكاليف فعالية كود - لشبونة و فليند",
    "Event organization\nCode Effectiveness Costs - Lisbon and Flind",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتكلفةفعليات كود لفرنسا",
    "Event organization\nThe cost of the code for France",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتكلفةفعليات كود ليوم التاسيس",
    "Event organization\nThe cost of the activation code for the founding day",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتم طلب الدعم من شركة حروف لتكون ضمن الرعاة في حفل التخرج لجامعة الإمام محمد بن سعود الاسلامية لتوفير معدات تصوير وإضاءة للحفل وتصوير المنتجات لتكون في فيديو وتمت الموافقة على دفع ١٠٠٠ ريال فقط لدعم الحفل وتأجير المعدات خارجيا.",
    "Event organization\nSupport was requested from Horouf Company to be among the sponsors of the graduation ceremony of Imam Muhammad bin Saud Islamic University to provide photography and lighting equipment for the ceremony and to photograph the products to be included in the video. It was agreed to pay ١٠٠٠ riyals only to support the ceremony and rent the equipment externally.",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنت كارد",
    "Event organization\nTint card",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنفيذ بوث",
    "Event organization\nExecuted by Booth",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنفيذ لقاءات بمعرض ستي سكيب\nلصالح وزراة الاتصالات وتقنية المعلومات",
    "Event organization\nImplementing meetings at the Cityscape exhibition\nFor the Ministry of Communications and Information Technology",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنفيذ مجسم فاخر\nالباب النجدي مع كرستال ومعدن\nحسب التصاميم المعتمدة",
    "Event organization\nLuxurious design\nNajdi door with crystal and metal\nAccording to approved designs",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنفيذ و طباعة لوحة الجدار التعريفي خشب mdf سنديان مقاس 2*",
    "Event organization\nImplementation and printing of the induction wall panel, MDF oak, size 2*",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتواصل مع 100 مطعم واضاف 100 قائمة المطاعم",
    "Event organization\nContact 100 Restaurant and 100 added a list of restaurants",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير اعلام دول العالم بعدد 193 علم مكتبي مقاس (16*24) مع القواعد استئجار",
    "Event organization\nProviding flags of countries of the world in number of 193 desk flag size (16*24) with bases for rent",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير التجهيزات الفنية للفعاليات التدريبيه",
    "Event organization\nProviding technical equipment for training events",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير بطاقات اسماء",
    "Event organization\nProviding name cards",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير جولف كار (استئجار)",
    "Event organization\nProviding a golf car (rental)",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير خدمات التصوير الفوتوغرافي بعدد 200 جلسة",
    "Event organization\nProviding photography services in 200 sessions",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير خدمات تصوير ومونتاج فيديو بعدد 70 جلسة",
    "Event organization\nProviding video filming and editing services in 70 sessions",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nخدمات لوجستية",
    "Event organization\nLogistics services",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nدروع",
    "Event organization\nShields",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nدفتر ملاحظات للشركات الناشئة",
    "Event organization\nNotebook for startups",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nستاند",
    "Event organization\nStand",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nستيكر",
    "Event organization\nSticker",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nستيكر للجدران",
    "Event organization\nWall sticker",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nشاشة مقاس 3 متر * 6 متر",
    "Event organization\nScreen size 3 meters * 6 meters",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nشعار المعهد و رسلانية",
    "Event organization\nThe institute's logo and Raslaniya",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nشعار المعهد و رسلانية دايد كت ستيكر",
    "Event organization\nInstitute logo and Raslaniya Dead Cut sticker",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nصناديق",
    "Event organization\nboxes",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nصيانة",
    "Event organization\nMaintenance",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nضيافة تشمل (قهوة سعودية ، شوكلت ، تمر )",
    "Event organization\nHospitality includes (Saudi coffee, chocolate, dates)",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nضيافة شوكلاته بالهوية (2 كيلو يوميا) شامل التوصيل",
    "Event organization\nChocolate hospitality with ID (2 kilo per day) including delivery",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nضيافة قهوة سعودية 4 اشخاص يوميا",
    "Event organization\nHospitality Saudi coffee 4 people daily",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطاولات كوكتيل",
    "Event organization\nCocktail tables",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطاولة توقيع اتفاقية",
    "Event organization\nAgreement signing table",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطباعة بطاقات تعريفية مع لانيرد",
    "Event organization\nPrint business cards with Lanyard",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطباعة و تركيب باترن ثلجي",
    "Event organization\nPrinting and installing snow patterns",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطباعه اكياس مقاس A4",
    "Event organization\nA4 size bag printing",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nعامل نظافة",
    "Event organization\nCleaner",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nعمال خدمة",
    "Event organization\nService workers",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nعمال نظافة",
    "Event organization\nCleaners",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nفولدر شهادة",
    "Event organization\nCertificate holder",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nقيمة حجز 12 جناح لمركز ريادة الاعمال الرقمية كود للمشاركة في معرض زاد 2025",
    "Event organization\n12 reservation value for a pavilion for the Digital Entrepreneurship Center Code to participate in the Zad exhibition 2025",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nكراسي",
    "Event organization\nChairs",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nكرافت بيبر بني",
    "Event organization\nBrown Kraft Paper",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nلايت بوكس",
    "Event organization\nLightbox",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمدرج تصوير مقاس 12 متر - 3 درجات",
    "Event organization\nPhotography set size 12 meters - 3 degrees",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمساعد إضاءة 4 ساعات أو أقل",
    "Event organization\n4 Lighting Assistant Hours or less",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمساعد إضاءة 4 ساعات فترة صباحية",
    "Event organization\n4 Lighting Assistant Morning shift hours",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور\nفيديو\nمونتاج",
    "Event organization\nPhotographer\nVideo\nMontage",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور (فوتو ، فيديو،برومو)",
    "Event organization\nPhotographer (photo, video, promo)",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فوتو 4 ساعات أو أقل",
    "Event organization\nPhotographer 4 Hours or less",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فوتو 4 ساعات فترة صباحية",
    "Event organization\nPhotographer 4 morning hours",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فوتو 8 ساعات أو أقل",
    "Event organization\nPhotographer 8 Hours or less",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فوتو4 ساعات أو أقل",
    "Event organization\nPhotographer: 4 hours or less",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فيديو 4 ساعات أو أقل",
    "Event organization\n4 Videographer Hours or less",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فيديو 4 ساعات فترة مسائية",
    "Event organization\nVideographer 4 evening hours",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فيديو 8 ساعات أو أقل",
    "Event organization\n8 Videographer Hours or less",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nملصقات",
    "Event organization\nstickers",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمنصة ستيج ارتفاع 40 سم",
    "Event organization\nStage platform 40 height cm",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمونتاج فيديو",
    "Event organization\nVideo montage",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمونتاج فيديو برومو عدد 1 + فيديو مقابلات\nعدد 1",
    "Event organization\nPromo video montage 1 + video interviews\n1 number",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمونتاج فيديو عدد 2 لكل يوم فيديو واحد",
    "Event organization\n2 video montage, one video per day",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nهدايا ضغيرة",
    "Event organization\nSmall gifts",
    "translate",
    "googletrans"
  ],
  [
    "Evets Package\nمستلزمات الطباعه",
    "Eves Package\nPrinting supplies",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2GPKD4EW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137690",
    "FACEBK *2GPKD4EW84 | Innovation Conference *6502 | USD 4.29 | Txn 31137690",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2H7AEDH982 | ضيوف الرحمن *7783 | SAR 763 | Txn 30284174",
    "FACEBK *2H7AEDH982 | Guests of the Most Merciful *7783 | SAR 763 | Txn 30284174",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2QQKATD982 | ضيوف الرحمن *7783 | SAR 3000 | Txn 30599850",
    "FACEBK *2QQKATD982 | Guests of the Most Merciful *7783 | SAR 3000 | Txn 30599850",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2SPVNM9982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578499",
    "FACEBK *2SPVNM9982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578499",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2YACE46984 | ضيوف الرحمن *7783 | SAR 1000 | Txn 31133368",
    "FACEBK *2YACE46984 | Guests of the Most Merciful *7783 | SAR 1000 | Txn 31133368",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3BZLTED982 | ضيوف الرحمن *7783 | SAR 268.98 | Txn 30084289",
    "FACEBK *3BZLTED982 | Guests of the Most Merciful *7783 | SAR 268.98 | Txn 30084289",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3CJUSW5982 | ضيوف الرحمن *7783 | SAR 4 | Txn 30915442",
    "FACEBK *3CJUSW5982 | Guests of the Most Merciful *7783 | SAR 4 | Txn 30915442",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3DZRK66X84 | مؤتمر الابتكار *6502 | USD 119.82 | Txn 31182496",
    "FACEBK *3DZRK66X84 | Innovation Conference *6502 | USD 119.82 | Txn 31182496",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3EPJGMH982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578500",
    "FACEBK *3EPJGMH982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578500",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3GVMU5NW84 | مؤتمر الابتكار *6502 | USD 38.29 | Txn 31153661",
    "FACEBK *3GVMU5NW84 | Innovation Conference *6502 | USD 38.29 | Txn 31153661",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *46Y575AX84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31142620",
    "FACEBK *46Y575AX84 | Innovation Conference *6502 | USD 15.93 | Txn 31142620",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *4EEARN5982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583520",
    "FACEBK *4EEARN5982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30583520",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *4UJXUWM982 | ضيوف الرحمن *7783 | SAR 3715 | Txn 30898171",
    "FACEBK *4UJXUWM982 | Guests of the Most Merciful *7783 | SAR 3715 | Txn 30898171",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *4Y2VB5JW84 | مؤتمر الابتكار *6502 | USD 2.45 | Txn 31137691",
    "FACEBK *4Y2VB5JW84 | Innovation Conference *6502 | USD 2.45 | Txn 31137691",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *54L5H5NW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137692",
    "FACEBK *54L5H5NW84 | Innovation Conference *6502 | USD 4.29 | Txn 31137692",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *598L7NR982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30586610",
    "FACEBK *598L7NR982 | Guests of the Most Merciful *7783 | SAR 3765 | Txn 30586610",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *59JYSS5A82 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583516",
    "FACEBK *59JYSS5A82 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30583516",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *59VWSDR982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30293868",
    "FACEBK *59VWSDR982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30293868",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *5WRM5PM982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578507",
    "FACEBK *5WRM5PM982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578507",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *69QNJTD982 | ضيوف الرحمن *7783 | SAR 1000 | Txn 30608773",
    "FACEBK *69QNJTD982 | Guests of the Most Merciful *7783 | SAR 1000 | Txn 30608773",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *6BQBU42X84 | مؤتمر الابتكار *6502 | USD 10.11 | Txn 31137693",
    "FACEBK *6BQBU42X84 | Innovation Conference *6502 | USD 10.11 | Txn 31137693",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *6KQXFNR982 | ضيوف الرحمن *7783 | SAR 118.58 | Txn 30599849",
    "FACEBK *6KQXFNR982 | Guests of the Most Merciful *7783 | SAR 118.58 | Txn 30599849",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *6NHTV5JW84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31161393",
    "FACEBK *6NHTV5JW84 | Innovation Conference *6502 | USD 65.55 | Txn 31161393",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *6NY6C4AW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137694",
    "FACEBK *6NY6C4AW84 | Innovation Conference *6502 | USD 4.29 | Txn 31137694",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *7CV9GN5982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578501",
    "FACEBK *7CV9GN5982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578501",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *7HG9QM9982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30581091",
    "FACEBK *7HG9QM9982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30581091",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *7L5T5J5A82 | ضيوف الرحمن *7783 | SAR 10.77 | Txn 30273977",
    "FACEBK *7L5T5J5A82 | Guests of the Most Merciful *7783 | SAR 10.77 | Txn 30273977",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *7UCBXMR982 | ضيوف الرحمن *7783 | SAR 40.44 | Txn 30583521",
    "FACEBK *7UCBXMR982 | Guests of the Most Merciful *7783 | SAR 40.44 | Txn 30583521",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *84NUANV982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30578505",
    "FACEBK *84NUANV982 | Guests of the Most Merciful *7783 | SAR 3765 | Txn 30578505",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *8MCBSW5982 | ضيوف الرحمن *7783 | SAR 3450 | Txn 30915441",
    "FACEBK *8MCBSW5982 | Guests of the Most Merciful *7783 | SAR 3450 | Txn 30915441",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *9C4Y266X84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31161394",
    "FACEBK *9C4Y266X84 | Innovation Conference *6502 | USD 65.55 | Txn 31161394",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *9SR54MH982 | ضيوف الرحمن *7783 | SAR 49.47 | Txn 30578504",
    "FACEBK *9SR54MH982 | Guests of the Most Merciful *7783 | SAR 49.47 | Txn 30578504",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *A6SNSD9982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30290885",
    "FACEBK *A6SNSD9982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30290885",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ABA8VDZ982 | ضيوف الرحمن *7783 | SAR 235 | Txn 30281045",
    "FACEBK *ABA8VDZ982 | Guests of the Most Merciful *7783 | SAR 235 | Txn 30281045",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *APJCANV982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578502",
    "FACEBK *APJCANV982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578502",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *AY372N9982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30583514",
    "FACEBK *AY372N9982 | Guests of the Most Merciful *7783 | SAR 3765 | Txn 30583514",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *B5299M9982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30559785",
    "FACEBK *B5299M9982 | Guests of the Most Merciful *7783 | SAR 3765 | Txn 30559785",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BBRHB7NW84 | مؤتمر الابتكار *6502 | USD 119.8 | Txn 31207710",
    "FACEBK *BBRHB7NW84 | Innovation Conference *6502 | USD 119.8 | Txn 31207710",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BFU9WDZ982 | ضيوف الرحمن *7783 | SAR 255 | Txn 30281046",
    "FACEBK *BFU9WDZ982 | Guests of the Most Merciful *7783 | SAR 255 | Txn 30281046",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BPS9F56X84 | مؤتمر الابتكار *6502 | USD 10.11 | Txn 31142624",
    "FACEBK *BPS9F56X84 | Innovation Conference *6502 | USD 10.11 | Txn 31142624",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BQU7S8EW84 | مؤتمر الابتكار *6502 | USD 6.32 | Txn 31300043",
    "FACEBK *BQU7S8EW84 | Innovation Conference *6502 | USD 6.32 | Txn 31300043",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BW6SKEV982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30300759",
    "FACEBK *BW6SKEV982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30300759",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *C5R5GN5982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578493",
    "FACEBK *C5R5GN5982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578493",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *CCMXMMR982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578492",
    "FACEBK *CCMXMMR982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578492",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *CSAF2JD982 | ضيوف الرحمن *7783 | SAR 812 | Txn 30273978",
    "FACEBK *CSAF2JD982 | Guests of the Most Merciful *7783 | SAR 812 | Txn 30273978",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *CTRRM4EW84 | مؤتمر الابتكار *6502 | USD 38.29 | Txn 31147948",
    "FACEBK *CTRRM4EW84 | Innovation Conference *6502 | USD 38.29 | Txn 31147948",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *D73F2NH982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30604825",
    "FACEBK *D73F2NH982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30604825",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *DL9KW8SW84 | مؤتمر الابتكار *6502 | USD 7.22 | Txn 31290087",
    "FACEBK *DL9KW8SW84 | Innovation Conference *6502 | USD 7.22 | Txn 31290087",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *DTKHEPM982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583517",
    "FACEBK *DTKHEPM982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30583517",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *E6JQ5SD982 | ضيوف الرحمن *7783 | SAR 92 | Txn 30572546",
    "FACEBK *E6JQ5SD982 | Guests of the Most Merciful *7783 | SAR 92 | Txn 30572546",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *E7DYME5982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30293867",
    "FACEBK *E7DYME5982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30293867",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *EKUWWE5A82 | ضيوف الرحمن *7783 | SAR 652 | Txn 30093941",
    "FACEBK *EKUWWE5A82 | Guests of the Most Merciful *7783 | SAR 652 | Txn 30093941",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *EUY7MBM982 | ضيوف الرحمن *7783 | SAR 687 | Txn 30094074",
    "FACEBK *EUY7MBM982 | Guests of the Most Merciful *7783 | SAR 687 | Txn 30094074",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *F97A9PV982 | ضيوف الرحمن *7783 | SAR 116.13 | Txn 30608774",
    "FACEBK *F97A9PV982 | Guests of the Most Merciful *7783 | SAR 116.13 | Txn 30608774",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *FD5HGB5982 | ضيوف الرحمن *7783 | SAR 524.96 | Txn 30124161",
    "FACEBK *FD5HGB5982 | Guests of the Most Merciful *7783 | SAR 524.96 | Txn 30124161",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *FKHEW4SW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31147947",
    "FACEBK *FKHEW4SW84 | Innovation Conference *6502 | USD 15.93 | Txn 31147947",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *FPHD5PM982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578494",
    "FACEBK *FPHD5PM982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578494",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *GAK295WW84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31171446",
    "FACEBK *GAK295WW84 | Innovation Conference *6502 | USD 65.55 | Txn 31171446",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *GBNAK4EW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31147945",
    "FACEBK *GBNAK4EW84 | Innovation Conference *6502 | USD 15.93 | Txn 31147945",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *GFH4TEM982 | ضيوف الرحمن *7783 | SAR 812 | Txn 30284173",
    "FACEBK *GFH4TEM982 | Guests of the Most Merciful *7783 | SAR 812 | Txn 30284173",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *H9LSTAZ982 | ضيوف الرحمن *7783 | SAR 262.04 | Txn 30112647",
    "FACEBK *H9LSTAZ982 | Guests of the Most Merciful *7783 | SAR 262.04 | Txn 30112647",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *HNLSXEM982 | ضيوف الرحمن *7783 | SAR 268 | Txn 30281044",
    "FACEBK *HNLSXEM982 | Guests of the Most Merciful *7783 | SAR 268 | Txn 30281044",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *HTDTDJD982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30287395",
    "FACEBK *HTDTDJD982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30287395",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *JB6DD5EW84 | مؤتمر الابتكار *6502 | USD 119.82 | Txn 31177731",
    "FACEBK *JB6DD5EW84 | Innovation Conference *6502 | USD 119.82 | Txn 31177731",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *JGYS6QM982 | ضيوف الرحمن *7783 | SAR 578.26 | Txn 30608775",
    "FACEBK *JGYS6QM982 | Guests of the Most Merciful *7783 | SAR 578.26 | Txn 30608775",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *JTG2NBM982 | ضيوف الرحمن *7783 | SAR 727 | Txn 30094075",
    "FACEBK *JTG2NBM982 | Guests of the Most Merciful *7783 | SAR 727 | Txn 30094075",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *KQ5ZGMH982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578495",
    "FACEBK *KQ5ZGMH982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578495",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *KRWNHD9982 | ضيوف الرحمن *7783 | SAR 218.98 | Txn 30281048",
    "FACEBK *KRWNHD9982 | Guests of the Most Merciful *7783 | SAR 218.98 | Txn 30281048",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *KV4VD4EW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137686",
    "FACEBK *KV4VD4EW84 | Innovation Conference *6502 | USD 4.29 | Txn 31137686",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *LBBFF4WW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137687",
    "FACEBK *LBBFF4WW84 | Innovation Conference *6502 | USD 4.29 | Txn 31137687",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *LNQHC4EW84 | مؤتمر الابتكار *6502 | USD 2.45 | Txn 31137695",
    "FACEBK *LNQHC4EW84 | Innovation Conference *6502 | USD 2.45 | Txn 31137695",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *N2TVP56X84 | مؤتمر الابتكار *6502 | USD 38.29 | Txn 31153662",
    "FACEBK *N2TVP56X84 | Innovation Conference *6502 | USD 38.29 | Txn 31153662",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *N86DMEV982 | ضيوف الرحمن *7783 | SAR 1144 | Txn 30315177",
    "FACEBK *N86DMEV982 | Guests of the Most Merciful *7783 | SAR 1144 | Txn 30315177",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *NEN2L4EW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31147946",
    "FACEBK *NEN2L4EW84 | Innovation Conference *6502 | USD 15.93 | Txn 31147946",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *NKGFS4SW84 | مؤتمر الابتكار *6502 | USD 10.11 | Txn 31142622",
    "FACEBK *NKGFS4SW84 | Innovation Conference *6502 | USD 10.11 | Txn 31142622",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *P3W85NZ982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30581089",
    "FACEBK *P3W85NZ982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30581089",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *PEBZGSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583518",
    "FACEBK *PEBZGSD982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30583518",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *PMD3KMH982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578503",
    "FACEBK *PMD3KMH982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578503",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *Q2D5J4EW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31142619",
    "FACEBK *Q2D5J4EW84 | Innovation Conference *6502 | USD 15.93 | Txn 31142619",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *Q4VCED9982 | ضيوف الرحمن *7783 | SAR 1800 | Txn 30273979",
    "FACEBK *Q4VCED9982 | Guests of the Most Merciful *7783 | SAR 1800 | Txn 30273979",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *Q55XS42X84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137688",
    "FACEBK *Q55XS42X84 | Innovation Conference *6502 | USD 4.29 | Txn 31137688",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *QEYBT4EW84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31157700",
    "FACEBK *QEYBT4EW84 | Innovation Conference *6502 | USD 65.55 | Txn 31157700",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *QQ8YQSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583515",
    "FACEBK *QQ8YQSD982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30583515",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *RFNNE4WW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137689",
    "FACEBK *RFNNE4WW84 | Innovation Conference *6502 | USD 4.29 | Txn 31137689",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *RWBTY8A984 | ضيوف الرحمن *7783 | SAR 1166.34 | Txn 31129109",
    "FACEBK *RWBTY8A984 | Guests of the Most Merciful *7783 | SAR 1166.34 | Txn 31129109",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *S8S64PM982 | ضيوف الرحمن *7783 | SAR 32.02 | Txn 30578497",
    "FACEBK *S8S64PM982 | Guests of the Most Merciful *7783 | SAR 32.02 | Txn 30578497",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *S8W5GSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30581090",
    "FACEBK *S8W5GSD982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30581090",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *SF38FSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578496",
    "FACEBK *SF38FSD982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578496",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *SNZTHE5982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30290883",
    "FACEBK *SNZTHE5982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30290883",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *SQ87DMR982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30568699",
    "FACEBK *SQ87DMR982 | Guests of the Most Merciful *7783 | SAR 3765 | Txn 30568699",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *TAZ8F4EW84 | مؤتمر الابتكار *6502 | USD 10.11 | Txn 31142623",
    "FACEBK *TAZ8F4EW84 | Innovation Conference *6502 | USD 10.11 | Txn 31142623",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *TVZRFPM982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30586608",
    "FACEBK *TVZRFPM982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30586608",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *UDHTXDR982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30296968",
    "FACEBK *UDHTXDR982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30296968",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *UTW99EV982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30290884",
    "FACEBK *UTW99EV982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30290884",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *V2N8U4SW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31142621",
    "FACEBK *V2N8U4SW84 | Innovation Conference *6502 | USD 15.93 | Txn 31142621",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *VCFZXSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30586609",
    "FACEBK *VCFZXSD982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30586609",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *VT2FZE5A82 | ضيوف الرحمن *7783 | SAR 768 | Txn 30100430",
    "FACEBK *VT2FZE5A82 | Guests of the Most Merciful *7783 | SAR 768 | Txn 30100430",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *W4UWWE5A82 | ضيوف الرحمن *7783 | SAR 14.96 | Txn 30084288",
    "FACEBK *W4UWWE5A82 | Guests of the Most Merciful *7783 | SAR 14.96 | Txn 30084288",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *WJM4CE5982 | ضيوف الرحمن *7783 | SAR 232 | Txn 30281047",
    "FACEBK *WJM4CE5982 | Guests of the Most Merciful *7783 | SAR 232 | Txn 30281047",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *X4CGNJD982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30296969",
    "FACEBK *X4CGNJD982 | Guests of the Most Merciful *7783 | SAR 940 | Txn 30296969",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *XHLBQSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583519",
    "FACEBK *XHLBQSD982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30583519",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *XPEAMDR982 | ضيوف الرحمن *7783 | SAR 128 | Txn 30284172",
    "FACEBK *XPEAMDR982 | Guests of the Most Merciful *7783 | SAR 128 | Txn 30284172",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *YBAXU4SW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31142618",
    "FACEBK *YBAXU4SW84 | Innovation Conference *6502 | USD 15.93 | Txn 31142618",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *YHRNTNM982 | ضيوف الرحمن *7783 | SAR 92 | Txn 30572545",
    "FACEBK *YHRNTNM982 | Guests of the Most Merciful *7783 | SAR 92 | Txn 30572545",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *YMZDAN5982 | ضيوف الرحمن *7783 | SAR 3200 | Txn 30572547",
    "FACEBK *YMZDAN5982 | Guests of the Most Merciful *7783 | SAR 3200 | Txn 30572547",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZF8245AW84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31165970",
    "FACEBK *ZF8245AW84 | Innovation Conference *6502 | USD 65.55 | Txn 31165970",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZJ5QNAV982 | ضيوف الرحمن *7783 | SAR 3700 | Txn 30079289",
    "FACEBK *ZJ5QNAV982 | Guests of the Most Merciful *7783 | SAR 3700 | Txn 30079289",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZJW94NZ982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578506",
    "FACEBK *ZJW94NZ982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578506",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZW6QN66X84 | مؤتمر الابتكار *6502 | USD 59.31 | Txn 31188804",
    "FACEBK *ZW6QN66X84 | Innovation Conference *6502 | USD 59.31 | Txn 31188804",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZXUN3NZ982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578498",
    "FACEBK *ZXUN3NZ982 | Guests of the Most Merciful *7783 | SAR 119 | Txn 30578498",
    "translate",
    "googletrans"
  ],
  [
    "FIoward | فلورد",
    "FLoward | Floward",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner\nزيادة في الحساب تم السداد عن طريق شوق",
    "Formal Dinner\nAn increase in the account was paid through Shouq",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner\nعشاء في لندن كود جزء من فارس وجزء خالد",
    "Formal Dinner\nDinner in London Cod is part knight, part immortal",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner\nغداء عمل لمركز كود",
    "Formal Dinner\nCODE Center working lunch",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner حفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة\nغداء عمل",
    "Formal Dinner Opening ceremony of the expansion project at the Code Center with the meeting\nof the agency\nBusiness lunch",
    "translate",
    "googletrans"
  ],
  [
    "GODADDY*#4182102278 | حروف اشتراكات *1791 | USD 137.16 | Txn 31063830",
    "GODADDY*#4182102278 | Subscription letters *1791 | USD 137.16 | Txn 31063830",
    "translate",
    "googletrans"
  ],
  [
    "GODADDY*#7038054986 | حروف اشتراكات *1791 | USD 55.42 | Txn 31202339",
    "GODADDY*#7038054986 | Subscription letters *1791 | USD 55.42 | Txn 31202339",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE *ADS5782449803 | ضيوف الرحمن *7783 | SAR 2000 | Txn 30915443",
    "GOOGLE *ADS5782449803 | Guests of the Most Merciful *7783 | SAR 2000 | Txn 30915443",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE *ADS5782449803 | ضيوف الرحمن *7783 | SAR 2000 | Txn 30929624",
    "GOOGLE *ADS5782449803 | Guests of the Most Merciful *7783 | SAR 2000 | Txn 30929624",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE *ADS5782449803 | ضيوف الرحمن *7783 | SAR 5000 | Txn 30564034",
    "GOOGLE *ADS5782449803 | Guests of the Most Merciful *7783 | SAR 5000 | Txn 30564034",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE*ADS5782449803 | ضيوف الرحمن *7783 | SAR 4000 | Txn 30084205",
    "GOOGLE*ADS5782449803 | Guests of the Most Merciful *7783 | SAR 4000 | Txn 30084205",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE*ADS5782449803 | ضيوف الرحمن *7783 | SAR 7000 | Txn 30273976",
    "GOOGLE*ADS5782449803 | Guests of the Most Merciful *7783 | SAR 7000 | Txn 30273976",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nباج مطبوع وملون بحجم 10*8 سم مع حامل الباج القماش",
    "Gifts\nPrinted and colored bag size 10*8 cm with cloth bag holder",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nبطاقة اسماء (tent card) ورقية بحجم\n25*10 سم",
    "Gifts\nTent card, paper size\n25*10 cm",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nتوزيعات",
    "Gifts\nDistributions",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nشراء هدية تخرج لاحد الموظفين",
    "Gifts\nBuying a graduation gift for an employee",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nقلم حبر ازرق بلاستيك بشعار الهيئة",
    "Gifts\nBlue plastic ink pen with the authority’s logo",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nورق نوت وغطاء ورقي بحجم بشعار الهيئة A5",
    "Gifts\nNote paper and a paper cover in the size of A5 with the authority’s logo",
    "translate",
    "googletrans"
  ],
  [
    "Gifts دروع\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة",
    "Gifts Armor\nOpening ceremony of the expansion project at the Code Center with the meeting\nof the agency",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nالبرنامج الوطني للتنمية المجتمعية في المناطق_تقديم خدمات الرصد الإعلامي لعام 2025م",
    "Government Expenses\nThe National Program for Community Development in the Regions_providing media monitoring services for the year 2025 AD",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nالمركز الوطني للحياة الفطرية_تنظيم وتجهيز المعارض والفعاليات داخل وخارج المملكة",
    "Government Expenses\nThe National Center for Wildlife_organizing and preparing exhibitions and events inside and outside the Kingdom",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nالهيئة السعودية للسياحة_ الإدارة الإعلامية وخدمات العلاقات العامة لبرامج العمرة",
    "Government Expenses\nSaudi Tourism Authority - Media Department and Public Relations Services for Umrah Programs",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nالهيئة العامة للموانىء_تنفيذ وتصميم وبناء جناح الهيئة العامة للموانئ في معرض Antwerp XL",
    "Government Expenses\nThe General Authority for Ports_Implementation, design and construction of the General Authority for Ports pavilion at the Antwerp XL exhibition",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nبنك التصدير والإستيراد السعودي_اتفاقية إطارية تنفيذ المعارض",
    "Government Expenses\nSaudi Export-Import Bank_Framework Agreement for Exhibition Implementation",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nتجديد رخصة عمل",
    "Government Expenses\nRenewal of a work permit",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nتجديد رخصة عمل عمر ورسوم التجديد",
    "Government Expenses\nRenewal of work license age and renewal fees",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nدارة الملك عبدالعزيز _التصميم وبناء وتنفيذ مشاريع المعارض الداخلية لعام 2025م",
    "Government Expenses\nKing Abdulaziz House - Design, construction and implementation of internal exhibition projects for the year 2025 AD",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nرسوم اشتراك هيئة المحاسبين للمحاسب",
    "Government Expenses\nAssociation of Accountants subscription fees for the accountant",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nصندوق التنمية الصناعية _ خدمات الإعلام والمحتوى 2025",
    "Government Expenses\nIndustrial Development Fund _ Media and Content Services 2025",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nفعاليات مجمع الملك سلمان العالمي للغة العربية",
    "Government Expenses\nActivities of the King Salman International Academy for the Arabic Language",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nكراسة الحياة الفطرية",
    "Government Expenses\nWildlife brochure",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nمدينة الملك عبدالله للطاقة الذرية والمتجددة_ الاتفاقية الإطارية لتقديم خدمات مصاحبة لفعاليات وأنشطة التواصل المؤسسي",
    "Government Expenses\nKing Abdullah City for Atomic and Renewable Energy - Framework agreement to provide services accompanying institutional communication events and activities",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nمعقب لنقل كفالة عبير",
    "Government Expenses\nFollowing the transfer of Abeer’s sponsorship",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nوزارة الاستثمار _ تقديم خدمات إعلامية للإدارة العامة للاتصال المؤسسي",
    "Government Expenses\nMinistry of Investment - Providing information services to the General Administration of Institutional Communication",
    "translate",
    "googletrans"
  ],
  [
    "Guest\nقهوجي",
    "Guest\nMy coffee",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nحجز قاعة",
    "Hall rental\nBook a hall",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nشركة المساحة البيضاء لحاضنات و مسرعات الأعمال",
    "Hall rental\nWhite Space Company for business incubators and accelerators",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nقاعة اجتماعات في فندق خمس نجوم",
    "Hall rental\nA meeting room in a five-star hotel",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nقاعة تتسع لعدد 35 شخص",
    "Hall rental\nA hall that can accommodate 35 people",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nقاعة صغير تتسع 10 اشخاص",
    "Hall rental\nSmall hall that can accommodate 10 people",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nمواد تعريفية تعبر عن تاريخ المملكة - فاخرة لاجتماعات ثنائية",
    "Hall rental\nIntroductory materials that express the history of the Kingdom - luxury for bilateral meetings",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nاخبار السعودية",
    "Influencers\nSaudi Arabia news",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nالمؤثرين في التيك توك",
    "Influencers\nInfluencers on Tik Tok",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nالنشرعن طريق الحسابات المؤثرة في منصات التواصل الاجتماعي",
    "Influencers\nPublishing through influential accounts on social media platforms",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nاياد الحمود",
    "Influencers\nIyad Al-Hamoud",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nتغطية مؤتمر الحج العمرة للمؤثرين",
    "Influencers\nCoverage of the Hajj and Umrah conference for influencers",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nثواب السبيعي - كوت تويت",
    "Influencers\nThawab Al-Subaie - Quot Tweet",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nخبر عاجل",
    "Influencers\nBreaking news",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nخبر مع منشور في منصة x في صحيفة الرياض",
    "Influencers\nNews with a publication on the x platform in Al-Riyadh newspaper",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nخبر مع منشور في منصة x في صحيفة اليوم",
    "Influencers\nNews with a publication on the x platform in today’s newspaper",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nريم بن صديق",
    "Influencers\nReem bin Siddiq",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nسعود الغربي",
    "Influencers\nSaud Al-Gharbi",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nسلطان المرواني - سناب شات",
    "Influencers\nSultan Al Marwani - Snapchat",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله",
    "Influencers\nAbdullah",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله البرقاوي",
    "Influencers\nAbdullah Al-Barqawi",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله البندر - كوت تويت",
    "Influencers\nAbdullah Al-Bandar - Quot Tweets",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله الخريف",
    "Influencers\nAbdullah Al Khareef",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله السبع",
    "Influencers\nAbdullah Al-Sabaa",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعمر فاروق -فيديو انستقرام",
    "Influencers\nOmar Farouk - Instagram video",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nفيصل السيف",
    "Influencers\nFaisal Al-Saif",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nفيصل العبدالكريم",
    "Influencers\nFaisal Al-Abdulkarim",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nلبني الخميس",
    "Influencers\nLubna Thursday",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nلبني الخميس - سناب شات",
    "Influencers\nLubna Al-Khamis - Snapchat",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nمؤثر باكستاني",
    "Influencers\nPakistani influencer",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nمحمد الحاجي",
    "Influencers\nMuhammad Al-Hajji",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nمحمد النحيت",
    "Influencers\nMuhammad Al-Nahit",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nمشهور الديبان",
    "Influencers\nMashhour Al-Deban",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nنايفكو",
    "Influencers\nNaifco",
    "translate",
    "googletrans"
  ],
  [
    "Influencers سللطان المرواني",
    "Influencers Sultan Al Marwani",
    "translate",
    "googletrans"
  ],
  [
    "Influencers ناصر القطامي",
    "Influencers Nasser Al-Qatami",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nانفوجرافيك - رسوم بيانية ثابتة",
    "Infographic\nInfographic - static charts",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nفيديوغرافيك - فيديو معلوماتي مع نصوص",
    "Infographic\nVideographic - informational video with texts",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nمصمم جرافيك",
    "Infographic\nGraphic designer",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nمصمم جرافيك\nفني ابداع لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "Infographic\nGraphic designer\nCreativity technician for projects in the year 2023\nAnd the shot is from the era of Fares in 2025",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nمصمم جرافيك\nلمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "Infographic\nGraphic designer\nFor projects in the year 2023\nAnd the shot is from the era of Fares in 2025",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn P3097640936 | مؤتمر الابتكار *6502 | USD 174.3 | Txn 31153663",
    "LinkedIn P3097640936 | Innovation Conference *6502 | USD 174.3 | Txn 31153663",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn P3099404252 | مؤتمر الابتكار *6502 | USD 152.52 | Txn 31165969",
    "LinkedIn P3099404252 | Innovation Conference *6502 | USD 152.52 | Txn 31165969",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn P3100955553 | مؤتمر الابتكار *6502 | USD 173.24 | Txn 31182495",
    "LinkedIn P3100955553 | Innovation Conference *6502 | USD 173.24 | Txn 31182495",
    "translate",
    "googletrans"
  ],
  [
    "MAGNIFIC BUSINESS | حروف اشتراكات *1791 | USD 1508.64 | Txn 31071391",
    "MAGNIFIC BUSINESS | Subscription letters *1791 | USD 1508.64 | Txn 31071391",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n- خطة ترويجية متكاملة تشمل القنوات الرقمية والاجتماعية.\n- شراء المساحات الإعلانية المدفوعة (Social Media Ads, Google).\n- إدارة حملات الترويج ومتابعة الأداء بشكل يومي.",
    "Social media management\n- An integrated promotional plan that includes digital and social channels.\n- Purchasing paid advertising space (Social Media Ads, Google).\n- Managing promotional campaigns and monitoring performance on a daily basis.",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nأعمال الشراء الخاصة بالمساحات الاعلانية في وسائل\nالتواصل الجتماعي والمنشورات المدفوعة لمدة 12 شهر\n(الترويج)",
    "Social media management\nProcurement work for advertising space in Wasael\nSocial media and paid posts for 12 month\n(promotion)",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإدارة وتنفيذ الحملات الإعلامية",
    "Social media management\nManaging and implementing media campaigns",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدار التقرير الخاص بالأزمات",
    "Social media management\nIssuing the crisis report",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدار التقرير الربعي",
    "Social media management\nIssuing the quarterly report",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدار تقارير رصد يومية خلال فترة موسم الحج",
    "Social media management\nIssuing daily monitoring reports during the Hajj season",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدار تقريرين ختاميين لمشاركة البرنامج إعلاميا خلال موسم رمضان والحج",
    "Social media management\nIssuing two final reports for the program’s media participation during the Ramadan and Hajj seasons",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدارتقرير رصد إسبوعي",
    "Social media management\nIssuing a weekly monitoring report",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nالإدارة والنشر",
    "Social media management\nManagement and publishing",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nالاشتراك والإدارة لأداة الرصد والتحليل ترصد عن أهم الأخبار المتداولة في المنظومة",
    "Social media management\nSubscription and management of the monitoring and analysis tool that monitors the most important news circulating in the system",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nبناء وتطوير الحتوى لجميع قنوات ومنصات التواصل 1\nالجتماعي الخاصة بالبرنامج ونشرها بي 8 لغات رئيسية. 22 وحدة",
    "Social media management\nBuilding and developing content for all 1 communication channels and platforms\n8 publishes the program's social media profile in major languages. 22 unit",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nتقارير الأداء والمستندات التحليلية",
    "Social media management\nPerformance reports and analytical documents",
    "translate",
    "googletrans"
  ],
  [
    "Maps\nخرائط - خرائط مرتبطة بالاماكن المقدسة",
    "Maps\nMaps - Maps related to holy places",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nآلية استخدام ودمج المواد التوعوية والمعرفية داخل الهيئة ومع الشركات",
    "Marketing\nMechanism for using and integrating awareness and knowledge materials within the Authority and with companies",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nتقارير ورش العمل",
    "Marketing\nWorkshop reports",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nتقرير الأداء ويتضمن تحليل الأثر والتوصيات",
    "Marketing\nThe performance report includes impact analysis and recommendations",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nتقرير مؤشرات الأداء الرئيسية KPIs لقياس تحسين المعرفة والخدمات",
    "Marketing\nReport KPIs to measure improvement of knowledge and services",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nتكلفة عمل هوية تجارية للشركة - آمل تحويل 50% من المبلغ الآن للفاتورة المرفقه",
    "Marketing\nThe cost of creating a commercial identity for the company - I hope to transfer 50% from the amount now to the attached invoice",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nقائمة شركات إدارة الوجهات المحلية ووكلاء السفر",
    "Marketing\nList of local destination management companies and travel agents",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nملف يحتوي على الأسئلة الشائعة وأجوبتها",
    "Marketing\nA file containing frequently asked questions and their answers",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nهدايا للعملاء تم سدادها بواسطتي",
    "Marketing\nGifts to clients paid for by me",
    "translate",
    "googletrans"
  ],
  [
    "Media Buying\n(X) منصة إكس\n4,000,000",
    "Media Buying\n(X) X platform\n4,000,000",
    "translate",
    "googletrans"
  ],
  [
    "Media Buying\nميزانية الحملات الاعلانية",
    "Media Buying\nAdvertising campaign budget",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nPhotographyرواد الألعاب نوفمبر",
    "Media Coverage\nPhotography Pioneers November",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nالبرنامج التنفيذي\n(photography)مصور(فوتو، فيديو)",
    "Media Coverage\nExecutive programme\n(photography)Photographer (photo, video)",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nتصوير فوتوغرافي CODE MEET AND GREET",
    "Media Coverage\nPhotography CODE MEET AND GREET",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nتغطيات الفعاليات من خلال التوثيق الفوتوغرافي",
    "Media Coverage\nCoverage of events through photographic documentation",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nتغطية إخبارية - تغطية إخبارية مرتبطة بربنامج خدمة ضيوف الرحمن",
    "Media Coverage\nNews coverage - News coverage related to the Guests of God Service Program",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nجولة مرئية - زيارة مقر الربنامج أو أحد مبادراته لتوثيق العمل هناك",
    "Media Coverage\nVisual tour – visit the program headquarters or one of its initiatives to document the work there",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nزيارة رئيس جامعة الملك فهد للبترول والمعادن",
    "Media Coverage\nVisit of the President of King Fahd University of Petroleum and Minerals",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nيوم العروض تحدي التقنية اللوجستية",
    "Media Coverage\nDemo Day Logistics Technology Challenge",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage (photography، Video)\nBiban24 | بيبان24",
    "Media Coverage (photography, video)\nBiban24 | Biban24",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage Photography\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء الخاص بالوكاله",
    "Media Coverage Photography\nThe opening ceremony of the expansion project at the Code Center with the agency’s meeting",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage مصور(فوتو، فيديو)\nديوانية كود",
    "Media Coverage Photographer (photo, video)\nDiwaniyah Code",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage مصور(فوتو، فيديو) رواد الألعاب السعودية",
    "Media Coverage Photographer (photo, video), pioneers of Saudi games",
    "translate",
    "googletrans"
  ],
  [
    "Medium Campaign\nحملة متوسطة (حملة الألعاب)",
    "Medium campaign\nMedium Campaign (Game Campaign)",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nتكلفة توصيل مندوب الهدايا",
    "Miscellaneous\nThe cost of delivering a gift representative",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nدعم من الشركة للموظف هادي لزوم النقل من جدة الي الرياض",
    "Miscellaneous\nSupport from the company for employee Hadi who needs transportation from Jeddah to Riyadh",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nعيديات عمال المبني",
    "Miscellaneous\nBuilding workers' holidays",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nفاتورة شراء من كوفي Happy hour",
    "Miscellaneous\nPurchase invoice from Happy Hour Coffee",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nقيمة اعمال خيرية من الشركة",
    "Miscellaneous\nThe value of charitable work from the company",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nمصاريف ترفية الخميس طلال",
    "Miscellaneous\nThursday Talal entertainment expenses",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nمصاريف ترفية الخميس ل عبير",
    "Miscellaneous\nThursday entertainment expenses for Abeer",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nمصاريف للبوفية",
    "Miscellaneous\nBuffet expenses",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nمصاريف للهابي اور",
    "Miscellaneous\nHappy hour expenses",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nهدية عيد ميلاد عمر",
    "Miscellaneous\nOmar's birthday gift",
    "translate",
    "googletrans"
  ],
  [
    "Montage\nالفيديو الختامي للحاضنة وفيديو سفراء النقل - دقيقتين او دقيقتين\nونصف",
    "Edit\nThe closing video of the incubator and the video of the transportation ambassadors - one or two minutes\nAnd a half",
    "translate",
    "googletrans"
  ],
  [
    "Montage\nفيديو مقابلات برنامج محطتك - دقيقتين ، دقيقتين ونصف",
    "Edit\nVideo interviews for your station program - two minutes, two and a half minutes",
    "translate",
    "googletrans"
  ],
  [
    "Montage\nمونتاج وتلوين حلقات البودكاست",
    "Edit\nEditing and coloring podcast episodes",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\n3 فيديوهات موشن جرافيك مع فويس أوفر.",
    "Motions Production\n3 Motion graphics videos with voice over.",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nإنتاج فيديو موشن جرافيك",
    "Motions Production\nMotion graphics video production",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nفيديو موشن جرافيك لليوم الوطني\nالمدة: بحد أقصى 60 ثانية",
    "Motions Production\nMotion graphic video for National Day\nDuration: Maximum 60 seconds",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nكتابة سيناريو وانتاج فيديو موشن وتسجيل صوتي",
    "Motions Production\nScript writing, motion video production, and audio recording",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nموشن جرافيك يوضح عمل وإنجازات الجمعية السعودية للمراجعين الداخليين\nخلال العام الحالي 2023م\nالمدة: 50 ثانية\nاللغة العربية\"",
    "Motions Production\nMotion graphics showing the work and achievements of the Saudi Society of Internal Auditors\nDuring the current year 2023 AD\nDuration: 50 seconds\n\"Arabic language\"",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nنتاج فيديو موشن جرافيك",
    "Motions Production\nMotion graphics video production",
    "translate",
    "googletrans"
  ],
  [
    "Mudad | مؤتمر الابتكار *6502 | USD 122.61 | Txn 31279608",
    "Mudad | Innovation Conference *6502 | USD 122.61 | Txn 31279608",
    "translate",
    "googletrans"
  ],
  [
    "Nupco | نوبكو",
    "Nupco | Nobco",
    "translate",
    "googletrans"
  ],
  [
    "ODOO DWC | مؤتمر الابتكار *6502 | USD 324 | Txn 31259930",
    "ODOO DWC | Innovation Conference *6502 | USD 324 | Txn 31259930",
    "translate",
    "googletrans"
  ],
  [
    "ODOO DWC | مؤتمر الابتكار *6502 | USD 324 | Txn 31264545",
    "ODOO DWC | Innovation Conference *6502 | USD 324 | Txn 31264545",
    "translate",
    "googletrans"
  ],
  [
    "OPENART AI | حروف اشتراكات *1791 | USD 174 | Txn 30640408",
    "OPENART AI | Subscription letters *1791 | USD 174 | Txn 30640408",
    "translate",
    "googletrans"
  ],
  [
    "Office Supplies\nلوازم مكتبية",
    "Office Supplies\nOffice supplies",
    "translate",
    "googletrans"
  ],
  [
    "Office Supplies\nمصاريف للمكتب",
    "Office Supplies\nOffice expenses",
    "translate",
    "googletrans"
  ],
  [
    "Office Supplies\nمصاريف مكتب",
    "Office Supplies\nOffice expenses",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nAditional item اليوم الوطني في المعامل فعاليات داخلية لكود",
    "Other Activities\nAdditional item National Day in the laboratories Internal activities of Code",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nAditional item فعالية تحديات جازان",
    "Other Activities\nAdditional item Jazan Challenges Event",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nايجار شهر من تاريخ 01 مايو الي نهاية شهر مايو بقيمة 5000 الالاف شهري",
    "Other Activities\nOne month's rent from the date of 01 in May until the end of May, with a value of 5000 in thousands per month.",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nايجار نص شهر من تاريخ 15 ابريل الي نهاية شهر ابريل بقيمة 5000 الالاف شهري",
    "Other Activities\nHalf a month's rent from the date of 15 April until the end of April, with a value of 5000 in thousands monthly.",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nبوكية ورد وطاولة كوكتيل",
    "Other Activities\nA bouquet of flowers and a cocktail table",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتحويل المبلغ الى حسابي ليتم شراء المتطلبات خلال اليوم",
    "Other Activities\nTransfer the amount to my account so that the supplies can be purchased during the day",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتحويل المبلغ في حسابي البنكي ليتم شراء المتطلبات خلال اليوم",
    "Other Activities\nTransfer the amount into my bank account to purchase the supplies during the day",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتصميم و تنفيذ وتوريد مواد تعريفية وتذكارية عبارة عن طائرة داكوتا",
    "Other Activities\nDesign, implementation and supply of identification and commemorative materials for the Dakota aircraft",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتصميم و تنفيذ وتوريد مواد تعريفية وتذكارية مستلهمة من المملكة",
    "Other Activities\nDesign, implementation and supply of informational and souvenir materials inspired by the Kingdom",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتنفيذ فعاليات البرامج والمعامل",
    "Other Activities\nImplementing program and laboratory activities",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتوفير ملفات جلد للتوقيع علي الاتفاقيات بالهوية الجديدة",
    "Other Activities\nProviding leather files to sign agreements with the new identity",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتوفيراعلام مكتبية للدول",
    "Other Activities\nProviding office media for countries",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nجهاز كمبيوتر مع شاشة",
    "Other Activities\nComputer with screen",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nحجز قاعة اجتماعات لعدد 12 شخص (بشكل مجلس) مع تجهيزها بالصور الملكية واستراحة قهوة بنفس المكان",
    "Other Activities\nBook a meeting room for 12 people (in the form of a council), equipped with royal photographs and a coffee break in the same place.",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nرحلة عملة مشروع سنغافورة",
    "Other Activities\nSingapore project coin journey",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nشاشة عرض لا تقل 2*3LED",
    "Other Activities\nDisplay screen no less than 2*3LED",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nشبة انترنت لاسكلي عالي السرعة 300 ميغا بالسرعة",
    "Other Activities\n300 high-speed wireless Internet network with mega speed",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nعازف",
    "Other Activities\nA musician",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nفعاليات كود London and Paris Roadshow",
    "Other Activities\nCode events London and Paris Roadshow",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nكاونتر تسجيل خاشبي امام باب القاعة بحجم 2*1 بشعار الهيئة",
    "Other Activities\nWooden registration counter in front of the hall door, size 2*1 with the Authority’s logo",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nمكينة تصوير ليزر",
    "Other Activities\nLaser imaging machine",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nميكرفون لاسلكي علي الطاولة الرئيسية 20 u-shape",
    "Other Activities\n20 u-shape wireless microphone on the main table",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nميكرفون يدوي لاسلكي",
    "Other Activities\nWireless handheld microphone",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities حفل افتتاح مشروع التوسعة في مركز كود مع اللقاء الخاص بالوكاله\nتفعيلات للموظفين",
    "Other Activities Opening ceremony of the expansion project at the Code Center with a special meeting with the agency\nActivations for employees",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities طاولات\nرواد الألعاب السعودية",
    "Other Activities Tables\nPioneers of Saudi Games",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities نقل رواد الألعاب السعودية",
    "Other Activities Transporting Saudi Games pioneers",
    "translate",
    "googletrans"
  ],
  [
    "POWER BI FOR EVERYONE | ضيوف الرحمن *7783 | SAR 217.5 | Txn 30008244",
    "POWER BI FOR EVERYONE | Guests of the Most Merciful *7783 | SAR 217.5 | Txn 30008244",
    "translate",
    "googletrans"
  ],
  [
    "PREMIUM GOVERNMENT | ضيوف الرحمن *7783 | SAR 65665 | Txn 31182483",
    "PREMIUM GOVERNMENT | Guests of the Most Merciful *7783 | SAR 65665 | Txn 31182483",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nتحدي التقنية اللوجستية",
    "Photography\nLogistics technology challenge",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء الخاص بالوكاله",
    "Photography\nThe opening ceremony of the expansion project at the Code Center with the agency’s meeting",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nشبكة المواهب الرقميه",
    "Photography\nDigital Talent Network",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nملتقى ريادة ملهمه",
    "Photography\nInspiring leadership forum",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nهاكثون حائل",
    "Photography\nHail hackathon",
    "translate",
    "googletrans"
  ],
  [
    "Photography Production\nتغطية مصوره",
    "Photography Production\nPhotographic coverage",
    "translate",
    "googletrans"
  ],
  [
    "Photography Production\nمصور عند الطلب (Call-On (عدد (7) زيارات / فيديو + فوتوغرافي",
    "Photography Production\nCall-On Photographer (7) Visits / Video + Photography",
    "translate",
    "googletrans"
  ],
  [
    "Physical Marketing\nحسب توجيه أ/ سلطان الدفع من حساب الاكادمية",
    "Physical Marketing\nAs directed by Mr. Sultan, payment is made from the academy’s account",
    "translate",
    "googletrans"
  ],
  [
    "Podcast\nبودكاست - برنامج \"روح مكان\" اعداد ثالث حلقات مرتبطة بالاماكن المقدسة",
    "Podcast\nPodcast - “Spirit of a Place” program, preparing three episodes related to holy places",
    "translate",
    "googletrans"
  ],
  [
    "Printing\nطباعة",
    "Printing\nPrint",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nإصدار تقارير خاصة بالأزمات",
    "Professional Service\nIssuing crisis reports",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nإصدار تقرير رصد أسبوعي",
    "Professional Service\nIssuing a weekly monitoring report",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاستراتيجية تطوير المنهج وخطة التنفيذ",
    "Professional Service\nCurriculum development strategy and implementation plan",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاشتراك قوي لاكاديمية الاعلام",
    "Professional Service\nStrong subscription to the Media Academy",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاشتراك نظام محاسبي لاكاديميةالاعلام",
    "Professional Service\nSubscription to the Media Academy’s accounting system",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاصدار التقارير الربعي",
    "Professional Service\nIssuing quarterly reports",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاصدار تقارير يومية خلال فترة موسم الحج",
    "Professional Service\nIssuing daily reports during the Hajj season",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاصدار تقريرين ختاميين لمشاركة البرنامج إعلاميا خلال موسعي رمضان والحج",
    "Professional Service\nIssuing two final reports for the program’s media participation during Ramadan and Hajj",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nتقارير الأداء والمستندات التحليلية",
    "Professional Service\nPerformance reports and analytical documents",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nقيمة برنامج تدريبي",
    "Professional Service\nThe value of a training program",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nمشتريات اكاديمية الاعلام السعوديه آمل تحويل المبلغ لحسابي",
    "Professional Service\nSaudi Media Academy purchases. I hope to transfer the amount to my account",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nإصدار تقارير خاصة بالأزمات",
    "Professional fee\nIssuing crisis reports",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nاصدار التقارير الربعي",
    "Professional fee\nIssuing quarterly reports",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nاصدار تقريرين ختاميين لمشاركة البرنامج إعلاميا خلال موسعي رمضان والحج",
    "Professional fee\nIssuing two final reports for the program’s media participation during Ramadan and Hajj",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nخدمات استشارية",
    "Professional fee\nConsulting services",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nدفعة اولى من العقد تحت الحساب الى حين صدور الشهادة",
    "Professional fee\nA first payment of the contract is on account until the certificate is issued",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nرحلة عمل البتول",
    "Professional fee\nBatoul's work trip",
    "translate",
    "googletrans"
  ],
  [
    "REPLIT INC. | حروف اشتراكات *1791 | USD 20.81 | Txn 31294500",
    "REPLIT INC. | Subscription letters *1791 | USD 20.81 | Txn 31294500",
    "translate",
    "googletrans"
  ],
  [
    "Report\nتصميم التقرير السنوي للأمانة العامة للجان الفصل في المنازعات والمخالفات التأمينية",
    "Report\nDesigning the annual report of the General Secretariat of the committees for resolving insurance disputes and violations",
    "translate",
    "googletrans"
  ],
  [
    "Report\nتقارير معمقة - تحقيقات مطولة تتناول موضوعا مرتبطا بالحج",
    "Report\nIn-depth Reports - Extensive investigations covering a topic related to Hajj",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/05/0018, خصم",
    "Reversal of: BILL/2024/05/0018, discount",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00009, استرداد جزء من الفاتورة",
    "Reversal of: INV/2024/00009, Refund part of the bill",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00012, اشعار الغاء",
    "Reversal of: INV/2024/00012, cancellation notice",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00013, أشعار ألغاء",
    "Reversal of: INV/2024/00013, cancellation notice",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00016, أشعار ألغاء",
    "Reversal of: INV/2024/00016, cancellation notice",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00021, أشعار ألغاء",
    "Reversal of: INV/2024/00021, cancellation notice",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00026, ألغاء إشعار",
    "Reversal of: INV/2024/00026, Cancel notice",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nFrance Event visa\nأدوات تحليل مواقع التواصل و رواتب فري لانسر",
    "SLA\nFrance Event visa\nSocial media analysis tools and Free Lancer salaries",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nتحويل مكافآت لمتدربي الأكاديمية حسب طلب العميل",
    "SLA\nTransferring rewards to academy trainees according to the client’s request",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nتنظيم السيستم",
    "SLA\nSystem organization",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nراتب كتابة المحتوي لضيوف الرحمن",
    "SLA\nContent writing salary for the guests of God",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nرواتب فري لانسر",
    "SLA\nFree Lancer salaries",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nرواتب فري لانسر\nمصممين",
    "SLA\nFree Lancer salaries\nDesigners",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nرواتب فري لانسر مصممين",
    "SLA\nFree lancer designers salaries",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nمخالصة ابراهيم الحمود",
    "SLA\nSincerely, Ibrahim Al-Hamoud",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nمكافأة تدريب",
    "SLA\nTraining bonus",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nمكافأة تدريب عن شهر ديسمبر و6 ايام من شهر نوفمبر",
    "SLA\nA training bonus for the month of December and 6 days in November",
    "translate",
    "googletrans"
  ],
  [
    "STRATEGYZER AG | حروف اشتراكات *1791 | USD 598 | Txn 31049801",
    "STRATEGYZER AG | Subscription letters *1791 | USD 598 | Txn 31049801",
    "translate",
    "googletrans"
  ],
  [
    "Scfhs | هيئة التخصصات الصحية",
    "Scfhs| Authority for Health Specialties",
    "translate",
    "googletrans"
  ],
  [
    "Small Campaign\nحملات ترويجية",
    "Small campaign\nPromotional campaigns",
    "translate",
    "googletrans"
  ],
  [
    "Small Campaign\nحملة صغيرة",
    "Small campaign\nSmall campaign",
    "translate",
    "googletrans"
  ],
  [
    "Strategy Communications\nاستراتيجية وخطة محتوى لمدة شهر لمنصة لينكدان",
    "Strategy Communications\nOne-month content strategy and plan for LinkedIn",
    "translate",
    "googletrans"
  ],
  [
    "Strategy Communications\nاسترتيجية التواصل الرقمي والغير رقمي",
    "Strategy Communications\nDigital and non-digital communication strategy",
    "translate",
    "googletrans"
  ],
  [
    "Strategy Communications\nخطة سنوية لتخصيص ميزانية ترويجية",
    "Strategy Communications\nAn annual plan to allocate a promotional budget",
    "translate",
    "googletrans"
  ],
  [
    "Strategy improvement\nاسترتجية وخطة ادارة الحشود",
    "Strategy improvement\nCrowd management strategy and plan",
    "translate",
    "googletrans"
  ],
  [
    "Subscriptions\nدفعة اولي لتكلفة الموقع",
    "Subscriptions\nInitial payment for the site cost",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 113.85 | Txn 31115947",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 113.85 | Txn 31115947",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 136.85 | Txn 31115948",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 136.85 | Txn 31115948",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 141.7 | Txn 31020081",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 141.7 | Txn 31020081",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 197.8 | Txn 31133367",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 197.8 | Txn 31133367",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 2472.5 | Txn 30578508",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 2472.5 | Txn 30578508",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 25.3 | Txn 30898170",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 25.3 | Txn 30898170",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 25.3 | Txn 30903047",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 25.3 | Txn 30903047",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 25.3 | Txn 30903048",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 25.3 | Txn 30903048",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 26.45 | Txn 31115952",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 26.45 | Txn 31115952",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 277.61 | Txn 30245696",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 277.61 | Txn 30245696",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 293.68 | Txn 31308995",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 293.68 | Txn 31308995",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 307.05 | Txn 31137651",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 307.05 | Txn 31137651",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 307.05 | Txn 31147923",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 307.05 | Txn 31147923",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 47.15 | Txn 30912002",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 47.15 | Txn 30912002",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 48.3 | Txn 31115951",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 48.3 | Txn 31115951",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 48.3 | Txn 31115953",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 48.3 | Txn 31115953",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 57.87 | Txn 31153613",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 57.87 | Txn 31153613",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 70.15 | Txn 31115949",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 70.15 | Txn 31115949",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 782.74 | Txn 30711780",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 782.74 | Txn 30711780",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 887.8 | Txn 31177683",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 887.8 | Txn 31177683",
    "translate",
    "googletrans"
  ],
  [
    "TIKTOK ADS | ضيوف الرحمن *7783 | SAR 92 | Txn 31115946",
    "TIKTOK ADS | Guests of the Most Merciful *7783 | SAR 92 | Txn 31115946",
    "translate",
    "googletrans"
  ],
  [
    "Tea Cup - كأس شاهي",
    "Tea Cup - Shahi cup",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 112.7 | Txn 30929625",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 112.7 | Txn 30929625",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 1133.07 | Txn 30335470",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 1133.07 | Txn 30335470",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 161 | Txn 30943887",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 161 | Txn 30943887",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 164.45 | Txn 31121333",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 164.45 | Txn 31121333",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 1644.5 | Txn 30296970",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 1644.5 | Txn 30296970",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 1944.56 | Txn 30591134",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 1944.56 | Txn 30591134",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 197.8 | Txn 31133369",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 197.8 | Txn 31133369",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 25.3 | Txn 30898172",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 25.3 | Txn 30898172",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 25.3 | Txn 30903046",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 25.3 | Txn 30903046",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 25.3 | Txn 30908240",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 25.3 | Txn 30908240",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 25.3 | Txn 30908242",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 25.3 | Txn 30908242",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 307.05 | Txn 31142600",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 307.05 | Txn 31142600",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 307.05 | Txn 31157675",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 307.05 | Txn 31157675",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 307.05 | Txn 31161373",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 307.05 | Txn 31161373",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 307.05 | Txn 31165948",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 307.05 | Txn 31165948",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 307.05 | Txn 31165949",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 307.05 | Txn 31165949",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 307.05 | Txn 31171403",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 307.05 | Txn 31171403",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 47.15 | Txn 30912001",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 47.15 | Txn 30912001",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 48.3 | Txn 31115950",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 48.3 | Txn 31115950",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 48.3 | Txn 31115954",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 48.3 | Txn 31115954",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 69 | Txn 30915440",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 69 | Txn 30915440",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 763.6 | Txn 30130600",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 763.6 | Txn 30130600",
    "translate",
    "googletrans"
  ],
  [
    "TikTok Ads | ضيوف الرحمن *7783 | SAR 90.85 | Txn 30924531",
    "TikTok Ads | Guests of the Most Merciful *7783 | SAR 90.85 | Txn 30924531",
    "translate",
    "googletrans"
  ],
  [
    "Translation\n40 TOV (الانجليزية - البكستاني - الهندية - البنقلاديشية - الفلبينية - الاندونيسية- الصينية - الماليزية",
    "Translation\n40 TOV (English - Pakistani - Hindi - Bangladeshi - Filipino - Indonesian - Chinese - Malaysian",
    "translate",
    "googletrans"
  ],
  [
    "Translation\nترجمة الملف التعريفي",
    "Translation\nProfile translation",
    "translate",
    "googletrans"
  ],
  [
    "Transportations\nسيارة سيدان مع سائق لمدة 12 ساعة",
    "Transportations\nSedan car with driver for 12 hours",
    "translate",
    "googletrans"
  ],
  [
    "UNIQODE.COM | ضيوف الرحمن *7783 | SAR 405.551 | Txn 30822808",
    "UNIQODE.COM | Guests of the Most Merciful *7783 | SAR 405.551 | Txn 30822808",
    "translate",
    "googletrans"
  ],
  [
    "VIP Catrenig\n70 كرتةن مياه زمزم",
    "VIP Catering\n70 Zamzam water carton",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nإنتاج فيديو إبداعي لليوم الوطني السعودي",
    "Video Production\nProducing a creative video for Saudi National Day",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nانترو البرنامج تصميم وتنفيذ\nمقدمة بصرية",
    "Video Production\nIntro program design and implementation\nVisual introduction",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتصوير اكتمال لوحة جبل الرماة",
    "Video Production\nDepiction of the completion of the Mount of Archers painting",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتصوير جماليات الكرسي",
    "Video Production\nDepicting the aesthetics of the chair",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتصوير حلقات بودكاست",
    "Video Production\nFilming podcast episodes",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتصوير درون في مكة",
    "Video Production\nDrone photography in Mecca",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتصوير فوتوغرافي في الرياض",
    "Video Production\nPhotography in Riyadh",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتصوير فوتوغرافي في مكة",
    "Video Production\nPhotography in Mecca",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتصوير فيديو في الرياض",
    "Video Production\nFilming a video in Riyadh",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتصوير فيديو في مكة",
    "Video Production\nFilming a video in Mecca",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتغطية فعالية ليالي رمضان",
    "Video Production\nCovering the Ramadan Nights event",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nتغطية فيديو",
    "Video Production\nVideo coverage",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nفديو ابداعي لليوم الوطني",
    "Video Production\nCreative video for National Day",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nفيديو Footage\nالمدة: من دقيقة إلى دقيقتين",
    "Video Production\nFootage video\nDuration: one to two minutes",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nفيديوهات تعليمية قصيرة متعددة اللغات ومتخصصة لكل دولة مصدر رئيسية مع النصوص المخصصة ولوحات القصة والتعليق الصوتي",
    "Video Production\nShort multilingual educational videos tailored to each major source country with custom scripts, storyboards and voiceover",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nفيديوهات سينمائية إبداعية",
    "Video Production\nCreative cinematic videos",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nكاست",
    "Video Production\nCast",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nمقابلات فيديو - مقابلات مع قيادات وزارة الحج والبرنامج لشرح الاهداف",
    "Video Production\nVideo interviews - interviews with leaders of the Ministry of Hajj and the program to explain the goals",
    "translate",
    "googletrans"
  ],
  [
    "Video Production\nهاردسك 2 تيرا أرشفة وتسليم\nالمواد",
    "Video Production\nHarddisk 2 TERA Archive and Deliver\nMaterials",
    "translate",
    "googletrans"
  ],
  [
    "Voice OVER\n\"تسجيل صوتي لمشروع موشن مركز السعودي للأعمال ( فيديو الرمز الموحد + وزارة التجارة) مع بدر الدوسري",
    "Voice OVER\n“An audio recording of the Saudi Business Center motion project (video of the unified code + the Ministry of Commerce) with Badr Al-Dosari",
    "translate",
    "googletrans"
  ],
  [
    "Voice OVER\n\"تم تسجيل التعليق الصوتي لمشروع فيديو موشن جرافيكس وزارة السياحة بقيمة ١٠٠٠ ريال مع الموهبة الصوتية بدر الدوسري وتم اعتماد الصوت",
    "Voice OVER\n“The audio commentary for the Ministry of Tourism’s motion graphics video project was recorded at a value of ١٠٠٠ riyals with the voice talent Badr Al-Dosari, and the audio was approved.”",
    "translate",
    "googletrans"
  ],
  [
    "Voice OVER\nالفيديو الوطني لحروف",
    "Voice OVER\nNational video for letters",
    "translate",
    "googletrans"
  ],
  [
    "Voice OVER\nتعليق صوتي فري لانسر",
    "Voice OVER\nFree Lancer voiceover",
    "translate",
    "googletrans"
  ],
  [
    "WWW_CONTABO_COM | ضيوف الرحمن *7783 | SAR 58.049 | Txn 30344676",
    "WWW_CONTABO_COM | Guests of the Most Merciful *7783 | SAR 58.049 | Txn 30344676",
    "translate",
    "googletrans"
  ],
  [
    "WWW_CONTABO_COM | ضيوف الرحمن *7783 | SAR 58.538 | Txn 30032774",
    "WWW_CONTABO_COM | Guests of the Most Merciful *7783 | SAR 58.538 | Txn 30032774",
    "translate",
    "googletrans"
  ],
  [
    "WWW_CONTABO_COM | ضيوف الرحمن *7783 | SAR 59.385 | Txn 30218044",
    "WWW_CONTABO_COM | Guests of the Most Merciful *7783 | SAR 59.385 | Txn 30218044",
    "translate",
    "googletrans"
  ],
  [
    "WWW_CONTABO_COM | ضيوف الرحمن *7783 | SAR 63.156 | Txn 30564033",
    "WWW_CONTABO_COM | Guests of the Most Merciful *7783 | SAR 63.156 | Txn 30564033",
    "translate",
    "googletrans"
  ],
  [
    "WWW_CONTABO_COM | ضيوف الرحمن *7783 | SAR 64.139 | Txn 30425823",
    "WWW_CONTABO_COM | Guests of the Most Merciful *7783 | SAR 64.139 | Txn 30425823",
    "translate",
    "googletrans"
  ],
  [
    "Water - ماء (200ml)",
    "Water (200ml)",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nإعداد تقارير شهرية: لكل من ورش العمل وتقرير لصور الشعارات بعد إضافتها في قوائم الطعام",
    "Workshop\nPreparing monthly reports: for each of the workshops and a report on logo images after adding them to the menus",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nإعداد تقرير شهري بأخذ عينة عشوائية من الجهات للتأكد من تضمين الشعار في قوائم الطعام",
    "Workshop\nPreparing a monthly report by taking a random sample of entities to ensure that the logo is included in the food menus",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nالتواصل مع الجهات المختارة بعد اعتمادها من البيئة وذلك لتطبيق المنهجية (إضافة الشعار) في قوائمها.",
    "Workshop\nCommunicate with the selected entities after their approval by the environment in order to apply the methodology (adding the logo) to their lists.",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nالعمل على إعداد قائمة بالمطاعم، الفنادق، شركات الطيران، وشركات الضيافة المستهدفة والتواصل معها\nلتطبيق المنهجية بعد اعتمادها من البيئة",
    "Workshop\nPrepare a list of targeted restaurants, hotels, airlines, and hospitality companies and communicate with them\nTo apply the methodology after it is approved by the environment",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nتطوير آلية المبادرة",
    "Workshop\nDeveloping the initiative mechanism",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nتطوير خطة الاستدامة",
    "Workshop\nDevelop a sustainability plan",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nتقديم الدعم اللازم بالاجابة على استفسارات المشاركين بالمبادر ة من خلال معلومات التواصل المتوفرة",
    "Workshop\nProviding the necessary support by answering the inquiries of participants in the initiative through the available contact information",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nتقديم ورش عمل تعريفية (عن بعد)، بعد االعتماد من هيئة فنون الطهي للتعريف بالمبادرة وطريقة التسجيل\nوكيفية استخدام الشعار",
    "Workshop\nProviding introductory workshops (remotely), after approval from the Culinary Arts Authority, to introduce the initiative and the method of registration\nHow to use the logo",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nتوفير متحدث واحد للتواجد في الجناح والتعريف بالمشروع على مدار الفعالية.",
    "Workshop\nProviding one speaker to be present at the pavilion and introduce the project throughout the event.",
    "translate",
    "googletrans"
  ],
  [
    "Workshop\nحصر معلومات الجهات المسجلة في مبادرة دمج قوائم الطعام",
    "Workshop\nCollect information about entities registered in the menu integration initiative",
    "translate",
    "googletrans"
  ],
  [
    "ZOOM.COM 888-799-9666 | مؤتمر الابتكار *6502 | USD 113.85 | Txn 31165972",
    "ZOOM.COM 888-799-9666 | Innovation Conference *6502 | USD 113.85 | Txn 31165972",
    "translate",
    "googletrans"
  ],
  [
    "ZOOM.COM 888-799-9666 | مؤتمر الابتكار *6502 | USD 148.35 | Txn 31171445",
    "ZOOM.COM 888-799-9666 | Innovation Conference *6502 | USD 148.35 | Txn 31171445",
    "translate",
    "googletrans"
  ],
  [
    "ZOOM.COM 888-799-9666 | مؤتمر الابتكار *6502 | USD 18.27 | Txn 31177732",
    "ZOOM.COM 888-799-9666 | Innovation Conference *6502 | USD 18.27 | Txn 31177732",
    "translate",
    "googletrans"
  ],
  [
    "ZOOM.COM 888-799-9666 | مؤتمر الابتكار *6502 | USD 19.54 | Txn 31165971",
    "ZOOM.COM 888-799-9666 | Innovation Conference *6502 | USD 19.54 | Txn 31165971",
    "translate",
    "googletrans"
  ],
  [
    "ZOOM.COM 888-799-9666 | مؤتمر الابتكار *6502 | USD 57.5 | Txn 31165973",
    "ZOOM.COM 888-799-9666 | Innovation Conference *6502 | USD 57.5 | Txn 31165973",
    "translate",
    "googletrans"
  ],
  [
    "ZOOM.COM 888-799-9666 | مؤتمر الابتكار *6502 | USD 58.61 | Txn 31165974",
    "ZOOM.COM 888-799-9666 | Innovation Conference *6502 | USD 58.61 | Txn 31165974",
    "translate",
    "googletrans"
  ],
  [
    "catering\nfor 30 persons رواد الألعاب نوفمبر",
    "catering\nfor 30 persons Gaming Pioneers November",
    "translate",
    "googletrans"
  ],
  [
    "content\nالمجهر - حلقة ضمن المحتوى الذي نعرض في إطار صور وأنيميشن",
    "content. content\nMicroscope - an episode within the content that we display in the context of images and animation",
    "translate",
    "googletrans"
  ],
  [
    "content\nمواد وثائقية - مثلا طريق مكة او ما يتم الاتفاق عليه",
    "content. content\nDocumentary materials - for example, the Mecca road or whatever is agreed upon",
    "translate",
    "googletrans"
  ],
  [
    "hostinger.com | حروف اشتراكات *1791 | USD 124.07 | Txn 30779948",
    "hostinger.com | Subscription letters *1791 | USD 124.07 | Txn 30779948",
    "translate",
    "googletrans"
  ],
  [
    "internet\nمصروف انترنت باسم فارس لحساب الشركة",
    "internet\nInternet expense in the name of Fares for the company’s account",
    "translate",
    "googletrans"
  ],
  [
    "miscellaneous\nاصلاح في المكتب",
    "miscellaneous\nRepair in the office",
    "translate",
    "googletrans"
  ],
  [
    "miscellaneous\nبخور&تمور & مغاسل&سندوتش",
    "miscellaneous\nIncense & dates & washbasins & sandwiches",
    "translate",
    "googletrans"
  ],
  [
    "miscellaneous\nتوريد وتركيب ستائر للمكتب",
    "miscellaneous\nSupply and installation of office curtains",
    "translate",
    "googletrans"
  ],
  [
    "miscellaneous\nرسوم شحن ورسوم حكومية",
    "miscellaneous\nShipping fees and government fees",
    "translate",
    "googletrans"
  ],
  [
    "miscellaneous\nكراتين مياه",
    "miscellaneous\nWater cartons",
    "translate",
    "googletrans"
  ],
  [
    "miscellaneous\nمستلزمات للاب توب (ماوس وكيبورد)",
    "miscellaneous\nLaptop accessories (mouse and keyboard)",
    "translate",
    "googletrans"
  ],
  [
    "miscellaneous\nمصاريف للمكتب",
    "miscellaneous\nOffice expenses",
    "translate",
    "googletrans"
  ],
  [
    "petty cash for يوم التاسيس",
    "petty cash for founding day",
    "translate",
    "googletrans"
  ],
  [
    "printing\nرواد الألعاب نوفمبر",
    "printing\nGaming Pioneers November",
    "translate",
    "googletrans"
  ],
  [
    "recording\nتذاكر",
    "recording\ntickets",
    "translate",
    "googletrans"
  ],
  [
    "stc السعودية",
    "stc Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "آركان العقارية",
    "Arkan Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "آكاديمية مهد",
    "Mahd Academy",
    "translate",
    "googletrans"
  ],
  [
    "آكاديمية موهوب",
    "Mawhib Academy",
    "translate",
    "googletrans"
  ],
  [
    "أدارة الرصد الإعلامي للهيئة",
    "Managing the Authority’s media monitoring",
    "translate",
    "googletrans"
  ],
  [
    "أدارة الرصد الإعلامي للهيئة\nالتقارير اليومية\nرصد لحظي علي مدار الساعة\nتقارير الازمات\nاشتراك اداة الرصد والتحليل",
    "Managing the Authority’s media monitoring\nDaily reports\nReal-time monitoring around the clock\nCrisis reports\nSubscription to the monitoring and analysis tool",
    "translate",
    "googletrans"
  ],
  [
    "أسس العقاريه",
    "Real estate foundations",
    "translate",
    "googletrans"
  ],
  [
    "أسلوب الرفاهية للدعاية والاعلان",
    "Luxury style of advertising",
    "translate",
    "googletrans"
  ],
  [
    "أسيد فيصل حسن الشامي",
    "Acid Faisal Hassan Al-Shami",
    "translate",
    "googletrans"
  ],
  [
    "أعمال جائزة تجربة العميل العالمية",
    "Global Customer Experience Award Business",
    "translate",
    "googletrans"
  ],
  [
    "أكاديمية الإعلام السعودي",
    "Saudi Media Academy",
    "translate",
    "googletrans"
  ],
  [
    "ألبيرت سخابو دينوف",
    "Albert Schabo Deneuve",
    "translate",
    "googletrans"
  ],
  [
    "أنوار العجمي",
    "Anwar Al-Ajami",
    "translate",
    "googletrans"
  ],
  [
    "إدارة وتنفيذ الحملات الإعلامية",
    "Managing and implementing media campaigns",
    "translate",
    "googletrans"
  ],
  [
    "إدارة وتنفيذ الحملات الإعلامية لاطلاق التقرير السنوي",
    "Managing and implementing media campaigns to launch the annual report",
    "translate",
    "googletrans"
  ],
  [
    "إدارة وتنفيذ الفعاليات الخاصة بالبرامج والمشاريع بعدد زوار 150 لمدة ما بين 1 إلى 3 أيام",
    "Managing and implementing events for programs and projects with the number of 150 visitors for a period between 1 to 3 days",
    "translate",
    "googletrans"
  ],
  [
    "إدارة وتنفيذ الفعاليات بعدد زوار يتجاوز 200 ألف لمدة ما بين 3 إلى 5 أيام",
    "Managing and implementing events with a number of visitors exceeding 200 thousand for a period between 3 to 5 days",
    "translate",
    "googletrans"
  ],
  [
    "إدارة وتنفيذ الفعاليات بعدد زوار يتجاوز 50 ألف لمدة ما بين 3 إلى 5 أيام",
    "Managing and implementing events with a number of visitors exceeding 50 thousand for a period between 3 to 5 days",
    "translate",
    "googletrans"
  ],
  [
    "إصدار تقارير خاصة بالأزمات",
    "Issuing crisis reports",
    "translate",
    "googletrans"
  ],
  [
    "إصدار تقرير رصد أسبوعي",
    "Issuing a weekly monitoring report",
    "translate",
    "googletrans"
  ],
  [
    "إعداد وتنفيذ فيديو سينمائي تسويقي يبرز منصة األعمال كوجهة موحدة تمّكن المستثمرين وأصحاب األعمال من الوصول إلى الخدمات الحكومية بسهولة وكفاءة. تعتمد الفكرة على سرد بصري جذاب يحاكي رحلة المستثمر ويبرز أثر المنصة في تبسيط اإلجراءات وتسريع إنجاز األعمال. ويوظف الفيديو مشاهد واقعية وهوية بصرية احترافية تعزز الوعي بالمنصة وخدماتها ومزاياها، بهدف بناء صورة ذهنية قوية وترسيخ مكانة المنصة كحل رقمي داعم لبيئة أعمال أكثر سهولة وتنافسية.",
    "Preparing and implementing a cinematic marketing video that highlights the business platform as a unified destination that enables investors and business owners to access government services easily and efficiently. The idea is based on an attractive visual narrative that simulates the investor’s journey and highlights the impact of the platform in simplifying procedures and accelerating business completion. The video employs realistic scenes and a professional visual identity that enhances awareness of the platform, its services and its benefits, with the aim of building a strong mental image and consolidating the platform’s position as a digital solution that supports a more accessible and competitive business environment.",
    "translate",
    "googletrans"
  ],
  [
    "إمدادات الكهرباء للجناح",
    "Electricity supply to the pavilion",
    "translate",
    "googletrans"
  ],
  [
    "ابراهيم الاموي",
    "Ibrahim Al-Amawi",
    "translate",
    "googletrans"
  ],
  [
    "ابراهيم الحمود",
    "Ibrahim Al-Hamoud",
    "translate",
    "googletrans"
  ],
  [
    "ابن راشد للتمور الفاخرة",
    "Ibn Rashid for luxury dates",
    "translate",
    "googletrans"
  ],
  [
    "ابي بكر الصديق",
    "Abu Bakr Al-Siddiq",
    "translate",
    "googletrans"
  ],
  [
    "اثير العوفي",
    "Atheer Al-Awfi",
    "translate",
    "googletrans"
  ],
  [
    "احمد الصبغي",
    "Ahmed Al-Sabaghy",
    "translate",
    "googletrans"
  ],
  [
    "احمد عبدالفتاح",
    "Ahmed Abdel Fattah",
    "translate",
    "googletrans"
  ],
  [
    "احمد محمد العلفي",
    "Ahmed Mohammed Al-Alfi",
    "translate",
    "googletrans"
  ],
  [
    "ادارة الرصد والتحليل",
    "Monitoring and Analysis Department",
    "translate",
    "googletrans"
  ],
  [
    "ادارة المشروع - حروف",
    "Project management - letters",
    "translate",
    "googletrans"
  ],
  [
    "ادارة محتوي المنصات الرقمية",
    "Managing the content of digital platforms",
    "translate",
    "googletrans"
  ],
  [
    "ادوات ورشة عمل الجلود",
    "Leather workshop tools",
    "translate",
    "googletrans"
  ],
  [
    "ادوات ورشة عمل صناعة المسبح",
    "Swimming pool making workshop tools",
    "translate",
    "googletrans"
  ],
  [
    "ارجان العقارية",
    "Arjan Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "ارمال العقارية",
    "Ermal Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "استرداد بوليصة موظف",
    "Recover an employee's policy",
    "translate",
    "googletrans"
  ],
  [
    "استيديو واحة",
    "Oasis studio",
    "translate",
    "googletrans"
  ],
  [
    "اسس التنفيذ للسلامة",
    "Implementation foundations for safety",
    "translate",
    "googletrans"
  ],
  [
    "اصدار تقارير يومية خلال فترة موسم الحج",
    "Issuing daily reports during the Hajj season",
    "translate",
    "googletrans"
  ],
  [
    "اصدار تقريرين ختاميين لمشاركة البرنامج إعلاميا خلال موسعي رمضان والحج",
    "Issuing two final reports for the program’s media participation during Ramadan and Hajj",
    "translate",
    "googletrans"
  ],
  [
    "اضاءات وصوت مع فني التشغيل عدد 1 ومدير للمسرح عدد 1 ومشرف 1",
    "Lighting and sound with operation technician number 1, stage manager number 1 and supervisor 1",
    "translate",
    "googletrans"
  ],
  [
    "اعتماد",
    "Adoption",
    "translate",
    "googletrans"
  ],
  [
    "الاتحاد السعودي للهجن",
    "Saudi Camel Federation",
    "translate",
    "googletrans"
  ],
  [
    "الاشترااك والإدارة لاداة الرصد والتحليل من أهم الأخبار المتداولة في المنظومة",
    "Subscription and management of the monitoring and analysis tool is one of the most important news circulating in the system",
    "translate",
    "googletrans"
  ],
  [
    "الاشتراك والإدارة لإدارة الرصد والتحليل وإعداد لوحة التحكم المباشرة",
    "Subscription and management to manage monitoring, analysis and live dashboard setup",
    "translate",
    "googletrans"
  ],
  [
    "الاشتراك والاداره اداره الرصد والتحليل للرصد واعداد لوحة التحكم المباشرة",
    "Subscription and management: Manage monitoring and analysis for monitoring and setting up a direct control panel",
    "translate",
    "googletrans"
  ],
  [
    "الاصول الثقافية",
    "Cultural assets",
    "translate",
    "googletrans"
  ],
  [
    "الاصول الثقافيه",
    "Cultural assets",
    "translate",
    "googletrans"
  ],
  [
    "الاماني للحلول الدولية",
    "Al Amani International Solutions",
    "translate",
    "googletrans"
  ],
  [
    "الامداد العصري للتجارة",
    "Modern Imdad Trading",
    "translate",
    "googletrans"
  ],
  [
    "الامير سعود الفيصل ابن عبدالعزيز",
    "Prince Saud Al-Faisal bin Abdulaziz",
    "translate",
    "googletrans"
  ],
  [
    "الامير سلطان بن العزيز الفرعي",
    "Prince Sultan bin Al-Aziz Al-Fari",
    "translate",
    "googletrans"
  ],
  [
    "الامير عبدالعزيز بن مساعد بن جلوي",
    "Prince Abdulaziz bin Musaed bin Jalawi",
    "translate",
    "googletrans"
  ],
  [
    "الامير عبدالله بن جلوي بن تركي",
    "Prince Abdullah bin Jalawi bin Turki",
    "translate",
    "googletrans"
  ],
  [
    "الامير فيصل بن بندربن عبدالعزيز",
    "Prince Faisal bin Bandar bin Abdulaziz",
    "translate",
    "googletrans"
  ],
  [
    "الانترنت الأرضي والراوتر من ليب (المسرح)",
    "Landline Internet and router from Leap (Al-Sararah)",
    "translate",
    "googletrans"
  ],
  [
    "الاندلس العقارية",
    "Al-Andalus Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "البحري لللخدمات اللوجستية",
    "Bahri Logistics Services",
    "translate",
    "googletrans"
  ],
  [
    "الترويج في منصات التواصل الإجتماعي",
    "Promotion on social media platforms",
    "translate",
    "googletrans"
  ],
  [
    "الترويج لآثر رؤية المملكة في منظومة خدمة ضيوف الرحمن والمشاريع والمبادرات القائمة عن طريق مؤثرين محليا ودوليا",
    "Promoting the impact of the Kingdom’s vision on the system of serving the guests of God and existing projects and initiatives through local and international influencers.",
    "translate",
    "googletrans"
  ],
  [
    "الترويج لأثر رؤية المملكة في منظومة خدمة ضيوف الرحمن والمشاريع والمبادرات القائمة عن طريق (مؤثرين) محليًا ودوليًا",
    "Promoting the impact of the Kingdom’s vision on the system of serving the guests of God and existing projects and initiatives through (influencers) locally and internationally.",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز آثر رؤية 2030",
    "Promoting campaigns and communication products to reach the target international audience to highlight the impact of the 2030 vision",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز آثر رؤية 2030\nانتداب عبدالله الجريد",
    "Promoting campaigns and communication products to reach the target international audience to highlight the impact of the 2030 vision\nAssignment of Abdullah Al-Jarid",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز آثر رؤية 2030\nحملة رمضان",
    "Promoting campaigns and communication products to reach the target international audience to highlight the impact of the 2030 vision\nRamadan campaign",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز آثر رؤية 2030\nحملة منجزات البرنامج 2025",
    "Promoting campaigns and communication products to reach the target international audience to highlight the impact of the 2030 vision\n2025 Program Achievements Campaign",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز آثر رؤية 2030\nشركة إس آر إم جي ميديا سولوشنز",
    "Promoting campaigns and communication products to reach the target international audience to highlight the impact of the 2030 vision\nSRMG Media Solutions",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز آثر رؤية 2030\nفيديوهات اسامة الحربي",
    "Promoting campaigns and communication products to reach the target international audience to highlight the impact of the 2030 vision\nOsama Al-Harbi videos",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز آثر رؤية 2030\nمجرة الدولية",
    "Promoting campaigns and communication products to reach the target international audience to highlight the impact of the 2030 vision\nMajarra International",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية والإعلامية للوصول للجمهور الدولي المستهدف لإبراز أثر رؤية المملكة 2030",
    "Promoting communications and media campaigns and products to reach the targeted international audience to highlight the impact of the Kingdom’s 2030 vision",
    "translate",
    "googletrans"
  ],
  [
    "الترويج للحملات والمنتجات الاتصالية والاعلامية للوصول للجمهور الدولي المستهدف لابراز آثر رؤية المملكة 2030",
    "Promoting communications and media campaigns and products to reach the targeted international audience to highlight the impact of the Kingdom’s vision 2030",
    "translate",
    "googletrans"
  ],
  [
    "الترويج لموسم الحج",
    "Promoting the Hajj season",
    "translate",
    "googletrans"
  ],
  [
    "التصنيع",
    "Manufacturing",
    "translate",
    "googletrans"
  ],
  [
    "التصوير الفوتوغرافي",
    "Photography",
    "translate",
    "googletrans"
  ],
  [
    "التعاونية",
    "Cooperative",
    "translate",
    "googletrans"
  ],
  [
    "التغطية الإعلامية لمبادرات أسبوع البيئة : تقديم خدمات تصوير فيديو وتصوير فوتوغرافي لمبادرات أسبوع البيئة في كلٍ من مدينة حائل لمدة 4 أيام ومدينة الباحة لمدة يوم 1، يشمل توثيق جميع الفعاليات والأنشطة، بالإضافة إلى مونتاج الفيديوهات وإخراجها بشكل احترافي يعكس جودة المبادرات وجاهزيتها للنشر على المنصات المختلفة، مع تغطية جوية (درون).",
    "Media coverage of Environment Week initiatives: Providing video and photography services for Environment Week initiatives in both the city of Hail for a period of 4 days and the city of Al-Baha for a period of 1 days, including documentation of all events and activities, in addition to video montage and directing in a professional manner that reflects the quality of the initiatives and their readiness for publication on various platforms, with aerial (drone) coverage.",
    "translate",
    "googletrans"
  ],
  [
    "التقارير التحليلية الشهرية",
    "Monthly analytical reports",
    "translate",
    "googletrans"
  ],
  [
    "التقارير اليومية",
    "Daily reports",
    "translate",
    "googletrans"
  ],
  [
    "التقرير الربعي",
    "Quarterly report",
    "translate",
    "googletrans"
  ],
  [
    "التوثیق الثابت / تصویر فوتوغرافي ( یوم كامل ١٠ ساعات )",
    "Still Documentation / Photography (full day ١٠ hours)",
    "translate",
    "googletrans"
  ],
  [
    "التوثیق الثابت / تصویر فوتوغرافي ( یوم كامل ١٠ ساعات )\nعدد 3 مصورین لمدة 5 أیام | لحظات الحج -\nوثائقیات العاملین - البعثة",
    "Still Documentation / Photography (full day ١٠ hours)\nNumber of 3 photographers for 5 days Hajj moments -\nDocuments of workers - the mission",
    "translate",
    "googletrans"
  ],
  [
    "التوثیق المتحرك / تصویر فیدیو (یوم كامل ١٠ ساعات )",
    "Mobile documentation/video shooting (full day ١٠ hours)",
    "translate",
    "googletrans"
  ],
  [
    "التوثیق المتحرك / تصویر فیدیو (یوم كامل ١٠ ساعات )\nعدد 3 مصورین لمدة 5 أیام | لحظات الحج -\nوثائقیات العاملین - البعثة",
    "Mobile documentation/video shooting (full day ١٠ hours)\nNumber of 3 photographers for 5 days Hajj moments -\nDocuments of workers - the mission",
    "translate",
    "googletrans"
  ],
  [
    "الجمعية السعودية المراجعين الداخلين",
    "Saudi Society of Internal Auditors",
    "translate",
    "googletrans"
  ],
  [
    "الجهوزية التامة لاقامة المعارض",
    "Full readiness to hold exhibitions",
    "translate",
    "googletrans"
  ],
  [
    "الحبيب العقارية",
    "Al Habib Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "الحسن بن حسين ب علي - حي التعاون",
    "Al-Hassan bin Hussein B Ali - Al-Taawun District",
    "translate",
    "googletrans"
  ],
  [
    "الخزامی للاستثمار",
    "Al Khozama Investment",
    "translate",
    "googletrans"
  ],
  [
    "الخطة الاتصالية الخاصة بمركز ريادة الأعمال الرقمية",
    "The communication plan for the Digital Entrepreneurship Center",
    "translate",
    "googletrans"
  ],
  [
    "الدائري الشرقي",
    "Eastern Ring Road",
    "translate",
    "googletrans"
  ],
  [
    "الدائري الغربي الفرعي",
    "Western Sub-Ring Ring",
    "translate",
    "googletrans"
  ],
  [
    "الدخيل للعود",
    "Al-Dakheel for Oud",
    "translate",
    "googletrans"
  ],
  [
    "الدمام",
    "Dammam",
    "translate",
    "googletrans"
  ],
  [
    "الدمام 6701, Saudi Arabia",
    "Dammam 6701, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الديوان الملكي",
    "Royal Court",
    "translate",
    "googletrans"
  ],
  [
    "الربوة",
    "The hill",
    "translate",
    "googletrans"
  ],
  [
    "الرصد اللحظي للأزمات والحقوق الملكية الفكرية على مدار الساعة لمدة سنة",
    "Real-time monitoring of crises and intellectual property rights around the clock for a year",
    "translate",
    "googletrans"
  ],
  [
    "الرصد اللحظي للأزمات والحقوق الملكية الفكرية علي مدار الساعه لمدة سنه",
    "Real-time monitoring of crises and intellectual property rights around the clock for a year",
    "translate",
    "googletrans"
  ],
  [
    "الرمز للعقارات",
    "Symbol of real estate",
    "translate",
    "googletrans"
  ],
  [
    "الروضة",
    "Kindergarten",
    "translate",
    "googletrans"
  ],
  [
    "الرياض - المملكة العربية السعودية",
    "Riyadh - Kingdom of Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 11635, Saudi Arabia",
    "Riyadh 11635, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12241, Saudi Arabia",
    "Riyadh 12241, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12329, Saudi Arabia",
    "Riyadh 12329, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12355, Saudi Arabia",
    "Riyadh 12355, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12363, Saudi Arabia",
    "Riyadh 12363, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12382, Saudi Arabia",
    "Riyadh 12382, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12434, Saudi Arabia",
    "Riyadh 12434, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12472, Saudi Arabia",
    "Riyadh 12472, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12723, Saudi Arabia",
    "Riyadh 12723, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 12993, Saudi Arabia",
    "Riyadh 12993, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13224, Saudi Arabia",
    "Riyadh 13224, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13244, Saudi Arabia",
    "Riyadh 13244, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13252, Saudi Arabia",
    "Riyadh 13252, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13312, Saudi Arabia",
    "Riyadh 13312, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13315, Saudi Arabia",
    "Riyadh 13315, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13324, Saudi Arabia",
    "Riyadh 13324, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13325, Saudi Arabia",
    "Riyadh 13325, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13413, Saudi Arabia",
    "Riyadh 13413, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13521, Saudi Arabia",
    "Riyadh 13521, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13523, Saudi Arabia",
    "Riyadh 13523, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 13714, Saudi Arabia",
    "Riyadh 13714, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 17049, Saudi Arabia",
    "Riyadh 17049, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 22233, Saudi Arabia",
    "Riyadh 22233, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض 3080,, Saudi Arabia",
    "Riyadh 3080,, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الرياض, Saudi Arabia",
    "Riyadh, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الزخراء",
    "Al-Zahraa",
    "translate",
    "googletrans"
  ],
  [
    "السلمان العقارية",
    "Al-Salman Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "السلمان للعود",
    "Al-Salman Oud",
    "translate",
    "googletrans"
  ],
  [
    "الشركات والمشاركات الخارجية\nدعم وتنفيذ الشراكات والمشاركات الخارجية للأكاديمية",
    "Companies and external participations\nSupporting and implementing the Academy’s external partnerships and participations",
    "translate",
    "googletrans"
  ],
  [
    "الشركة السعودية لحلول التأشيرات والسفر شركة شخص واحد",
    "Saudi Visa and Travel Solutions Company is a one person company",
    "translate",
    "googletrans"
  ],
  [
    "الشركة السعودية للكهرباء",
    "Saudi Electricity Company",
    "translate",
    "googletrans"
  ],
  [
    "الشركة الكويتية لصناعات الغذائية ( كيفكو )",
    "Kuwait Food Industries Company (KIFCO)",
    "translate",
    "googletrans"
  ],
  [
    "الشركة الكويتية للاغذية ( كيفكو )",
    "Kuwait Food Company (KIFCO)",
    "translate",
    "googletrans"
  ],
  [
    "الشركة المتحدة للإلكترونيات_اكسترا",
    "United Electronics Company_Extra",
    "translate",
    "googletrans"
  ],
  [
    "الشركة الوطنية للاسكان",
    "National Housing Company",
    "translate",
    "googletrans"
  ],
  [
    "الشيخ محمد الشويعر",
    "Sheikh Muhammad Al-Shuwaier",
    "translate",
    "googletrans"
  ],
  [
    "الصحف العالمية",
    "International newspapers",
    "translate",
    "googletrans"
  ],
  [
    "الطريق الدائري الشمالي",
    "Northern Ring Road",
    "translate",
    "googletrans"
  ],
  [
    "الطيران السعودي",
    "Saudi Aviation",
    "translate",
    "googletrans"
  ],
  [
    "العربية للعود",
    "Arabian Oud",
    "translate",
    "googletrans"
  ],
  [
    "العليا",
    "Supreme",
    "translate",
    "googletrans"
  ],
  [
    "الغرفة التجارية الصناعية بالمنظقة الشرقية",
    "Chamber of Commerce and Industry in the Eastern Region",
    "translate",
    "googletrans"
  ],
  [
    "الفكرة الإبداعیة ، كتابة وتحریر Creative concept - القصص , Script and Story",
    "Creative idea, writing and editing Creative concept - Stories, Script and Story",
    "translate",
    "googletrans"
  ],
  [
    "الفكرة الإبداعیة ، كتابة وتحریر Creative concept - القصص , Script and Story\nكتابة الفكرة الإبداعیة والسیناریو\nللفیلم",
    "Creative idea, writing and editing Creative concept - Stories, Script and Story\nWriting the creative idea and scenario\nFor the movie",
    "translate",
    "googletrans"
  ],
  [
    "الفيحاء",
    "Al-Fayhaa",
    "translate",
    "googletrans"
  ],
  [
    "القصيم",
    "Al-Qassim",
    "translate",
    "googletrans"
  ],
  [
    "القصيم, Saudi Arabia",
    "Al-Qassim, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "القطيف",
    "Qatif",
    "translate",
    "googletrans"
  ],
  [
    "القطيف, Saudi Arabia",
    "Qatif, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "الكهرباء للتشغيل والتركيب (المسرح)",
    "Electricity for operation and installation (theatre)",
    "translate",
    "googletrans"
  ],
  [
    "الماجدية العقارية",
    "Al Majidiya Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "المحمدية - طريق الامام سعود",
    "Muhammadiyah - Imam Saud Road",
    "translate",
    "googletrans"
  ],
  [
    "المحمل العقارية",
    "Al Mahmal Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "المركز السعودي للأعمال الاقتصادية",
    "Saudi Center for Economic Business",
    "translate",
    "googletrans"
  ],
  [
    "المركز الوطني للدرسات والبحوث الإجتماعية",
    "National Center for Social Studies and Research",
    "translate",
    "googletrans"
  ],
  [
    "المركز الوطني للوثائق والمحفوطات",
    "National Center for Documents and Archives",
    "translate",
    "googletrans"
  ],
  [
    "المروج",
    "Meadowsweet",
    "translate",
    "googletrans"
  ],
  [
    "المطبوعات والهوية البصرية للفعالية (تجهيز 1128 حقيبة ورق كرافت تحمل هوية ورث)",
    "Publications and visual identity for the event (prepare 1128 kraft paper bag with a Worth ID)",
    "translate",
    "googletrans"
  ],
  [
    "المعهد العالي للسياحة والضيافه",
    "Higher Institute of Tourism and Hospitality",
    "translate",
    "googletrans"
  ],
  [
    "الملفات الإعلامية الربعية",
    "Quarterly media files",
    "translate",
    "googletrans"
  ],
  [
    "الملقا",
    "Al Malaga",
    "translate",
    "googletrans"
  ],
  [
    "الملك عبدالله ابن عبدالعزيز سعود الفرعي",
    "King Abdullah bin Abdulaziz Saud Al-Fari",
    "translate",
    "googletrans"
  ],
  [
    "الموسم",
    "season",
    "translate",
    "googletrans"
  ],
  [
    "الموشن الخاص بالستيدج والجناح للشاشة الرئيسية وشاشة البوابات والشاشة العلوية للجناح مع تصميم محتوى الشاشة",
    "The motion of the stage and the pavilion for the main screen, the portal screen, and the top screen of the pavilion, with the design of the screen content",
    "translate",
    "googletrans"
  ],
  [
    "النشر عبر مؤسسة إعلامية دولية",
    "Publishing through an international media organization",
    "translate",
    "googletrans"
  ],
  [
    "النعلية",
    "The sole",
    "translate",
    "googletrans"
  ],
  [
    "النفل",
    "The shamrock",
    "translate",
    "googletrans"
  ],
  [
    "الهيئة السعودية للسياحة",
    "Saudi Tourism Authority",
    "translate",
    "googletrans"
  ],
  [
    "الهيئة السعودية للمراجعين الداخليين",
    "Saudi Authority for Internal Auditors",
    "translate",
    "googletrans"
  ],
  [
    "الهيئة السعودية للمقاولين",
    "Saudi Contractors Authority",
    "translate",
    "googletrans"
  ],
  [
    "الهيئة السعودية للمواصفات والمقاييس والجودة",
    "Saudi Standards, Metrology and Quality Organization",
    "translate",
    "googletrans"
  ],
  [
    "الهيئة العامة للزكاة والدخل",
    "General Authority of Zakat and Income",
    "translate",
    "googletrans"
  ],
  [
    "الهيئة العامة للطيران المدني",
    "General Authority of Civil Aviation",
    "translate",
    "googletrans"
  ],
  [
    "الهيئة العامة للعناية بشؤون المسجد الحرام والمسجد النبوي",
    "The General Authority for the Affairs of the Grand Mosque and the Prophet’s Mosque",
    "translate",
    "googletrans"
  ],
  [
    "املج",
    "I trowel",
    "translate",
    "googletrans"
  ],
  [
    "املج 48511, Saudi Arabia",
    "Umluj 48511, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "امنه الزبيدي",
    "Amna Al-Zubaidi",
    "translate",
    "googletrans"
  ],
  [
    "اميرة الالمانية",
    "German princess",
    "translate",
    "googletrans"
  ],
  [
    "اندبندنت عربية",
    "Independent Arabic",
    "translate",
    "googletrans"
  ],
  [
    "اندبندنت عربية\nمنشور على منصه X",
    "Independent Arabic\nPublished on X platform",
    "translate",
    "googletrans"
  ],
  [
    "اوراق عمل بهوية ورث",
    "Inherited identity papers",
    "translate",
    "googletrans"
  ],
  [
    "ايجار 6 شهور",
    "6 months rent",
    "translate",
    "googletrans"
  ],
  [
    "ايسكريم كواليتي",
    "Quality ice cream",
    "translate",
    "googletrans"
  ],
  [
    "باجه",
    "Bajjah",
    "translate",
    "googletrans"
  ],
  [
    "بدل تشغيل وتقديم خدمات برنامج دعم نمو منشآت الصغيرة والمتوسطة",
    "Allowance for operating and providing services for the program to support the growth of small and medium enterprises",
    "translate",
    "googletrans"
  ],
  [
    "بديع للاستثمار",
    "Badie Investment",
    "translate",
    "googletrans"
  ],
  [
    "برنامج خدمة ضيوف الرحمن",
    "Guests of God service program",
    "translate",
    "googletrans"
  ],
  [
    "بريق الابداع للطباعة",
    "Brilliance of creativity for printing",
    "translate",
    "googletrans"
  ],
  [
    "بسكوت ديما",
    "Always a biscuit",
    "translate",
    "googletrans"
  ],
  [
    "بطولة حايل للخيول",
    "Hail Horse Championship",
    "translate",
    "googletrans"
  ],
  [
    "بناء وتطوير المحتوي لجميع قنوات ومنصات التواصل الاجتماعي الخاصة بالبرنامج ونشرها ب8 لغات رئيسية",
    "Building and developing content for all of the program’s social media channels and platforms and publishing it in 8 major languages",
    "translate",
    "googletrans"
  ],
  [
    "بنك D360",
    "D360 Bank",
    "translate",
    "googletrans"
  ],
  [
    "بنك اس تي سي شركة مساهمة مختلطة",
    "STC Bank is a mixed joint stock company",
    "translate",
    "googletrans"
  ],
  [
    "بنك الانماء",
    "Alinma Bank",
    "translate",
    "googletrans"
  ],
  [
    "بنك البلاد",
    "Bank of the country",
    "translate",
    "googletrans"
  ],
  [
    "بنك الجزيرة",
    "Al Jazira Bank",
    "translate",
    "googletrans"
  ],
  [
    "بنك الراجحي (نيوتك)",
    "Al Rajhi Bank (Newtech)",
    "translate",
    "googletrans"
  ],
  [
    "بيبي جوي",
    "Baby Joy",
    "translate",
    "googletrans"
  ],
  [
    "تأثیرات جرافیكس متقدمة ، VFX المؤثرات البصریة ٦٠ ثانیة",
    "Advanced graphics effects, VFX visual effects ٦٠ seconds",
    "translate",
    "googletrans"
  ],
  [
    "تأثیرات جرافیكس متقدمة ، VFX المؤثرات البصریة ٦٠ ثانیة\nالجرافیكس والمؤثرات البصریة\nبالذكاء الصناعي",
    "Advanced graphics effects, VFX visual effects ٦٠ seconds\nGraphics and visual effects\nWith artificial intelligence",
    "translate",
    "googletrans"
  ],
  [
    "تأثیرات جرافیكس متقدمة، VFX المؤثرات البصریة - Advanced graphics effects, VFX visual",
    "Advanced graphics effects, VFX visual effects - Advanced graphics effects, VFX visual",
    "translate",
    "googletrans"
  ],
  [
    "تأثیرات جرافیكس متقدمة، VFX المؤثرات البصریة - Advanced graphics effects, VFX visual\nلحظات الحج - وثائقيات العاملين - البعثة",
    "Advanced graphics effects, VFX visual effects - Advanced graphics effects, VFX visual\nHajj Moments - Staff Documentaries - The Mission",
    "translate",
    "googletrans"
  ],
  [
    "تاجير اله ايس كريم",
    "Ice cream machine rental",
    "translate",
    "googletrans"
  ],
  [
    "تجديد البوليصة",
    "Policy renewal",
    "translate",
    "googletrans"
  ],
  [
    "تجديد البوليصة سنوي",
    "The policy is renewed annually",
    "translate",
    "googletrans"
  ],
  [
    "تحریر صور فوتوغرافیة - Picture Editing & Retouching",
    "Editing photographs - Picture Editing & Retouching",
    "translate",
    "googletrans"
  ],
  [
    "تحریر صور فوتوغرافیة - Picture Editing & Retouching\nمعالجة الصور | لحظات الحج - وثائقیات\nالعاملین - البعثة",
    "Editing photographs - Picture Editing & Retouching\nImage processing | Hajj Moments - Documentaries\nWorkers - Mission",
    "translate",
    "googletrans"
  ],
  [
    "تحریر فیدیو -Editing Video",
    "Editing Video",
    "translate",
    "googletrans"
  ],
  [
    "تحریر فیدیو -Editing Video\nالمونتاج والتلوين",
    "Editing Video\nEditing and coloring",
    "translate",
    "googletrans"
  ],
  [
    "تحریر فیدیو -Editing Video\nعدد الفیدیوھات خلال الموسم | لحظات الحج\n- وثائقیات العاملین - البعثة",
    "Editing Video\nNumber of videos during the season Hajj moments\n- Documents of workers - the mission",
    "translate",
    "googletrans"
  ],
  [
    "تحسين استراتيجية الهوية",
    "Improve identity strategy",
    "translate",
    "googletrans"
  ],
  [
    "تخطيط وإدارة الحملات الإعلامية الرقمية",
    "Planning and managing digital media campaigns",
    "translate",
    "googletrans"
  ],
  [
    "ترفية",
    "entertainment",
    "translate",
    "googletrans"
  ],
  [
    "ترميز المالية",
    "Financial coding",
    "translate",
    "googletrans"
  ],
  [
    "تسجیل وھندسة صوتیه",
    "Audio recording and engineering",
    "translate",
    "googletrans"
  ],
  [
    "تسجیل وھندسة صوتیه\nالتعليق الصوتي",
    "Recording and audio engineering\nVoiceover",
    "translate",
    "googletrans"
  ],
  [
    "تسوية ضريبة لسنة سابقة الربع الاول",
    "Tax settlement for the previous year, first quarter",
    "translate",
    "googletrans"
  ],
  [
    "تشكي تشيز",
    "Chuck E. Cheese",
    "translate",
    "googletrans"
  ],
  [
    "تصاميم لعبة الرقم الوطني",
    "National number game designs",
    "translate",
    "googletrans"
  ],
  [
    "تصميم هويات فرعية لتكون متوافقة مع الهوية الرئيسية ومتماشية مع استخداماتها",
    "Designing sub-identities to be compatible with the main identity and in line with its uses",
    "translate",
    "googletrans"
  ],
  [
    "تصميم و تنفيذ و توريد مظلات للحج بشعار الهيئة",
    "Design, implementation and supply of umbrellas for Hajj with the Authority’s logo",
    "translate",
    "googletrans"
  ],
  [
    "تصميم وتنفيذ بانر فلين مقوي",
    "Design and implementation of a reinforced cork banner",
    "translate",
    "googletrans"
  ],
  [
    "تصميم وتنفيذ منطقة ورش العمل شامل هوية المعهد",
    "Design and implementation of the workshops area, including the institute’s identity",
    "translate",
    "googletrans"
  ],
  [
    "تصور تفصيلي شامل التفعيل وتفاصيل ورش العمل",
    "A detailed visualization, including activation and details of the workshops",
    "translate",
    "googletrans"
  ],
  [
    "تصوير الفيديو والمقابلات (فترة تصوير فيديو واحدة يومياً لمدة تصل إلى 4 ساعات، تغطي الحدث والمقابلات واللقطات العامة والتفصيلية، لمدة يومين)",
    "Video filming and interviews (one video filming period per day for up to 4 hours, covering the event, interviews, general and detailed shots, for two days)",
    "translate",
    "googletrans"
  ],
  [
    "تصوير فيديو ومنتاج",
    "Video shooting and production",
    "translate",
    "googletrans"
  ],
  [
    "تطبيق المطار",
    "Airport application",
    "translate",
    "googletrans"
  ],
  [
    "تطبيق نينجا",
    "Ninja app",
    "translate",
    "googletrans"
  ],
  [
    "تغطيات الفعاليات من خلال التوثيق الفيديو",
    "Coverage of events through video documentation",
    "translate",
    "googletrans"
  ],
  [
    "تغطية إخبارية-تغطية إخبارية مرتبطة ببر نامج خدمة ضيوف الرحمن",
    "News coverage - News coverage related to the program for serving the guests of God",
    "translate",
    "googletrans"
  ],
  [
    "تغطية المؤثرين",
    "Influencer coverage",
    "translate",
    "googletrans"
  ],
  [
    "تغطية تصوير",
    "Photography coverage",
    "translate",
    "googletrans"
  ],
  [
    "تقارير الأحداث والأزمات الإعلامية",
    "Media reports of events and crises",
    "translate",
    "googletrans"
  ],
  [
    "تقارير الأداء والمستندات التحليلية",
    "Performance reports and analytical documents",
    "translate",
    "googletrans"
  ],
  [
    "تقارير الأزمات",
    "Crisis reports",
    "translate",
    "googletrans"
  ],
  [
    "تقارير الاحداث والازمات الاعلامية",
    "Reports of media events and crises",
    "translate",
    "googletrans"
  ],
  [
    "تقديم قهوة سعودية\nCODE MEET AND GREET",
    "Providing Saudi coffee\nCODE MEET AND GREET",
    "translate",
    "googletrans"
  ],
  [
    "تقديم وتنفيذ أفكار إبداعية للحملات التسويقية",
    "Providing and implementing creative ideas for marketing campaigns",
    "translate",
    "googletrans"
  ],
  [
    "تقرير أسبوعي",
    "Weekly report",
    "translate",
    "googletrans"
  ],
  [
    "تقرير زيارة دولية",
    "International visit report",
    "translate",
    "googletrans"
  ],
  [
    "تقرير مستندات تحليلية",
    "Analytical documents report",
    "translate",
    "googletrans"
  ],
  [
    "تقفيل ايرادات سنة سابقة",
    "Closing previous year's revenues",
    "translate",
    "googletrans"
  ],
  [
    "تكامل القابضه",
    "Integration Holding",
    "translate",
    "googletrans"
  ],
  [
    "تكلفة طيران واقامة لتغطية مؤتمر الحج والعمرة",
    "Flight and accommodation costs to cover the Hajj and Umrah conference",
    "translate",
    "googletrans"
  ],
  [
    "تكلفة طيران واقامة وانتقالات لعدد 2 شخص لمدة 5 ايام",
    "Cost of flight, accommodation and transportation for 2 people for 5 days",
    "translate",
    "googletrans"
  ],
  [
    "تمارا - TAMARA",
    "Tamara - TAMARA",
    "translate",
    "googletrans"
  ],
  [
    "تمويل الأولى",
    "First financing",
    "translate",
    "googletrans"
  ],
  [
    "تنفس",
    "breathing",
    "translate",
    "googletrans"
  ],
  [
    "تنفيذ تصاميم",
    "Implementing designs",
    "translate",
    "googletrans"
  ],
  [
    "تنفيذ تصميم المواد التعريفية",
    "Implementation of the design of introductory materials",
    "translate",
    "googletrans"
  ],
  [
    "تنفيذ وتصميم التقرير الربعي والسنوي الخاص بمركز ريادة الأعمال الرقمية",
    "Implementing and designing the quarterly and annual report of the Digital Entrepreneurship Center",
    "translate",
    "googletrans"
  ],
  [
    "تنفيذ ورش عمل للفنون التقليدية في 4 مجالات (4 حرفيين من ورث + مساعدين + أدوات ومواد ل 1128 مشارك)",
    "Implementation of traditional arts workshops in 4 areas (4 artisans from the inheritance + assistants + tools and materials for 1128 participant)",
    "translate",
    "googletrans"
  ],
  [
    "تهيئة حسابات المعامل",
    "Configure parameter calculations",
    "translate",
    "googletrans"
  ],
  [
    "توصيل ونقل",
    "Delivery and transportation",
    "translate",
    "googletrans"
  ],
  [
    "توفير اشتراكات في المنصات الإبداعية لمدة 24 شهر على النحو التالي: (1) منصات خدمات المصممين (2) منصات تحرير ومونتاج الفيديو (3) منصات خدمات إرسال النشرات البريدية",
    "Providing subscriptions to creative platforms for a period of 24 a month as follows: (1) Designer services platforms (2) Video editing and editing platforms (3) Newsletter sending services platforms",
    "translate",
    "googletrans"
  ],
  [
    "توفير الحجز الإعلامي للحملات الرقمية موزعة على 3 منصات",
    "Providing media booking for digital campaigns distributed on 3 platforms",
    "translate",
    "googletrans"
  ],
  [
    "توفير المحتوى الكتابي والمرئي",
    "Providing written and visual content",
    "translate",
    "googletrans"
  ],
  [
    "توفير خدمات التصوير الفوتوغرافي بعدد 200 جلسة",
    "Providing photography services in 200 sessions",
    "translate",
    "googletrans"
  ],
  [
    "توفير خدمات تصوير ومونتاج فيديو بعدد 70 جلسة",
    "Providing video filming and editing services in 70 sessions",
    "translate",
    "googletrans"
  ],
  [
    "توفير شاشة بمقاس 75 بوصة LED",
    "Providing 75 inch LED screen",
    "translate",
    "googletrans"
  ],
  [
    "توفير طاوله تسع ل 15 شخص",
    "Providing a table for 15 people",
    "translate",
    "googletrans"
  ],
  [
    "توفير كراسي بلاستيك قوي التحمل",
    "Providing durable plastic chairs",
    "translate",
    "googletrans"
  ],
  [
    "جائزة الملك فيصل",
    "King Faisal Award",
    "translate",
    "googletrans"
  ],
  [
    "جامعة القصيم",
    "Qassim University",
    "translate",
    "googletrans"
  ],
  [
    "جامعة دار العلوم",
    "Dar Al Uloom University",
    "translate",
    "googletrans"
  ],
  [
    "جباتي وكرك",
    "Chapati and Karak",
    "translate",
    "googletrans"
  ],
  [
    "جبل كنعان",
    "Mount Canaan",
    "translate",
    "googletrans"
  ],
  [
    "جدة 23432, Saudi Arabia",
    "Jeddah 23432, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "جدة 23434, Saudi Arabia",
    "Jeddah 23434, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "جدة 23522, Saudi Arabia",
    "Jeddah 23522, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "جدة 23731, Saudi Arabia",
    "Jeddah 23731, Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "حاضنة اعمال",
    "Business incubator",
    "translate",
    "googletrans"
  ],
  [
    "حديقة الملك سلمان",
    "King Salman Park",
    "translate",
    "googletrans"
  ],
  [
    "حطين",
    "Hittin",
    "translate",
    "googletrans"
  ],
  [
    "حفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة\nغداء عمل",
    "Opening ceremony of the expansion project at the Code Center with the meeting\nof the agency\nBusiness lunch",
    "translate",
    "googletrans"
  ],
  [
    "حفل افتتاح مشروع التوسعة في مركز كود مع اللقاء الخاص بالوكاله\nتفعيلات للموظفين",
    "The opening ceremony of the expansion project at the Code Center with the agency’s meeting\nActivations for employees",
    "translate",
    "googletrans"
  ],
  [
    "حفل وزارة الاستثمار",
    "Ministry of Investment ceremony",
    "translate",
    "googletrans"
  ],
  [
    "حقائب قماشية بهوية ورث",
    "Heirloom canvas bags",
    "translate",
    "googletrans"
  ],
  [
    "حلوى عمانية",
    "Omani sweets",
    "translate",
    "googletrans"
  ],
  [
    "حلويات زماني",
    "Sweets of my time",
    "translate",
    "googletrans"
  ],
  [
    "حلويات سناف",
    "Snaf sweets",
    "translate",
    "googletrans"
  ],
  [
    "حملة رمضان",
    "Ramadan campaign",
    "translate",
    "googletrans"
  ],
  [
    "حملة صغيرة",
    "Small campaign",
    "translate",
    "googletrans"
  ],
  [
    "حملة متوسطة",
    "Medium campaign",
    "translate",
    "googletrans"
  ],
  [
    "حي ابحر الجنوبية",
    "Southern Obhur neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي البلد",
    "Al-Balad neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الحمراء",
    "Al-Hamra neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الخليج",
    "Gulf neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الديره",
    "Deira neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الرائد",
    "Al-Raed neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الربيع",
    "Al-Rabea neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الروضة",
    "Al-Rawda neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الريان",
    "Al-Rayyan neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي السليمانية",
    "Sulaymaniyah neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي السويدي الغربي",
    "Al-Suwaidi Al-Gharbi neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الشرقية جدة",
    "Al-Sharqiya district, Jeddah",
    "translate",
    "googletrans"
  ],
  [
    "حي الشهدا",
    "Al-Shuhada neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي العارض",
    "Al-Arid neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي العاصمة",
    "Capital district",
    "translate",
    "googletrans"
  ],
  [
    "حي العليا",
    "Olaya district",
    "translate",
    "googletrans"
  ],
  [
    "حي الفوطة",
    "Al-Fouta neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي القادسية",
    "Al-Qadisiyah neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي القصواء",
    "Al-Qaswa neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي المؤتمرات",
    "Conferences district",
    "translate",
    "googletrans"
  ],
  [
    "حي المحمدية",
    "Muhammadiyah neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي المروة",
    "Al-Marwa neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي المصيف",
    "Al-Masif neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الملقا",
    "Al-Malqa neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الملك سلمان",
    "King Salman neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي النرجس",
    "Narjis neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الوادي",
    "Al-Wadi neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي الياسمين",
    "Al-Yasmine neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي ام الحمام الغربي",
    "Umm Al-Hamam Al-Gharbi neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "حي قرطبة",
    "Cordoba neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "خالد سعاده طبيخ",
    "Khaled Saada Tabikh",
    "translate",
    "googletrans"
  ],
  [
    "خبرة",
    "expertise",
    "translate",
    "googletrans"
  ],
  [
    "خدمات استشارية للسياحة",
    "Tourism consulting services",
    "translate",
    "googletrans"
  ],
  [
    "خدمات المراجعة السنوية",
    "Annual audit services",
    "translate",
    "googletrans"
  ],
  [
    "خدمات عامة",
    "Public services",
    "translate",
    "googletrans"
  ],
  [
    "خدمة الرصد الإعلامي",
    "Media monitoring service",
    "translate",
    "googletrans"
  ],
  [
    "خدمة الرصد الإعلامي\nتشمل الخدمة ما يلي:\nالرصد اللحظي لجميع المنصات الرقمية ووسائل الإعلام التقليدية على مدار الساعة (24/7)، ويشمل رصد الأخبار والتغريدات والمنشورات والمقالات والتقارير الإعلامية ذات الصلة بالعميل.\nالتقارير اليومية الشاملة التي تتضمن\nملخص يومي بأبرز ما تم رصده من أخبار وتفاعلات\nتحليل المشاعر (إيجابي / سلبي / محايد)\nحجم التغطية الإعلامية ومصادرها\nأبرز المؤثرين والحسابات المتفاعلة\nالتنبيهات والتوصيات العاجلة عند الحاجة",
    "Media monitoring service\nThe service includes the following:\nReal-time monitoring of all digital platforms and traditional media around the clock (24/7), which includes monitoring news, tweets, publications, articles, and media reports related to the client.\nComprehensive daily reports that include\nA daily summary of the most prominent news and interactions observed\nSentiment analysis (positive/negative/neutral)\nThe amount of media coverage and its sources\nTop influencers and engaged accounts\nUrgent alerts and recommendations when needed",
    "translate",
    "googletrans"
  ],
  [
    "خريطة تمور المملكة",
    "Map of the Kingdom's dates",
    "translate",
    "googletrans"
  ],
  [
    "خصم علي اعمال الديكورات لعدم اكمال",
    "Discount on decoration work not completed",
    "translate",
    "googletrans"
  ],
  [
    "خصم من سنوات سابقة",
    "Discount from previous years",
    "translate",
    "googletrans"
  ],
  [
    "خلود العنزي",
    "Kholoud Al-Enezi",
    "translate",
    "googletrans"
  ],
  [
    "دجاج التنمية",
    "Development chicken",
    "translate",
    "googletrans"
  ],
  [
    "دجاج الوطنية",
    "National Chicken",
    "translate",
    "googletrans"
  ],
  [
    "دجاج انتاج",
    "Chicken production",
    "translate",
    "googletrans"
  ],
  [
    "دجاج رضوى",
    "Radwa chicken",
    "translate",
    "googletrans"
  ],
  [
    "دجاج سيرا",
    "Seera chicken",
    "translate",
    "googletrans"
  ],
  [
    "دجاج فقية",
    "Fakieh chicken",
    "translate",
    "googletrans"
  ],
  [
    "دراهم",
    "Dirhams",
    "translate",
    "googletrans"
  ],
  [
    "درع مع بوكس بهوية الحفل",
    "A shield with a box with the party’s identity",
    "translate",
    "googletrans"
  ],
  [
    "درعة للعطور",
    "Deraa Perfumes",
    "translate",
    "googletrans"
  ],
  [
    "دروع",
    "Shields",
    "translate",
    "googletrans"
  ],
  [
    "دروع\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة",
    "Shields\nOpening ceremony of the expansion project at the Code Center with the meeting\nof the agency",
    "translate",
    "googletrans"
  ],
  [
    "درووع",
    "Shields",
    "translate",
    "googletrans"
  ],
  [
    "دعم استشاري",
    "Consulting support",
    "translate",
    "googletrans"
  ],
  [
    "دعم الاتصالات الداخلية - عقد لمدة 6 أشهر (فيصل).",
    "Internal Communications Support - Contract for 6 months (Faisal).",
    "translate",
    "googletrans"
  ],
  [
    "دفعة الأولى: إقامة فعالية اللقاء السنوي 2024 لموظفي وزارة الاستثمار",
    "First batch: Holding the annual meeting event 2024 for employees of the Ministry of Investment",
    "translate",
    "googletrans"
  ],
  [
    "دفعة ثانية و نهائية: إقامة فعالية اللقاء السنوي 2024 لموظفي وزارة الإستثمار حسب تفاصيل العرض الفني المعتمد\nتنظيم فعالية",
    "Second and final batch: Holding the annual meeting event 2024 for employees of the Ministry of Investment according to the details of the approved technical proposal\nOrganizing an event",
    "translate",
    "googletrans"
  ],
  [
    "دور العقارية",
    "Real estate role",
    "translate",
    "googletrans"
  ],
  [
    "ديوانية كود\nضيافة 40 شخص",
    "Diwaniyah Code\nHospitality 40 person",
    "translate",
    "googletrans"
  ],
  [
    "رؤئ الحرم",
    "Visions of the sanctuary",
    "translate",
    "googletrans"
  ],
  [
    "رؤية سينمائية للإنتاج المرئي و المسموع",
    "A cinematic vision for audio-visual production",
    "translate",
    "googletrans"
  ],
  [
    "راكز العقارية",
    "Rakez Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "ربيع سعد الدين سوبرة",
    "Rabie Saad El-Din Soubra",
    "translate",
    "googletrans"
  ],
  [
    "رتال العقارية",
    "Retal Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "رخصة السلامة",
    "Safety license",
    "translate",
    "googletrans"
  ],
  [
    "رد بول تيلكوم",
    "Red Bull Telekom",
    "translate",
    "googletrans"
  ],
  [
    "رز الشعلان",
    "Shaalan rice",
    "translate",
    "googletrans"
  ],
  [
    "رسوم الإدارة والتنسيق والتجهيز",
    "Management, coordination and processing fees",
    "translate",
    "googletrans"
  ],
  [
    "رسوم البناء والتشغيل لاشتراطات معرض ليب (الجناح)",
    "Construction and operating fees for LEAP exhibition requirements (pavilion)",
    "translate",
    "googletrans"
  ],
  [
    "رسوم التجاري السجل",
    "Commercial register fees",
    "translate",
    "googletrans"
  ],
  [
    "رسوم التشغيل الخاصة باشتراطات ليب (المسرح)",
    "Operating fees for LEAP requirements (theater)",
    "translate",
    "googletrans"
  ],
  [
    "رسوم توصيل",
    "Delivery fees",
    "translate",
    "googletrans"
  ],
  [
    "رسوم نشر في صحيفة أعمالي",
    "Fees for publishing in my business newspaper",
    "translate",
    "googletrans"
  ],
  [
    "رصد لحظي لمدة ساعة",
    "Real-time monitoring for an hour",
    "translate",
    "googletrans"
  ],
  [
    "رفيق المأمون محمد",
    "Rafiq al-Ma'mun Muhammad",
    "translate",
    "googletrans"
  ],
  [
    "رقم 13",
    "No. 13",
    "translate",
    "googletrans"
  ],
  [
    "رقمية",
    "Digital",
    "translate",
    "googletrans"
  ],
  [
    "ريحانه بنت زيد",
    "Rayhana bint Zaid",
    "translate",
    "googletrans"
  ],
  [
    "زهور الريف",
    "Countryside flowers",
    "translate",
    "googletrans"
  ],
  [
    "زود العقارية",
    "Zod Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "زيت زيتون الجوف",
    "Al-Jouf olive oil",
    "translate",
    "googletrans"
  ],
  [
    "زين للاتصالات",
    "Zain Telecom",
    "translate",
    "googletrans"
  ],
  [
    "سار الحديدة",
    "Hodeidah walked",
    "translate",
    "googletrans"
  ],
  [
    "ساسكو",
    "Sasco",
    "translate",
    "googletrans"
  ],
  [
    "ساكو",
    "Saco",
    "translate",
    "googletrans"
  ],
  [
    "سالم بن ابي بكر شيخان",
    "Salem bin Abi Bakr Sheikhan",
    "translate",
    "googletrans"
  ],
  [
    "سبيكر بلغتين عربي وإنجليزي (MC) عدد 2",
    "Speaker in Arabic and English (MC), number 2",
    "translate",
    "googletrans"
  ],
  [
    "سعدا سعود فالح الرشيدي",
    "Saada Saud Faleh Al-Rashidi",
    "translate",
    "googletrans"
  ],
  [
    "سعداء",
    "Happy",
    "translate",
    "googletrans"
  ],
  [
    "سلاسل الامداد",
    "Supply chains",
    "translate",
    "googletrans"
  ],
  [
    "سلام موبايل",
    "Hello mobile",
    "translate",
    "googletrans"
  ],
  [
    "سلطان الربيعي",
    "Sultan Al-Rubaie",
    "translate",
    "googletrans"
  ],
  [
    "سلطان المرواني",
    "Sultan Al Marwani",
    "translate",
    "googletrans"
  ],
  [
    "سللطان المرواني",
    "Sultan Al Marwani",
    "translate",
    "googletrans"
  ],
  [
    "سمسا",
    "smsa",
    "translate",
    "googletrans"
  ],
  [
    "سنبلة قروب",
    "Sunbola Group",
    "translate",
    "googletrans"
  ],
  [
    "سنة سابقة",
    "previous year",
    "translate",
    "googletrans"
  ],
  [
    "سور خارجي (جدار خشبي ارتفاع 1.22*14م)",
    "External wall (wooden wall, height 1.22*14m)",
    "translate",
    "googletrans"
  ],
  [
    "سور خارجي (جدار خشبي ارتفاع 1.22*21م)",
    "External wall (wooden wall, height 1.22*21m)",
    "translate",
    "googletrans"
  ],
  [
    "سويتر",
    "Sweater",
    "translate",
    "googletrans"
  ],
  [
    "سيكشنال",
    "Sectional",
    "translate",
    "googletrans"
  ],
  [
    "شارع آل أبوحيمد",
    "Al Abu Hamid Street",
    "translate",
    "googletrans"
  ],
  [
    "شارع التخصيصي",
    "Al-Takhasosi Street",
    "translate",
    "googletrans"
  ],
  [
    "شارع العاذية",
    "Al-Adhiya Street",
    "translate",
    "googletrans"
  ],
  [
    "شارع المشرقة",
    "Al-Mashreqa Street",
    "translate",
    "googletrans"
  ],
  [
    "شارع ام الحمام الغربي",
    "Umm Al-Hamam West Street",
    "translate",
    "googletrans"
  ],
  [
    "شارع خالد بن الوليد",
    "Khaled Bin Al Waleed Street",
    "translate",
    "googletrans"
  ],
  [
    "شارع عائشة بنت أبي بكر",
    "Aisha Bint Abi Bakr Street",
    "translate",
    "googletrans"
  ],
  [
    "شارع فلسطين",
    "Palestine Street",
    "translate",
    "googletrans"
  ],
  [
    "شاشة 2p مقاس 4*10م",
    "2p screen size 4*10m",
    "translate",
    "googletrans"
  ],
  [
    "شاي وجباتي",
    "My meal tea",
    "translate",
    "googletrans"
  ],
  [
    "شحن حسابات الترويج في حسابات التواصل الاجتماعي",
    "Charging promotion accounts on social media accounts",
    "translate",
    "googletrans"
  ],
  [
    "شركة آسمو لوجستك",
    "Asmo Logistics Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة أرماح",
    "Armah Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة أزمان الرمال التجارية",
    "Azman Al-Ramal Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة أصول وايرادات العقارية",
    "Real estate assets and revenues company",
    "translate",
    "googletrans"
  ],
  [
    "شركة أفكار الغذاء للمنتجات الغذائية",
    "Food Ideas Company for food products",
    "translate",
    "googletrans"
  ],
  [
    "شركة أكاديمية الحوكمة العالي للتدريب",
    "High Governance Academy for Training Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة أكوا باور مساهمة سعودية مدرجة",
    "ACWA Power is a listed Saudi joint stock company",
    "translate",
    "googletrans"
  ],
  [
    "شركة أماكن الأعمال المحدودة",
    "BUSINESS PLACES LIMITED",
    "translate",
    "googletrans"
  ],
  [
    "شركة إبداع الفن والإضاءة",
    "Creativity Art and Lighting Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة إس آر إم جي ميديا سولوشنز",
    "SRMG Media Solutions",
    "translate",
    "googletrans"
  ],
  [
    "شركة إسكلة للخدمات التسويقية",
    "Iskala Marketing Services Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ابريز الهدايا للتجارة",
    "Abreez Gifts Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة اختراع الحلول لتقنية المعلومات",
    "Invention Solutions Company for Information Technology",
    "translate",
    "googletrans"
  ],
  [
    "شركة اخطبوط انك العربية لتقنية المعلومات",
    "Akhtaboot Inc., the Arabic company for information technology",
    "translate",
    "googletrans"
  ],
  [
    "شركة ارتقاء للدعاية والاعلان",
    "Ertiqaa Advertising Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة اسناد",
    "Isnad Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة اكيد للسفر والسياحة",
    "Akeed Travel and Tourism Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الإتمام الاستشارية شركة شخص واحد",
    "Al-Ettam Consulting Company is a one-person company",
    "translate",
    "googletrans"
  ],
  [
    "شركة التكنولوجيا الذهبية للتجارة",
    "Golden Technology Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الحرفية للمواقع الاثرية",
    "Al-Harfiya Company for Archaeological Sites",
    "translate",
    "googletrans"
  ],
  [
    "شركة الخبرات الإبداعية",
    "Creative Experiences Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الخدمات الموثوقة",
    "Trusted service company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الخدمات الموثوقه لتنظيم المعارض والمؤتمرات",
    "Reliable services company for organizing exhibitions and conferences",
    "translate",
    "googletrans"
  ],
  [
    "شركة الخزامى التجارية",
    "Al Khozama Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الخط الرفيع لاقامة وتنظيم المعارض",
    "High Line Company for holding and organizing exhibitions",
    "translate",
    "googletrans"
  ],
  [
    "شركة الذهب الاخضر لتجارة",
    "Green Gold Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الربيع",
    "Al Rabie Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الرياض القابضة",
    "Riyadh Holding Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة السحابة الآلية للاتصالات وتقنية المعلومات",
    "Automated Cloud Company for Communications and Information Technology",
    "translate",
    "googletrans"
  ],
  [
    "شركة السحابة الآلية للاتصالات وتقنية المعومات",
    "Automated Cloud Company for Communications and Information Technology",
    "translate",
    "googletrans"
  ],
  [
    "شركة الصافي",
    "Al Safi Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الطبعة الخامسة للطباعة",
    "Fifth Edition Printing Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة العجلان القابضة مساهمة مقفله",
    "Al-Ajlan Holding Company is a closed joint stock company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الفنار مساهمة مقفلة",
    "Al-Fanar Company is a closed joint stock company",
    "translate",
    "googletrans"
  ],
  [
    "شركة القصواء للحج والعمرة المحدودة",
    "Al Qaswa Hajj and Umrah Company Limited",
    "translate",
    "googletrans"
  ],
  [
    "شركة القصواء للحج والعمره",
    "Al-Qaswaa Company for Hajj and Umrah",
    "translate",
    "googletrans"
  ],
  [
    "شركة الكترون التجارية",
    "Electron Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة اللحظة للإنتاج الاعلامي المرئي المسموع",
    "Al-Moza Company for Audiovisual Media Production",
    "translate",
    "googletrans"
  ],
  [
    "شركة المساحة البيضاء لحاضنات",
    "White Space Company for Incubators",
    "translate",
    "googletrans"
  ],
  [
    "شركة الوسائل السعودية للدعاية والاعلان",
    "Al-Wasail Saudi Advertising Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة الوسطي الثانية للتشغيل",
    "Second Central Operating Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة برو ميديا",
    "Pro Media Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة بريدفاست للتجارة",
    "Breadfast Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة بيت الفراشة للتكييف المركزي",
    "Bait Al Farasha Central Air Conditioning Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة بيرفيتو",
    "Perfeto Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة بيرفيتوشركة",
    "Perfetto Inc",
    "translate",
    "googletrans"
  ],
  [
    "شركة بيلتوب",
    "Belltop Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة بيوت",
    "Homes Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة تجربة حية لتنظيم المعارض والمؤتمرات",
    "Live Experience Company for organizing exhibitions and conferences",
    "translate",
    "googletrans"
  ],
  [
    "شركة تحكم التقنية - ttc",
    "Technical Control Company - ttc",
    "translate",
    "googletrans"
  ],
  [
    "شركة تراث المدينة",
    "City Heritage Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة تشكيل لادارة الموتمرات",
    "Tashkeel Conference Management Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة تفاصيل نوفا",
    "Nova Details Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة تمرة المالية",
    "Tamra Financial Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة تنشيط لتنظيم المعارض والمؤتمرات",
    "An activation company for organizing exhibitions and conferences",
    "translate",
    "googletrans"
  ],
  [
    "شركة تنفس لخدمات الاعاشة",
    "Breathing Services Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ثبات \\ مطعم لقمة",
    "Thabat Company / Loqma Restaurant",
    "translate",
    "googletrans"
  ],
  [
    "شركة جذور رسيل",
    "Roots Russell Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة جرير للتسويق",
    "Jarir Marketing Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة حلول الفعالية تنظيم الفعاليات والهرجانات السياحية",
    "Event Solutions Company organizes tourism events and festivals",
    "translate",
    "googletrans"
  ],
  [
    "شركة خدمة الفعاليات التجارية",
    "Commercial events service company",
    "translate",
    "googletrans"
  ],
  [
    "شركة خطة ذكية لخدمات الأعمال شركة شخص واحد",
    "Smart Plan Business Services Company is a one person company",
    "translate",
    "googletrans"
  ],
  [
    "شركة دار الشاي العربي",
    "Dar Al Arabi Tea Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة دراية المالية شركة مساهمة مقفلة مسجلة",
    "Derayah Financial Company is a registered closed joint stock company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ذاخر للتطوير",
    "Thakher Development Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة روح للدعاية والاعلان",
    "Rouh Advertising Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ريتاج",
    "Retaj Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ساسا للملح",
    "Sasa Salt Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة سبل للخدمات الرقمية",
    "Subul Digital Services Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة سلالات القهوة للتجارة",
    "Coffee Strains Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة سلسال لخدمات الاعاشة",
    "Salsal Catering Services Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة سماديم للدعية والإعلان",
    "Samadim Advertising and Advertising Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة سوفيال للدعاية والاعلان",
    "Sovial Advertising Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة سي الفعالیات الترفیھیه",
    "C Entertainment Events Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة شغف الطعام لخدمات الأعاشة",
    "Food passion company for catering services",
    "translate",
    "googletrans"
  ],
  [
    "شركة صادق لتقنية المعلومات",
    "Sadiq Information Technology Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة صلة",
    "Silah Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة طريق الفنون المحدودة",
    "Arts Way Company Limited",
    "translate",
    "googletrans"
  ],
  [
    "شركة عجلان واخوانة",
    "Ajlan and Brothers Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة عرب غرافيكس للتجارة",
    "Arab Graphics Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة عزم السعودية للإتصالات وتقنية المعلومات",
    "Saudi Azm Company for Communications and Information Technology",
    "translate",
    "googletrans"
  ],
  [
    "شركة عزم السعودية للاتصالات وتقنية المعلومات",
    "Saudi Azm Company for Communications and Information Technology",
    "translate",
    "googletrans"
  ],
  [
    "شركة عصر التجاره",
    "Asr Trading Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة عنبر لتقديم المشروبات",
    "Anbar Beverage Serving Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة عهد لخدمات الاعمال",
    "Ahed Business Services Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة عين خبير",
    "Ain Khabeer Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة غوار للاغذية",
    "Ghawar Food Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة فاي نال لمعدات التصوير",
    "Faynal Photography Equipment Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة فطيرة الفندير لتقدير الوجبات",
    "Fender Pie Company for Meal Estimation",
    "translate",
    "googletrans"
  ],
  [
    "شركة فطيرة الفندير لتقديم الوجبات",
    "Al-Fandir Pie Company for providing meals",
    "translate",
    "googletrans"
  ],
  [
    "شركة فن التسجيل للتصوير الفوتوغرافي",
    "Art Recording Photography Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة قصة محلية للانتاج الاعلامي المرئي والمسموع",
    "Local story company for audio-visual media production",
    "translate",
    "googletrans"
  ],
  [
    "شركة قطنة المنزل",
    "Home Cotton Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة كادر للإنتاج الإعلامي المرئي والمسموع",
    "Kader Company for Audiovisual Media Production",
    "translate",
    "googletrans"
  ],
  [
    "شركة كادر للإنتاج الإعلامي المرئي والمسموع\nالرياض\nحي المصيف",
    "Kader Company for Audiovisual Media Production\nRiyadh\nAl-Masif neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "شركة كونكت ادز السعودية المحدودة",
    "Saudi Connect Ads Company Limited",
    "translate",
    "googletrans"
  ],
  [
    "شركة كينزا",
    "Kenza Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة لجام الرياضية",
    "Leejam Sports Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة لقاح",
    "Vaccine company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ليد للصناعات الخشبية",
    "Lead Wooden Industries Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ليفريدج الاستشارية لادراة الاعمال",
    "Levridge Business Management Consulting Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ليندو للحلول المالية",
    "Lindo Financial Solutions Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة مجرة الدولية لخدمات الأعمال",
    "Majarra International Business Services Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة محمد علي سعدالدين",
    "Muhammad Ali Saad Al-Din Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة محور الإرادة للخدمات التجارية",
    "Axis Al-Erada Company for Commercial Services",
    "translate",
    "googletrans"
  ],
  [
    "شركة محور الارادة للخدمات التجارية",
    "Axis Al-Eradah Company for Commercial Services",
    "translate",
    "googletrans"
  ],
  [
    "شركة مخلص للدعاية والاعلان شركة شخص واحد",
    "Mukhles Advertising Company is a one person company",
    "translate",
    "googletrans"
  ],
  [
    "شركة مدينة مسك",
    "Misk City Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة مرافت لادارة الفعاليات",
    "Marafat Events Management Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة مراكي لتنظيم المعارض والمؤتمرات",
    "Maraki Company for Organizing Exhibitions and Conferences",
    "translate",
    "googletrans"
  ],
  [
    "شركة مسلة لخدمات الاعاشة",
    "Masla Catering Services Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة معلاق",
    "Maalak Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة موبي للمنظفات",
    "Mobi Detergents Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ميلا الذكية للاتصالات و تقنية المعلومات",
    "Mila Smart Communications and Information Technology Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة ميني برجر",
    "Mini Burger Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة نابكو الوطنية",
    "NAPCO National Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة نسكا /مطعم بوكيس",
    "Neska Company / Poke's Restaurant",
    "translate",
    "googletrans"
  ],
  [
    "شركة نظام رباح",
    "Rabah System Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة نقوا للاغذية",
    "Naqwa Foods Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة نماء الإعلامية",
    "Namaa Media Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة نماء المنورة",
    "Namaa Al-Munawara Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة نوفا للفنادق",
    "Nova Hotels Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة هامات الرائدة لتنظيم المعارض والمؤتمرات",
    "Hamat is a leading company for organizing exhibitions and conferences",
    "translate",
    "googletrans"
  ],
  [
    "شركة هلا للمدفوعات",
    "Hala Payments Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة هيلكوبتر",
    "Helicopter company",
    "translate",
    "googletrans"
  ],
  [
    "شركة وردة للحلويات",
    "Warda Sweets Company",
    "translate",
    "googletrans"
  ],
  [
    "شركة وصفه للخدمات الطبية",
    "Wasfa Medical Services Company",
    "translate",
    "googletrans"
  ],
  [
    "شهية للأغذيه",
    "Appetite for food",
    "translate",
    "googletrans"
  ],
  [
    "شور لتنظيم الرحلات",
    "Sure to organize trips",
    "translate",
    "googletrans"
  ],
  [
    "شورلتنظيم الرحلات",
    "Shore to organize trips",
    "translate",
    "googletrans"
  ],
  [
    "شوكلاته بوبلارس",
    "Chocolate poplars",
    "translate",
    "googletrans"
  ],
  [
    "صالح جمجوم",
    "Saleh Jamjoom",
    "translate",
    "googletrans"
  ],
  [
    "صفقة مالية",
    "Financial deal",
    "translate",
    "googletrans"
  ],
  [
    "صكوك",
    "Instruments",
    "translate",
    "googletrans"
  ],
  [
    "صيدلية فارمكلاوذز",
    "Pharmclouds Pharmacy",
    "translate",
    "googletrans"
  ],
  [
    "ضيافة - صحون توشكلت",
    "Hospitality - Toshakalt plates",
    "translate",
    "googletrans"
  ],
  [
    "ضيافة VIP مع مشروبات\nضيافة كبار الشخصيات مع مشروبات\nCODE MEET AND GREET",
    "VIP hospitality with drinks\nVIP hospitality with drinks\nCODE MEET AND GREET",
    "translate",
    "googletrans"
  ],
  [
    "ضيافة الفعاليات",
    "Event hosting",
    "translate",
    "googletrans"
  ],
  [
    "ضيافه 100 شخص رواد الألعاب السعودية",
    "Hospitality 100 is a pioneer in Saudi gaming",
    "translate",
    "googletrans"
  ],
  [
    "ضيافه شاملة القهوة عربية ل 20 شخص\nلقاء ضيوف من أمريكا",
    "Inclusive hospitality and Arabic coffee for 20 people\nMeeting guests from America",
    "translate",
    "googletrans"
  ],
  [
    "طارق محمد السيد محمد",
    "Tariq Muhammad Al-Sayyid Muhammad",
    "translate",
    "googletrans"
  ],
  [
    "طاولات\nرواد الألعاب السعودية",
    "Tables\nPioneers of Saudi Games",
    "translate",
    "googletrans"
  ],
  [
    "طاولة توقيع (طاولة خشبية مقاس 122*80*60سم)",
    "Signing table (wooden table size 122*80*60cm)",
    "translate",
    "googletrans"
  ],
  [
    "طاولة كوكتيل بار\nCODE MEET AND GREET",
    "Bar cocktail table\nCODE MEET AND GREET",
    "translate",
    "googletrans"
  ],
  [
    "طريق ابي محمد التركي",
    "Abu Muhammad Al-Turki Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق الأمير سعود بن مقرن",
    "Prince Saud bin Muqrin Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق الإمام سعود بن عبدالعزيز بن محمد تقاطع طريق الأمير تركي بن عبدالعزيز الأول",
    "Imam Saud bin Abdulaziz bin Muhammad Road, intersection with Prince Turki bin Abdulaziz I Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق الامام سعود بن عبدالعزيز بن محمد",
    "Imam Saud bin Abdulaziz bin Muhammad Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق الامير محمد بن عبدالعزيز",
    "Prince Mohammed bin Abdulaziz Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق الثمامة",
    "Al Thumama Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق الملك خالد",
    "King Khaled Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق الملك فهد",
    "King Fahd Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق انس بن مالك",
    "Anas bin Malik Road",
    "translate",
    "googletrans"
  ],
  [
    "طريق عثمان بن عفان الفرعي",
    "Othman Bin Affan Branch Road",
    "translate",
    "googletrans"
  ],
  [
    "طلحة بن عبيدالله",
    "Talha bin Obaidullah",
    "translate",
    "googletrans"
  ],
  [
    "طه خصيفان - حي الشاطئ",
    "Taha Khusaifan - Al-Shati District",
    "translate",
    "googletrans"
  ],
  [
    "طيب رويال",
    "Ok Royal",
    "translate",
    "googletrans"
  ],
  [
    "طيران ناس",
    "Flynas",
    "translate",
    "googletrans"
  ],
  [
    "ظهرة البديعة",
    "The beautiful back",
    "translate",
    "googletrans"
  ],
  [
    "ظهرة لبن",
    "Dhahrat Laban",
    "translate",
    "googletrans"
  ],
  [
    "عائشة المطيري",
    "Aisha Al-Mutairi",
    "translate",
    "googletrans"
  ],
  [
    "عادل الزهراني",
    "Adel Al-Zahrani",
    "translate",
    "googletrans"
  ],
  [
    "عازف عود\nCODE MEET AND GREET",
    "Oud player\nCODE MEET AND GREET",
    "translate",
    "googletrans"
  ],
  [
    "عبدالعزيز الرميح",
    "Abdulaziz Al-Rumaih",
    "translate",
    "googletrans"
  ],
  [
    "عبدالغني الشمري",
    "Abdul-Ghani Al-Shammari",
    "translate",
    "googletrans"
  ],
  [
    "عبدالله الجريد - انتداب",
    "Abdullah Al-Jareed - secondment",
    "translate",
    "googletrans"
  ],
  [
    "عبدالله العمودي",
    "Abdullah Al-Amoudi",
    "translate",
    "googletrans"
  ],
  [
    "عدل العقارية",
    "Edit real estate",
    "translate",
    "googletrans"
  ],
  [
    "عسل الفواجر",
    "Fawager honey",
    "translate",
    "googletrans"
  ],
  [
    "عصير ريتا",
    "Raita juice",
    "translate",
    "googletrans"
  ],
  [
    "عقار ماب",
    "Aqar Map",
    "translate",
    "googletrans"
  ],
  [
    "عقارات الحبيب",
    "Al Habib Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "عقد خدمات مشروع برنامج مسرعة الألعاب الإلكترونية الثانية",
    "Services contract for the second Electronic Games Accelerator Program project",
    "translate",
    "googletrans"
  ],
  [
    "عكاظ",
    "Okaz",
    "translate",
    "googletrans"
  ],
  [
    "علي احمد الزهراني",
    "Ali Ahmed Al-Zahrani",
    "translate",
    "googletrans"
  ],
  [
    "عمال نظافة عدد 1 لكل يوم",
    "1 number of cleaners per day",
    "translate",
    "googletrans"
  ],
  [
    "عنان العقارية",
    "Anan Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "عنوان القهوة",
    "Coffee address",
    "translate",
    "googletrans"
  ],
  [
    "عيادات اباس",
    "Abas Clinics",
    "translate",
    "googletrans"
  ],
  [
    "عيادات ارتية التخصصي",
    "Artia Specialized Clinics",
    "translate",
    "googletrans"
  ],
  [
    "عيادات الاستشاريون",
    "Consultants clinics",
    "translate",
    "googletrans"
  ],
  [
    "عيادات الكيسائي",
    "Al-Kissaei Clinics",
    "translate",
    "googletrans"
  ],
  [
    "عيادات سيقال",
    "Segal Clinics",
    "translate",
    "googletrans"
  ],
  [
    "غدران للاغذية",
    "Ghadran Foods",
    "translate",
    "googletrans"
  ],
  [
    "غرامةتاخير",
    "Delay fine",
    "translate",
    "googletrans"
  ],
  [
    "غرفة التخزين مقاس 4*4م",
    "Storage room size 4*4m",
    "translate",
    "googletrans"
  ],
  [
    "غرفة الرياض",
    "Riyadh room",
    "translate",
    "googletrans"
  ],
  [
    "غرفة متحدثين VIP مقاس 4*4م",
    "VIP speaker room size 4*4m",
    "translate",
    "googletrans"
  ],
  [
    "فاطمه ذاكر البحيري",
    "Fatima Zakir Al-Behairi",
    "translate",
    "googletrans"
  ],
  [
    "فرسان نجد للضيافة والفنون الشعبية",
    "Knights of Najd Hospitality and Folk Arts",
    "translate",
    "googletrans"
  ],
  [
    "فلاقة سالم الناجي",
    "Falaka Salem Al-Naji",
    "translate",
    "googletrans"
  ],
  [
    "فيديو سنمائية ابداعية",
    "Creative cinematic video",
    "translate",
    "googletrans"
  ],
  [
    "فيديو موشن جرافيك",
    "Motion graphics video",
    "translate",
    "googletrans"
  ],
  [
    "فيديوهات موسم الحج",
    "Hajj season videos",
    "translate",
    "googletrans"
  ],
  [
    "قصر الآواني",
    "Palace of utensils",
    "translate",
    "googletrans"
  ],
  [
    "قهوة الامراء",
    "Princes Coffee",
    "translate",
    "googletrans"
  ],
  [
    "قهوة خطوة جمل",
    "Camel step coffee",
    "translate",
    "googletrans"
  ],
  [
    "قهوجي وتمر\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة",
    "My coffee and dates\nOpening ceremony of the expansion project at the Code Center with the meeting\nof the agency",
    "translate",
    "googletrans"
  ],
  [
    "قهوجي وتمر\nديوانية كود",
    "My coffee and dates\nDiwaniyah Code",
    "translate",
    "googletrans"
  ],
  [
    "قولدز جيم",
    "Gold's Gym",
    "translate",
    "googletrans"
  ],
  [
    "قيس بن صرمة",
    "Qais bin Sarmah",
    "translate",
    "googletrans"
  ],
  [
    "قيمة العرضة السعودية للمركز الوطني",
    "The value of the Saudi Ardha to the National Centre",
    "translate",
    "googletrans"
  ],
  [
    "قيود",
    "Restrictions",
    "translate",
    "googletrans"
  ],
  [
    "كالو",
    "Kalo",
    "translate",
    "googletrans"
  ],
  [
    "كتابة ابداعية",
    "Creative writing",
    "translate",
    "googletrans"
  ],
  [
    "كتابة محتوي +تصاميم ابداعية",
    "Content writing + creative designs",
    "translate",
    "googletrans"
  ],
  [
    "كراتين مياه نوفا عدد 10 لكل يوم",
    "Nova water cartons 10 per day",
    "translate",
    "googletrans"
  ],
  [
    "كراسي صوفا عدد 6 مع طاولات عدد 4",
    "Sofa chairs number 6 with tables number 4",
    "translate",
    "googletrans"
  ],
  [
    "كراسي للحضور عدد 80 كرسي",
    "Chairs for attendees Number of 80 chair",
    "translate",
    "googletrans"
  ],
  [
    "كروز السعودية",
    "Cruise Saudi Arabia",
    "translate",
    "googletrans"
  ],
  [
    "كفالة",
    "Bail",
    "translate",
    "googletrans"
  ],
  [
    "كنان العقارية",
    "Kenan Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "كوفي بريك منوع",
    "Assorted coffee break",
    "translate",
    "googletrans"
  ],
  [
    "لافيرن للعطور",
    "Laverne Perfumes",
    "translate",
    "googletrans"
  ],
  [
    "لام لتأجير آلة أيس كريم",
    "Lam to rent an ice cream machine",
    "translate",
    "googletrans"
  ],
  [
    "لامارا للاحتفالات والمؤتمرات والمعارض",
    "Lamara for celebrations, conferences and exhibitions",
    "translate",
    "googletrans"
  ],
  [
    "لجام الرياضية | LEEJAM",
    "Lejam Sports | LEEJAM",
    "translate",
    "googletrans"
  ],
  [
    "لمونتاج والإخراج (مونتاج وإخراج فيديو واحد نهائي، يشمل اختيار اللقطات وترتيب المشاهد ومعالجة الألوان والصوت)",
    "For editing and directing (editing and directing one final video, including choosing shots, arranging scenes, and color and sound processing)",
    "translate",
    "googletrans"
  ],
  [
    "مؤثرين لتغطية مؤتمر ومعرض الحج",
    "Influencers to cover the Hajj conference and exhibition",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة آرت شوت للدعاية والاعلان",
    "Art Shot Advertising Corporation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة أصالة الضيافة للمناسبات",
    "Asala Hospitality Events Establishment",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة أصالة الضیافة للمناسبات",
    "Asala Al Dhiyafah Events Establishment",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة أضواء الفن للفعاليات الترفيهية",
    "Adwaa Al Fan Foundation for Entertainment Events",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة أنتاج التجريد للانتاج الاعلاني",
    "Abstract Production Foundation for advertising production",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة أون ست ميديا برودكشن",
    "Onset Media Production Corporation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة اربع الوان",
    "Four Colors Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة اركان لامعة",
    "Brilliant Arkan Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة اسرار الاحتراف للفعاليات الترفيهية",
    "Professional Secrets Foundation for Entertainment Events",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة البارحة للتجارة",
    "Al Barha Trading Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة البنفسجي المبدع",
    "Creative Violet Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة التركيز الحقيقي لخدمات الاعمال",
    "Real Focus Business Services Corporation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة الترويج الفني للدعاية والإعلان",
    "Artistic Promotion and Advertising Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة الترويج الفني للدعاية والاعلان",
    "Artistic Promotion and Advertising Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة السلسلة",
    "Al-Silsilah Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة العناية بالمنتج للتجارة",
    "Product Care Trading Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة الملك خالد",
    "King Khalid Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة الناسخ العربي للدعاية والإعلان",
    "Al-Nasikh Al-Arabi Advertising Establishment",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة الهدايا الدعائية للتجارة",
    "Promotional Gifts Trading Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة بدائل الإعمار للمقاولات",
    "Alternatives Al-Emar Contracting Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة بلاي للترفيه",
    "Play Entertainment Corporation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة بندر حسين محمد عطافي",
    "Bandar Hussein Muhammad Atafy Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة تمور قوت للتجارة",
    "Qout Dates Trading Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة تمور قوت للتجارة\nالرياض\nحي الياسمين",
    "Qout Dates Trading Est\nRiyadh\nAl-Yasmine neighborhood",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة جاد الفن التجارية",
    "Jad Al Fan Trading Establishment",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة جهينة للديكور",
    "Juhayna Decoration Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة حزة طعام لتقديم الوجبات",
    "Haza Food Foundation for providing meals",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة درر اروي للحفلات",
    "Durar Arwa Foundation for Parties",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة رباب علي محمد هزازي للدعاية",
    "Rabab Ali Muhammad Hazazi Advertising Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة ركن الشموخ للافراح والمناسبات",
    "Rukn Al Shoumoukh Establishment for Weddings and Events",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة زاوية الأعمال للزجاج",
    "Business Corner Glass Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة سعيد محمد بن صالح",
    "Saeed Mohammed bin Saleh Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة سفن آرت للإنتاج الإعلامي المرئي المسموع",
    "Seven Art Foundation for Audiovisual Media Production",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة سلطان عيسي السبيعي",
    "Sultan Issa Al Subaie Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة سليمان الضبيعي",
    "Suleiman Al-Dubaie Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة شامة للدعاية والاعلان",
    "Shamah Advertising Corporation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة عاصم عبدالكريم بن عبدالله الخضير التجارية",
    "Asim Abdul Karim bin Abdullah Al-Khudair Trading Establishment",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة عالم الاستراد للتجارة",
    "Import World Trading Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة عالم الاستيراد للتجارة",
    "Import World Trading Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة علم الغذاء التجارية",
    "Food Science Business Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة عنصر مضئ",
    "Luminous Element Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة فطور غداء لتقديم الوجبات",
    "A breakfast and lunch establishment providing meals",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة فكرة اولي ابيع المواد الغذائية",
    "First Idea Foundation, I sell food",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة فن وضوء للإنتاج الإعلامي المرئي والمسموع",
    "Art and Light Foundation for Audiovisual Media Production",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة قمة الجوهرة للتجارة",
    "Qimma Al-Jawhara Trading Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة مروج الأهلية",
    "Murooj National Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة مزلاج للانتاج الاعلامي المرئي والمسموع",
    "Mazlaj Foundation for Audiovisual Media Production",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة مصطفي جميل للدعاية والاعلان",
    "Mustafa Jameel Foundation for Publicity and Advertising",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة مي جمال الوكيل للتجارة",
    "Mai Jamal Al-Wakeel Trading Est",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة ناصر محمد السبيعي",
    "Nasser Muhammad Al-Subaie Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة نجومنا للفنون",
    "Our Stars Arts Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة نقاء الاعلام للانتاج الفني",
    "Naqaa Al-Elam Foundation for Artistic Production",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة نقاط الثلاث للتصوير الفوتغرافي",
    "Three Points Photography Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسة نقلاء عبدالله للمياه والمشروبات",
    "Naqla Abdullah Water and Beverage Establishment",
    "translate",
    "googletrans"
  ],
  [
    "مؤسسةرتيب لتنظيم الفعاليات",
    "Ratib Foundation for Organizing Events",
    "translate",
    "googletrans"
  ],
  [
    "مارس للإبداع",
    "March for creativity",
    "translate",
    "googletrans"
  ],
  [
    "مجلس ريادة الأعمال التاسع ضيافه 40 شخص",
    "Ninth Entrepreneurship Council Hospitality 40 person",
    "translate",
    "googletrans"
  ],
  [
    "مجلس ريادة الأعمال التاسع قهوجي وتمر",
    "Ninth Entrepreneurship Council Kahveji and Tamr",
    "translate",
    "googletrans"
  ],
  [
    "مجمع الرعاية الفريدة الطبية",
    "Unique Medical Care Complex",
    "translate",
    "googletrans"
  ],
  [
    "مجموعة الاصرار للعلاقات العامة و الاتصال",
    "Al-Asrar Group for Public Relations and Communication",
    "translate",
    "googletrans"
  ],
  [
    "محتوى السوشيل ميديا",
    "Social media content",
    "translate",
    "googletrans"
  ],
  [
    "محطة بوابة البحر الاحمر",
    "Red Sea Gate Station",
    "translate",
    "googletrans"
  ],
  [
    "محفظة برق",
    "Lightning wallet",
    "translate",
    "googletrans"
  ],
  [
    "محفظة دراية",
    "Derayah wallet",
    "translate",
    "googletrans"
  ],
  [
    "محمد القحطاني",
    "Muhammad Al-Qahtani",
    "translate",
    "googletrans"
  ],
  [
    "مخبوزات فونتي",
    "Fonti Bakery",
    "translate",
    "googletrans"
  ],
  [
    "مخبوزات مروج",
    "Murooj Bakery",
    "translate",
    "googletrans"
  ],
  [
    "مدارس ابن رشد",
    "Ibn Rushd Schools",
    "translate",
    "googletrans"
  ],
  [
    "مدارس الآرقم",
    "Al-Arqam Schools",
    "translate",
    "googletrans"
  ],
  [
    "مدارس التربية النموذجية",
    "Model education schools",
    "translate",
    "googletrans"
  ],
  [
    "مدارس الغد الاهلية",
    "Al-Ghad National Schools",
    "translate",
    "googletrans"
  ],
  [
    "مدارس تطلعات",
    "Aspirations schools",
    "translate",
    "googletrans"
  ],
  [
    "مدارس دوم العالمية",
    "Dome International Schools",
    "translate",
    "googletrans"
  ],
  [
    "مدارس منارات الرياض",
    "Manarat Schools Riyadh",
    "translate",
    "googletrans"
  ],
  [
    "مدارس مياسين المعرفه",
    "Mayasin Al-Ma'rifa Schools",
    "translate",
    "googletrans"
  ],
  [
    "مدرب ورشة العمل - حرفي جلود",
    "Workshop instructor - leather craftsman",
    "translate",
    "googletrans"
  ],
  [
    "مدرب ورشة العمل - حرفي مسبح",
    "Workshop Instructor - Pool Craftsman",
    "translate",
    "googletrans"
  ],
  [
    "مدى العقارية",
    "Mada Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "مدير مشروع",
    "Project manager",
    "translate",
    "googletrans"
  ],
  [
    "مدينة الرائدة الرقمية",
    "Pioneering Digital City",
    "translate",
    "googletrans"
  ],
  [
    "مذهلة",
    "Amazing",
    "translate",
    "googletrans"
  ],
  [
    "مركز الملك سلمان للابحاث والاعاقة.",
    "King Salman Center for Research and Disability.",
    "translate",
    "googletrans"
  ],
  [
    "مركز الوطني للنخيل والتمور",
    "National Center for Palms and Dates",
    "translate",
    "googletrans"
  ],
  [
    "مزاج مغربي",
    "Moroccan mood",
    "translate",
    "googletrans"
  ],
  [
    "مساعد مصور فيديو (طوال فترة التصوير لدعم تجهيز المعدات والتصوير والمقابلات، لمدة يومين)",
    "Assistant videographer (during the filming period to support equipment preparation, photography and interviews, for two days)",
    "translate",
    "googletrans"
  ],
  [
    "مستحقات نهاية الخدمة",
    "End of service benefits",
    "translate",
    "googletrans"
  ],
  [
    "مستشفئ التخصصي الطبي",
    "Specialized Medical Hospital",
    "translate",
    "googletrans"
  ],
  [
    "مستشفئ الحياة",
    "Al-Hayat Hospital",
    "translate",
    "googletrans"
  ],
  [
    "مستشفى آماد",
    "Amad Hospital",
    "translate",
    "googletrans"
  ],
  [
    "مستشفى الحبيب",
    "Al Habib Hospital",
    "translate",
    "googletrans"
  ],
  [
    "مستشفى المواساة",
    "Mouwasat Hospital",
    "translate",
    "googletrans"
  ],
  [
    "مستشفى سند آستر",
    "Sanad Aster Hospital",
    "translate",
    "googletrans"
  ],
  [
    "مستشفى ظافر",
    "Dhafer Hospital",
    "translate",
    "googletrans"
  ],
  [
    "مستشفيات الرعاية الطبية",
    "Medical care hospitals",
    "translate",
    "googletrans"
  ],
  [
    "مستشفيات مديدة",
    "Long hospitals",
    "translate",
    "googletrans"
  ],
  [
    "مستشفی الحمادي",
    "Al Hammadi Hospital",
    "translate",
    "googletrans"
  ],
  [
    "مستقبل الاستثمار",
    "The future of investment",
    "translate",
    "googletrans"
  ],
  [
    "مسرح خشبي مقاس 4*15م ارتفاع 60سم",
    "Wooden stage, size 4*15m, height 60cm",
    "translate",
    "googletrans"
  ],
  [
    "مشاركة كود في فعاليات عالمية",
    "Code participation in international events",
    "translate",
    "googletrans"
  ],
  [
    "مشاركة كود في فعاليات محلية",
    "Sharing the code in local events",
    "translate",
    "googletrans"
  ],
  [
    "مشتريات البوفية",
    "Buffet purchases",
    "translate",
    "googletrans"
  ],
  [
    "مشروع الترويج الدولي",
    "International promotion project",
    "translate",
    "googletrans"
  ],
  [
    "مشروع التسويق و الفعاليات لمركز ريادة\nالاعمال الرقمية\nتعميد رقم 5584",
    "Marketing and events project for the Riyada Centre\nDigital business\nChristening number 5584",
    "translate",
    "googletrans"
  ],
  [
    "مشروع دمج قوائم الطعام\nخطاب تعميد رقم 0010006985",
    "Menu integration project\nBaptism letter No. 0010006985",
    "translate",
    "googletrans"
  ],
  [
    "مشروع ضيوف الرحمن",
    "Guests of God Project",
    "translate",
    "googletrans"
  ],
  [
    "مصاريف صيانة المكتب",
    "Office maintenance expenses",
    "translate",
    "googletrans"
  ],
  [
    "مصاريف صيانة باب الشركة",
    "Company door maintenance expenses",
    "translate",
    "googletrans"
  ],
  [
    "مصنع صديق البيئه",
    "Environmentally friendly factory",
    "translate",
    "googletrans"
  ],
  [
    "مصور (فوتو)\nلقاء ضيوف من أمريكا",
    "Photographer (photo)\nMeeting guests from America",
    "translate",
    "googletrans"
  ],
  [
    "مصور فوتغرافي",
    "Photographer",
    "translate",
    "googletrans"
  ],
  [
    "مصور فوتغرافي\nمصور فيديو\nمونتاج\nبرنامج الابتكار المؤسسي (ورش عمل مكثفة)",
    "Photographer\nVideographer\nAnd montage\nCorporate Innovation Program (Intensive Workshops)",
    "translate",
    "googletrans"
  ],
  [
    "مصور فوتغرافي\nمصور فيديو\nمونتاج\nسلسلة لقاءات القطاع الدفاعي",
    "Photographer\nVideographer\nAnd montage\nDefense sector meetings series",
    "translate",
    "googletrans"
  ],
  [
    "مصور فيديو",
    "Videographer",
    "translate",
    "googletrans"
  ],
  [
    "مصور(فوتو، فيديو)\nديوانية كود",
    "Photographer (photo, video)\nDiwaniyah Code",
    "translate",
    "googletrans"
  ],
  [
    "مصور(فوتو، فيديو) رواد الألعاب السعودية",
    "Photographer (photo, video), pioneers of Saudi games",
    "translate",
    "googletrans"
  ],
  [
    "مطار الملك خالد",
    "King Khaled Airport",
    "translate",
    "googletrans"
  ],
  [
    "مطارات القابضة",
    "Airports Holdings",
    "translate",
    "googletrans"
  ],
  [
    "مطعم الرومنسية",
    "Romance Restaurant",
    "translate",
    "googletrans"
  ],
  [
    "مطعم توباز لصاحبه سمير عبد العزيز ابراهيم المحيش",
    "Topaz Restaurant, owned by Samir Abdel Aziz Ibrahim Al-Muhaish",
    "translate",
    "googletrans"
  ],
  [
    "مطعم شرمبشاك",
    "Shrimpshack restaurant",
    "translate",
    "googletrans"
  ],
  [
    "مطعم قدر كبسة",
    "Qadr Kabsa Restaurant",
    "translate",
    "googletrans"
  ],
  [
    "مطعم كالو",
    "Kalo Restaurant",
    "translate",
    "googletrans"
  ],
  [
    "مطعم كودو",
    "Kudo Restaurant",
    "translate",
    "googletrans"
  ],
  [
    "مطعم ليست لتقديم الوجبات",
    "Restaurant is not for serving meals",
    "translate",
    "googletrans"
  ],
  [
    "مظلات الحج مع تصميم شعار الهيئة",
    "Hajj umbrellas with the authority’s logo design",
    "translate",
    "googletrans"
  ],
  [
    "معرض الدفاع العالمي",
    "World Defense Exhibition",
    "translate",
    "googletrans"
  ],
  [
    "مغنى العقارية",
    "Moghna Real Estate",
    "translate",
    "googletrans"
  ],
  [
    "مكة المكرمة الفرعي",
    "Mecca sub-division",
    "translate",
    "googletrans"
  ],
  [
    "مكتب التصنيف للخدمات التجارية",
    "Classification Office for Commercial Services",
    "translate",
    "googletrans"
  ],
  [
    "مكتب عبدالرحمن الشدوخي محاسبون ومراجعون قانونيون",
    "Abdul Rahman Al-Shadoukhi Office of Chartered Accountants and Auditors",
    "translate",
    "googletrans"
  ],
  [
    "مكتب محمد اليزيدي للمحاماة",
    "Muhammad Al-Yazidi Law Office",
    "translate",
    "googletrans"
  ],
  [
    "مكتبة العبيكان",
    "Obeikan Library",
    "translate",
    "googletrans"
  ],
  [
    "منال بن دايل",
    "Manal bin Dayel",
    "translate",
    "googletrans"
  ],
  [
    "مهرجان الهجن",
    "Camel Festival",
    "translate",
    "googletrans"
  ],
  [
    "موسسة سكن",
    "Housing institution",
    "translate",
    "googletrans"
  ],
  [
    "موسسة نقاط الثلاث للتصوير الفوتوغرافي",
    "Three Points Photography Foundation",
    "translate",
    "googletrans"
  ],
  [
    "مونتاج",
    "montage",
    "translate",
    "googletrans"
  ],
  [
    "موهد إقبال موهد ياسين",
    "Date of Iqbal Maud Yasin",
    "translate",
    "googletrans"
  ],
  [
    "موهوب",
    "talented",
    "translate",
    "googletrans"
  ],
  [
    "مياه بيرين",
    "Perrin water",
    "translate",
    "googletrans"
  ],
  [
    "مياه زلال",
    "Albumin water",
    "translate",
    "googletrans"
  ],
  [
    "مياه فيحاء",
    "Fayhaa water",
    "translate",
    "googletrans"
  ],
  [
    "مُزن | MOZN",
    "Mozn | MOZN",
    "translate",
    "googletrans"
  ],
  [
    "نادك",
    "Call you",
    "translate",
    "googletrans"
  ],
  [
    "نادي الابل",
    "Camel Club",
    "translate",
    "googletrans"
  ],
  [
    "نادي الازياء",
    "Fashion club",
    "translate",
    "googletrans"
  ],
  [
    "نادي الازياد",
    "Al-Aziyad Club",
    "translate",
    "googletrans"
  ],
  [
    "نادي الصقور",
    "Falcons Club",
    "translate",
    "googletrans"
  ],
  [
    "ناصر القطامي",
    "Nasser Al-Qatami",
    "translate",
    "googletrans"
  ],
  [
    "ناصر بن جعوان",
    "Nasser bin Jawan",
    "translate",
    "googletrans"
  ],
  [
    "ناقل اكسبريس",
    "Naqel Express",
    "translate",
    "googletrans"
  ],
  [
    "نايف بن هذال",
    "Nayef bin Hazal",
    "translate",
    "googletrans"
  ],
  [
    "نبض",
    "to throb",
    "translate",
    "googletrans"
  ],
  [
    "نجد",
    "We find",
    "translate",
    "googletrans"
  ],
  [
    "نجود السويط",
    "Nujoud Al-Suwait",
    "translate",
    "googletrans"
  ],
  [
    "نعناع",
    "mint",
    "translate",
    "googletrans"
  ],
  [
    "نقل المواد والمعدات",
    "Transportation of materials and equipment",
    "translate",
    "googletrans"
  ],
  [
    "نقل رواد الألعاب السعودية",
    "Transporting Saudi Games Pioneers",
    "translate",
    "googletrans"
  ],
  [
    "نوادي الاجيال",
    "Generation clubs",
    "translate",
    "googletrans"
  ],
  [
    "نورة الشيباني",
    "Noura Al-Shaibani",
    "translate",
    "googletrans"
  ],
  [
    "نورة العجمي",
    "Noura Al-Ajmi",
    "translate",
    "googletrans"
  ],
  [
    "هاف",
    "Half",
    "translate",
    "googletrans"
  ],
  [
    "هدايا دروع تكريم",
    "Honorary shield gifts",
    "translate",
    "googletrans"
  ],
  [
    "هذا العرض ساري لمدة 90 يوما من تاريخ اصدار العرض",
    "This offer is valid for 90 days from the date of issue of the offer",
    "translate",
    "googletrans"
  ],
  [
    "هنوفيرين",
    "Honovirin",
    "translate",
    "googletrans"
  ],
  [
    "وادي الصمان",
    "Wadi Al-Summan",
    "translate",
    "googletrans"
  ],
  [
    "ودائع",
    "Deposits",
    "translate",
    "googletrans"
  ],
  [
    "ورش عمل الجلود والسبح",
    "Leather and rosary workshops",
    "translate",
    "googletrans"
  ],
  [
    "ورشة البناء بالطين (مبخرة بالمدكوك)",
    "Clay building workshop (incense burner with hammer)",
    "translate",
    "googletrans"
  ],
  [
    "ورشة البناء بالطين (مبخرة بالمدكوك): 288 مشارك",
    "Clay building workshop (rammed incense burner): 288 participant",
    "translate",
    "googletrans"
  ],
  [
    "ورشة التطريز (ميدالية بالتطريز على الخشب)",
    "Embroidery workshop (medal embroidery on wood)",
    "translate",
    "googletrans"
  ],
  [
    "ورشة التطريز والمنسوجات (فاصل كتاب)",
    "Embroidery and Textiles Workshop (Book Break)",
    "translate",
    "googletrans"
  ],
  [
    "ورشة الجص (قاعدة كوب من الجبس)",
    "Plaster workshop (gypsum cup base)",
    "translate",
    "googletrans"
  ],
  [
    "ورشة حياكة السدو ميدالية أو إسورة",
    "Sadu weaving workshop, medal or bracelet",
    "translate",
    "googletrans"
  ],
  [
    "ورشة عبد الكريم ابراهيم عبدالله الثميري",
    "Workshop of Abdul Karim Ibrahim Abdullah Al-Thumairy",
    "translate",
    "googletrans"
  ],
  [
    "وزارة الإتصالات",
    "Ministry of Communications",
    "translate",
    "googletrans"
  ],
  [
    "وزارة الاتصالات وتقنية المعلومات",
    "Ministry of Communications and Information Technology",
    "translate",
    "googletrans"
  ],
  [
    "وزارة البلديات والإسكان",
    "Ministry of Municipalities and Housing",
    "translate",
    "googletrans"
  ],
  [
    "وزارة البيئة",
    "Ministry of Environment",
    "translate",
    "googletrans"
  ],
  [
    "وزارة الموارد البشرية والتنمية الاجتماعية",
    "Ministry of Human Resources and Social Development",
    "translate",
    "googletrans"
  ],
  [
    "وصف الأعمال المسلمة إعداد وتنفيذ فيديو سينمائي تسويقي يبرز منصة الأعمال كوجهة موحدة تمّكن المستثمرين وأصحاب الأعمال من الوصول إلى الخدمات الحكومية بسهولة وكفاءة. تعتمد الفكرة على سرد بصري جذاب يحاكي رحلة المستثمر ويبرز أثر المنصة في تبسيط الإجراءات وتسريع إنجاز الأعمال. ويوظف الفيديو مشاهد واقعية وهوية بصرية احترافية تعزز الوعي بالمنصة وخدماتها ومزاياها، بهدف بناء صورة ذهنية قوية وترسيخ مكانة المنصة كحل رقمي داعم لبيئة أعمال أكثر سهولة وتنافسية.",
    "Description of the delivered business: Preparing and implementing a cinematic marketing video that highlights the business platform as a unified destination that enables investors and business owners to access government services easily and efficiently. The idea is based on an attractive visual narrative that simulates the investor's journey and highlights the impact of the platform in simplifying procedures and accelerating business completion. The video employs realistic scenes and a professional visual identity that enhances awareness of the platform, its services and its benefits, with the aim of building a strong mental image and consolidating the platform’s position as a digital solution that supports a more accessible and competitive business environment.",
    "translate",
    "googletrans"
  ],
  [
    "وكالات محلية",
    "Local agencies",
    "translate",
    "googletrans"
  ],
  [
    "وكالة جسور",
    "Jusoor Agency",
    "translate",
    "googletrans"
  ],
  [
    "وكالة خطة لتسويق",
    "Marketing plan agency",
    "translate",
    "googletrans"
  ],
  [
    "وكالة خطة للتسويق",
    "Marketing plan agency",
    "translate",
    "googletrans"
  ],
  [
    "وكالة شامة للانتاج الصوتي والمرئي\nبرنامج الابتكار المؤسسي (ورش عمل مكثفة)",
    "Shamah Agency for Audio and Visual Production\nCorporate Innovation Program (Intensive Workshops)",
    "translate",
    "googletrans"
  ],
  [
    "وكالة شامة للانتاج الصوتي والمرئي\nسلسلة لقاءات القطاع الدفاعي",
    "Shamah Agency for Audio and Visual Production\nDefense sector meetings series",
    "translate",
    "googletrans"
  ],
  [
    "وكالة شامه للإنتاج الصوتي والمرئي",
    "Shamah Agency for Audio and Visual Production",
    "translate",
    "googletrans"
  ],
  [
    "وكالة صيت كوم للدعاية والاعلان",
    "Sayet Com Advertising Agency",
    "translate",
    "googletrans"
  ],
  [
    "وكالة كلك للفعاليات",
    "Kalak Events Agency",
    "translate",
    "googletrans"
  ],
  [
    "وكالة نوب",
    "Nob Agency",
    "translate",
    "googletrans"
  ],
  [
    "وكاله سواحل الغربيه للدعاية والاعلان",
    "Western Coast Advertising Agency",
    "translate",
    "googletrans"
  ],
  [
    "يلو التعليمية",
    "Yellow Educational",
    "translate",
    "googletrans"
  ],
  [
    "ڈمصنع صديق البي",
    "Siddiq Al-Bay Factory",
    "translate",
    "googletrans"
  ],
  [
    "‏مكتب بسام علي الظبي محاسبون قانونين",
    "Bassam Ali Al Dhabi Certified Public Accountants Office",
    "translate",
    "googletrans"
  ],
  [
    "ﺷﺮﻛﺔ ﻣﺴﺎر اﻟﺘﻔﻮق اﻟﺘﺠﺎرﻳﺔ",
    "Masar Al-Tafawaq Trading Company",
    "translate",
    "googletrans"
  ]
]


def run_seed(env):
    Cache = env['hroof.translation.cache'].sudo().with_context(hroof_auto_cache=True)

    # Fetch existing keys in one query for fast idempotent deduplication
    existing_keys = set(
        Cache.search([('source_lang', '=', 'ar'), ('target_lang', '=', 'en')]).mapped(
            lambda r: (r.source_hash, r.translation_mode)
        )
    )

    to_create = []
    skipped = 0
    seen_in_seed = set()

    for source_text, translated_text, mode, provider in SEED_ENTRIES:
        norm = normalize_translation_source(source_text)
        if not norm or not translated_text:
            skipped += 1
            continue
        shash = compute_source_hash(norm)
        key = (shash, mode)
        if key in existing_keys or key in seen_in_seed:
            skipped += 1
            continue
        seen_in_seed.add(key)
        to_create.append({
            'source_text': norm,
            'translated_text': translated_text,
            'source_lang': 'ar',
            'target_lang': 'en',
            'translation_mode': mode,
            'provider': provider,
            'is_manual': False,
            'hit_count': 1,
        })

    inserted = 0
    batch_size = 200
    for i in range(0, len(to_create), batch_size):
        batch = to_create[i:i + batch_size]
        Cache.create(batch)
        inserted += len(batch)

    env.cr.commit()
    total_now = Cache.search_count([('source_lang', '=', 'ar'), ('target_lang', '=', 'en')])
    print(f'[HROOF SEED] Done! inserted={inserted}, skipped_existing={skipped}, total_cache_rows={total_now}')


# Auto-execute when piped into `odoo-bin shell`
if 'env' in globals():
    run_seed(env)
