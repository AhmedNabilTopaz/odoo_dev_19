"""Idempotent QAS / Production EN -> AR Seed Script for hroof.translation.cache.

Generated from hroof_a7eh English dynamic report strings (token-protected & verified).
- Never modifies any business records.
- Never overwrites existing cache entries or pinned manual overrides (is_manual=True).
- Safe to run multiple times (100% idempotent).

Run on Odoo.sh QAS shell:
    odoo-bin shell < ~/src/user/hroof_module_customization/scripts/seed_translation_cache_en_ar_qas.py
"""

from odoo.addons.hroof_module_customization.models.hroof_translation_cache import (
    compute_source_hash,
    normalize_translation_source,
)

SEED_ENTRIES = [
  [
    "12 - Mohammed Nasser Mohammed AlWazrah",
    "12 - محمد ناصر محمد الوازراه",
    "transliterate",
    "transliterator"
  ],
  [
    "13 - Tariq Ahmed Bahamam",
    "13 - طارق أحمد باهامام",
    "transliterate",
    "transliterator"
  ],
  [
    "19 - Layan Khalid bin Mohammed AlOsaimi",
    "19 - لايان خالد بين محمد الوسايمي",
    "transliterate",
    "transliterator"
  ],
  [
    "24 - Ghyoum Nayef AlOtaibi",
    "24 - غيوم ناييف الوتايبي",
    "transliterate",
    "transliterator"
  ],
  [
    "25 - Mohammed Abdullah Salem Alkaf",
    "25 - محمد عبدالله ساليم الكاف",
    "transliterate",
    "transliterator"
  ],
  [
    "26 - khalid alshammary",
    "26 - خالد الشامماري",
    "transliterate",
    "transliterator"
  ],
  [
    "28 - Elshaweesh Hashem Sari",
    "28 - يلشاويش هاشيم ساري",
    "transliterate",
    "transliterator"
  ],
  [
    "34 - Beshoy Ehab Fikry Zaki",
    "34 - بيشوي إيهاب فيكري زاكي",
    "transliterate",
    "transliterator"
  ],
  [
    "37 - Michael Ehab Anis Ibrahim",
    "37 - ميتشايل إيهاب انيس إبراهيم",
    "transliterate",
    "transliterator"
  ],
  [
    "41 - Abdullah Salah Mohammed Abdelghany",
    "41 - عبدالله صلاح محمد ابديلغاني",
    "transliterate",
    "transliterator"
  ],
  [
    "42 - Ehab Ezzat Elsayed Abdelmagid",
    "42 - إيهاب يززات يلساييد ابديلماجيد",
    "transliterate",
    "transliterator"
  ],
  [
    "43 - Salma Mustafa Elsayed AbdelAal",
    "43 - سلمى مصطفى يلساييد ابديلال",
    "transliterate",
    "transliterator"
  ],
  [
    "44 - Mostafa Mahmoud Mohamed Elsayed Mahmoud",
    "44 - مصطفى محمود محمد يلساييد محمود",
    "transliterate",
    "transliterator"
  ],
  [
    "45 - Laila Mansour Saleh Alali",
    "45 - لايلا منصور صالح الالي",
    "transliterate",
    "transliterator"
  ],
  [
    "ABDULLAH MOHAMMED",
    "عبدالله محمد",
    "transliterate",
    "transliterator"
  ],
  [
    "AL FAHAD SERVICES",
    "ال فهد سيرفيكيس",
    "transliterate",
    "transliterator"
  ],
  [
    "ALEPH",
    "اليف",
    "transliterate",
    "transliterator"
  ],
  [
    "ALSAMHANIA DEVELOPMENT",
    "السامهانيا ديفيلوبمينت",
    "transliterate",
    "transliterator"
  ],
  [
    "AMZAN TRADING ESTABLISHMENT",
    "امزان ترادينج يستابليشمينت",
    "transliterate",
    "transliterator"
  ],
  [
    "ARABSSTOCK UK LTD",
    "ارابسستوكك وك لتد",
    "transliterate",
    "transliterator"
  ],
  [
    "AWS",
    "اوس",
    "transliterate",
    "transliterator"
  ],
  [
    "AYA Azzaa",
    "ايا اززا",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdalah Faisal",
    "ابدالاه فيصل",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdelaziz Khatab",
    "عبدالعزيز خاتاب",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdelrahman Mohamed Helmy khedr",
    "عبدالرحمن محمد هيلمي خيدر",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdelrhman Magdy",
    "ابديلرهمان ماجدي",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdulla Alharani",
    "ابدوللا الهاراني",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdullah Alshafei",
    "عبدالله الشافيي",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdullah Salah Mohammed Abdelghany",
    "عبدالله صلاح محمد ابديلغاني",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdulmohsin Qadi",
    "ابدولموهسين قادي",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdulrahman Rabie",
    "عبدالرحمن رابي",
    "transliterate",
    "transliterator"
  ],
  [
    "Abdulwahed Alzubaidi",
    "ابدولواهيد الزوبايدي",
    "transliterate",
    "transliterator"
  ],
  [
    "Abeer Saeed",
    "ابير سعيد",
    "transliterate",
    "transliterator"
  ],
  [
    "Aber AL Qahtani",
    "ابير ال القحطاني",
    "transliterate",
    "transliterator"
  ],
  [
    "Abrar Ahmed",
    "ابرار أحمد",
    "transliterate",
    "transliterator"
  ],
  [
    "Accelerate Group",
    "اككيليرات جروب",
    "transliterate",
    "transliterator"
  ],
  [
    "Adel Alzahrany",
    "عادل الزاهراني",
    "transliterate",
    "transliterator"
  ],
  [
    "Adobe",
    "ادوب",
    "transliterate",
    "transliterator"
  ],
  [
    "Advisory Board Centre Pty Ltd",
    "ادفيسوري بوارد كينتر بتي لتد",
    "transliterate",
    "transliterator"
  ],
  [
    "Ahmed Fadl",
    "أحمد فادل",
    "transliterate",
    "transliterator"
  ],
  [
    "Ahmed Sherif",
    "أحمد شريف",
    "transliterate",
    "transliterator"
  ],
  [
    "Ahmed waled",
    "أحمد واليد",
    "transliterate",
    "transliterator"
  ],
  [
    "Akrm",
    "اكرم",
    "transliterate",
    "transliterator"
  ],
  [
    "Alanoud Aldakan",
    "الانود الداكان",
    "transliterate",
    "transliterator"
  ],
  [
    "Alanoud Almoutary",
    "الانود الموتاري",
    "transliterate",
    "transliterator"
  ],
  [
    "Albatool Alotaibi",
    "الباتول الوتايبي",
    "transliterate",
    "transliterator"
  ],
  [
    "Alhanoud Almatri",
    "الهانود الماتري",
    "transliterate",
    "transliterator"
  ],
  [
    "Ali Salama",
    "علي سالاما",
    "transliterate",
    "transliterator"
  ],
  [
    "Amazon",
    "امازون",
    "transliterate",
    "transliterator"
  ],
  [
    "Amazon SA",
    "امازون سا",
    "transliterate",
    "transliterator"
  ],
  [
    "Americas Sales Office",
    "اميريكاس ساليس وففيك",
    "transliterate",
    "transliterator"
  ],
  [
    "Americas Sales, Services",
    "اميريكاس ساليس سيرفيكيس",
    "transliterate",
    "transliterator"
  ],
  [
    "Amgad mohamed",
    "امجاد محمد",
    "transliterate",
    "transliterator"
  ],
  [
    "Ammar Almessady",
    "اممار الميسسادي",
    "transliterate",
    "transliterator"
  ],
  [
    "Anas mohamed ahmed",
    "اناس محمد أحمد",
    "transliterate",
    "transliterator"
  ],
  [
    "Anthropic (Claude)",
    "انثروبيك كلاودي",
    "transliterate",
    "transliterator"
  ],
  [
    "Areej Sami",
    "اريج سامي",
    "transliterate",
    "transliterator"
  ],
  [
    "Asia/Pacific Sales Office",
    "اسياباكيفيك ساليس وففيك",
    "transliterate",
    "transliterator"
  ],
  [
    "Asia/Pacific Services and R&D",
    "اسياباكيفيك سيرفيكيس اند رد",
    "transliterate",
    "transliterator"
  ],
  [
    "Assem Mohamed",
    "اسسيم محمد",
    "transliterate",
    "transliterator"
  ],
  [
    "Atheer Elofi",
    "اثير يلوفي",
    "transliterate",
    "transliterator"
  ],
  [
    "Ayaa Albeshary",
    "ايا البيشاري",
    "transliterate",
    "transliterator"
  ],
  [
    "Ayman Alsadey",
    "أيمن الساديي",
    "transliterate",
    "transliterator"
  ],
  [
    "Bab Samhan",
    "باب سامهان",
    "transliterate",
    "transliterator"
  ],
  [
    "Badr Aldosari",
    "بادر الدوساري",
    "transliterate",
    "transliterator"
  ],
  [
    "Badr Saeed",
    "بادر سعيد",
    "transliterate",
    "transliterator"
  ],
  [
    "Baraa Ahmed Abdelfattah",
    "بارا أحمد ابديلفاتتاه",
    "transliterate",
    "transliterator"
  ],
  [
    "Beautiful.ai",
    "بياوتيفولاي",
    "transliterate",
    "transliterator"
  ],
  [
    "Bomo Fresh chocolate",
    "بومو فريش تشوكولات",
    "transliterate",
    "transliterator"
  ],
  [
    "Bostani Chocolate",
    "بوستاني تشوكولات",
    "transliterate",
    "transliterator"
  ],
  [
    "Brand24",
    "براند",
    "transliterate",
    "transliterator"
  ],
  [
    "CHATGPT",
    "تشاتجبت",
    "transliterate",
    "transliterator"
  ],
  [
    "CLOUD11 FZE",
    "كلود فز",
    "transliterate",
    "transliterator"
  ],
  [
    "Careem Card",
    "كاريم كارد",
    "transliterate",
    "transliterator"
  ],
  [
    "ClickUp",
    "كليككوب",
    "transliterate",
    "transliterator"
  ],
  [
    "Cloud11",
    "كلود",
    "transliterate",
    "transliterator"
  ],
  [
    "Contabo",
    "كونتابو",
    "transliterate",
    "transliterator"
  ],
  [
    "Crowne Plaza Jeddah",
    "كروون بلازا جيدداه",
    "transliterate",
    "transliterator"
  ],
  [
    "DEDALOS HOLIDAYS P.C.",
    "ديدالوس هوليدايس بك",
    "transliterate",
    "transliterator"
  ],
  [
    "Dalia Salah Al",
    "داليا صلاح ال",
    "transliterate",
    "transliterator"
  ],
  [
    "Dalia Salah Al-Wateedi",
    "داليا صلاح الواتيدي",
    "transliterate",
    "transliterator"
  ],
  [
    "Dashlane",
    "داشلان",
    "transliterate",
    "transliterator"
  ],
  [
    "Diamond Shahin",
    "دياموند شاهين",
    "transliterate",
    "transliterator"
  ],
  [
    "DigitalOcean",
    "ديجيتالوكيان",
    "transliterate",
    "transliterator"
  ],
  [
    "Domino's",
    "دومينوس",
    "transliterate",
    "transliterator"
  ],
  [
    "Doris Choucair",
    "دوريس تشوكاير",
    "transliterate",
    "transliterator"
  ],
  [
    "Dropbox",
    "دروببوكس",
    "transliterate",
    "transliterator"
  ],
  [
    "EIN PRESSWIRE NEWS",
    "يين بريسسوير نيوس",
    "transliterate",
    "transliterator"
  ],
  [
    "EMEA Sales Office",
    "يميا ساليس وففيك",
    "transliterate",
    "transliterator"
  ],
  [
    "EMEA Services, R&D and Headquarters",
    "يميا سيرفيكيس رد اند هيادقوارتيرس",
    "transliterate",
    "transliterator"
  ],
  [
    "ENVATO",
    "ينفاتو",
    "transliterate",
    "transliterator"
  ],
  [
    "EOSP",
    "يوسب",
    "transliterate",
    "transliterator"
  ],
  [
    "Elementor",
    "يليمينتور",
    "transliterate",
    "transliterator"
  ],
  [
    "Ellara Basem",
    "يللارا باسيم",
    "transliterate",
    "transliterator"
  ],
  [
    "Elm Company",
    "يلم كومباني",
    "transliterate",
    "transliterator"
  ],
  [
    "Emad Nabil",
    "يماد نبيل",
    "transliterate",
    "transliterator"
  ],
  [
    "Enigma",
    "ينيجما",
    "transliterate",
    "transliterator"
  ],
  [
    "Event Partner PTE LTD",
    "يفينت بارتنير بت لتد",
    "transliterate",
    "transliterator"
  ],
  [
    "FORESIGHT DATA AGENCY",
    "فوريسيغت داتا اجينكي",
    "transliterate",
    "transliterator"
  ],
  [
    "FREEPIK COMPANY SLU",
    "فريبيك كومباني سلو",
    "transliterate",
    "transliterator"
  ],
  [
    "Facebook",
    "فاكيبوك",
    "transliterate",
    "transliterator"
  ],
  [
    "Fares Hemdan",
    "فاريس هيمدان",
    "transliterate",
    "transliterator"
  ],
  [
    "Faris",
    "فاريس",
    "transliterate",
    "transliterator"
  ],
  [
    "Faris Hemdan",
    "فاريس هيمدان",
    "transliterate",
    "transliterator"
  ],
  [
    "Faten Fayez",
    "فاتين فاييز",
    "transliterate",
    "transliterator"
  ],
  [
    "Figma",
    "فيجما",
    "transliterate",
    "transliterator"
  ],
  [
    "FooEvents",
    "فويفينتس",
    "transliterate",
    "transliterator"
  ],
  [
    "Form Approvals",
    "فورم اببروفالس",
    "transliterate",
    "transliterator"
  ],
  [
    "Francesco Ballestrazz",
    "فرانكيسكو بالليسترازز",
    "transliterate",
    "transliterator"
  ],
  [
    "Freepik",
    "فريبيك",
    "transliterate",
    "transliterator"
  ],
  [
    "Gerges",
    "جيرجيس",
    "transliterate",
    "transliterator"
  ],
  [
    "GoDaddy",
    "جوداددي",
    "transliterate",
    "transliterator"
  ],
  [
    "Google",
    "جوجل",
    "transliterate",
    "transliterator"
  ],
  [
    "Gosi",
    "جوسي",
    "transliterate",
    "transliterator"
  ],
  [
    "HUNGERSTATION COMPANY LLC",
    "هونجيرستاتيون كومباني للك",
    "transliterate",
    "transliterator"
  ],
  [
    "Hady Zidane",
    "هادي زيدان",
    "transliterate",
    "transliterator"
  ],
  [
    "Hager Khames",
    "هاجير خاميس",
    "transliterate",
    "transliterator"
  ],
  [
    "Haitham Zidane",
    "هايثام زيدان",
    "transliterate",
    "transliterator"
  ],
  [
    "Hamad",
    "هاماد",
    "transliterate",
    "transliterator"
  ],
  [
    "Hamad Alabon",
    "هاماد الابون",
    "transliterate",
    "transliterator"
  ],
  [
    "Harbi",
    "الحربي",
    "transliterate",
    "transliterator"
  ],
  [
    "Hootsuite",
    "هوتسويت",
    "transliterate",
    "transliterator"
  ],
  [
    "Hostinger",
    "هوستينجير",
    "transliterate",
    "transliterator"
  ],
  [
    "HubSpot",
    "هوبسبوت",
    "transliterate",
    "transliterator"
  ],
  [
    "HungerStation",
    "هونجيرستاتيون",
    "transliterate",
    "transliterator"
  ],
  [
    "Hussein Ahmed",
    "حسين أحمد",
    "transliterate",
    "transliterator"
  ],
  [
    "INNOVACIENT, LLC",
    "يننوفاكيينت للك",
    "transliterate",
    "transliterator"
  ],
  [
    "Ibrahim Hamoud",
    "إبراهيم هامود",
    "transliterate",
    "transliterator"
  ],
  [
    "Ibraim Alam Sakit",
    "يبرايم الام ساكيت",
    "transliterate",
    "transliterator"
  ],
  [
    "Icebox Communication",
    "يكيبوكس كوممونيكاتيون",
    "transliterate",
    "transliterator"
  ],
  [
    "JAHEZ INTERNATIONAL COMPANY FOR INFORMATION SYSTEMS TECHNOLOGY",
    "جاهيز ينتيرناتيونال كومباني فور ينفورماتيون سيستيمس تيتشنولوجي",
    "transliterate",
    "transliterator"
  ],
  [
    "JISR HR HOLDING LTD",
    "جيسر هر هولدينج لتد",
    "transliterate",
    "transliterator"
  ],
  [
    "Jiyoung yu",
    "جييونج يو",
    "transliterate",
    "transliterator"
  ],
  [
    "KEETA TECHNOLOGIES ARABIA COMPANY LIMITED",
    "كيتا تيتشنولوجييس ارابيا كومباني ليميتيد",
    "transliterate",
    "transliterator"
  ],
  [
    "KEY CAPITAL",
    "كيي كابيتال",
    "transliterate",
    "transliterator"
  ],
  [
    "KHAMSAT",
    "خامسات",
    "transliterate",
    "transliterator"
  ],
  [
    "Kayant Alemayah Company",
    "كايانت اليماياه كومباني",
    "transliterate",
    "transliterator"
  ],
  [
    "Keemart",
    "كيمارت",
    "transliterate",
    "transliterator"
  ],
  [
    "Klavoza Enterprises",
    "كلافوزا ينتيربريسيس",
    "transliterate",
    "transliterator"
  ],
  [
    "LLC",
    "للك",
    "transliterate",
    "transliterator"
  ],
  [
    "Lamya Altasan",
    "لاميا التاسان",
    "transliterate",
    "transliterator"
  ],
  [
    "Layla Alali",
    "لايلا الالي",
    "transliterate",
    "transliterator"
  ],
  [
    "Lean Technologies Saudi for Information Technology Company",
    "ليان تيتشنولوجييس ساودي فور ينفورماتيون تيتشنولوجي كومباني",
    "transliterate",
    "transliterator"
  ],
  [
    "LinkedIn",
    "لينكيدين",
    "transliterate",
    "transliterator"
  ],
  [
    "Lovart AI",
    "لوفارت اي",
    "transliterate",
    "transliterator"
  ],
  [
    "Lusha",
    "لوشا",
    "transliterate",
    "transliterator"
  ],
  [
    "MAF Carrefour KSA",
    "ماف كارريفور كسا",
    "transliterate",
    "transliterator"
  ],
  [
    "MANYCHAT",
    "مانيتشات",
    "transliterate",
    "transliterator"
  ],
  [
    "MBM Services",
    "مبم سيرفيكيس",
    "transliterate",
    "transliterator"
  ],
  [
    "Magnific",
    "ماجنيفيك",
    "transliterate",
    "transliterator"
  ],
  [
    "Mahmoud Magdy",
    "محمود ماجدي",
    "transliterate",
    "transliterator"
  ],
  [
    "Mahmoud Mohamed",
    "محمود محمد",
    "transliterate",
    "transliterator"
  ],
  [
    "Mailchimp",
    "مايلتشيمب",
    "transliterate",
    "transliterator"
  ],
  [
    "Manzoor Alam Khan Mazar",
    "مانزور الام خان مازار",
    "transliterate",
    "transliterator"
  ],
  [
    "Marwa Rakek",
    "ماروا راكيك",
    "transliterate",
    "transliterator"
  ],
  [
    "Marwan Ashraf",
    "ماروان أشرف",
    "transliterate",
    "transliterator"
  ],
  [
    "Mashary Alaskry",
    "ماشاري الاسكري",
    "transliterate",
    "transliterator"
  ],
  [
    "Maya Ahmed",
    "مايا أحمد",
    "transliterate",
    "transliterator"
  ],
  [
    "Maysara Salah Aldeen",
    "مايسارا صلاح الدين",
    "transliterate",
    "transliterator"
  ],
  [
    "Melkartis",
    "ميلكارتيس",
    "transliterate",
    "transliterator"
  ],
  [
    "Microsoft",
    "ميكروسوفت",
    "transliterate",
    "transliterator"
  ],
  [
    "Millennium Copthorne Middle EST HOL",
    "ميلليننيوم كوبثورن ميددل يست هول",
    "transliterate",
    "transliterator"
  ],
  [
    "Mishari Abdulrahman Al",
    "مشاري عبدالرحمن ال",
    "transliterate",
    "transliterator"
  ],
  [
    "Moaiad",
    "مواياد",
    "transliterate",
    "transliterator"
  ],
  [
    "Mohamed Aabdelrady Ahmed",
    "محمد ابديلرادي أحمد",
    "transliterate",
    "transliterator"
  ],
  [
    "Mohamed Al",
    "محمد ال",
    "transliterate",
    "transliterator"
  ],
  [
    "Mohamed Azaz",
    "محمد ازاز",
    "transliterate",
    "transliterator"
  ],
  [
    "Mohamed Yazed",
    "محمد يازيد",
    "transliterate",
    "transliterator"
  ],
  [
    "Mohamed alwazrah",
    "محمد الوازراه",
    "transliterate",
    "transliterator"
  ],
  [
    "Mohammed Mansour",
    "محمد منصور",
    "transliterate",
    "transliterator"
  ],
  [
    "Mohammed Noor",
    "محمد نور",
    "transliterate",
    "transliterator"
  ],
  [
    "Mohammed salman",
    "محمد سلمان",
    "transliterate",
    "transliterator"
  ],
  [
    "Mostafa Youssry",
    "مصطفى يوسسري",
    "transliterate",
    "transliterator"
  ],
  [
    "Mounira Aljabren",
    "مونيرا الجابرين",
    "transliterate",
    "transliterator"
  ],
  [
    "Mudad",
    "موداد",
    "transliterate",
    "transliterator"
  ],
  [
    "Muhammed Habosha",
    "موهامميد هابوشا",
    "transliterate",
    "transliterator"
  ],
  [
    "Muhammed Osama",
    "موهامميد أسامة",
    "transliterate",
    "transliterator"
  ],
  [
    "NAJD WINGS TRAVEL & TOURISM",
    "ناجد وينجس ترافيل & توريسم",
    "transliterate",
    "transliterator"
  ],
  [
    "NOB Marketing Solutions",
    "نوب ماركيتينج سولوتيونس",
    "transliterate",
    "transliterator"
  ],
  [
    "Nada",
    "ندى",
    "transliterate",
    "transliterator"
  ],
  [
    "Nadia Hussein",
    "ناديا حسين",
    "transliterate",
    "transliterator"
  ],
  [
    "Neda Sayed Zakie Hussein",
    "نيدا ساييد زاكي حسين",
    "transliterate",
    "transliterator"
  ],
  [
    "Noha Moahmed",
    "نوها مواهميد",
    "transliterate",
    "transliterator"
  ],
  [
    "Noor",
    "نور",
    "transliterate",
    "transliterator"
  ],
  [
    "ORPIT TECHNOLOGY EST",
    "وربيت تيتشنولوجي يست",
    "transliterate",
    "transliterator"
  ],
  [
    "Odoo",
    "ودو",
    "transliterate",
    "transliterator"
  ],
  [
    "Omar Alharbi",
    "عمر الهاربي",
    "transliterate",
    "transliterator"
  ],
  [
    "OpenArt AI",
    "وبينارت اي",
    "transliterate",
    "transliterator"
  ],
  [
    "Osama Gamal",
    "أسامة جمال",
    "transliterate",
    "transliterator"
  ],
  [
    "PADDLE",
    "باددل",
    "transliterate",
    "transliterator"
  ],
  [
    "PAYPAL",
    "بايبال",
    "transliterate",
    "transliterator"
  ],
  [
    "PIPO Europe Limited",
    "بيبو يوروب ليميتيد",
    "transliterate",
    "transliterator"
  ],
  [
    "PURESPECTRUM UK LIMITED",
    "بوريسبيكتروم وك ليميتيد",
    "transliterate",
    "transliterator"
  ],
  [
    "Pedro Perdigão",
    "بيدرو بيرديجو",
    "transliterate",
    "transliterator"
  ],
  [
    "People Matter FZE",
    "بيوبل ماتتير فز",
    "transliterate",
    "transliterator"
  ],
  [
    "Perihan Ismail",
    "بيريهان يسمايل",
    "transliterate",
    "transliterator"
  ],
  [
    "Photographer",
    "فوتوجرافير",
    "transliterate",
    "transliterator"
  ],
  [
    "Photographer / Mohamed Yazed",
    "فوتوجرافير / محمد يازيد",
    "transliterate",
    "transliterator"
  ],
  [
    "Pipedrive",
    "بيبيدريف",
    "transliterate",
    "transliterator"
  ],
  [
    "Pivotx LLC",
    "بيفوتكس للك",
    "transliterate",
    "transliterator"
  ],
  [
    "Premium Government",
    "بريميوم جوفيرنمينت",
    "transliterate",
    "transliterator"
  ],
  [
    "Projects Manger",
    "بروجيكتس مانجير",
    "transliterate",
    "transliterator"
  ],
  [
    "QR CODE GENERATOR PRO S.L.",
    "قر كود جينيراتور برو سل",
    "transliterate",
    "transliterator"
  ],
  [
    "QR Code Generator",
    "قر كود جينيراتور",
    "transliterate",
    "transliterator"
  ],
  [
    "Qiwa",
    "قيوا",
    "transliterate",
    "transliterator"
  ],
  [
    "Qote",
    "قوت",
    "transliterate",
    "transliterator"
  ],
  [
    "RC HOTELS (PTE) LTD",
    "رك هوتيلس بتي لتد",
    "transliterate",
    "transliterator"
  ],
  [
    "RH",
    "ره",
    "transliterate",
    "transliterator"
  ],
  [
    "RSMG",
    "رسمج",
    "transliterate",
    "transliterator"
  ],
  [
    "Radix Technologies",
    "راديكس تيتشنولوجييس",
    "transliterate",
    "transliterator"
  ],
  [
    "Rahmat",
    "راهمات",
    "transliterate",
    "transliterator"
  ],
  [
    "Rana Alqhtani",
    "رانا القهتاني",
    "transliterate",
    "transliterator"
  ],
  [
    "Ravintola Shelter",
    "رافينتولا شيلتير",
    "transliterate",
    "transliterator"
  ],
  [
    "Rawaan Almutary",
    "راوان الموتاري",
    "transliterate",
    "transliterator"
  ],
  [
    "Reality Code for Information Technology",
    "رياليتي كود فور ينفورماتيون تيتشنولوجي",
    "transliterate",
    "transliterator"
  ],
  [
    "Redaa Mansour",
    "ريدا منصور",
    "transliterate",
    "transliterator"
  ],
  [
    "Reem AL Zahrani",
    "ريم ال الزهراني",
    "transliterate",
    "transliterator"
  ],
  [
    "Rehab Alzohaifi",
    "ريهاب الزوهايفي",
    "transliterate",
    "transliterator"
  ],
  [
    "Render by Aladdin",
    "ريندير بي الاددين",
    "transliterate",
    "transliterator"
  ],
  [
    "Replit",
    "ريبليت",
    "transliterate",
    "transliterator"
  ],
  [
    "Reza Tawfiq",
    "ريزا تاوفيق",
    "transliterate",
    "transliterator"
  ],
  [
    "Riyad Bank",
    "ريياد بانك",
    "transliterate",
    "transliterator"
  ],
  [
    "Riyadh",
    "ريياذ",
    "transliterate",
    "transliterator"
  ],
  [
    "Rose Wood",
    "روس وود",
    "transliterate",
    "transliterator"
  ],
  [
    "SALLA APP EST",
    "ساللا ابب يست",
    "transliterate",
    "transliterator"
  ],
  [
    "SAMYAH HASSAN",
    "سامياه حسن",
    "transliterate",
    "transliterator"
  ],
  [
    "SARAH ALHARBI",
    "سارة الهاربي",
    "transliterate",
    "transliterator"
  ],
  [
    "SARURA",
    "سارورا",
    "transliterate",
    "transliterator"
  ],
  [
    "SASU Melkartis",
    "ساسو ميلكارتيس",
    "transliterate",
    "transliterator"
  ],
  [
    "SAUDI ORGANIZATION FOR CHARTERED AND PROFESSIONAL ACCOUNTANT",
    "ساودي ورجانيزاتيون فور تشارتيريد اند بروفيسسيونال اككونتانت",
    "transliterate",
    "transliterator"
  ],
  [
    "SHER ZADA MUHAMMAD QAVI",
    "شير زادا محمد قافي",
    "transliterate",
    "transliterator"
  ],
  [
    "SOLID DESIGN ARTS ROOFTOPS COMPANY",
    "سوليد ديسيجن ارتس روفتوبس كومباني",
    "transliterate",
    "transliterator"
  ],
  [
    "SUD Lisboa",
    "سود ليسبوا",
    "transliterate",
    "transliterator"
  ],
  [
    "SWAVY",
    "سوافي",
    "transliterate",
    "transliterator"
  ],
  [
    "Salama Mostafa",
    "سالاما مصطفى",
    "transliterate",
    "transliterator"
  ],
  [
    "Salha abdullh",
    "سالها ابدولله",
    "transliterate",
    "transliterator"
  ],
  [
    "Saudi Media Academy",
    "ساودي ميديا اكاديمي",
    "transliterate",
    "transliterator"
  ],
  [
    "Semrush",
    "سيمروش",
    "transliterate",
    "transliterator"
  ],
  [
    "Shutterstock",
    "شوتتيرستوكك",
    "transliterate",
    "transliterator"
  ],
  [
    "Signit Information Systems Technology Company",
    "سيجنيت ينفورماتيون سيستيمس تيتشنولوجي كومباني",
    "transliterate",
    "transliterator"
  ],
  [
    "Sleek",
    "سليك",
    "transliterate",
    "transliterator"
  ],
  [
    "Slush",
    "سلوش",
    "transliterate",
    "transliterator"
  ],
  [
    "Smart Space Office Furniture Trading LLC",
    "سمارت سباك وففيك فورنيتور ترادينج للك",
    "transliterate",
    "transliterator"
  ],
  [
    "Snapchat",
    "سنابتشات",
    "transliterate",
    "transliterator"
  ],
  [
    "Sound Studio",
    "سوند ستوديو",
    "transliterate",
    "transliterator"
  ],
  [
    "Sprout Social",
    "سبروت سوكيال",
    "transliterate",
    "transliterator"
  ],
  [
    "Stan (Melal)",
    "ستان ميلال",
    "transliterate",
    "transliterator"
  ],
  [
    "Strategyzer",
    "ستراتيجيزير",
    "transliterate",
    "transliterator"
  ],
  [
    "Sultan",
    "سلطان",
    "transliterate",
    "transliterator"
  ],
  [
    "Sultan Alyazeedi",
    "سلطان اليازيدي",
    "transliterate",
    "transliterator"
  ],
  [
    "Sultan Alyazidy",
    "سلطان اليازيدي",
    "transliterate",
    "transliterator"
  ],
  [
    "TALHA",
    "تالها",
    "transliterate",
    "transliterator"
  ],
  [
    "TASHIRTK CO FOR TRD",
    "تاشيرتك كو فور ترد",
    "transliterate",
    "transliterator"
  ],
  [
    "THE STOCK",
    "ث ستوكك",
    "transliterate",
    "transliterator"
  ],
  [
    "THEMEHIGH",
    "ثيميهيغ",
    "transliterate",
    "transliterator"
  ],
  [
    "Talal Alaisa",
    "تالال الايسا",
    "transliterate",
    "transliterator"
  ],
  [
    "Talkwalker",
    "تالكوالكير",
    "transliterate",
    "transliterator"
  ],
  [
    "Tarek Adel",
    "طارق عادل",
    "transliterate",
    "transliterator"
  ],
  [
    "Tareq",
    "تاريق",
    "transliterate",
    "transliterator"
  ],
  [
    "Tasheertak for Commercial Services",
    "تاشيرتاك فور كومميركيال سيرفيكيس",
    "transliterate",
    "transliterator"
  ],
  [
    "Tender",
    "تيندير",
    "transliterate",
    "transliterator"
  ],
  [
    "The Chefz",
    "ث تشيفز",
    "transliterate",
    "transliterator"
  ],
  [
    "The Ritz Carlton",
    "ث ريتز كارلتون",
    "transliterate",
    "transliterator"
  ],
  [
    "TikTok",
    "تيكتوك",
    "transliterate",
    "transliterator"
  ],
  [
    "Twitter",
    "تويتتير",
    "transliterate",
    "transliterator"
  ],
  [
    "UBIQUITI DISTRIBUTION UK LIMITED",
    "وبيقويتي ديستريبوتيون وك ليميتيد",
    "transliterate",
    "transliterator"
  ],
  [
    "Uniqode",
    "ونيقود",
    "transliterate",
    "transliterator"
  ],
  [
    "Upwork",
    "وبوورك",
    "transliterate",
    "transliterator"
  ],
  [
    "VEED LIMITED",
    "فيد ليميتيد",
    "transliterate",
    "transliterator"
  ],
  [
    "Viva Technology",
    "فيفا تيتشنولوجي",
    "transliterate",
    "transliterator"
  ],
  [
    "WAWebPlus (Paddle)",
    "واويببلوس باددلي",
    "transliterate",
    "transliterator"
  ],
  [
    "WHOOP",
    "وهوب",
    "transliterate",
    "transliterator"
  ],
  [
    "WINDSOR",
    "ويندسور",
    "transliterate",
    "transliterator"
  ],
  [
    "WOO",
    "وو",
    "transliterate",
    "transliterator"
  ],
  [
    "Wael Helal",
    "وائل هيلال",
    "transliterate",
    "transliterator"
  ],
  [
    "Wateedi",
    "واتيدي",
    "transliterate",
    "transliterator"
  ],
  [
    "Wondershare",
    "وونديرشار",
    "transliterate",
    "transliterator"
  ],
  [
    "WooCommerce",
    "ووكومميرك",
    "transliterate",
    "transliterator"
  ],
  [
    "Yousef Hamdan",
    "يوسف هامدان",
    "transliterate",
    "transliterator"
  ],
  [
    "Yousef Mohamed",
    "يوسف محمد",
    "transliterate",
    "transliterator"
  ],
  [
    "Youssef Almutary",
    "يوسف الموتاري",
    "transliterate",
    "transliterator"
  ],
  [
    "Youssef Hemdan",
    "يوسف هيمدان",
    "transliterate",
    "transliterator"
  ],
  [
    "Youstena",
    "يوستينا",
    "transliterate",
    "transliterator"
  ],
  [
    "Zain",
    "زاين",
    "transliterate",
    "transliterator"
  ],
  [
    "Zeina Dahwi",
    "زيينا داهوي",
    "transliterate",
    "transliterator"
  ],
  [
    "Zoho",
    "زوهو",
    "transliterate",
    "transliterator"
  ],
  [
    "Zoom",
    "زوم",
    "transliterate",
    "transliterator"
  ],
  [
    "afkar alghidha",
    "افكار الغيذا",
    "transliterate",
    "transliterator"
  ],
  [
    "almatar.com",
    "الماتاركوم",
    "transliterate",
    "transliterator"
  ],
  [
    "dnet",
    "دنيت",
    "transliterate",
    "transliterator"
  ],
  [
    "finance",
    "فينانك",
    "transliterate",
    "transliterator"
  ],
  [
    "flyadeal",
    "فلياديال",
    "transliterate",
    "transliterator"
  ],
  [
    "iTunes",
    "يتونيس",
    "transliterate",
    "transliterator"
  ],
  [
    "info",
    "ينفو",
    "transliterate",
    "transliterator"
  ],
  [
    "krhx",
    "كرهكس",
    "transliterate",
    "transliterator"
  ],
  [
    "muqeem",
    "موقيم",
    "transliterate",
    "transliterator"
  ],
  [
    "stc السعودية",
    "ستك السعودية",
    "transliterate",
    "transliterator"
  ],
  [
    "taw",
    "تاو",
    "transliterate",
    "transliterator"
  ],
  [
    "* Reply volume is tailored to each account’s normal engagement, with a target of no more than 30% above its average to maintain natural activity. * Replies are delivered gradually within 12 hours (SLA) from request confirmation. * Replies are distributed across a diverse network of accounts to ensure authentic engagement. * Client to provide 4 positive and 2 neutral/negative key messages for content adaptation and distribution",
    "* تم تصميم حجم الرد بما يتناسب مع التفاعل الطبيعي لكل حساب، مع هدف لا يزيد عن 30% فوق المتوسط ​​للحفاظ على النشاط الطبيعي. * يتم تسليم الردود تدريجيًا خلال 12 ساعة (SLA) من تأكيد الطلب. * يتم توزيع الردود عبر شبكة متنوعة من الحسابات لضمان المشاركة الحقيقية. * يقدم العميل رسائل 4 الإيجابية و2 المحايدة/السلبية لتكييف المحتوى وتوزيعه",
    "translate",
    "googletrans"
  ],
  [
    ", King Fahad Rd",
    ", طريق الملك فهد",
    "translate",
    "googletrans"
  ],
  [
    "-\n2 Hootsuite Advanced Inbox access - sold per number of users\n3 Hootsuite Enterprise Plan - sold by number of Users\nIncludes:\n- Hootsuite Enterprise Platform with Single Sign On (SSO)\n- Unlimited Social Profiles\n- Platform includes 10 Ad Profiles with Hootsuite Social Advertising and Unlimited Boost Spend\n1 Ensure a smooth setup and ongoing guidance with:\n- guided implementation and enablement\n- enriched digital onboarding journey\n- ongoing, reliable Customer Support\n5 Flexible hours designed to support ongoing technical consultation, optimization, industry best practices, adoption, etc.\n10 Hootsuite Listening, Daily Sample Rate - sold by number of topics, Includes:\n- Sampling on topics with 3000 mentions per day\n- Unlimited Quick Search on 30 days' data\n- Data saved per topic for 13 months rolling period",
    "-\nالوصول إلى 2 Hootsuite Advanced Inbox - يُباع لكل عدد من المستخدمين\n3 Hootsuite Enterprise Plan - تُباع حسب عدد المستخدمين\nيشمل:\n- منصة Hootsuite للمؤسسات مع تسجيل الدخول الموحد (SSO)\n- ملفات تعريف اجتماعية غير محدودة\n- يتضمن النظام الأساسي ملفات تعريف إعلانات 10 مع إعلانات Hootsuite الاجتماعية والإنفاق غير المحدود\n1 تأكد من الإعداد السلس والتوجيه المستمر مع:\n- التنفيذ والتمكين الموجهين\n- رحلة تأهيل رقمية غنية\n- دعم العملاء المستمر والموثوق\n5 ساعات مرنة مصممة لدعم الاستشارات الفنية المستمرة والتحسين وأفضل ممارسات الصناعة والاعتماد وما إلى ذلك.\nالاستماع إلى 10 Hootsuite، معدل العينة اليومي - يُباع حسب عدد المواضيع، ويشمل:\n- أخذ عينات من المواضيع مع ذكر 3000 يوميًا\n- بحث سريع غير محدود على بيانات أيام 30\n- البيانات المحفوظة لكل موضوع لمدة 13 أشهر",
    "translate",
    "googletrans"
  ],
  [
    "1 Hacker Way",
    "طريقة هكر 1",
    "translate",
    "googletrans"
  ],
  [
    "1 Hacker Way, Menlo Park 94025, United States",
    "1 Hacker Way، مينلو بارك 94025، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "1 Place de la Porte de Versailles",
    "1 ساحة باب فرساي",
    "translate",
    "googletrans"
  ],
  [
    "1 Place de la Porte de Versailles, Paris 75015, France",
    "1 Place de la Porte de Versailles، باريس 75015، فرنسا",
    "translate",
    "googletrans"
  ],
  [
    "10 Days after End of Next Month",
    "10 يوم بعد نهاية الشهر القادم",
    "translate",
    "googletrans"
  ],
  [
    "1000 West Maude Avenue",
    "1000 شارع ويست مود",
    "translate",
    "googletrans"
  ],
  [
    "1000 West Maude Avenue, Sunnyvale 94085, United States",
    "1000 شارع ويست مود، سانيفيل 94085، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "101 Avenue of the Americas",
    "101 شارع الأمريكتين",
    "translate",
    "googletrans"
  ],
  [
    "101 Avenue of the Americas, New York 10013, United States",
    "101 شارع الأمريكتين، نيويورك 10013، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "106 Burndy Road",
    "106 طريق بورندي",
    "translate",
    "googletrans"
  ],
  [
    "106 Burndy Road, Littleton 03561, Saudi Arabia",
    "106 طريق بورندي، ليتلتون 03561، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "111 East 8th Avenue, Vancouver V5T 4L1, Canada",
    "111 East 8th Avenue، فانكوفر V5T 4L1، كندا",
    "translate",
    "googletrans"
  ],
  [
    "115 London Road",
    "115 طريق لندن",
    "translate",
    "googletrans"
  ],
  [
    "115 London Road, MORDEN SM4 5HP, United Kingdom",
    "115 طريق لندن، MORDEN SM4 5HP، المملكة المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "1160, United Arab Emirates",
    "1160، الإمارات العربية المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "12237 N Sunset Vista Dr",
    "12237 N صنسيت فيستا د",
    "translate",
    "googletrans"
  ],
  [
    "12237 N Sunset Vista Dr, Fountain Hills 85268-6163, United States",
    "12237 N Sunset Vista Dr, فاونتن هيلز 85268-6163, الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "123334 Aloroba Street",
    "123334 شارع العروبة",
    "translate",
    "googletrans"
  ],
  [
    "123334 Aloroba Street, Riyadh, Saudi Arabia",
    "123334 شارع العروبة، الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "131 S Dearborn St",
    "131 S شارع ديربورن",
    "translate",
    "googletrans"
  ],
  [
    "131 S Dearborn St, Chicago 60603, United States",
    "131 S شارع ديربورن، شيكاغو 60603، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "13266, 7845, Riyadh, Saudi Arabia",
    "13266، 7845، الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "13315 thumama street",
    "13315 شارع الثمامة",
    "translate",
    "googletrans"
  ],
  [
    "1480, Saudi Arabia",
    "1480، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "15 Avenue jean jaures",
    "15 شارع جان جوريس",
    "translate",
    "googletrans"
  ],
  [
    "15 Days",
    "أيام 15",
    "translate",
    "googletrans"
  ],
  [
    "1600 Amphitheatre Parkway",
    "1600 مدرج باركواي",
    "translate",
    "googletrans"
  ],
  [
    "1600 Amphitheatre Parkway, Mountain View 94043, Saudi Arabia",
    "1600 Amphitheatre Parkway، ماونتن فيو 94043، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "1800 Owens Street",
    "1800 شارع أوينز",
    "translate",
    "googletrans"
  ],
  [
    "1800 Owens Street, San Francisco 94158, United States",
    "1800 شارع أوينز، سان فرانسيسكو 94158، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "1957 Ventures Digital Marketing & Social Media work",
    "1957 Ventures التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "2 New Street Square",
    "2 ساحة الشارع الجديد",
    "translate",
    "googletrans"
  ],
  [
    "2 New Street Square, LONDON EC4A 3BZ, United Kingdom",
    "2 نيو ستريت سكوير، لندن EC4A 3BZ، المملكة المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "2 Solutions Developed for Leap booth",
    "تم تطوير حلول 2 لكشك Leap",
    "translate",
    "googletrans"
  ],
  [
    "2/7 Net 30",
    "2/7 صافي 30",
    "translate",
    "googletrans"
  ],
  [
    "21 Days",
    "أيام 21",
    "translate",
    "googletrans"
  ],
  [
    "2155 E GoDaddy Way, Tempe 85284, United States",
    "2155 E GoDaddy Way، تيمبي 85284، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "23525, Jeddah, Saudi Arabia",
    "23525، جدة، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "2382,9355 Al Awsat Valley Street,PO BOX:2459",
    "2382,9355 شارع الوادي الأوسط,صندوق البريد:2459",
    "translate",
    "googletrans"
  ],
  [
    "24أخبار\nمنشور على منصه X",
    "24 أخبار\nمنشور على منصحه X",
    "translate",
    "googletrans"
  ],
  [
    "25 First Street",
    "25 الشارع الأول",
    "translate",
    "googletrans"
  ],
  [
    "25 First Street, Cambridge 02141, United States",
    "25 الشارع الأول، كامبريدج 02141، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "30 Days",
    "أيام 30",
    "translate",
    "googletrans"
  ],
  [
    "30% Now, Balance 60 Days",
    "30% الآن، رصيد 60 من الأيام",
    "translate",
    "googletrans"
  ],
  [
    "31952, AL Khobar, Saudi Arabia",
    "31952، الخبر، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "3259 Anas Ibn Malik Rd, Al Malqa,",
    "3259 طريق أنس بن مالك، الملقا،",
    "translate",
    "googletrans"
  ],
  [
    "405 North Angier Avenue Northeast",
    "405 شمال شارع أنجير شمال شرق البلاد",
    "translate",
    "googletrans"
  ],
  [
    "405 North Angier Avenue Northeast, Atlanta 30308, United States",
    "405 North Angier Avenue Northeast، أتلانتا 30308، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "410 Terry Avenue North",
    "410 تيري أفينيو نورث",
    "translate",
    "googletrans"
  ],
  [
    "410 Terry Avenue North, Seattle 98109, United States",
    "410 Terry Avenue North، سياتل 98109، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "442 Shotwell Street",
    "442 شارع شوتويل",
    "translate",
    "googletrans"
  ],
  [
    "442 Shotwell Street, San Francisco 94110, United States",
    "442 شارع شوتويل، سان فرانسيسكو 94110، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "45 Days",
    "أيام 45",
    "translate",
    "googletrans"
  ],
  [
    "460 Park Avenue South",
    "460 بارك أفينيو ساوث",
    "translate",
    "googletrans"
  ],
  [
    "460 Park Avenue South, New York 10016, United States",
    "460 بارك أفينيو ساوث، نيويورك 10016، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "475 Brannan Street",
    "475 شارع برانان",
    "translate",
    "googletrans"
  ],
  [
    "475 Brannan Street, San Francisco 94107, United States",
    "475 شارع برانان، سان فرانسيسكو 94107، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "580 Howard St",
    "580 هوارد سانت",
    "translate",
    "googletrans"
  ],
  [
    "580 Howard St, San Francisco 94105, United States",
    "580 شارع هوارد، سان فرانسيسكو 94105، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "6 El-Sahaba Mosque",
    "6 مسجد الصحابة",
    "translate",
    "googletrans"
  ],
  [
    "6 El-Sahaba Mosque, Egypt",
    "6 مسجد الصحابة، مصر",
    "translate",
    "googletrans"
  ],
  [
    "60 Days",
    "أيام 60",
    "translate",
    "googletrans"
  ],
  [
    "6663,Thumamah Road, AlGhadir District",
    "6663، طريق الثمامة، حي الغدير",
    "translate",
    "googletrans"
  ],
  [
    "7465, Hiteen District, 13516",
    "7465، منطقة حطين، 13516",
    "translate",
    "googletrans"
  ],
  [
    "7774 Prince Mohammed Ibn Saad Ibn Abdulaziz Road",
    "7774 طريق الأمير محمد بن سعد بن عبد العزيز",
    "translate",
    "googletrans"
  ],
  [
    "800 Boylston Street",
    "800 شارع بويلستون",
    "translate",
    "googletrans"
  ],
  [
    "800 Boylston Street, Boston 02199, United States",
    "800 شارع بويلستون، بوسطن 02199، الولايات المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "8113 Ath Thumamah Rd- Al Rabie Dist.",
    "8113 طريق الثمامة- حي الربيع.",
    "translate",
    "googletrans"
  ],
  [
    "8113 Ath Thumamah Rd- Al Rabie Dist., Riyadh, Saudi Arabia",
    "8113 طريق الثمامة- حي الربيع, الرياض, المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "9355 Al Awsat Valley Street",
    "9355 شارع الوادي الأوسط",
    "translate",
    "googletrans"
  ],
  [
    "9355 Al Awsat Valley Street, Riyadh 12214, Saudi Arabia",
    "9355 شارع الوادي الأوسط، الرياض 12214، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "94103, Saudi Arabia",
    "94103، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "95110, Saudi Arabia",
    "95110، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "ABDULLAH MOHAMMED",
    "عبدالله محمد",
    "translate",
    "googletrans"
  ],
  [
    "ADVANCED TECHNOLOGY AND CYBERSECURITY COMPANY LIMITED ONE PERSON COMPANY",
    "شركة التكنولوجيا المتقدمة والأمن السيبراني شركة الشخص الواحد المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "AHAD Business Solution",
    "العهد لحلول الأعمال",
    "translate",
    "googletrans"
  ],
  [
    "AKEED TRAVEL AND TOURISM COMPANY ONE PERSON COMPANY",
    "شركة أكيد للسفر والسياحة شركة الشخص الواحد",
    "translate",
    "googletrans"
  ],
  [
    "AL FAHAD SERVICES",
    "خدمات الفهد",
    "translate",
    "googletrans"
  ],
  [
    "AL Khobar",
    "الخبر",
    "translate",
    "googletrans"
  ],
  [
    "AL SHARQ AL AWSAT",
    "الشرق الأوسط",
    "translate",
    "googletrans"
  ],
  [
    "AL SHARQ AL AWSAT\nInterview on Asharq Al-Awsat, including\na two-question video interview and a\nwritten interview .",
    "الشرق الأوسط\nمقابلة في صحيفة الشرق الأوسط ومنها\nمقابلة فيديو من سؤالين و\nمقابلة مكتوبة.",
    "translate",
    "googletrans"
  ],
  [
    "ALEPH",
    "ألف",
    "translate",
    "googletrans"
  ],
  [
    "ALFANAR",
    "الفنار",
    "translate",
    "googletrans"
  ],
  [
    "ALSAMHANIA DEVELOPMENT",
    "تطوير السمحانية",
    "translate",
    "googletrans"
  ],
  [
    "AMZAN TRADING ESTABLISHMENT",
    "مؤسسة أمزان التجارية",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC | حروف اشتراكات *1791 | USD 10 | Txn 31101683",
    "انثروبيك | حروف اشتراكات *1791 | دولار أمريكي 10 | تكسن 31101683",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC | حروف اشتراكات *1791 | USD 20 | Txn 31097632",
    "انثروبيك | حروف اشتراكات *1791 | دولار أمريكي 20 | تكسن 31097632",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Hroof Tech *3988 | USD 20 | Txn 30703905",
    "أنثروبي* كلود سوب | حروف تك *3988 | دولار أمريكي 20 | تكسن 30703905",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Hroof Tech *3988 | USD 20 | Txn 30847639",
    "أنثروبي* كلود سوب | حروف تك *3988 | دولار أمريكي 20 | تكسن 30847639",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Hroof Tech *3988 | USD 20 | Txn 30990608",
    "أنثروبي* كلود سوب | حروف تك *3988 | دولار أمريكي 20 | تكسن 30990608",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Hroof Tech *3988 | USD 20 | Txn 31124238",
    "أنثروبي* كلود سوب | حروف تك *3988 | دولار أمريكي 20 | تكسن 31124238",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Hroof Tech *3988 | USD 20 | Txn 31274214",
    "أنثروبي* كلود سوب | حروف تك *3988 | دولار أمريكي 20 | تكسن 31274214",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Mohamed Habosha *0357 | SAR 75.094 | Txn 30915134",
    "أنثروبي* كلود سوب | محمد حبوشة *0357 | ريال سعودي 75.094 | تكسن 30915134",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Mohamed Habosha *0357 | SAR 75.102 | Txn 30765625",
    "أنثروبي* كلود سوب | محمد حبوشة *0357 | ريال سعودي 75.102 | تكسن 30765625",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Mohamed Habosha *0357 | SAR 75.116 | Txn 30622255",
    "أنثروبي* كلود سوب | محمد حبوشة *0357 | ريال سعودي 75.116 | تكسن 30622255",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Mohamed Habosha *0357 | SAR 86.362 | Txn 31192798",
    "أنثروبي* كلود سوب | محمد حبوشة *0357 | ريال سعودي 86.362 | تكسن 31192798",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | Mohamed Habosha *0357 | SAR 86.367 | Txn 31050028",
    "أنثروبي* كلود سوب | محمد حبوشة *0357 | ريال سعودي 86.367 | تكسن 31050028",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE SUB | حروف اشتراكات *1791 | USD 115 | Txn 31176227",
    "أنثروبي* كلود سوب | حروف اشتراكات *1791 | دولار أمريكي 115 | تكسن 31176227",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 133.6 | Txn 31253507",
    "الأنثروبي* فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 133.6 | تكسن 31253507",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 148.71 | Txn 31136783",
    "الأنثروبي* فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 148.71 | تكسن 31136783",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 152.07 | Txn 31114735",
    "الأنثروبي* فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 152.07 | تكسن 31114735",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 153.89 | Txn 31101684",
    "الأنثروبي* فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 153.89 | تكسن 31101684",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 160.39 | Txn 31060003",
    "الأنثروبي* فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 160.39 | تكسن 31060003",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 160.39 | Txn 31060004",
    "الأنثروبي* فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 160.39 | تكسن 31060004",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 269.61 | Txn 31243279",
    "الأنثروبي* فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 269.61 | تكسن 31243279",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC* CLAUDE TEAM | حروف اشتراكات *1791 | USD 343.42 | Txn 30985050",
    "الأنثروبي* فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 343.42 | تكسن 30985050",
    "translate",
    "googletrans"
  ],
  [
    "ANTHROPIC: CLAUDE TEAM | حروف اشتراكات *1791 | USD 1200 | Txn 30510923",
    "أنثروبيك: فريق كلود | حروف اشتراكات *1791 | دولار أمريكي 1200 | تكسن 30510923",
    "translate",
    "googletrans"
  ],
  [
    "ARABSSTOCK UK LTD",
    "ارابستوك المملكة المتحدة المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "AVENIDA CERDANYOLA, 75 - 77",
    "أفينيدا سيردانيولا، 75 - 77",
    "translate",
    "googletrans"
  ],
  [
    "AVENIDA CERDANYOLA, 75 - 77, SANT CUGAT DEL VALLES 08172, Spain",
    "أفينيدا سيردانيولا، 75 - 77، سانت كوجات ديل فاليس 08172، إسبانيا",
    "translate",
    "googletrans"
  ],
  [
    "AWS",
    "أوس",
    "translate",
    "googletrans"
  ],
  [
    "AWS EMEA | Hroof Tech *3988 | USD 20.26 | Txn 31024776",
    "أوس أوروبا والشرق الأوسط وأفريقيا | حروف تك *3988 | دولار أمريكي 20.26 | تكسن 31024776",
    "translate",
    "googletrans"
  ],
  [
    "AWS EMEA | Hroof Tech *3988 | USD 31.9 | Txn 31156528",
    "أوس أوروبا والشرق الأوسط وأفريقيا | حروف تك *3988 | دولار أمريكي 31.9 | تكسن 31156528",
    "translate",
    "googletrans"
  ],
  [
    "Abdelaziz Khatab",
    "عبد العزيز خطاب",
    "translate",
    "googletrans"
  ],
  [
    "Abdelrahman Mohamed Helmy khedr",
    "عبد الرحمن محمد حلمي خضر",
    "translate",
    "googletrans"
  ],
  [
    "Abdullah Salah Mohammed Abdelghany",
    "عبد الله صلاح محمد عبد الغني",
    "translate",
    "googletrans"
  ],
  [
    "Aber AL Qahtani",
    "عابر القحطاني",
    "translate",
    "googletrans"
  ],
  [
    "Accelerate Group",
    "تسريع المجموعة",
    "translate",
    "googletrans"
  ],
  [
    "Account Management",
    "إدارة الحساب",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nAss Project Manager",
    "إدارة الحساب\nمدير مشروع الحمار",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nAuditor",
    "إدارة الحساب\nمدقق حسابات",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nCopywriter",
    "إدارة الحساب\nمؤلف الإعلانات",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nDesigner",
    "إدارة الحساب\nمصمم",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nFull-Service Marketing, Communications and PR Agency",
    "إدارة الحساب\nوكالة متكاملة للتسويق والاتصالات والعلاقات العامة",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nMedia Planner",
    "إدارة الحساب\nمخطط وسائل الإعلام",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nProject Manager",
    "إدارة الحساب\nمدير المشروع",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nالدعم الفني لإدارة الحساب وإعداد الخطط\nوالتقارير لمدة عام",
    "إدارة الحساب\nالدعم الفني والابتكارات الأساسية\nالتقارير لعام",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nتوثيق حساب لينكدين",
    "إدارة الحساب\nقصة حساب لينكدين",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nدليل رقمي شامل متعدد اللغات",
    "إدارة الحساب\nالدليل الرقمي شامل متعدد اللغات",
    "translate",
    "googletrans"
  ],
  [
    "Account Management\nعمولة بيع ترسية مشروع المركزالوطني",
    "إدارة الحساب\nعمولة بيع ترسية مشروع المركز الوطني",
    "translate",
    "googletrans"
  ],
  [
    "Account Manager",
    "مدير الحساب",
    "translate",
    "googletrans"
  ],
  [
    "Adobe",
    "أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | FARIS HAMDAN *2942 | SAR 131 | Txn 30676149",
    "أدوبي | فارس حمدان *2942 | ريال سعودي 131 | تكسن 30676149",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | FARIS HAMDAN *2942 | SAR 255 | Txn 30840328",
    "أدوبي | فارس حمدان *2942 | ريال سعودي 255 | تكسن 30840328",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | FARIS HAMDAN *2942 | SAR 255 | Txn 30955803",
    "أدوبي | فارس حمدان *2942 | ريال سعودي 255 | تكسن 30955803",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | FARIS HAMDAN *2942 | SAR 255 | Txn 31106015",
    "أدوبي | فارس حمدان *2942 | ريال سعودي 255 | تكسن 31106015",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | HR PettyCash *5703 | SAR -118.135 | Txn 31051016",
    "أدوبي | الموارد البشرية النثرية *5703 | ريال سعودي -118.135 | تكسن 31051016",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | HR PettyCash *5703 | SAR -1924.74 | Txn 31065097",
    "أدوبي | الموارد البشرية النثرية *5703 | ريال سعودي -1924.74 | تكسن 31065097",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | HR PettyCash *5703 | SAR 118.135 | Txn 31050898",
    "أدوبي | الموارد البشرية النثرية *5703 | ريال سعودي 118.135 | تكسن 31050898",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | HR PettyCash *5703 | SAR 1936.72 | Txn 31030029",
    "أدوبي | الموارد البشرية النثرية *5703 | ريال سعودي 1936.72 | تكسن 31030029",
    "translate",
    "googletrans"
  ],
  [
    "Adobe | HR PettyCash *5703 | SAR 2126.1 | Txn 31050897",
    "أدوبي | الموارد البشرية النثرية *5703 | ريال سعودي 2126.1 | تكسن 31050897",
    "translate",
    "googletrans"
  ],
  [
    "Adobe.com | FARIS HAMDAN *2942 | SAR 131 | Txn 29989825",
    "أدوبي.كوم | فارس حمدان *2942 | ريال سعودي 131 | تكسن 29989825",
    "translate",
    "googletrans"
  ],
  [
    "Adobe.com | FARIS HAMDAN *2942 | SAR 131 | Txn 30179264",
    "أدوبي.كوم | فارس حمدان *2942 | ريال سعودي 131 | تكسن 30179264",
    "translate",
    "googletrans"
  ],
  [
    "Adobe.com | FARIS HAMDAN *2942 | SAR 131 | Txn 30343041",
    "أدوبي.كوم | فارس حمدان *2942 | ريال سعودي 131 | تكسن 30343041",
    "translate",
    "googletrans"
  ],
  [
    "Adobe.com | FARIS HAMDAN *2942 | SAR 131 | Txn 30396386",
    "أدوبي.كوم | فارس حمدان *2942 | ريال سعودي 131 | تكسن 30396386",
    "translate",
    "googletrans"
  ],
  [
    "Adobe.com | FARIS HAMDAN *2942 | SAR 131 | Txn 30533936",
    "أدوبي.كوم | فارس حمدان *2942 | ريال سعودي 131 | تكسن 30533936",
    "translate",
    "googletrans"
  ],
  [
    "Advisory Board Centre Pty Ltd",
    "مركز المجلس الاستشاري بي تي واي المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "Agency Fee",
    "رسوم الوكالة",
    "translate",
    "googletrans"
  ],
  [
    "Agency Fee\n10%",
    "رسوم الوكالة\n10%",
    "translate",
    "googletrans"
  ],
  [
    "Agency Fee\n15%",
    "رسوم الوكالة\n15%",
    "translate",
    "googletrans"
  ],
  [
    "Agency Fee\n20%",
    "رسوم الوكالة\n20%",
    "translate",
    "googletrans"
  ],
  [
    "Agency Fee\n25%",
    "رسوم الوكالة\n25%",
    "translate",
    "googletrans"
  ],
  [
    "Agency Fee\nSocial Media Agency For Sep 2024\nPO 1936",
    "رسوم الوكالة\nوكالة وسائل التواصل الاجتماعي لشهر سبتمبر 2024\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Ahmed Fadl",
    "احمد فضل",
    "translate",
    "googletrans"
  ],
  [
    "Ahmed Waled",
    "احمد وليد",
    "translate",
    "googletrans"
  ],
  [
    "Air Freight",
    "الشحن الجوي",
    "translate",
    "googletrans"
  ],
  [
    "Airline & Hotel",
    "طيران وفندق",
    "translate",
    "googletrans"
  ],
  [
    "Airline & Hotel\nBusiness Trip",
    "طيران وفندق\nرحلة عمل",
    "translate",
    "googletrans"
  ],
  [
    "Airline & Hotel\nCode Biz Trip",
    "طيران وفندق\nرحلة كود بيز",
    "translate",
    "googletrans"
  ],
  [
    "Airline & Hotel\nHotel Event Exps",
    "طيران وفندق\nتجارب حدث الفندق",
    "translate",
    "googletrans"
  ],
  [
    "Airline & Hotel\nغرفة ديلوكس 5 أيام",
    "طيران وفندق\nغرفة ديلوكس 5 أيام",
    "translate",
    "googletrans"
  ],
  [
    "Airline tickets",
    "تذاكر الطيران",
    "translate",
    "googletrans"
  ],
  [
    "Airline tickets and hotels\n(Slush event)",
    "تذاكر الطيران والفنادق\n(حدث سلاش)",
    "translate",
    "googletrans"
  ],
  [
    "Airline tickets and hotels (5 startup )\n(Web summit)",
    "تذاكر الطيران والفنادق (بدء التشغيل 5)\n(قمة الويب)",
    "translate",
    "googletrans"
  ],
  [
    "Akhbar 24",
    "أخبار 24",
    "translate",
    "googletrans"
  ],
  [
    "Al Fanar Building,Northern Ring Road, between Exits 5 & 6",
    "مبنى الفنار، الطريق الدائري الشمالي، بين مخرجي 5 و6",
    "translate",
    "googletrans"
  ],
  [
    "Al Ihsaa Street,P.O. Box: 20001",
    "شارع الاحساء، ص.ب. الصندوق: 20001",
    "translate",
    "googletrans"
  ],
  [
    "Al Shaikh Street",
    "شارع آل الشيخ",
    "translate",
    "googletrans"
  ],
  [
    "Al Shaikh Street, Riyadh, Saudi Arabia",
    "شارع الشيخ، الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Al Thaghr - Al Nakheel Dis. Digital City 6614",
    "الثغر - حي النخيل. المدينة الرقمية 6614",
    "translate",
    "googletrans"
  ],
  [
    "Al Thaghr - Al Nakheel Dis. Digital City 6614, Riyadh, Saudi Arabia",
    "الثغر - حي النخيل. المدينة الرقمية 6614، الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Al Yassmin District,,King Abdulaziz Road,",
    "حي الياسمين، طريق الملك عبد العزيز،",
    "translate",
    "googletrans"
  ],
  [
    "AlINMA",
    "الإنماء",
    "translate",
    "googletrans"
  ],
  [
    "Alanoud Aldakan",
    "العنود الدكان",
    "translate",
    "googletrans"
  ],
  [
    "Alhafof",
    "الهفوف",
    "translate",
    "googletrans"
  ],
  [
    "Alhafof, Riydah, Saudi Arabia",
    "الهفوف، الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Amazon",
    "أمازون",
    "translate",
    "googletrans"
  ],
  [
    "Amazon SA",
    "أمازون سا",
    "translate",
    "googletrans"
  ],
  [
    "Anas Bin Malik Street",
    "شارع أنس بن مالك",
    "translate",
    "googletrans"
  ],
  [
    "Anas Bin Malik Street, Riyadh, Saudi Arabia",
    "شارع أنس بن مالك، الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Anthropic (Claude)",
    "أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "Art Director",
    "مدير فني",
    "translate",
    "googletrans"
  ],
  [
    "Aschauer Straße 32a, München 81549, Germany",
    "Aschauer Straße 32a، ميونيخ، 81549، ألمانيا",
    "translate",
    "googletrans"
  ],
  [
    "Assem Mohamed",
    "عاصم محمد",
    "translate",
    "googletrans"
  ],
  [
    "Atheer Elofi",
    "أثير العوفي",
    "translate",
    "googletrans"
  ],
  [
    "Atlanta",
    "أتلانتا",
    "translate",
    "googletrans"
  ],
  [
    "Avenida Brasília",
    "أفينيدا برازيليا",
    "translate",
    "googletrans"
  ],
  [
    "Avenida Brasília, Lisboa 1300-598, Portugal",
    "أفينيدا برازيليا، لشبونة 1300-598، البرتغال",
    "translate",
    "googletrans"
  ],
  [
    "Avenue Monterey 16",
    "شارع مونتيري 16",
    "translate",
    "googletrans"
  ],
  [
    "Avenue Monterey 16, Luxembourg 2163, Luxembourg",
    "Avenue Monterey 16, لوكسمبورج 2163, لوكسمبورج",
    "translate",
    "googletrans"
  ],
  [
    "Ayman Alsadey",
    "أيمن السعدي",
    "translate",
    "googletrans"
  ],
  [
    "BAWAN COMPANY",
    "شركة بوان",
    "translate",
    "googletrans"
  ],
  [
    "Bab Samhan",
    "باب سمحان",
    "translate",
    "googletrans"
  ],
  [
    "Bakery For Catering",
    "مخبز للتموين",
    "translate",
    "googletrans"
  ],
  [
    "Bani Masud Riyadh",
    "الرياض بني مسعود",
    "translate",
    "googletrans"
  ],
  [
    "Bank Fees",
    "رسوم البنك",
    "translate",
    "googletrans"
  ],
  [
    "Baraa Ahmed Abdelfattah",
    "براء أحمد عبد الفتاح",
    "translate",
    "googletrans"
  ],
  [
    "Biban24 | بيبان24 & CODE MEET AND GREET",
    "بيبان24 | بيبان24 & كود لقاء وترحيب",
    "translate",
    "googletrans"
  ],
  [
    "Bomo Fresh chocolate",
    "بومو شوكولاتة طازجة",
    "translate",
    "googletrans"
  ],
  [
    "Booth size 7.5 X 12m, includes all 1 specifications and requirements As will be\napproved in the design",
    "حجم الجناح 7.5 X 12m، يشمل جميع مواصفات ومتطلبات 1 كما سيكون\nالمعتمدة في التصميم",
    "translate",
    "googletrans"
  ],
  [
    "Bostani Chocolate",
    "شوكولاتة بستاني",
    "translate",
    "googletrans"
  ],
  [
    "Boston",
    "بوسطن",
    "translate",
    "googletrans"
  ],
  [
    "Both",
    "كلاهما",
    "translate",
    "googletrans"
  ],
  [
    "Both\n\"Control room for the stage &\nSpeakers room with technical \"",
    "كلاهما\n\"غرفة التحكم للمسرح &\nغرفة مكبرات الصوت مع التقنية \"",
    "translate",
    "googletrans"
  ],
  [
    "Both\n\"Parameter wall back of stage size 21mW X\n5mH, with branding\nside fences size 14+14+21m X 1mH, with 3\nbranding\"",
    "كلاهما\n\"جدار المعلمة الخلفي لحجم المسرح 21 ميجاوات X\n5mH، مع العلامات التجارية\nحجم الأسوار الجانبية 14+14+21mX 1mH، مع 3\nالعلامة التجارية\"",
    "translate",
    "googletrans"
  ],
  [
    "Both\nBooth size 7.5 X 12m, luxury finish",
    "كلاهما\nحجم الكشك 7.5 X 12 م، تشطيب فاخر",
    "translate",
    "googletrans"
  ],
  [
    "Both\nChairs for stage seating",
    "كلاهما\nكراسي للجلوس على المسرح",
    "translate",
    "googletrans"
  ],
  [
    "Both\nLED screen for main stage size 10 X 4 m",
    "كلاهما\nشاشة LED للمسرح الرئيسي مقاس 10 X 4 م",
    "translate",
    "googletrans"
  ],
  [
    "Both\nMain stage floor size 14 X 4m",
    "كلاهما\nحجم أرضية المسرح الرئيسي 14 X 4 م",
    "translate",
    "googletrans"
  ],
  [
    "Both\nغرامة علي bouth",
    "كلاهما\nعلي سواء",
    "translate",
    "googletrans"
  ],
  [
    "Boulevard Riyadh City",
    "بوليفارد مدينة الرياض",
    "translate",
    "googletrans"
  ],
  [
    "Boulevard Riyadh City\nCity Riyadh\nScreens 5\nSeats 242\nSpots175",
    "بوليفارد مدينة الرياض\nمدينة الرياض\nشاشات 5\nمقاعد 242\nالبقع175",
    "translate",
    "googletrans"
  ],
  [
    "Brand Guidelines",
    "إرشادات العلامة التجارية",
    "translate",
    "googletrans"
  ],
  [
    "Brand Guidelines\n(Mid-Size, Standard Guide, 20-30. pages)",
    "إرشادات العلامة التجارية\n(متوسط الحجم، الدليل القياسي، صفحات 20-30)",
    "translate",
    "googletrans"
  ],
  [
    "Brand24",
    "العلامة التجارية24",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses",
    "مصاريف البوفيه",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nCoffee",
    "مصاريف البوفيه\nقهوة",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nCoffee Machine",
    "مصاريف البوفيه\nآلة القهوة",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nmarket expenses altamimi",
    "مصاريف البوفيه\nمصاريف سوق التميمي",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nفطور رمضان",
    "مصاريف البوفيه\nفطور رمضان",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nمشتريات بوفية للمكتب",
    "مصاريف البوفيه\nمشتريات بوفيه للمكتب",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nمصاريف بوفيه للمكتب",
    "مصاريف البوفيه\nمصاريف بوفيه للمكتب",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nمصاريف للبوفية",
    "مصاريف البوفيه\nمصاريف للبوفية",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nهدايا رمضان",
    "مصاريف البوفيه\nهدايا رمضان",
    "translate",
    "googletrans"
  ],
  [
    "Buffet Expenses\nوجبات ترفيه",
    "مصاريف البوفيه\nوجبات ترفيه",
    "translate",
    "googletrans"
  ],
  [
    "Building No 2065,King Abdullah Street,King Salman District",
    "مبنى رقم 2065، شارع الملك عبد الله، حي الملك سلمان",
    "translate",
    "googletrans"
  ],
  [
    "Building No 2065,King Abdullah Street,King Salman District, Riyadh 12444, Saudi Arabia",
    "مبنى رقم 2065، شارع الملك عبد الله، حي الملك سلمان، الرياض 12444، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip",
    "رحلة عمل",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nAIMAN ALSAEEDI",
    "رحلة عمل\nأيمن السعيدي",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nAeshah Alyazidi",
    "رحلة عمل\nعائشه اليزيدي",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nFARANCE VISA",
    "رحلة عمل\nتأشيرة فرنسا",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nSultan Alyazidi",
    "رحلة عمل\nالسلطان اليزيدي",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nUK VISA",
    "رحلة عمل\nتأشيرة المملكة المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nalbatol",
    "رحلة عمل\nalbatol",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nالبتول",
    "رحلة عمل\nالبتول",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nتذاكر طيران",
    "رحلة عمل\nتذكرة الطيران",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nحجز طيران هادي زيدان من جده الي الرياض",
    "رحلة عمل\nحجز طيران هادي زيدان من جده الي الرياض",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nرحلة سفر البتول لسنغافورة",
    "رحلة عمل\nرحلة سفر البتول لسنغافورة",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nرحلة سفر فارس الي البحرين",
    "رحلة عمل\nرحلة فارس سفر الي البحرين",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nرحلة سفر لضيوف الرحمن في جدة لمؤتمر الحج",
    "رحلة عمل\nرحلة لضيوف سفر الرحمن في مؤتمر الحج جدة",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nرحلة سفر للمغرب لسلطان وفارس",
    "رحلة عمل\nرحلة سفر للمغرب لسلطان ووارس",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nعبير",
    "رحلة عمل\nعبير",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nنفقات السفر ومهمات العمل",
    "رحلة عمل\nالسفر ومهمات العمل",
    "translate",
    "googletrans"
  ],
  [
    "Business Trip\nيوسف المطيري",
    "رحلة عمل\nيوسف المطيري",
    "translate",
    "googletrans"
  ],
  [
    "Business solutions",
    "حلول الأعمال",
    "translate",
    "googletrans"
  ],
  [
    "CALLE MOLINA LARIO, 13 - PISO 5º",
    "كالي مولينا لاريو، 13 - PISO 5°",
    "translate",
    "googletrans"
  ],
  [
    "CALLE MOLINA LARIO, 13 - PISO 5º, Málaga 29015, Spain",
    "كالي مولينا لاريو، 13 - PISO 5°، مالقة 29015، إسبانيا",
    "translate",
    "googletrans"
  ],
  [
    "CHATGPT",
    "تشاتغبت",
    "translate",
    "googletrans"
  ],
  [
    "CLAUDE.AI SUBSCRIPTION | Hroof-US *0043 | USD 23 | Txn 30044679",
    "اشتراك CLAUDE.AI | حروف-US *0043 | دولار أمريكي 23 | تكسن 30044679",
    "translate",
    "googletrans"
  ],
  [
    "CLAUDE.AI SUBSCRIPTION | Hroof-US *0043 | USD 23 | Txn 30258649",
    "اشتراك CLAUDE.AI | حروف-US *0043 | دولار أمريكي 23 | تكسن 30258649",
    "translate",
    "googletrans"
  ],
  [
    "CLAUDE.AI SUBSCRIPTION | Mohamed Habosha *0357 | SAR 75.03 | Txn 30493560",
    "اشتراك CLAUDE.AI | محمد حبوشة *0357 | ريال سعودي 75.03 | تكسن 30493560",
    "translate",
    "googletrans"
  ],
  [
    "CLAUDE.AI SUBSCRIPTION | Mohamed Habosha *0357 | SAR 75.102 | Txn 30360962",
    "اشتراك CLAUDE.AI | محمد حبوشة *0357 | ريال سعودي 75.102 | تكسن 30360962",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 10.42 | Txn 29931523",
    "النقر | حروف-US *0043 | دولار أمريكي 10.42 | تكسن 29931523",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 12.26 | Txn 30101162",
    "النقر | حروف-US *0043 | دولار أمريكي 12.26 | تكسن 30101162",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 13.57 | Txn 30254809",
    "النقر | حروف-US *0043 | دولار أمريكي 13.57 | تكسن 30254809",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 17.77 | Txn 30044686",
    "النقر | حروف-US *0043 | دولار أمريكي 17.77 | تكسن 30044686",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 2.45 | Txn 30008770",
    "النقر | حروف-US *0043 | دولار أمريكي 2.45 | تكسن 30008770",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 2.45 | Txn 30409634",
    "النقر | حروف-US *0043 | دولار أمريكي 2.45 | تكسن 30409634",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 3.06 | Txn 30405845",
    "النقر | حروف-US *0043 | دولار أمريكي 3.06 | تكسن 30405845",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 3.68 | Txn 30186376",
    "النقر | حروف-US *0043 | دولار أمريكي 3.68 | تكسن 30186376",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 6.74 | Txn 30155238",
    "النقر | حروف-US *0043 | دولار أمريكي 6.74 | تكسن 30155238",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 724 | Txn 30032142",
    "النقر | حروف-US *0043 | دولار أمريكي 724 | تكسن 30032142",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 762 | Txn 30251407",
    "النقر | حروف-US *0043 | دولار أمريكي 762 | تكسن 30251407",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 800 | Txn 30389527",
    "النقر | حروف-US *0043 | دولار أمريكي 800 | تكسن 30389527",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | Hroof-US *0043 | USD 9.5 | Txn 30273999",
    "النقر | حروف-US *0043 | دولار أمريكي 9.5 | تكسن 30273999",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 10.42 | Txn 31253508",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 10.42 | تكسن 31253508",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 10.65 | Txn 30994438",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 10.65 | تكسن 30994438",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 11.65 | Txn 30964542",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 11.65 | تكسن 30964542",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 12.57 | Txn 30985051",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 12.57 | تكسن 30985051",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 14.57 | Txn 31075697",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 14.57 | تكسن 31075697",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 14.71 | Txn 30795302",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 14.71 | تكسن 30795302",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 15.94 | Txn 30934620",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 15.94 | تكسن 30934620",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 17.77 | Txn 30919498",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 17.77 | تكسن 30919498",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 18.66 | Txn 31049800",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 18.66 | تكسن 31049800",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 2.9 | Txn 31006079",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 2.9 | تكسن 31006079",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 22.8 | Txn 30675393",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 22.8 | تكسن 30675393",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 24 | Txn 30697809",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 24 | تكسن 30697809",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 3.17 | Txn 30736110",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 3.17 | تكسن 30736110",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 5.33 | Txn 31105821",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 5.33 | تكسن 31105821",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 6.13 | Txn 30964543",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 6.13 | تكسن 30964543",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 817 | Txn 31049799",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 817 | تكسن 31049799",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 838 | Txn 30627955",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 838 | تكسن 30627955",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 876 | Txn 30483718",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 876 | تكسن 30483718",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 90 | Txn 31054744",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 90 | تكسن 31054744",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 947 | Txn 31177750",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 947 | تكسن 31177750",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 955 | Txn 30755281",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 955 | تكسن 30755281",
    "translate",
    "googletrans"
  ],
  [
    "CLICKUP | حروف اشتراكات *1791 | USD 955 | Txn 30911514",
    "النقر | حروف اشتراكات *1791 | دولار أمريكي 955 | تكسن 30911514",
    "translate",
    "googletrans"
  ],
  [
    "CLOUD11 FZE-LLC",
    "كلاود 11 منطقة حرة - ذ.م.م",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 60.843 | Txn 31269172",
    "كونتابو* الدفع | ضيوف الرحمن *7783 | ريال سعودي 60.843 | تكسن 31269172",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 62.052 | Txn 30844808",
    "كونتابو* الدفع | ضيوف الرحمن *7783 | ريال سعودي 62.052 | تكسن 30844808",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 62.173 | Txn 30699047",
    "كونتابو* الدفع | ضيوف الرحمن *7783 | ريال سعودي 62.173 | تكسن 30699047",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 62.29 | Txn 31121334",
    "كونتابو* الدفع | ضيوف الرحمن *7783 | ريال سعودي 62.29 | تكسن 31121334",
    "translate",
    "googletrans"
  ],
  [
    "CONTABO* PAYMENT | ضيوف الرحمن *7783 | SAR 63.267 | Txn 30986192",
    "كونتابو* الدفع | ضيوف الرحمن *7783 | ريال سعودي 63.267 | تكسن 30986192",
    "translate",
    "googletrans"
  ],
  [
    "Cambridge",
    "كامبريدج",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment",
    "إدارة الحملة",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\n- إعداد الفكرة الإبداعية للحملة بما يتناسب مع هوية العميل واليوم الوطني.\n- تطوير الشعارات والرسائل الإعلانية (Slogans, Taglines).\n- إدارة المشروع بشكل متكامل من خلال جدولة المهام ومتابعة مراحل التنفيذ.\n- التنسيق المباشر بين فريق الإبداع، الترويج، والعميل لضمان انسجام الجهود.\n- إنشاء رقم واتساب مخصص للحملة وإدارته ليكون قناة رئيسية للتفاعل مع الجمهور (استقبال الرسائل، الردود، المتابعة، والربط مع باقي أنشطة الحملة).",
    "إدارة الحملة\n- إعداد الفكرة الإبداعية للحملة بما في ذلك تمكين العميل والوطني.\n- تطوير الشعارات والرسائل الإعلانية (الشعارات والشعارات).\n- إدارة المشروع بشكل كامل من خلال جدول المهام ومتابعة مراحل التنفيذ.\n- العدد اليدوي بين فريق الإبداع، الترويجي، والميلي الدائم، المستمرة.\n- إنشاء رقم واتساب مخصص للحملة وإدارته ليكون قناة رئيسية للتفاعل مع الجمهور (استقبال الرسائل، الردود، المتابعة، والتشغيل مع بقية تفعيل البرمجة).",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nMonthly Hero Campaigns - Concept",
    "إدارة الحملة\nحملات البطل الشهرية - المفهوم",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nإدارة وتنفيذ الحملات الإعلامية",
    "إدارة الحملة\nإدارة الولادة",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nادارة الحملات الترويجية",
    "إدارة الحملة\nإدارة الحملات الترويجية",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nادارة حملات اعلانية شهريا",
    "إدارة الحملة\nادارة حملات اعلانية شهريا",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nادارة حملة اعلانية علي موقع التواصل الاجتماعي عدد 1 شهر",
    "إدارة الحملة\nإدارة حملة إعلانية علي مواقع التواصل الاجتماعي عدد 1 شهر",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Managment\nتقديم وتنفيذ أفكار إبداعية للحملات التسويقية",
    "إدارة الحملة\nتقديم أفكار إبداعية للحملات التسويقية",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Planning",
    "تخطيط الحملة",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Planning\nCampaign messaging and plan for creative work.",
    "تخطيط الحملة\nرسائل الحملة وخطة العمل الإبداعي.",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report.",
    "تقرير الحملة.",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report.\nA campaign performance report highlights the impact of a campaign on main digital metrics, by analyzing visible and hidden interest of people in the campaign and providing actionable recommendations based on findings.",
    "تقرير الحملة.\nيسلط تقرير أداء الحملة الضوء على تأثير الحملة على المقاييس الرقمية الرئيسية، من خلال تحليل الاهتمامات المرئية والخفية للأشخاص في الحملة وتقديم توصيات قابلة للتنفيذ بناءً على النتائج.",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report",
    "تقرير الحملة/ التقرير النهائي",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report\nاشتراك اداه رصد لاعلانات لمدة شهرين من تاريخ 15 سبتمير 2025 الي 15 نوفمبر 2025",
    "تقرير الحملة/ التقرير النهائي\nاشتراك اداه خصصت لتعليقات لمدة شهرين من تاريخ 15 سبتمير 2025 الي 15 نوفمبر 2025",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report\nاصدار نسخة من التقرير باللغة الانجليزية\n- ترجمة محتوى التقرير من اللغة العربية\n- تحرير وتصميم تقرير شامل عن الفعالية\n- مقاس (20*26) وبما لا يتجاوز 300 صفحة.",
    "تقرير الحملة/ التقرير النهائي\nاصدار نسخة من التقرير باللغة الانجليزية\n- ترجمة محتوى التقرير من اللغة العربية\n- تحرير وتصميم تعديل عن الفعالية\n- باللون البرتقالي (20*26) وبما لا يتجاوز صفحة 300.",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report\nتقرير تحليل الفجوات المعرفية لدى الزوار",
    "تقرير الحملة/ التقرير النهائي\nتقرير تحليل الفجوات السياحية لدى الزوار",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Report/ Final Report\nتقرير تحليلي شامل لقياس أداء الحملة من حيث الوصول، التفاعل، والمخرجات الرقمية مع إبراز نقاط القوة وفرص التحسين",
    "تقرير الحملة/ التقرير النهائي\nتقرير تحليلي يتضمن استكمال عملية البدء من حيث الوصول، التفاعل، والمخرجات الرقمية مع إبراز القوة نقاط القوة وفرص التحسين",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Strategy",
    "استراتيجية الحملة",
    "translate",
    "googletrans"
  ],
  [
    "Campaign Strategy\nA strong campaign message and plan are essential for creative work to be successful. This plan should be translated into a clear, strong, creative brief.",
    "استراتيجية الحملة\nتعد رسالة وخطة الحملة القوية أمرًا ضروريًا لنجاح العمل الإبداعي. وينبغي ترجمة هذه الخطة إلى ملخص واضح وقوي ومبدع.",
    "translate",
    "googletrans"
  ],
  [
    "Careem Card",
    "بطاقة كريم",
    "translate",
    "googletrans"
  ],
  [
    "Cash",
    "نقدي",
    "translate",
    "googletrans"
  ],
  [
    "Cash Basis Taxes",
    "الضرائب على أساس نقدي",
    "translate",
    "googletrans"
  ],
  [
    "Catering",
    "تقديم الطعام",
    "translate",
    "googletrans"
  ],
  [
    "Catreing (saudi coffee, chocolate,water,dates)\nBiban24 | بيبان24",
    "تقديم الطعام (قهوة سعودية، شوكولاتة، مياه، تمر)\nبيبان24 | بيبان 24",
    "translate",
    "googletrans"
  ],
  [
    "Catreng",
    "كاترينج",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nAmerican University Visit",
    "كاترينج\nزيارة الجامعة الأمريكية",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nCODE Majlis",
    "كاترينج\nمجلس الكود",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nCatering( saudi coffee, date ,water,Chocolate)",
    "كاترينج\nتقديم الطعام (قهوة سعودية، تمر، مياه، شوكولاتة)",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nService with a serving waiter\nInclude :\n- Menu as agreed with full setup\n- 30 chairs and tables for lunch",
    "تقديم الطعام\nالخدمة مع نادل الخدمة\nتشمل:\n- القائمة على النحو المتفق عليه مع الإعداد الكامل\n- كراسي وطاولات 30 لتناول طعام الغداء",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nأعاشة",
    "تقديم الطعام\nالإعاشة",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nتحدي التقنية اللوجستية",
    "كاترينج\nتحدي التقنية التقنية",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nزيارة رئيس جامعة الملك فهد للبترول والمعادن",
    "تقديم الطعام\nزيارة رئيس جامعة الملك فهد للبترول",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nضيافة",
    "كاترينج\nضيافة",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nضيافة الفعاليات",
    "كاترينج\nضيافة الفعاليات",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nمتصاريف ضيافة",
    "تقديم الطعام\nمصاريف ضيافة",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nهاكثون حائل",
    "تقديم الطعام\nهاكاثون حائل",
    "translate",
    "googletrans"
  ],
  [
    "Catreng\nيوم العروض تحدي التقنية اللوجستية",
    "كاترينج\nيوم العروض تحدي التقنية",
    "translate",
    "googletrans"
  ],
  [
    "Catreng ديوانية كود\nضيافة 40 شخص",
    "كود ديوانية تقديم الطعام\nضيافة 40 person",
    "translate",
    "googletrans"
  ],
  [
    "Catreng ضيافه 100 شخص رواد الألعاب السعودية",
    "ضيافه 100 شخص الألعاب رواد السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Certified Chair Executive Program - final instalment for\nthe program on 2 & 3 June 2025, Dubai",
    "برنامج الكرسي التنفيذي المعتمد - الدفعة النهائية لـ\nالبرنامج على 2 و3 يونيو 2025، دبي",
    "translate",
    "googletrans"
  ],
  [
    "Chairs for stage seating",
    "كراسي للجلوس على المسرح",
    "translate",
    "googletrans"
  ],
  [
    "Chicago",
    "شيكاغو",
    "translate",
    "googletrans"
  ],
  [
    "Chocolate",
    "الشوكولاته",
    "translate",
    "googletrans"
  ],
  [
    "ClickUp",
    "انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "Cloud11",
    "كلاود11",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Day Small",
    "يوم القهوة صغير",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest",
    "ضيف القهوة",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nCODE Majlis",
    "ضيف القهوة\nمجلس الكود",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nCoffee Break 50 pax",
    "ضيف القهوة\nاستراحة القهوة 50 باكس",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nقهوجي",
    "ضيف القهوة\nقهوجي",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nقهوجي( تمر، شوكلاته)",
    "ضيف القهوة\nقهوجي(جرب، شوكلاته)",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nكوفي بريك وغداء لعدد 35 شخص",
    "ضيف القهوة\nكوفي بريك وغداء لعدد 35 شخص",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest\nكوفي بريك وغداء لعدد 70 شخص",
    "ضيف القهوة\nكوفي بريك وغداء لعدد 70 شخص",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest قهوجي وتمر\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة",
    "ضيف القهوة قهوجي وتمر\nمشروع توسعة في مركز الكود مع اللقاء\nالخاص بالوكالة",
    "translate",
    "googletrans"
  ],
  [
    "Coffee Guest قهوجي وتمر\nديوانية كود",
    "ضيف القهوة قهوجي وتمر\nكود الديوانية",
    "translate",
    "googletrans"
  ],
  [
    "Commission",
    "عمولة",
    "translate",
    "googletrans"
  ],
  [
    "Commission Sales",
    "مبيعات العمولة",
    "translate",
    "googletrans"
  ],
  [
    "Commission Sales\nعمولة مبيعات مشروع مركز الاعمال",
    "مبيعات العمولة\nعمولة مبيعات مشروع مركز الأعمال",
    "translate",
    "googletrans"
  ],
  [
    "Communication strategy",
    "استراتيجية الاتصال",
    "translate",
    "googletrans"
  ],
  [
    "Community Management",
    "إدارة المجتمع",
    "translate",
    "googletrans"
  ],
  [
    "Consulting",
    "استشارات",
    "translate",
    "googletrans"
  ],
  [
    "Contabo",
    "كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "Content & design for stage & booth screens",
    "محتوى وتصميم شاشات المسرح والمقصورات",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media",
    "محتوى وسائل التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\n\"خدمات كتابة محتوى لشهرين لكل من العميلين نابكو و بنك الرياض، حيث أن بنك الرياض أعتمد الشهر الأول.\nسيتم دفع ٥٠٪ من قيمة الفاتورة حتى اعتماد العميلين النهائي على المحتوى\nقيمة الفاتورة كاملة ٤٦٠٠ \"",
    "محتوى وسائل التواصل الاجتماعي\n\"خدمات كتابة محتوى لشهرين لكل من العملاء نابكو و بنك الرياض، حيث أن بنك الرياض أعتمد الأول.\nسيتم دفع ٥٠٪ من القيمة المحددة حتى يعتمد العميل النهائي على المحتوى\nالقيمة المحددة كاملة ٤٦٠٠ \"",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\n\"كتابة محتوى بلوق لشهر يناير عربي وانقليزي بمعدل ٠.٥٠ ريال للكلمة + كتابة اختبار شهر يناير\nقيمة الفاتورة 837 ريال\"",
    "محتوى وسائل التواصل الاجتماعي\n\"كتابة محتوى بلوك لشهر يناير عربي وانقليزي مستقلة ٠.٥٠ ريال للكلمة + كتابة اختبار شهر يناير\nقيمة القيمة 837 ريال\"",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nPosts",
    "محتوى وسائل التواصل الاجتماعي\nالمشاركات",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Agency For April 2025\nPO 1936",
    "محتوى وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي لشهر أبريل 2025\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Agency For Aug 2024\nPO 1936",
    "محتوى وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي لشهر أغسطس 2024\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Agency For DEC 2024\nPO 1936",
    "محتوى وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي لـ DEC 2024\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Agency For Feb 2025\nPO 1936",
    "محتوى وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي لشهر فبراير 2025\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Agency For Jan 2025\nPO 1936",
    "محتوى وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي لـ Jan 2025\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Agency For Mar 2025\nPO 1936",
    "محتوى وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي لشهر مارس 2025\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Agency For Nov 2024\nPO 1936",
    "محتوى وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي لشهر نوفمبر 2024\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Agency For Oct 2024\nPO 1936",
    "محتوى وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي لشهر أكتوبر 2024\nبو 1936",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Content ( 16 Posts /Month )",
    "محتوى وسائل التواصل الاجتماعي\nمحتوى الوسائط الاجتماعية (منشورات 16 /شهر)",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from April 2026",
    "محتوى وسائل التواصل الاجتماعي\nالتجنيب على وسائل التواصل الاجتماعي من أبريل 2026",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from Aug 2025 To Dec 2025",
    "محتوى وسائل التواصل الاجتماعي\nالتجنيب على وسائل التواصل الاجتماعي من أغسطس 2025 إلى ديسمبر 2025",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from Aug 2026",
    "محتوى وسائل التواصل الاجتماعي\nالتجنيب على وسائل التواصل الاجتماعي من أغسطس 2026",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from Dec 2026",
    "محتوى وسائل التواصل الاجتماعي\nالتجنيب على وسائل التواصل الاجتماعي من ديسمبر 2026",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from July 2026",
    "محتوى وسائل التواصل الاجتماعي\nالتجنيب على وسائل التواصل الاجتماعي اعتبارًا من يوليو 2026",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from May 2026",
    "محتوى وسائل التواصل الاجتماعي\nالتجنيب على وسائل التواصل الاجتماعي من مايو 2026",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from Nov 2026",
    "محتوى وسائل التواصل الاجتماعي\nالتجنيب على وسائل التواصل الاجتماعي من نوفمبر 2026",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from Oct 2026",
    "محتوى وسائل التواصل الاجتماعي\nالتجنيب على وسائل التواصل الاجتماعي من أكتوبر 2026",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial Media Retainer from SEP 2026",
    "محتوى وسائل التواصل الاجتماعي\nحامل وسائل التواصل الاجتماعي من SEP 2026",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nSocial media agency to handle our company social media account.",
    "محتوى وسائل التواصل الاجتماعي\nوكالة وسائل التواصل الاجتماعي للتعامل مع حساب وسائل التواصل الاجتماعي لشركتنا.",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nالشهر الاول من انشاء المحتوي الفني (Sep)",
    "محتوى وسائل التواصل الاجتماعي\nالشهر الاول من إنشاء المحتوي الكامل (سبتمبر)",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nالشهر الثالث من انشاء المحتوي الفني",
    "محتوى وسائل التواصل الاجتماعي\nالشهر الثالث لإنشاء المحتوي الكامل",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nالشهر الثاني من انشاء المحتوي الفني",
    "محتوى وسائل التواصل الاجتماعي\nالشهر الثاني لإنشاء المحتوي الفني",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nالشهر الرابع من انشاء المحتوي الفني",
    "محتوى وسائل التواصل الاجتماعي\nالشهر الرابع من إنشاء المحتوي الفني",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nبناء وتطوير المحتوي لجميع قنوات ومنصات التواصل الاجتماعي الخاصة بالبرنامج ونشرها ب8 لغات رئيسية",
    "محتوى وسائل التواصل الاجتماعي\nبناء المحتوي على جميع قنوات ومنصات التواصل الاجتماعي الخاصة بالبرنامج ونشرها بـ 8 لغات رئيسية",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nتطوير خطة محتوى شهرية متنوعة ومصممة خصيصًا لمنصة لينكدإن.",
    "محتوى وسائل التواصل الاجتماعي\nتطوير خطة محتوى شهرية متنوعة ومصممة خصيصًا لمنصة لينكدإن.",
    "translate",
    "googletrans"
  ],
  [
    "Content Social Media\nمحتوى مواقع التواصل الاجتماعي",
    "محتوى وسائل التواصل الاجتماعي\nمحتوى مواقع التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Content writting\nكتابة محتوي +تصاميم ابداعية\nفاتورة July",
    "كتابة المحتوى\nكتابة محتوي +تصاميم إبداعية\nبحلول يوليو",
    "translate",
    "googletrans"
  ],
  [
    "Control room for the stage & speakers room",
    "غرفة التحكم للمسرح وغرفة مكبرات الصوت",
    "translate",
    "googletrans"
  ],
  [
    "Copywriters",
    "مؤلفو النصوص",
    "translate",
    "googletrans"
  ],
  [
    "Copywriters\nfreelancer",
    "مؤلفو النصوص\nمستقل",
    "translate",
    "googletrans"
  ],
  [
    "Copywriters\nكتابة محتوى",
    "مؤلفو النصوص\nكتابة محتوى",
    "translate",
    "googletrans"
  ],
  [
    "Copywriters\nكتابة محتوي",
    "مؤلفو النصوص\nكتابة متضمنة",
    "translate",
    "googletrans"
  ],
  [
    "Copywriters\nكتابة محتوي لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "مؤلفو النصوص\nكتابة محتوي لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "translate",
    "googletrans"
  ],
  [
    "Coupons",
    "كوبونات",
    "translate",
    "googletrans"
  ],
  [
    "Coupons\nفاعليات ليوم المراه",
    "كوبونات\nفاعليات المراه",
    "translate",
    "googletrans"
  ],
  [
    "Creative Idea",
    "فكرة إبداعية",
    "translate",
    "googletrans"
  ],
  [
    "Creative Idea\nVideo Script",
    "فكرة إبداعية\nسيناريو الفيديو",
    "translate",
    "googletrans"
  ],
  [
    "Creative Implemented",
    "تم تنفيذ التصميم الإبداعي",
    "translate",
    "googletrans"
  ],
  [
    "Creative Implemented\nsend it to my account and I will transfer it to him personally as per his request",
    "تم تنفيذ التصميم الإبداعي\nأرسلها إلى حسابي وسأحولها إليه شخصيا حسب طلبه",
    "translate",
    "googletrans"
  ],
  [
    "Creative Implemented\nرسم تسوري بورد لحملة منصة الأعمال للتوجه الإبداعي المعتمد، بتكلفة ٣٠٠ دولار وهي ١٥ فريم كل فريم ٢٠ دولار",
    "تم تنفيذ التصميم الإبداعي\nرسم تسوري بورد أولة منصة الأعمال للأكاديميين المعتمدين، رسميًا لـ ٣٠٠ دولار وهي ١٥ فريم كل فريم ٢٠ دولار",
    "translate",
    "googletrans"
  ],
  [
    "Creative Implemented\nفني ابداع لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "تم تنفيذ التصميم الإبداعي\nفني ابداع لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "translate",
    "googletrans"
  ],
  [
    "Creative Implemented\nكتابة محتوى + تصاميم منشورات مواقع",
    "تم تنفيذ التصميم الإبداعي\nكتابة محتوى + تصاميم منشورات المواقع",
    "translate",
    "googletrans"
  ],
  [
    "Creative Social Media Agency Riyad Bank Monthly Retainer",
    "وكالة إبداعية لوسائل التواصل الاجتماعي بنك الرياض التجنيب الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Creative Social Media Agency Riyad Bank Monthly Retainer PO 89744",
    "وكالة إبداعية لوسائل التواصل الاجتماعي بنك الرياض التوكيل الشهري PO 89744",
    "translate",
    "googletrans"
  ],
  [
    "Creative Social Media Agency Riyad Bank Monthly Retainer PO 91498",
    "وكالة إبداعية لوسائل التواصل الاجتماعي بنك الرياض التوكيل الشهري PO 91498",
    "translate",
    "googletrans"
  ],
  [
    "Creative Talent Hiring (1-Year Contract)",
    "توظيف المواهب الإبداعية (عقد 1-Year)",
    "translate",
    "googletrans"
  ],
  [
    "Creative social media Agency Po 92954",
    "وكالة الوسائط الاجتماعية الإبداعية Po 92954",
    "translate",
    "googletrans"
  ],
  [
    "Crowne Plaza Jeddah",
    "كراون بلازا جدة",
    "translate",
    "googletrans"
  ],
  [
    "Customer Invoices",
    "فواتير العملاء",
    "translate",
    "googletrans"
  ],
  [
    "DASHLANE U* DASHLANE P | حروف اشتراكات *1791 | USD 37.49 | Txn 30633117",
    "داشلان يو* داشلان بي | حروف اشتراكات *1791 | دولار أمريكي 37.49 | تكسن 30633117",
    "translate",
    "googletrans"
  ],
  [
    "DASHLANE U* DASHLANE P | حروف اشتراكات *1791 | USD 64.99 | Txn 30595182",
    "داشلان يو* داشلان بي | حروف اشتراكات *1791 | دولار أمريكي 64.99 | تكسن 30595182",
    "translate",
    "googletrans"
  ],
  [
    "DEDALOS HOLIDAYS P.C.",
    "ديدالوس هوليدايز بي سي",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | FARIS HAMDAN *2942 | SAR 281.212 | Txn 30458547",
    "ديجيتال أوشن.كوم | فارس حمدان *2942 | ريال سعودي 281.212 | تكسن 30458547",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | FARIS HAMDAN *2942 | SAR 281.407 | Txn 30335259",
    "ديجيتال أوشن.كوم | فارس حمدان *2942 | ريال سعودي 281.407 | تكسن 30335259",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | Hroof-US *0043 | USD 74.98 | Txn 29880901",
    "ديجيتال أوشن.كوم | حروف-US *0043 | دولار أمريكي 74.98 | تكسن 29880901",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | Hroof-US *0043 | USD 74.98 | Txn 30078738",
    "ديجيتال أوشن.كوم | حروف-US *0043 | دولار أمريكي 74.98 | تكسن 30078738",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | Hroof-US *0043 | USD 74.98 | Txn 30251408",
    "ديجيتال أوشن.كوم | حروف-US *0043 | دولار أمريكي 74.98 | تكسن 30251408",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 65.2 | Txn 31152260",
    "ديجيتال أوشن.كوم | حروف اشتراكات *1791 | دولار أمريكي 65.2 | تكسن 31152260",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 74.98 | Txn 30599374",
    "ديجيتال أوشن.كوم | حروف اشتراكات *1791 | دولار أمريكي 74.98 | تكسن 30599374",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 74.98 | Txn 30730246",
    "ديجيتال أوشن.كوم | حروف اشتراكات *1791 | دولار أمريكي 74.98 | تكسن 30730246",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 74.98 | Txn 30882547",
    "ديجيتال أوشن.كوم | حروف اشتراكات *1791 | دولار أمريكي 74.98 | تكسن 30882547",
    "translate",
    "googletrans"
  ],
  [
    "DIGITALOCEAN.COM | حروف اشتراكات *1791 | USD 74.98 | Txn 31049798",
    "ديجيتال أوشن.كوم | حروف اشتراكات *1791 | دولار أمريكي 74.98 | تكسن 31049798",
    "translate",
    "googletrans"
  ],
  [
    "DOMINOS | HR PettyCash *5703 | SAR 273 | Txn 30494736",
    "الدومينو | الموارد البشرية النثرية *5703 | ريال سعودي 273 | تكسن 30494736",
    "translate",
    "googletrans"
  ],
  [
    "Daily Monitoring Report",
    "تقرير الرصد اليومي",
    "translate",
    "googletrans"
  ],
  [
    "Daily Monitoring Report\nتقارير رصد يومية عبر منصة اكس تتضمن متابعة وتحليل المحتوى المنشور وقياس التفاعل المرتبط بالحسابات والمواضيع ذات الصلة.",
    "تقرير الرصد اليومي\nتقارير يومية عبر منصة اكس تتضمن متابعة تحليل المنشور وقياس التفاعلات بالحسابات والمواضيع ذات العلاقة.",
    "translate",
    "googletrans"
  ],
  [
    "Dammam",
    "الدمام",
    "translate",
    "googletrans"
  ],
  [
    "Dammam, Saudi Arabia",
    "الدمام، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Dashlane",
    "داشلان",
    "translate",
    "googletrans"
  ],
  [
    "Data Analysis",
    "تحليل البيانات",
    "translate",
    "googletrans"
  ],
  [
    "Data Analysis\nالمرحلة الاولي لتحليل الوضع الراهن",
    "تحليل البيانات\nالمرحلة الأولى لتحليل الوضع الراهن",
    "translate",
    "googletrans"
  ],
  [
    "Days",
    "أيام",
    "translate",
    "googletrans"
  ],
  [
    "Delivery",
    "توصيل",
    "translate",
    "googletrans"
  ],
  [
    "Delivery\nرواد الألعاب نوفمبر",
    "التسليم\nرواد نوفمبر",
    "translate",
    "googletrans"
  ],
  [
    "Delivery of the Two Traditional Arts Workshops",
    "تسليم ورشتي الفنون التقليدية",
    "translate",
    "googletrans"
  ],
  [
    "Delivery of the Two Traditional Arts Workshops\n• Provision of 4 specialized craftsmen for Sea and Navigation (Wood Craft), Palm weaving (Palm Frond Craft) for 4 days per craft\n• Provision of all workshop tools and materials for the four crafts, serving 288 participants",
    "تسليم ورشتي الفنون التقليدية\n• توفير حرفيين متخصصين 4 للبحر والملاحة (الحرف الخشبية) ونسيج النخيل (حرفة سعف النخيل) لمدة 4 أيام لكل سفينة\n• توفير جميع أدوات ومواد الورشة للحرف الأربعة التي تخدم المشاركين في 288",
    "translate",
    "googletrans"
  ],
  [
    "Design",
    "تصميم",
    "translate",
    "googletrans"
  ],
  [
    "Design\nمودرد ديكوارات للمكتب",
    "التصميم\nمودرد ديكورات للمكتب",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement",
    "تنفيذ التصميم",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\n(Design updates for 10 presentation decks, including brand-aligned formatting, unified margins, and logo integration across all slides)",
    "تنفيذ التصميم\n(تحديثات التصميم لمجموعات العرض التقديمي 10، بما في ذلك التنسيق المتوافق مع العلامة التجارية والهوامش الموحدة وتكامل الشعار عبر جميع الشرائح)",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\nLogo & Mini Brand Identity Package",
    "تنفيذ التصميم\nالشعار وحزمة هوية العلامة التجارية المصغرة",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\nإعداد المحتوى من الملفات الخاصة بالمشروع وتصميم التقرير\nيشمل التقرير\nملخص المبادرة والبرامج\nبرنامج حاضنة محطتك\nبرنامج سفراء النقل\nالحفل الختامي",
    "تنفيذ التصميم\nإعداد المحتوى من الملفات الخاصة بالمشروع وتصميم التقرير\nتشمل التقرير\nملخص الهاتف المحمول\nبرنامج حاضنة محطتك\nبرنامج سفراء النقل\nعيد الميلاد",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\nإعداد وتصميم ملخص تنفيذي\n- مقاس (20*20) وبما لا يتجاوز 20 صفحة باللغة العربية و اللغة الانجليزية",
    "تنفيذ التصميم\nإعداد وتصميم الهدف التنفيذي\n- باللغة الإنجليزية (20*20) بما لا يسمح بتجاوز 20 صفحة باللغة العربية واللغة الانجليزية",
    "translate",
    "googletrans"
  ],
  [
    "Design Implement\nتنصيص وتحرير وتصميم تقرير الفعالية\n- تنصيص وصياغة جميع محتوى المنتدى\n- تحرير وتصميم تقرير شامل عن المنتدى باللغة العربية\n- مقاس (20*26) وبما لا يتجاوز 300 صفحة.",
    "تنفيذ التصميم\nتويص وتحرير وتقرير الفعالية\n- وتوصيص وصاياة جميع محتوى المنتدى\n- تحرير وتصميم تعديل عن المنتدى باللغة العربية\n- باللون البرتقالي (20*26) وبما لا يتجاوز صفحة 300.",
    "translate",
    "googletrans"
  ],
  [
    "Design Social Media",
    "تصميم وسائل التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Design Social Media\nAdditional item UX & UI Code",
    "تصميم وسائل التواصل الاجتماعي\nعنصر إضافي UX ورمز واجهة المستخدم",
    "translate",
    "googletrans"
  ],
  [
    "Design Social Media\nDesign لمشاريع في سنة 2023",
    "تصميم وسائل التواصل الاجتماعي\nتصميم لمشاريع في سنة 2023",
    "translate",
    "googletrans"
  ],
  [
    "Design Social Media\nSocial Media Designs",
    "تصميم وسائل التواصل الاجتماعي\nتصاميم وسائل التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Design Social Media\nمحتوي وتصميم مواقع التواصل الاجتماعي شهري",
    "تصميم وسائل التواصل الاجتماعي\nتحتوي على تصميم مواقع التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Design and execution of the Booth\nBiban24 | بيبان24",
    "تصميم وتنفيذ جناح\nبيبان24 | بيبان24",
    "translate",
    "googletrans"
  ],
  [
    "Diamond Shahin",
    "الماس شاهين",
    "translate",
    "googletrans"
  ],
  [
    "Digi",
    "ديجي",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing",
    "التسويق الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\n2. On-Page & Off-Page SEO Implementation",
    "التسويق الرقمي\n2. تنفيذ تحسين محركات البحث على الصفحة وخارجها",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nAPP\nNational news agency and wire service.\nAPP FTP, digital, and social media.\nCountry: Pakistan\nPopulation: 250mn\nOperating: 1947",
    "التسويق الرقمي\nالتطبيق\nوكالة الأنباء الوطنية وخدمة الأسلاك.\nAPP FTP والوسائط الرقمية ووسائل التواصل الاجتماعي.\nالدولة : باكستان\nالسكان: 250 مليون\nالتشغيل: 1947",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nAnadolu Agency\nNational news agency and wire service that\ndominates Caucasia and CIS regions.\nCountry: Turkiye\nPopulation: 85mn\nOperating: 1920",
    "التسويق الرقمي\nوكالة الأناضول\nوكالة الأنباء الوطنية وخدمة الأسلاك ذلك\nيهيمن على مناطق القوقاز ورابطة الدول المستقلة.\nالدولة : تركيا\nالسكان: 85 مليون\nالتشغيل: 1920",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nAntara\nNational news agency and wire service.\nAnatara News, PR Wire, TV, and digital.",
    "التسويق الرقمي\nعنترة\nوكالة الأنباء الوطنية وخدمة الأسلاك.\nأخبار أناتارا، وسلك العلاقات العامة، والتلفزيون، والرقمي.",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nBBC News\nCommercially funded arm of BBC. In the UK,\nBBC1 tops the viewership followed by ITV\n300mn households and 1.8mn hotel rooms worldwide",
    "التسويق الرقمي\nبي بي سي نيوز\nالذراع الممول تجاريا لهيئة الإذاعة البريطانية. في المملكة المتحدة،\nتتصدر قناة BBC1 نسبة المشاهدة تليها قناة ITV\n300 مليون أسرة و1.8mn غرفة فندقية حول العالم",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nBBC.com\nThe second largest news website from the UK\nis Guardian.com with 365mn monthly visits.\n1.2bn annual visits",
    "التسويق الرقمي\nبي بي سي.كوم\nثاني أكبر موقع إخباري من المملكة المتحدة\nهو Guardian.com مع 365 مليون زيارة شهرية.\n1.2bn الزيارات السنوية",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nBSS\nNational news agency.\nCountry: Bangladesh\nPopulation: 173mn\nOperating: 1972",
    "التسويق الرقمي\nبي.اس.اس\nوكالة الأنباء الوطنية.\nالدولة: بنجلاديش\nالسكان: 173 مليون\nالتشغيل: 1972",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nBernama\nNational news agency and wire service.\nBernama TV, radio, and digital.\nCountry: Malaysia\nPopulation: 34mn\nOperating: 1968",
    "التسويق الرقمي\nبيرناما\nوكالة الأنباء الوطنية وخدمة الأسلاك.\nتلفزيون برناما والراديو والرقمية.\nالدولة: ماليزيا\nالسكان: 34 مليون\nالتشغيل: 1968",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nBlog Posts",
    "التسويق الرقمي\nمنشورات المدونة",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nBloomberg TV\nSeveral brands and platforms exist, such as\nBloomberg Live, BusinessWeek, Markets,\nOpinion, Politics, and CityLab\n400mn homes worldwide",
    "التسويق الرقمي\nتلفزيون بلومبرج\nتوجد العديد من العلامات التجارية والمنصات، مثل\nبلومبرج لايف، بيزنس ويك، الأسواق،\nالرأي والسياسة وCityLab\n400 مليون منزل حول العالم",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nBloomberg.com*\nNews, Markets, Economics, Industries,\nNewsletters + Podcasts\n600mn annual visits\n*Not all links are open to public",
    "التسويق الرقمي\nبلومبرج.كوم*\nأخبار، أسواق، اقتصاد، صناعات،\nالنشرات الإخبارية + البودكاست\n600 مليون زيارة سنوية\n* ليست كل الروابط مفتوحة للعامة",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nCNN International**\nVarious programming options available such\nas Quest Means Business, Connect the World,\nIsa Soares Tonight, Amanpour\n475mn households around the globe",
    "التسويق الرقمي\nسي إن إن إنترناشونال**\nخيارات البرمجة المختلفة المتاحة مثل\nمثل Quest يعني العمل، وربط العالم،\nعيسى سواريس الليلة، أمانبور\n475 مليون أسرة حول العالم",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nCNN.com\nWorld, Asia, Business, Markets, Health, Travel,\nEntertainment, Features, Science + Podcasts\n710 mn annual visits",
    "التسويق الرقمي\nCNN.com\nالعالم، آسيا، الأعمال، الأسواق، الصحة، السفر،\nالترفيه والميزات والعلوم + البودكاست\n710 مليون زيارة سنوية",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nCommunity Newsletter Design & Development",
    "التسويق الرقمي\nتصميم وتطوير النشرة الإخبارية للمجتمع",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nIRNA\nNational news agency and publishes a\nnewspaper. Formerly known as Pars.\nCountry: Iran\nPopulation: 90mn\nOperating: 1934",
    "التسويق الرقمي\nايرنا\nوكالة الأنباء الوطنية وتنشر أ\nصحيفة. المعروف سابقا باسم بارس.\nالدولة : إيران\nالسكان: 90 مليون\nالتشغيل: 1934",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nKAZinform\nNational news agency with branches in Russia,\nChina and beyond.\nCountry: Kazakhstan\nPopulation: 20mn\nOperating: 1920",
    "التسويق الرقمي\nكازينفورم\nوكالة الأنباء الوطنية ولها فروع في روسيا،\nالصين وخارجها.\nالدولة: كازاخستان\nالسكان: 20 مليون\nالتشغيل: 1920",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nKeyword Research & Analysis",
    "التسويق الرقمي\nبحث وتحليل الكلمات الرئيسية",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nSEO Performance Monitoring & Reporting",
    "التسويق الرقمي\nمراقبة أداء تحسين محركات البحث وإعداد التقارير",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nSocial Media Captions",
    "التسويق الرقمي\nالتسميات التوضيحية لوسائل التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nTwitter",
    "التسويق الرقمي\nتويتر",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nأعمال الشراء الخاصة بالمساحات الإعلانية في وسائل التواصل الإجتماعي والمنشورات المدفوعة لمدة 12 شهر (الترويج)",
    "التسويق الرقمي\nأعمال الشراء بالمساحات الخاصة الإعلانية في التواصل الاجتماعي والمنشورات بسعر مناسب لـ 12 شهر (الترويج)",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nإعداد وتنفيذ الإعلانات الخارجية",
    "التسويق الرقمي\nإعداد المراهقين للإعلانات الخارجية",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالترويج",
    "التسويق الرقمي\nلإعادة",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالترويج لاثر رؤية المملكة في منظومة خدمة ضيوف الرحمن والمشاريع والمبادرات",
    "التسويق الرقمي\nعروض لاثر رؤية المملكة في خدمة ضيوف الرحمن والمشاريع والمبادرات",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالترويج للحملات والمنتجات الاتصالية للوصول للجمهور الدولي المستهدف لابراز اثر رؤية 2030",
    "التسويق الرقمي\nالترويج للحملات الترويجية للمنتجات للوصول إلى الجمهور العالمي المستهدف ولابراز رؤية 2030",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالنشر عبر مؤسسة اعلامية دولية",
    "التسويق الرقمي\nالنشر عبر مؤسسة اعلامية اختيارية",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nالنشرعن طريق الحسابات المؤثرة في منصات التواصل الاجتماعي",
    "التسويق الرقمي\nالنشرعن الطريقة المؤثرة في أجهزة التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nشحت الحسابات",
    "التسويق الرقمي\nحتت مسؤول",
    "translate",
    "googletrans"
  ],
  [
    "Digital Marketing\nشحن حسابات الترويج",
    "التسويق الرقمي\nشحن حسابات بيع",
    "translate",
    "googletrans"
  ],
  [
    "DigitalOcean",
    "المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "Discount",
    "تخفيض",
    "translate",
    "googletrans"
  ],
  [
    "Domino's",
    "الدومينو",
    "translate",
    "googletrans"
  ],
  [
    "Doris Choucair",
    "دوريس شقير",
    "translate",
    "googletrans"
  ],
  [
    "Dozens",
    "العشرات",
    "translate",
    "googletrans"
  ],
  [
    "Dropbox",
    "دروببوإكس",
    "translate",
    "googletrans"
  ],
  [
    "Dubai",
    "دبي",
    "translate",
    "googletrans"
  ],
  [
    "Dubai, United Arab Emirates",
    "دبي، الإمارات العربية المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "Dues & Subscriptions",
    "المستحقات والاشتراكات",
    "translate",
    "googletrans"
  ],
  [
    "Dues & Subscriptions\n\"Monthly Website Hosting & Domain\nManagement \"",
    "المستحقات والاشتراكات\n\"استضافة المواقع والمجالات الشهرية\nالإدارة \"",
    "translate",
    "googletrans"
  ],
  [
    "Dues & Subscriptions\nAmazon SA tool",
    "المستحقات والاشتراكات\nأداة أمازون سا",
    "translate",
    "googletrans"
  ],
  [
    "Dues & Subscriptions\nMonthly Website Content Management",
    "المستحقات والاشتراكات\nإدارة محتوى الموقع شهريًا",
    "translate",
    "googletrans"
  ],
  [
    "Dues & Subscriptions\nالاشتراك والإدارة لأداة الرصد والتحليل ترصد عن أهم الأخبار المتداول في المنظومة",
    "المستحقات والاشتراكات\nالاشتراك والإدارة لأداة الرصد والتحليل لرصد أهم أخبار التداول في المنظومة",
    "translate",
    "googletrans"
  ],
  [
    "E-invoice\nالربط مع هيئة الزكاة والدخل (ZATCA)",
    "الفاتورة الإلكترونية\nالداخلية مع هيئة الزكاة والدخل (ZATCA)",
    "translate",
    "googletrans"
  ],
  [
    "EIN PRESSWIRE NEWS",
    "عين بريس واير نيوز",
    "translate",
    "googletrans"
  ],
  [
    "EMKAN FINANCING COMPANY",
    "شركة إمكان للتمويل",
    "translate",
    "googletrans"
  ],
  [
    "ENVATO",
    "إنفاتو",
    "translate",
    "googletrans"
  ],
  [
    "ENVATO | مؤتمر الابتكار *6502 | USD 33 | Txn 31030058",
    "انفاتو | مؤتمر شارك *6502 | دولار أمريكي 33 | تكسن 31030058",
    "translate",
    "googletrans"
  ],
  [
    "ENVATO | مؤتمر الابتكار *6502 | USD 33 | Txn 31161395",
    "انفاتو | مؤتمر شارك *6502 | دولار أمريكي 33 | تكسن 31161395",
    "translate",
    "googletrans"
  ],
  [
    "Egypt",
    "مصر",
    "translate",
    "googletrans"
  ],
  [
    "Electricity, insurance, and cleaning",
    "الكهرباء والتأمين والنظافة",
    "translate",
    "googletrans"
  ],
  [
    "Elementor",
    "عنصر",
    "translate",
    "googletrans"
  ],
  [
    "Elm Company",
    "شركة علم",
    "translate",
    "googletrans"
  ],
  [
    "Email",
    "بريد إلكتروني",
    "translate",
    "googletrans"
  ],
  [
    "End of Following Month",
    "نهاية الشهر التالي",
    "translate",
    "googletrans"
  ],
  [
    "Equipment",
    "معدات",
    "translate",
    "googletrans"
  ],
  [
    "Equipment\nعصارة براون",
    "المعدات\nعصارة براون",
    "translate",
    "googletrans"
  ],
  [
    "Event",
    "حدث",
    "translate",
    "googletrans"
  ],
  [
    "Event MCIT Project",
    "حدث مشروع وزارة الاتصالات وتكنولوجيا المعلومات",
    "translate",
    "googletrans"
  ],
  [
    "Event Partner PTE LTD",
    "شريك الحدث بي تي إي المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization",
    "تنظيم الحدث",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\n.)الخدمات اللوجستية و تشمل: (شحن-تغليف-رسوم-جمارك-توصيل",
    "تنظيم الحدث\n.)الخدمات التي تشمل و تشمل: (شحن-تغليف-رسوم-جمارك-توصيل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\n2 Solutions Developed for Leap booth",
    "تنظيم الحدث\nتم تطوير حلول 2 لكشك Leap",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\njarir from sultan",
    "تنظيم الحدث\nجرير من السلطان",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nإدارة وتنفيذ الفعاليات الخاصة بالبرامج والمشاريع بعدد زوار 150 زائر لمدة ما بين 1 إلى 3 أيام",
    "تنظيم الحدث\nإدارة الفعاليات الخاصة بالبرامج والمشاريع الزائر الزائر 150 زائر لمدة ما بين 1 إلى 3 أيام",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nإدارة وتنفيذ الفعاليات الخاصة بالبرامج والمشاريع بعدد زوار 150 زائر لمدة ما بين 1 إلى 3 أيام فعالية",
    "تنظيم الحدث\nإدارة الفعاليات الخاصة بالبرامج والمشاريع الباحث الزائر 150 زائر لمدة ما بين 1 إلى 3 أيام الفعالية",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاختام",
    "تنظيم الحدث\nاختام",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاستئجار حافلة ليوم واحد",
    "تنظيم الحدث\nخذها لوقت واحد",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاضاءات الاطلاق للمسرح",
    "تنظيم الحدث\nاضاءات الاطلاق للمسرح",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاضاءات المتحدثين للمسرح",
    "تنظيم الحدث\nاضاءات الوضوحين للمسرح",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاضافة الايقونات بقوائم المطاعم وتعديلها",
    "تنظيم الحدث\nإضافة ايقونات بقوائم المطاعم وتعديلها",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاعلام ريشة",
    "تنظيم الحدث\nاعلام ريشة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاعلام صغيرة",
    "تنظيم الحدث\nاعلام صغير",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nاعلان ترويجي لمؤتمر مستقبل الطيران اعلان في شاشات معرض دبيلمؤتمر مستقبل الطيران",
    "تنظيم الحدث\nإعلان لمؤتمر مؤتمر مستقبل الطيران إعلان في معرض مؤتمر دبي لمؤتمر الطيران المستقبلي",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nباجات تسجيل لدخول المعرض",
    "تنظيم الحدث\nباجيت تسجيل لدخول الكون",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبطاقات تعريف",
    "تنظيم الحدث\nتعريف البطاقات",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبناء جناح الشركات الناشئة",
    "تنظيم الحدث\nجناح بناء الشركات الناشئة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبناء جناح باب التمكين",
    "تنظيم الحدث\nجناح بناء باب التمكين",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبوث الشركات الناشئة: مكون من طابق واحد مقاسكلي 11* 3 متر مع شاشات\n.تليفزيون",
    "تنظيم الحدث\nالشركات الناشئة: مكونة من طابق واحد مقاس كلي 11* 3 متر مع\n.تليفزيون",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبوث باب التمكين: مقاسكلي 5 * 3 متر مع شاشات كبيرة وشاشة تفاعلية",
    "تنظيم الحدث\nبوث باب التمكين:كلي 5 * 3 متر مع شاشة ملونة وشاشة تفاعلية",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nبوكس جلدي\n.حسب التصاميم المعتمدة",
    "تنظيم الحدث\nصندوق جلدي\n.حسب التصاميم المعتمدة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتاشيرة للبتول للسفر",
    "تنظيم الحدث\nتاشيره للبتول متنقله",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم\nوتذكارية تعريفية مواد\nفي المدني للطيران ترمز\nVIP",
    "تنظيم الحدث\nتصميم\nوتذكارية تعريفية للمواد\nفي المدنية الرياضية ترمز\nVIP",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم وتنفيذ ملفات لحفظ المذكرات والاتفاقيات",
    "تنظيم الحدث\nتصميم ملفات المحافظات والتجديدات والتجديدات",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم وتنفيذ ملفات لحفظ المذكرات والاتفاقيات وتصميم وتنفيذ ملفات فاخرة مصنوعة من الجلد بشعار الهيئة لحفظ المذكرات والاتفاقيات بعدد 50 ملف",
    "تنظيم الحدث\nتصميم قوالب المحافظات وتقسيم المحافظات وتقسيم المحافظات وتقسيم المحافظات وتقسيم المحافظات وتقسيم المحافظات وتقسيم المحافظات إلى 50 ملف",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم وتنفيذ وتوريد مواد تعريفية ورمزية ترمز لصناعه الطيران بالمملكة",
    "تنظيم الحدث\nتصميم وتوريد منتجات تعريفية ورمزية ترمز لصناعة الطيران بالمملكة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتصميم وتنفيذ وتوريد مواد تعلايفية وتذكارية ترمز للطيران المدني في المملكة",
    "تنظيم الحدث\nتصميم وتوريد المواد التعليمية والتعليمية ترمز للهندسة المدنية في المملكة المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتعديل ديكور الخشب سي ان سي",
    "تنظيم الحدث\nتعديل ديكور خشب سي ان سي",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتقديم 9 من الاصناف للمخبوزات المنوعة من ساندوتشات وكروسون محشي وفطائر بالاضافة للقهوة السوداء والشاي والعصيرات الطازجة تقدم مع طاولة بوفيه",
    "تنظيم الحدث\nتقديم 9 من الاصناف للمخبوزات المتنوعه من ساندوتشات وكروسون محشي وطائر بالاضافة للقهوة السوداء والعصيرات التلال تقدم مع طاولة بوفيه",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتكاليف فعالية كود - لشبونة و فليند",
    "تنظيم الحدث\nتكاليف التكلفة - لشبونة و فليند",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتكلفةفعليات كود لفرنسا",
    "تنظيم الحدث\nتكلفة تفعيلات كود فرنسا",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتكلفةفعليات كود ليوم التاسيس",
    "تنظيم الحدث\nتكلفة فعليات كود وقت التاسيس",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتم طلب الدعم من شركة حروف لتكون ضمن الرعاة في حفل التخرج لجامعة الإمام محمد بن سعود الاسلامية لتوفير معدات تصوير وإضاءة للحفل وتصوير المنتجات لتكون في فيديو وتمت الموافقة على دفع ١٠٠٠ ريال فقط لدعم الحفل وتأجير المعدات خارجيا.",
    "تنظيم الحدث\nتم طلب الدعم من شركة حروف التقدمة ضمن العلماء المتقدمين لجامعة الإمام محمد بن سعود الإسلامية تقديم تصوير وإضاءة للحفل وتصوير المنتجات العجينة للفيديو وتقنيات الموافقة على دفع ١٠٠٠ ريال فقط لرعاية وتأجير المعدات الخارجية.",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنت كارد",
    "تنظيم الحدث\nتند كارد",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنفيذ بوث",
    "تنظيم الحدث\nنفذ بوث",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنفيذ لقاءات بمعرض ستي سكيب\nلصالح وزراة الاتصالات وتقنية المعلومات",
    "تنظيم الحدث\nتنفيذ الاتصالات بمعرض سيتي سكيب\nمعلومات عن وزارة الاتصالات وتقنية المعلومات",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنفيذ مجسم فاخر\nالباب النجدي مع كرستال ومعدن\nحسب التصاميم المعتمدة",
    "تنظيم الحدث\nتنفيذ مجسم فاخر\nباب النجدي مع كرستال ومعدن\nحسب التصاميم المعتمدة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتنفيذ و طباعة لوحة الجدار التعريفي خشب mdf سنديان مقاس 2*",
    "تنظيم الحدث\nتنفيذ و طباعة لوحة الحائط التعريفي خشب mdf سنديان باللون الأبيض 2*",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتواصل مع 100 مطعم واضاف 100 قائمة المطاعم",
    "تنظيم الحدث\nتواصل مع مطعم 100 وأضاف 100 قائمة المطاعم",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير اعلام دول العالم بعدد 193 علم مكتبي مقاس (16*24) مع القواعد استئجار",
    "تنظيم الحدث\nتوفير اعلام دول العالم الكبرى 193 علم المكتبي باللون الأصفر (16*24) مع تعلم الرسم",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير التجهيزات الفنية للفعاليات التدريبيه",
    "تنظيم الحدث\nتوفير المساحة للفعاليات التدريبية",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير بطاقات اسماء",
    "تنظيم الحدث\nتوفير بطاقات اسماء",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير جولف كار (استئجار)",
    "تنظيم الحدث\nتوفير جولف كار (استئجار)",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير خدمات التصوير الفوتوغرافي بعدد 200 جلسة",
    "تنظيم الحدث\nتوفير خدمات التصوير الفوتوغرافي البعيدة لجلسة 200",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nتوفير خدمات تصوير ومونتاج فيديو بعدد 70 جلسة",
    "تنظيم الحدث\nتوفير خدمة تصوير ومونتاج الفيديو لجلسة 70",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nخدمات لوجستية",
    "تنظيم الحدث\nخدمات لوجستية",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nدروع",
    "تنظيم الحدث\nمكافأة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nدفتر ملاحظات للشركات الناشئة",
    "تنظيم الحدث\nدفتر مشاريع تجارية ناشئة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nستاند",
    "تنظيم الحدث\nالوقوف",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nستيكر",
    "تنظيم الحدث\nملصق",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nستيكر للجدران",
    "تنظيم الحدث\nستيكر للجدران",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nشاشة مقاس 3 متر * 6 متر",
    "تنظيم الحدث\nشاشة مقاس 3 متر * 6 متر",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nشعار المعهد و رسلانية",
    "تنظيم الحدث\nشعار المعهد و رسلانية",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nشعار المعهد و رسلانية دايد كت ستيكر",
    "تنظيم الحدث\nشعار المعهد و رسلانية دايد كت ستيكر",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nصناديق",
    "تنظيم الحدث\nصناديق",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nصيانة",
    "تنظيم الحدث\nصيانة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nضيافة تشمل (قهوة سعودية ، شوكلت ، تمر )",
    "تنظيم الحدث\nضيافة تشمل (قهوة سعودية ، شوكلت ، تجربة )",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nضيافة شوكلاته بالهوية (2 كيلو يوميا) شامل التوصيل",
    "تنظيم الحدث\nضيافة شوكلاته بالهوية (2كيلو يوميا) تشمل التوصيل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nضيافة قهوة سعودية 4 اشخاص يوميا",
    "تنظيم الحدث\nضيافة قهوة سعودية 4 أشخاص يوميا",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطاولات كوكتيل",
    "تنظيم الحدث\nجداول كوكتيل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطاولة توقيع اتفاقية",
    "تنظيم الحدث\nطاولة اختيار",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطباعة بطاقات تعريفية مع لانيرد",
    "تنظيم الحدث\nطباعة بطاقات تعريفية مع لانيرد",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطباعة و تركيب باترن ثلجي",
    "تنظيم الحدث\nطباعة وكتابة باترن ثلجي",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nطباعه اكياس مقاس A4",
    "تنظيم الحدث\nطابعه اكياس مقاس A4",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nعامل نظافة",
    "تنظيم الحدث\nعامل نظافة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nعمال خدمة",
    "تنظيم الحدث\nعمال الخدمة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nعمال نظافة",
    "تنظيم الحدث\nعمال النظافة",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nفولدر شهادة",
    "تنظيم الحدث\nفولدر فيرا",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nقيمة حجز 12 جناح لمركز ريادة الاعمال الرقمية كود للمشاركة في معرض زاد 2025",
    "تنظيم الحدث\nالقيمة المطلوبة جناح 12 لمركز ريادة الأعمال رمز المشاركة الرقمية في معرض زاد 2025",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nكراسي",
    "تنظيم الحدث\nكراسي",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nكرافت بيبر بني",
    "تنظيم الحدث\nكرافت بيبر بني",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nلايت بوكس",
    "تنظيم الحدث\nلايت بوكس",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمدرج تصوير مقاس 12 متر - 3 درجات",
    "تنظيم الحدث\nمدرج تصوير مقاس 12 متر - 3",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمساعد إضاءة 4 ساعات أو أقل",
    "تنظيم الحدث\nمساعد إضاءة 4 ساعات أو أقل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمساعد إضاءة 4 ساعات فترة صباحية",
    "تنظيم الحدث\nمساعد إضاءة 4 ساعات فترة صباحية",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور\nفيديو\nمونتاج",
    "تنظيم الحدث\nصور\nفيديو\nمونتاج",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور (فوتو ، فيديو،برومو)",
    "تنظيم الحدث\nمصور (فوتو، فيديو، برومو)",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فوتو 4 ساعات أو أقل",
    "تنظيم الحدث\nمصور فوتو ساعات 4 أو أقل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فوتو 4 ساعات فترة صباحية",
    "تنظيم الحدث\nمصور فوتو 4 ساعات فترة صباحية",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فوتو 8 ساعات أو أقل",
    "تنظيم الحدث\nمصور فوتو ساعات 8 أو أقل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فوتو4 ساعات أو أقل",
    "تنظيم الحدث\nصور فوتو4 ساعات أو أقل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فيديو 4 ساعات أو أقل",
    "تنظيم الحدث\nصور فيديو 4 ساعات أو أقل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فيديو 4 ساعات فترة مسائية",
    "تنظيم الحدث\nصور فيديو 4 ساعات مسائية",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمصور فيديو 8 ساعات أو أقل",
    "تنظيم الحدث\nصور فيديو 8 ساعات أو أقل",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nملصقات",
    "تنظيم الحدث\nملصقات",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمنصة ستيج ارتفاع 40 سم",
    "تنظيم الحدث\nمنصة ستيج عالية 40 سم",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمونتاج فيديو",
    "تنظيم الحدث\nمونتاج فيديو",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمونتاج فيديو برومو عدد 1 + فيديو مقابلات\nعدد 1",
    "تنظيم الحدث\nمونتاج فيديو برومو عدد 1 + فيديو طرائف\nعدد 1",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nمونتاج فيديو عدد 2 لكل يوم فيديو واحد",
    "تنظيم الحدث\nمونتاج فيديو عدد 2 لكل يوم فيديو واحد",
    "translate",
    "googletrans"
  ],
  [
    "Event organization\nهدايا ضغيرة",
    "تنظيم الحدث\nهدايا صغيرة",
    "translate",
    "googletrans"
  ],
  [
    "Event tickets (Slush event)",
    "تذاكر الحدث (حدث Slush)",
    "translate",
    "googletrans"
  ],
  [
    "Evets Package",
    "باقة إيفيتس",
    "translate",
    "googletrans"
  ],
  [
    "Evets Package\nمستلزمات الطباعه",
    "باقة إيفيتس\nمستلزمات الطباعه",
    "translate",
    "googletrans"
  ],
  [
    "Exchange Difference",
    "فرق الصرف",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2GPKD4EW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137690",
    "فيس بي كيه *2GPKD4EW84 | مؤتمر شارك *6502 | دولار أمريكي 4.29 | تكسن 31137690",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2H7AEDH982 | ضيوف الرحمن *7783 | SAR 763 | Txn 30284174",
    "فيسبوك *2H7AEDH982 | ضيوف الرحمن *7783 | ريال سعودي 763 | تكسن 30284174",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2QQKATD982 | ضيوف الرحمن *7783 | SAR 3000 | Txn 30599850",
    "فيس بي كيه *2QQKATD982 | ضيوف الرحمن *7783 | ريال سعودي 3000 | تكسن 30599850",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2SPVNM9982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578499",
    "فيس بوك *2SPVNM9982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578499",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *2YACE46984 | ضيوف الرحمن *7783 | SAR 1000 | Txn 31133368",
    "فيس بوك *2YACE46984 | ضيوف الرحمن *7783 | ريال سعودي 1000 | تكسن 31133368",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3BZLTED982 | ضيوف الرحمن *7783 | SAR 268.98 | Txn 30084289",
    "فيس بوك *3BZLTED982 | ضيوف الرحمن *7783 | ريال سعودي 268.98 | تكسن 30084289",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3CJUSW5982 | ضيوف الرحمن *7783 | SAR 4 | Txn 30915442",
    "فيسبوك *3CJUSW5982 | ضيوف الرحمن *7783 | ريال سعودي 4 | تكسن 30915442",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3DZRK66X84 | مؤتمر الابتكار *6502 | USD 119.82 | Txn 31182496",
    "فيس بي كيه *3DZRK66X84 | مؤتمر شارك *6502 | دولار أمريكي 119.82 | تكسن 31182496",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3EPJGMH982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578500",
    "فيس بي كيه *3EPJGMH982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578500",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3GVMU5NW84 | مؤتمر الابتكار *6502 | USD 38.29 | Txn 31153661",
    "فيس بي كيه *3GVMU5NW84 | مؤتمر شارك *6502 | دولار أمريكي 38.29 | تكسن 31153661",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *3KGBHX5982 | PEP SAR *3229 | SAR 185.16 | Txn 30943906",
    "فيس بي كيه *3KGBHX5982 | بيب ريال *3229 | ريال سعودي 185.16 | تكسن 30943906",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *46Y575AX84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31142620",
    "فيس بي كيه *46Y575AX84 | مؤتمر شارك *6502 | دولار أمريكي 15.93 | تكسن 31142620",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *4EEARN5982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583520",
    "فيسبوك *4EEARN5982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30583520",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *4UJXUWM982 | ضيوف الرحمن *7783 | SAR 3715 | Txn 30898171",
    "فيسبوك *4UJXUWM982 | ضيوف الرحمن *7783 | ريال سعودي 3715 | تكسن 30898171",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *4Y2VB5JW84 | مؤتمر الابتكار *6502 | USD 2.45 | Txn 31137691",
    "فيسبوك *4Y2VB5JW84 | مؤتمر شارك *6502 | دولار أمريكي 2.45 | تكسن 31137691",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *54L5H5NW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137692",
    "فيس بوك *54L5H5NW84 | مؤتمر شارك *6502 | دولار أمريكي 4.29 | تكسن 31137692",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *598L7NR982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30586610",
    "فيس بوك *598L7NR982 | ضيوف الرحمن *7783 | ريال سعودي 3765 | تكسن 30586610",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *59JYSS5A82 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583516",
    "فيس بوك *59JYSS5A82 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30583516",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *59VWSDR982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30293868",
    "فيس بي كيه *59VWSDR982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30293868",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *5WRM5PM982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578507",
    "فيس بي كيه *5WRM5PM982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578507",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *69QNJTD982 | ضيوف الرحمن *7783 | SAR 1000 | Txn 30608773",
    "فيسبوك *69QNJTD982 | ضيوف الرحمن *7783 | ريال سعودي 1000 | تكسن 30608773",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *6BQBU42X84 | مؤتمر الابتكار *6502 | USD 10.11 | Txn 31137693",
    "فيس بي كيه *6BQBU42X84 | مؤتمر شارك *6502 | دولار أمريكي 10.11 | تكسن 31137693",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *6KQXFNR982 | ضيوف الرحمن *7783 | SAR 118.58 | Txn 30599849",
    "فيس بي كيه *6KQXFNR982 | ضيوف الرحمن *7783 | ريال سعودي 118.58 | تكسن 30599849",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *6NHTV5JW84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31161393",
    "فيس بي كيه *6NHTV5JW84 | مؤتمر شارك *6502 | دولار أمريكي 65.55 | تكسن 31161393",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *6NY6C4AW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137694",
    "فيسبوك *6NY6C4AW84 | مؤتمر شارك *6502 | دولار أمريكي 4.29 | تكسن 31137694",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *7CV9GN5982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578501",
    "فيس بوك *7CV9GN5982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578501",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *7HG9QM9982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30581091",
    "فيس بوك *7HG9QM9982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30581091",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *7L5T5J5A82 | ضيوف الرحمن *7783 | SAR 10.77 | Txn 30273977",
    "فيس بوك *7L5T5J5A82 | ضيوف الرحمن *7783 | ريال سعودي 10.77 | تكسن 30273977",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *7UCBXMR982 | ضيوف الرحمن *7783 | SAR 40.44 | Txn 30583521",
    "فيس بي كيه *7UCBXMR982 | ضيوف الرحمن *7783 | ريال سعودي 40.44 | تكسن 30583521",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *84NUANV982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30578505",
    "فيسبوك *84NUANV982 | ضيوف الرحمن *7783 | ريال سعودي 3765 | تكسن 30578505",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *8MCBSW5982 | ضيوف الرحمن *7783 | SAR 3450 | Txn 30915441",
    "فيس بوك *8MCBSW5982 | ضيوف الرحمن *7783 | ريال سعودي 3450 | تكسن 30915441",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *9C4Y266X84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31161394",
    "فيس بوك *9C4Y266X84 | مؤتمر شارك *6502 | دولار أمريكي 65.55 | تكسن 31161394",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *9PWR67ARC4 | Tasami Project *5165 | SAR 3770 | Txn 31147921",
    "فيسبوك *9PWR67ARC4 | مشروع تسامي *5165 | ريال سعودي 3770 | تكسن 31147921",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *9SR54MH982 | ضيوف الرحمن *7783 | SAR 49.47 | Txn 30578504",
    "فيس بي كيه *9SR54MH982 | ضيوف الرحمن *7783 | ريال سعودي 49.47 | تكسن 30578504",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *A3RET2A984 | PEP SAR *3229 | SAR 646.3 | Txn 30929656",
    "فيسبوك *A3RET2A984 | بيب ريال *3229 | ريال سعودي 646.3 | تكسن 30929656",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *A6SNSD9982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30290885",
    "فيس بوك *A6SNSD9982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30290885",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ABA8VDZ982 | ضيوف الرحمن *7783 | SAR 235 | Txn 30281045",
    "فيس بوك *ABA8VDZ982 | ضيوف الرحمن *7783 | ريال سعودي 235 | تكسن 30281045",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *APJCANV982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578502",
    "فيسبوك *APJCANV982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578502",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *AY372N9982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30583514",
    "فيس بوك *AY372N9982 | ضيوف الرحمن *7783 | ريال سعودي 3765 | تكسن 30583514",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *B5299M9982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30559785",
    "فيس بوك *B5299M9982 | ضيوف الرحمن *7783 | ريال سعودي 3765 | تكسن 30559785",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BBRHB7NW84 | مؤتمر الابتكار *6502 | USD 119.8 | Txn 31207710",
    "فيس بوك *BBRHB7NW84 | مؤتمر شارك *6502 | دولار أمريكي 119.8 | تكسن 31207710",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BFU9WDZ982 | ضيوف الرحمن *7783 | SAR 255 | Txn 30281046",
    "فيس بوك *BFU9WDZ982 | ضيوف الرحمن *7783 | ريال سعودي 255 | تكسن 30281046",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BPS9F56X84 | مؤتمر الابتكار *6502 | USD 10.11 | Txn 31142624",
    "فيس بوك *BPS9F56X84 | مؤتمر شارك *6502 | دولار أمريكي 10.11 | تكسن 31142624",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BQU7S8EW84 | مؤتمر الابتكار *6502 | USD 6.32 | Txn 31300043",
    "فيس بوك *BQU7S8EW84 | مؤتمر شارك *6502 | دولار أمريكي 6.32 | تكسن 31300043",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *BW6SKEV982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30300759",
    "فيس بي كيه *BW6SKEV982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30300759",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *C5R5GN5982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578493",
    "فيس بوك *C5R5GN5982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578493",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *CBYFBX5982 | PEP SAR *3229 | SAR 1906 | Txn 30943907",
    "فيس بوك *CBYFBX5982 | بيب ريال *3229 | ريال سعودي 1906 | تكسن 30943907",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *CCMXMMR982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578492",
    "فيس بوك *CCMXMMR982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578492",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *CSAF2JD982 | ضيوف الرحمن *7783 | SAR 812 | Txn 30273978",
    "فيس بوك *CSAF2JD982 | ضيوف الرحمن *7783 | ريال سعودي 812 | تكسن 30273978",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *CTRRM4EW84 | مؤتمر الابتكار *6502 | USD 38.29 | Txn 31147948",
    "فيس بوك *CTRRM4EW84 | مؤتمر شارك *6502 | دولار أمريكي 38.29 | تكسن 31147948",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *D73F2NH982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30604825",
    "فيس بوك *D73F2NH982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30604825",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *DL9KW8SW84 | مؤتمر الابتكار *6502 | USD 7.22 | Txn 31290087",
    "فيس بوك *DL9KW8SW84 | مؤتمر شارك *6502 | دولار أمريكي 7.22 | تكسن 31290087",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *DTKHEPM982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583517",
    "فيس بوك *DTKHEPM982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30583517",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *E6JQ5SD982 | ضيوف الرحمن *7783 | SAR 92 | Txn 30572546",
    "فيس بوك *E6JQ5SD982 | ضيوف الرحمن *7783 | ريال سعودي 92 | تكسن 30572546",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *E7DYME5982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30293867",
    "فيس بوك *E7DYME5982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30293867",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *EKUWWE5A82 | ضيوف الرحمن *7783 | SAR 652 | Txn 30093941",
    "فيس بوك *EKUWWE5A82 | ضيوف الرحمن *7783 | ريال سعودي 652 | تكسن 30093941",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *EUY7MBM982 | ضيوف الرحمن *7783 | SAR 687 | Txn 30094074",
    "فيس بوك *EUY7MBM982 | ضيوف الرحمن *7783 | ريال سعودي 687 | تكسن 30094074",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *F97A9PV982 | ضيوف الرحمن *7783 | SAR 116.13 | Txn 30608774",
    "فيس بوك *F97A9PV982 | ضيوف الرحمن *7783 | ريال سعودي 116.13 | تكسن 30608774",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *FD5HGB5982 | ضيوف الرحمن *7783 | SAR 524.96 | Txn 30124161",
    "فيس بوك *FD5HGB5982 | ضيوف الرحمن *7783 | ريال سعودي 524.96 | تكسن 30124161",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *FKHEW4SW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31147947",
    "فيس بوك *FKHEW4SW84 | مؤتمر شارك *6502 | دولار أمريكي 15.93 | تكسن 31147947",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *FPHD5PM982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578494",
    "فيس بوك *FPHD5PM982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578494",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *GAK295WW84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31171446",
    "فيس بوك *GAK295WW84 | مؤتمر شارك *6502 | دولار أمريكي 65.55 | تكسن 31171446",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *GBNAK4EW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31147945",
    "فيس بوك *GBNAK4EW84 | مؤتمر شارك *6502 | دولار أمريكي 15.93 | تكسن 31147945",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *GFH4TEM982 | ضيوف الرحمن *7783 | SAR 812 | Txn 30284173",
    "فيس بوك *GFH4TEM982 | ضيوف الرحمن *7783 | ريال سعودي 812 | تكسن 30284173",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *H9LSTAZ982 | ضيوف الرحمن *7783 | SAR 262.04 | Txn 30112647",
    "فيس بوك *H9LSTAZ982 | ضيوف الرحمن *7783 | ريال سعودي 262.04 | تكسن 30112647",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *HNLSXEM982 | ضيوف الرحمن *7783 | SAR 268 | Txn 30281044",
    "فيس بوك *HNLSXEM982 | ضيوف الرحمن *7783 | ريال سعودي 268 | تكسن 30281044",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *HTDTDJD982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30287395",
    "فيس بوك *HTTDJD982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30287395",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *JB6DD5EW84 | مؤتمر الابتكار *6502 | USD 119.82 | Txn 31177731",
    "فيس بوك *JB6DD5EW84 | مؤتمر شارك *6502 | دولار أمريكي 119.82 | تكسن 31177731",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *JGYS6QM982 | ضيوف الرحمن *7783 | SAR 578.26 | Txn 30608775",
    "فيس بوك *JGYS6QM982 | ضيوف الرحمن *7783 | ريال سعودي 578.26 | تكسن 30608775",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *JTG2NBM982 | ضيوف الرحمن *7783 | SAR 727 | Txn 30094075",
    "فيس بوك *JTG2NBM982 | ضيوف الرحمن *7783 | ريال سعودي 727 | تكسن 30094075",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *KQ5ZGMH982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578495",
    "فيس بوك *KQ5ZGMH982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578495",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *KRWNHD9982 | ضيوف الرحمن *7783 | SAR 218.98 | Txn 30281048",
    "فيس بوك *KRWNHD9982 | ضيوف الرحمن *7783 | ريال سعودي 218.98 | تكسن 30281048",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *KV4VD4EW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137686",
    "فيس بي كيه *KV4VD4EW84 | مؤتمر شارك *6502 | دولار أمريكي 4.29 | تكسن 31137686",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *LBBFF4WW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137687",
    "فيس بوك *LBBFF4WW84 | مؤتمر شارك *6502 | دولار أمريكي 4.29 | تكسن 31137687",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *LGLESWZ982 | PEP SAR *3229 | SAR 1906 | Txn 30939950",
    "فيس بوك *LGLESWZ982 | بيب ريال *3229 | ريال سعودي 1906 | تكسن 30939950",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *LNQHC4EW84 | مؤتمر الابتكار *6502 | USD 2.45 | Txn 31137695",
    "فيس بوك *LNQHC4EW84 | مؤتمر شارك *6502 | دولار أمريكي 2.45 | تكسن 31137695",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *LSRMY4N984 | PEP SAR *3229 | SAR 72.3 | Txn 31177719",
    "فيس بوك *LSRMY4N984 | بيب ريال *3229 | ريال سعودي 72.3 | تكسن 31177719",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *N2TVP56X84 | مؤتمر الابتكار *6502 | USD 38.29 | Txn 31153662",
    "فيس بوك *N2TVP56X84 | مؤتمر شارك *6502 | دولار أمريكي 38.29 | تكسن 31153662",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *N86DMEV982 | ضيوف الرحمن *7783 | SAR 1144 | Txn 30315177",
    "فيس بوك *N86DMEV982 | ضيوف الرحمن *7783 | ريال سعودي 1144 | تكسن 30315177",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *NEN2L4EW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31147946",
    "فيس بوك *NEN2L4EW84 | مؤتمر شارك *6502 | دولار أمريكي 15.93 | تكسن 31147946",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *NKGFS4SW84 | مؤتمر الابتكار *6502 | USD 10.11 | Txn 31142622",
    "فيس بوك *NKGFS4SW84 | مؤتمر شارك *6502 | دولار أمريكي 10.11 | تكسن 31142622",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *P3W85NZ982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30581089",
    "فيس بوك *P3W85NZ982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30581089",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *PEBZGSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583518",
    "فيس بوك *PEBZGSD982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30583518",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *PMD3KMH982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578503",
    "فيس بي كيه *PMD3KMH982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578503",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *PZND84W984 | PEP SAR *3229 | SAR 221.49 | Txn 31129118",
    "فيس بوك *PZND84W984 | بيب ريال *3229 | ريال سعودي 221.49 | تكسن 31129118",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *Q2D5J4EW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31142619",
    "فيس بوك *Q2D5J4EW84 | مؤتمر شارك *6502 | دولار أمريكي 15.93 | تكسن 31142619",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *Q4VCED9982 | ضيوف الرحمن *7783 | SAR 1800 | Txn 30273979",
    "فيس بوك *Q4VCED9982 | ضيوف الرحمن *7783 | ريال سعودي 1800 | تكسن 30273979",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *Q55XS42X84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137688",
    "فيس بوك *Q55XS42X84 | مؤتمر شارك *6502 | دولار أمريكي 4.29 | تكسن 31137688",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *QEYBT4EW84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31157700",
    "فيس بوك *QEYBT4EW84 | مؤتمر شارك *6502 | دولار أمريكي 65.55 | تكسن 31157700",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *QQ8YQSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583515",
    "فيس بوك *QQ8YQSD982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30583515",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *RFNNE4WW84 | مؤتمر الابتكار *6502 | USD 4.29 | Txn 31137689",
    "فيس بوك *RFNNE4WW84 | مؤتمر شارك *6502 | دولار أمريكي 4.29 | تكسن 31137689",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *RWBTY8A984 | ضيوف الرحمن *7783 | SAR 1166.34 | Txn 31129109",
    "فيس بوك *RWBTY8A984 | ضيوف الرحمن *7783 | ريال سعودي 1166.34 | تكسن 31129109",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *S8S64PM982 | ضيوف الرحمن *7783 | SAR 32.02 | Txn 30578497",
    "فيس بوك *S8S64PM982 | ضيوف الرحمن *7783 | ريال سعودي 32.02 | تكسن 30578497",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *S8W5GSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30581090",
    "فيس بوك *S8W5GSD982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30581090",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *SF38FSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578496",
    "فيس بوك *SF38FSD982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578496",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *SNZTHE5982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30290883",
    "فيس بوك *SNZTHE5982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30290883",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *SQ87DMR982 | ضيوف الرحمن *7783 | SAR 3765 | Txn 30568699",
    "فيس بوك *SQ87DMR982 | ضيوف الرحمن *7783 | ريال سعودي 3765 | تكسن 30568699",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *T5V87YM982 | PEP SAR *3229 | SAR 0.45 | Txn 30947558",
    "فيس بوك *T5V87YM982 | بيب ريال *3229 | ريال سعودي 0.45 | تكسن 30947558",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *TAZ8F4EW84 | مؤتمر الابتكار *6502 | USD 10.11 | Txn 31142623",
    "فيس بوك *TAZ8F4EW84 | مؤتمر شارك *6502 | دولار أمريكي 10.11 | تكسن 31142623",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *TLVBDW9982 | PEP SAR *3229 | SAR 6.86 | Txn 30935061",
    "فيس بوك *TLVBDW9982 | بيب ريال *3229 | ريال سعودي 6.86 | تكسن 30935061",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *TVZRFPM982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30586608",
    "فيس بوك *TVZRFPM982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30586608",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *UDHTXDR982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30296968",
    "فيس بي كيه *UDHTXDR982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30296968",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *UTW99EV982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30290884",
    "فيس بوك *UTW99EV982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30290884",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *V2N8U4SW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31142621",
    "فيس بوك *V2N8U4SW84 | مؤتمر شارك *6502 | دولار أمريكي 15.93 | تكسن 31142621",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *VCFZXSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30586609",
    "فيس بي كيه *VCFZXSD982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30586609",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *VT2FZE5A82 | ضيوف الرحمن *7783 | SAR 768 | Txn 30100430",
    "فيس بوك *VT2FZE5A82 | ضيوف الرحمن *7783 | ريال سعودي 768 | تكسن 30100430",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *W4UWWE5A82 | ضيوف الرحمن *7783 | SAR 14.96 | Txn 30084288",
    "فيس بوك *W4UWWE5A82 | ضيوف الرحمن *7783 | ريال سعودي 14.96 | تكسن 30084288",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *WJM4CE5982 | ضيوف الرحمن *7783 | SAR 232 | Txn 30281047",
    "فيس بوك *WJM4CE5982 | ضيوف الرحمن *7783 | ريال سعودي 232 | تكسن 30281047",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *X4CGNJD982 | ضيوف الرحمن *7783 | SAR 940 | Txn 30296969",
    "فيس بوك *X4CGNJD982 | ضيوف الرحمن *7783 | ريال سعودي 940 | تكسن 30296969",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *XFDCX6SQC4 | Tasami Project *5165 | SAR 1270 | Txn 31153608",
    "فيس بي كيه *XFDCX6SQC4 | مشروع تسامي *5165 | ريال سعودي 1270 | تكسن 31153608",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *XHLBQSD982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30583519",
    "فيس بي كيه *XHLBQSD982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30583519",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *XPEAMDR982 | ضيوف الرحمن *7783 | SAR 128 | Txn 30284172",
    "فيس بوك *XPEAMDR982 | ضيوف الرحمن *7783 | ريال سعودي 128 | تكسن 30284172",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *YBAXU4SW84 | مؤتمر الابتكار *6502 | USD 15.93 | Txn 31142618",
    "فيس بوك *YBAXU4SW84 | مؤتمر شارك *6502 | دولار أمريكي 15.93 | تكسن 31142618",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *YHRNTNM982 | ضيوف الرحمن *7783 | SAR 92 | Txn 30572545",
    "فيس بوك *YHRNTNM982 | ضيوف الرحمن *7783 | ريال سعودي 92 | تكسن 30572545",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *YMZDAN5982 | ضيوف الرحمن *7783 | SAR 3200 | Txn 30572547",
    "فيس بوك *YMZDAN5982 | ضيوف الرحمن *7783 | ريال سعودي 3200 | تكسن 30572547",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *YT4X94W984 | PEP SAR *3229 | SAR 25.39 | Txn 31121359",
    "فيس بوك *YT4X94W984 | بيب ريال *3229 | ريال سعودي 25.39 | تكسن 31121359",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZF8245AW84 | مؤتمر الابتكار *6502 | USD 65.55 | Txn 31165970",
    "فيس بوك *ZF8245AW84 | مؤتمر شارك *6502 | دولار أمريكي 65.55 | تكسن 31165970",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZJ5QNAV982 | ضيوف الرحمن *7783 | SAR 3700 | Txn 30079289",
    "فيس بوك *ZJ5QNAV982 | ضيوف الرحمن *7783 | ريال سعودي 3700 | تكسن 30079289",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZJW94NZ982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578506",
    "فيس بوك *ZJW94NZ982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578506",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZW6QN66X84 | مؤتمر الابتكار *6502 | USD 59.31 | Txn 31188804",
    "فيس بي كيه *ZW6QN66X84 | مؤتمر شارك *6502 | دولار أمريكي 59.31 | تكسن 31188804",
    "translate",
    "googletrans"
  ],
  [
    "FACEBK *ZXUN3NZ982 | ضيوف الرحمن *7783 | SAR 119 | Txn 30578498",
    "فيس بوك *ZXUN3NZ982 | ضيوف الرحمن *7783 | ريال سعودي 119 | تكسن 30578498",
    "translate",
    "googletrans"
  ],
  [
    "FIGMA | Hroof Tech *3988 | USD 20 | Txn 30473478",
    "فيجما | حروف تك *3988 | دولار أمريكي 20 | تكسن 30473478",
    "translate",
    "googletrans"
  ],
  [
    "FIGMA | Hroof Tech *3988 | USD 20 | Txn 30604423",
    "فيجما | حروف تك *3988 | دولار أمريكي 20 | تكسن 30604423",
    "translate",
    "googletrans"
  ],
  [
    "FIGMA | Hroof Tech *3988 | USD 20 | Txn 30745006",
    "فيجما | حروف تك *3988 | دولار أمريكي 20 | تكسن 30745006",
    "translate",
    "googletrans"
  ],
  [
    "FIGMA | Hroof Tech *3988 | USD 20 | Txn 30897301",
    "فيجما | حروف تك *3988 | دولار أمريكي 20 | تكسن 30897301",
    "translate",
    "googletrans"
  ],
  [
    "FIGMA | Hroof Tech *3988 | USD 20 | Txn 31033528",
    "فيجما | حروف تك *3988 | دولار أمريكي 20 | تكسن 31033528",
    "translate",
    "googletrans"
  ],
  [
    "FIGMA | Hroof Tech *3988 | USD 20 | Txn 31165050",
    "فيجما | حروف تك *3988 | دولار أمريكي 20 | تكسن 31165050",
    "translate",
    "googletrans"
  ],
  [
    "FIoward | فلورد",
    "فلووارد | فلاورد",
    "translate",
    "googletrans"
  ],
  [
    "FORM APPROVALS | Mohamed Habosha *0357 | SAR 360.067 | Txn 30068255",
    "الموافقات النموذجية | محمد حبوشة *0357 | ريال سعودي 360.067 | تكسن 30068255",
    "translate",
    "googletrans"
  ],
  [
    "FORM APPROVALS | Mohamed Habosha *0357 | SAR 540.058 | Txn 30185645",
    "الموافقات النموذجية | محمد حبوشة *0357 | ريال سعودي 540.058 | تكسن 30185645",
    "translate",
    "googletrans"
  ],
  [
    "FREEPIK COMPANY SLU",
    "شركة فريبيك SLU",
    "translate",
    "googletrans"
  ],
  [
    "FUNNING",
    "مرح",
    "translate",
    "googletrans"
  ],
  [
    "Facebook",
    "فيسبوك",
    "translate",
    "googletrans"
  ],
  [
    "Fares",
    "فارس",
    "translate",
    "googletrans"
  ],
  [
    "Fees",
    "مصاريف",
    "translate",
    "googletrans"
  ],
  [
    "Figma",
    "فيجما",
    "translate",
    "googletrans"
  ],
  [
    "Finland",
    "فنلندا",
    "translate",
    "googletrans"
  ],
  [
    "Floor No. 1, Building No. 3403, Al Hawi Street,",
    "الطابق رقم 1، المبنى رقم 3403، شارع الحاوي،",
    "translate",
    "googletrans"
  ],
  [
    "Floor No. 1, Building No. 3403, Al Hawi Street,, 7465, Hiteen District, 13516, Riyadh 12214, Saudi Arabia",
    "الطابق رقم 1, مبنى رقم 3403, شارع الحاوي,, 7465, منطقة حطين, 13516, الرياض 12214, المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "FooEvents",
    "أحداث",
    "translate",
    "googletrans"
  ],
  [
    "Form Approvals",
    "الموافقات على النماذج",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner",
    "عشاء رسمي",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner\n50 Person\n(Slush event)",
    "عشاء رسمي\n50 شخص\n(حدث سلاش)",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner\nزيادة في الحساب تم السداد عن طريق شوق",
    "عشاء رسمي\nزيادة في الحساب تم السداد عن طريق شوق",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner\nعشاء في لندن كود جزء من فارس وجزء خالد",
    "عشاء رسمي\nعشاء في لندن كود جزء من فارس وجزء خالد",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner\nغداء عمل لمركز كود",
    "عشاء رسمي\nعمل غداء لمركز كود",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner For 15 people\n(Web summit)",
    "عشاء رسمي لأفراد 15\n(قمة الويب)",
    "translate",
    "googletrans"
  ],
  [
    "Formal Dinner حفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة\nغداء عمل",
    "حفل عشاء رسمي افتتاح المشروع التوسعة في مركز الكود مع اللقاء\nالخاص بالوكالة\nعمل غداء",
    "translate",
    "googletrans"
  ],
  [
    "Foundation (Strategic Positioning )\nConduct 1 strategic discovery workshop\nMarket snapshot analysis and competitive mapping\nDevelopment of brand positioning framework\nDefinition of unique value proposition for AI agent “Sara”\nDevelopment of messaging architecture (master message + segment adaptations)\nTrust-building communication framework",
    "الأساس (التموضع الاستراتيجي)\nقم بإجراء ورشة عمل الاكتشاف الاستراتيجي 1\nتحليل لقطة السوق ورسم الخرائط التنافسية\nتطوير إطار تحديد المواقع العلامة التجارية\nتعريف عرض القيمة الفريدة لوكيل الذكاء الاصطناعي \"سارة\"\nتطوير بنية الرسائل (الرسالة الرئيسية + تعديلات المقطع)\nإطار التواصل لبناء الثقة",
    "translate",
    "googletrans"
  ],
  [
    "Fountain Hills",
    "فاونتن هيلز",
    "translate",
    "googletrans"
  ],
  [
    "France",
    "فرنسا",
    "translate",
    "googletrans"
  ],
  [
    "Freepik",
    "فريبيك",
    "translate",
    "googletrans"
  ],
  [
    "From P00021",
    "من P00021",
    "translate",
    "googletrans"
  ],
  [
    "Full Fledge Campaign",
    "الحملة الكاملة",
    "translate",
    "googletrans"
  ],
  [
    "Full Fledge Campaign\nOmnichannel campaign that has up to (10) campaign applications",
    "الحملة الكاملة\nحملة متعددة القنوات تحتوي على ما يصل إلى (10) من تطبيقات الحملة",
    "translate",
    "googletrans"
  ],
  [
    "GODADDY*#4110819400 | FARIS HAMDAN *2942 | SAR 207.09 | Txn 30648822",
    "جودادي*#4110819400 | فارس حمدان *2942 | ريال سعودي 207.09 | تكسن 30648822",
    "translate",
    "googletrans"
  ],
  [
    "GODADDY*#4182102278 | حروف اشتراكات *1791 | USD 137.16 | Txn 31063830",
    "جودادي*#4182102278 | حروف اشتراكات *1791 | دولار أمريكي 137.16 | تكسن 31063830",
    "translate",
    "googletrans"
  ],
  [
    "GODADDY*#7030759988 | FARIS HAMDAN *2942 | SAR 183.71 | Txn 31060594",
    "جودادي*#7030759988 | فارس حمدان *2942 | ريال سعودي 183.71 | تكسن 31060594",
    "translate",
    "googletrans"
  ],
  [
    "GODADDY*#7030787530 | Hroof SA *3096 | SAR 105.518 | Txn 31061293",
    "جودادي*#7030787530 | حروف SA *3096 | ريال سعودي 105.518 | تكسن 31061293",
    "translate",
    "googletrans"
  ],
  [
    "GODADDY*#7038054986 | حروف اشتراكات *1791 | USD 55.42 | Txn 31202339",
    "جودادي*#7038054986 | حروف اشتراكات *1791 | دولار أمريكي 55.42 | تكسن 31202339",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE *ADS5782449803 | ضيوف الرحمن *7783 | SAR 2000 | Txn 30915443",
    "جوجل *ADS5782449803 | ضيوف الرحمن *7783 | ريال سعودي 2000 | تكسن 30915443",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE *ADS5782449803 | ضيوف الرحمن *7783 | SAR 2000 | Txn 30929624",
    "جوجل *ADS5782449803 | ضيوف الرحمن *7783 | ريال سعودي 2000 | تكسن 30929624",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE *ADS5782449803 | ضيوف الرحمن *7783 | SAR 5000 | Txn 30564034",
    "جوجل *ADS5782449803 | ضيوف الرحمن *7783 | ريال سعودي 5000 | تكسن 30564034",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE *ADS9726820701 | Tasami 2Project *7112 | SAR 6250 | Txn 31207701",
    "جوجل *ADS9726820701 | مشروع تسامي 2 *7112 | ريال سعودي 6250 | تكسن 31207701",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE*ADS5782449803 | ضيوف الرحمن *7783 | SAR 4000 | Txn 30084205",
    "جوجل*ADS5782449803 | ضيوف الرحمن *7783 | ريال سعودي 4000 | تكسن 30084205",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE*ADS5782449803 | ضيوف الرحمن *7783 | SAR 7000 | Txn 30273976",
    "جوجل*ADS5782449803 | ضيوف الرحمن *7783 | ريال سعودي 7000 | تكسن 30273976",
    "translate",
    "googletrans"
  ],
  [
    "GOOGLE*ADS9726820701 | Tasami 2Project *7112 | SAR 6250 | Txn 31213222",
    "جوجل*ADS9726820701 | مشروع تسامي 2 *7112 | ريال سعودي 6250 | تكسن 31213222",
    "translate",
    "googletrans"
  ],
  [
    "Gainesville",
    "غينزفيل",
    "translate",
    "googletrans"
  ],
  [
    "Gerges",
    "جرجس",
    "translate",
    "googletrans"
  ],
  [
    "Gifts",
    "الهدايا",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nNua Luxury Nakheel Mint 500G Gaca Project",
    "الهدايا\nمشروع Nua Luxury Nakheel Mint 500G Gaca",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nSmall desk flag with country emblems",
    "الهدايا\nعلم مكتب صغير بشعارات الدولة",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nباج مطبوع وملون بحجم 10*8 سم مع حامل الباج القماش",
    "الهدايا\nباج كبير وملون بحجم 10*8 سم مع حامل الباج من القماش",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nبطاقة اسماء (tent card) ورقية بحجم\n25*10 سم",
    "الهدايا\nبطاقة اسم (بطاقة الخيمة) ورقية بحجم كبير\n25*10 سم",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nتوزيعات",
    "الهدايا\nتوزيعات",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nشراء هدية تخرج لاحد الموظفين",
    "الهدايا\nشراء هدية التخرج لاحد الموظفين",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nقلم حبر ازرق بلاستيك بشعار الهيئة",
    "الهدايا\nقلم ازرق بلاستيك بشعار الهيئة",
    "translate",
    "googletrans"
  ],
  [
    "Gifts\nورق نوت وغطاء ورقي بحجم بشعار الهيئة A5",
    "الهدايا\nورق نوت وغطاء ورقي بحجم بشعار الهيئة A5",
    "translate",
    "googletrans"
  ],
  [
    "Gifts دروع\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء\nالخاص بالوكالة",
    "الهدايا دروع\nمشروع توسعة في مركز الكود مع اللقاء\nالخاص بالوكالة",
    "translate",
    "googletrans"
  ],
  [
    "GoDaddy",
    "جودادي",
    "translate",
    "googletrans"
  ],
  [
    "Google",
    "جوجل",
    "translate",
    "googletrans"
  ],
  [
    "Gosi",
    "جوسي",
    "translate",
    "googletrans"
  ],
  [
    "Government",
    "حكومة",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses",
    "النفقات الحكومية",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nAbeer Magdy",
    "النفقات الحكومية\nعبير مجدي",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nPayment of work permit for Abeer Magdy, residence permit - 2153897612, payment number - 15461113736589",
    "النفقات الحكومية\nدفع تصريح عمل عبير مجدي تصريح الإقامة - 2153897612 رقم الدفع - 15461113736589",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nTransfer of services of employee Muhammad Osama",
    "النفقات الحكومية\nنقل خدمات الموظف محمد أسامة",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nالبرنامج الوطني للتنمية المجتمعية في المناطق_تقديم خدمات الرصد الإعلامي لعام 2025م",
    "النفقات الحكومية\nالبرنامج الوطني للتنمية المجتمعية في المناطق_تقديم خدمات الرصد الإعلامي لعام 2025م",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nالمركز الوطني للحياة الفطرية_تنظيم وتجهيز المعارض والفعاليات داخل وخارج المملكة",
    "النفقات الحكومية\nالمركز الوطني للحياة الفطرية_تنظيم وتجهيز المعارض والفعاليات داخل وخارج المملكة",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nالهيئة السعودية للسياحة_ الإدارة الإعلامية وخدمات العلاقات العامة لبرامج العمرة",
    "النفقات الحكومية\nالهيئة السعودية للسياحة_ الإدارة العامة للعلاقات العامة لبرامج العمرة",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nالهيئة العامة للموانىء_تنفيذ وتصميم وبناء جناح الهيئة العامة للموانئ في معرض Antwerp XL",
    "النفقات الحكومية\nالهيئة العامة للموانىء_تنفيذ هيكل الهيئة العامة للمساهمين في معرض أنتويرب XL",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nبنك التصدير والإستيراد السعودي_اتفاقية إطارية تنفيذ المعارض",
    "النفقات الحكومية\nبنك التصدير والستيراد السعودي_اتفاقية إطارية لتنفيذ الاتفاق",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nتجديد رخصة عمل",
    "النفقات الحكومية\nتجديد ترخيص العمل",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nتجديد رخصة عمل عمر ورسوم التجديد",
    "النفقات الحكومية\nتجديد ترخيص عمل عمر ورسوم مجانية",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nدارة الملك عبدالعزيز _التصميم وبناء وتنفيذ مشاريع المعارض الداخلية لعام 2025م",
    "النفقات الحكومية\nدارة الملك عبدالعزيز _التصميم مفاهيم المعارضة الداخلية لعام 2025م",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nرسوم اشتراك هيئة المحاسبين للمحاسب",
    "النفقات الحكومية\nرسوم الاشتراك هيئة المحاسبين للمحاسبين",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nصندوق التنمية الصناعية _ خدمات الإعلام والمحتوى 2025",
    "النفقات الحكومية\nصندوق التنمية الصناعية _ خدمات الإعلام والمحتوى 2025",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nفعاليات مجمع الملك سلمان العالمي للغة العربية",
    "النفقات الحكومية\nفعاليات مجمع الملك سلمان العالمي للغة العربية",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nكراسة الحياة الفطرية",
    "النفقات الحكومية\nكراسة الحياة الفطرية",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nمدينة الملك عبدالله للطاقة الذرية والمتجددة_ الاتفاقية الإطارية لتقديم خدمات مصاحبة لفعاليات وأنشطة التواصل المؤسسي",
    "النفقات الحكومية\nمدينة عبدالله للطاقة الذرية والمتجددة_ باستثناء إطارية تقدم خدمات مصاحبة لفعاليات وأنشطة التواصل الوطني",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nمعقب لنقل كفالة عبير",
    "النفقات الحكومية\nمعقب نقل كفالة عبير",
    "translate",
    "googletrans"
  ],
  [
    "Government Expenses\nوزارة الاستثمار _ تقديم خدمات إعلامية للإدارة العامة للاتصال المؤسسي",
    "النفقات الحكومية\nوزارة الاستثمار _ تقديم خدمات إعلامية للإدارة العامة للاتصالات المحلية",
    "translate",
    "googletrans"
  ],
  [
    "Graphic Designer/ Finalizer",
    "مصمم جرافيك / اللمسات النهائية",
    "translate",
    "googletrans"
  ],
  [
    "Ground Transportation",
    "النقل البري",
    "translate",
    "googletrans"
  ],
  [
    "Ground Transportation\nVIP 50-seater coach + secondary driver + airport transfers (CDG ⇄ hotel).",
    "النقل البري\nحافلة VIP 50 + سائق ثانوي + النقل من المطار (فندق CDG ⇄).",
    "translate",
    "googletrans"
  ],
  [
    "Guest\nقهوجي",
    "ضيف\nقهوجي",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | FARIS HAMDAN *2942 | SAR 113.479 | Txn 30558811",
    "هوستنجر* HOSTINGER.C | فارس حمدان *2942 | ريال سعودي 113.479 | تكسن 30558811",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | FARIS HAMDAN *2942 | SAR 113.509 | Txn 30840327",
    "هوستنجر* HOSTINGER.C | فارس حمدان *2942 | ريال سعودي 113.509 | تكسن 30840327",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | FARIS HAMDAN *2942 | SAR 113.524 | Txn 30693722",
    "هوستنجر* HOSTINGER.C | فارس حمدان *2942 | ريال سعودي 113.524 | تكسن 30693722",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | FARIS HAMDAN *2942 | SAR 113.539 | Txn 30981506",
    "هوستنجر* HOSTINGER.C | فارس حمدان *2942 | ريال سعودي 113.539 | تكسن 30981506",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | FARIS HAMDAN *2942 | SAR 543.514 | Txn 30438897",
    "هوستنجر* HOSTINGER.C | فارس حمدان *2942 | ريال سعودي 543.514 | تكسن 30438897",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | Saudi MediaAcademy *7966 | USD 144.91 | Txn 30050425",
    "هوستنجر* HOSTINGER.C | أكاديمية الإعلام السعودي *7966 | دولار أمريكي 144.91 | تكسن 30050425",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | Saudi MediaAcademy *7966 | USD 144.91 | Txn 30320461",
    "هوستنجر* HOSTINGER.C | أكاديمية الإعلام السعودي *7966 | دولار أمريكي 144.91 | تكسن 30320461",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | Saudi MediaAcademy *7966 | USD 30.24 | Txn 30028287",
    "هوستنجر* HOSTINGER.C | أكاديمية الإعلام السعودي *7966 | دولار أمريكي 30.24 | تكسن 30028287",
    "translate",
    "googletrans"
  ],
  [
    "HOSTINGER* HOSTINGER.C | Saudi MediaAcademy *7966 | USD 30.24 | Txn 30422011",
    "هوستنجر* HOSTINGER.C | أكاديمية الإعلام السعودي *7966 | دولار أمريكي 30.24 | تكسن 30422011",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION COMPANY LLC",
    "شركة هنقرستيشن ذ.م.م",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | HR PettyCash *5703 | SAR 332.45 | Txn 30556267",
    "هنقرستيشن ذ م م | الموارد البشرية النثرية *5703 | ريال سعودي 332.45 | تكسن 30556267",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | HR PettyCash *5703 | SAR 411.5 | Txn 30608763",
    "هنقرستيشن ذ م م | الموارد البشرية النثرية *5703 | ريال سعودي 411.5 | تكسن 30608763",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | HR PettyCash *5703 | SAR 450.5 | Txn 30676344",
    "هنقرستيشن ذ م م | الموارد البشرية النثرية *5703 | ريال سعودي 450.5 | تكسن 30676344",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | HR PettyCash *5703 | SAR 603.5 | Txn 30556268",
    "هنقرستيشن ذ م م | الموارد البشرية النثرية *5703 | ريال سعودي 603.5 | تكسن 30556268",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | HR PettyCash *5703 | SAR 621 | Txn 30374545",
    "هنقرستيشن ذ م م | الموارد البشرية النثرية *5703 | ريال سعودي 621 | تكسن 30374545",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | Mohamed Habosha *0357 | SAR -33.79 | Txn 30485111",
    "هنقرستيشن ذ م م | محمد حبوشة *0357 | ريال سعودي -33.79 | تكسن 30485111",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | Mohamed Habosha *0357 | SAR -69 | Txn 30507644",
    "هنقرستيشن ذ م م | محمد حبوشة *0357 | ريال سعودي -69 | تكسن 30507644",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | Mohamed Habosha *0357 | SAR 352.09 | Txn 30483842",
    "هنقرستيشن ذ م م | محمد حبوشة *0357 | ريال سعودي 352.09 | تكسن 30483842",
    "translate",
    "googletrans"
  ],
  [
    "HUNGERSTATION LLC | Mohamed Habosha *0357 | SAR 439.11 | Txn 30506751",
    "هنقرستيشن ذ م م | محمد حبوشة *0357 | ريال سعودي 439.11 | تكسن 30506751",
    "translate",
    "googletrans"
  ],
  [
    "Hai Tian Lu",
    "هاي تيان لو",
    "translate",
    "googletrans"
  ],
  [
    "Hai Tian Lu, Shenzhen Shi, China",
    "هاي تيان لو، شنتشن شي، الصين",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental",
    "تأجير القاعة",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nحجز قاعة",
    "تأجير القاعة\nكم قاعة",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nشركة المساحة البيضاء لحاضنات و مسرعات الأعمال",
    "تأجير القاعة\nشركة المساحة البيضاء لحاضنات وأسرع الأعمال",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nقاعة اجتماعات في فندق خمس نجوم",
    "تأجير القاعة\nقاعة طويلة في فندق خمس نجوم",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nقاعة تتسع لعدد 35 شخص",
    "تأجير القاعة\nقاعة تتسع لعدد 35 شخص",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nقاعة صغير تتسع 10 اشخاص",
    "تأجير القاعة\nقاعة تتسع صغيرة 10 للناس",
    "translate",
    "googletrans"
  ],
  [
    "Hall rental\nمواد تعريفية تعبر عن تاريخ المملكة - فاخرة لاجتماعات ثنائية",
    "تأجير القاعة\nكتب تعريفية عن تاريخ المملكة - فاخرة لاجتماعات ثنائية",
    "translate",
    "googletrans"
  ],
  [
    "Hamad Alabon",
    "حمد العلبون",
    "translate",
    "googletrans"
  ],
  [
    "Happy Hour",
    "ساعة سعيدة",
    "translate",
    "googletrans"
  ],
  [
    "Hasan Abdul Wahab Al Khalidiya",
    "حسن عبد الوهاب الخالدية",
    "translate",
    "googletrans"
  ],
  [
    "Helsinki",
    "هلسنكي",
    "translate",
    "googletrans"
  ],
  [
    "Helsinki, Finland",
    "هلسنكي، فنلندا",
    "translate",
    "googletrans"
  ],
  [
    "Hootsuite",
    "هوتسويت",
    "translate",
    "googletrans"
  ],
  [
    "Hosting",
    "استضافة",
    "translate",
    "googletrans"
  ],
  [
    "Hostinger",
    "هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "Hotel",
    "الفندق",
    "translate",
    "googletrans"
  ],
  [
    "Hotel\n4-star hotel block, single occupancy, 20 rooms × 6 nights, preference (upon availability) central Paris (13th–15th arrondissement), including of Withholding tax.",
    "فندق\nمبنى فندقي من فئة 4، إشغال فردي، غرف 20 × ليالي 6، التفضيل (حسب التوفر) في وسط باريس (الدائرة 13 إلى 15)، بما في ذلك الضريبة المقتطعة.",
    "translate",
    "googletrans"
  ],
  [
    "Hotel\n4-star hotel block, single occupancy, 20 rooms × 6 nights, preference (upon availability) central Paris (13th–15th arrondissement), including of taxes and service fees.",
    "فندق\nمبنى فندقي من فئة 4، إشغال فردي، غرف 20 × ليالي 6، التفضيل (حسب التوافر) في وسط باريس (الدائرة 13 إلى 15)، بما في ذلك الضرائب ورسوم الخدمة.",
    "translate",
    "googletrans"
  ],
  [
    "Hours",
    "ساعات",
    "translate",
    "googletrans"
  ],
  [
    "Hroof vehicle / Courier",
    "حروف مركبة / ساعي",
    "translate",
    "googletrans"
  ],
  [
    "HungerStation",
    "هنقرستيشن",
    "translate",
    "googletrans"
  ],
  [
    "ICE KREAM",
    "آيس كريم",
    "translate",
    "googletrans"
  ],
  [
    "INNOVACIENT, LLC",
    "إنوفاسينت، ذ.م.م",
    "translate",
    "googletrans"
  ],
  [
    "Ibrahim Hamoud",
    "ابراهيم حمود",
    "translate",
    "googletrans"
  ],
  [
    "Icebox Communication",
    "الاتصالات الجليدية",
    "translate",
    "googletrans"
  ],
  [
    "Immediate Payment",
    "الدفع فوري",
    "translate",
    "googletrans"
  ],
  [
    "Influencers",
    "المؤثرون",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAbdulaziz Almagbas",
    "المؤثرون\nعبد العزيز المقبس",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAbdullah Albandar - X1 Online Posting via X",
    "المؤثرون\nعبدالله البندر - X1 النشر عبر الإنترنت عبر X",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAbdullah Alrebdi",
    "المؤثرون\nعبدالله الربدي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAbdullah Alsaba",
    "المؤثرون\nعبدالله السبع",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAbdullah Alsubaie",
    "المؤثرون\nعبدالله السبيعي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAbdurahman Alsadhan",
    "المؤثرون\nعبدالرحمن السدحان",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAbu Hassa",
    "المؤثرون\nابو حسن",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAbu Nourah",
    "المؤثرون\nابو نورة",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAhmed aljebreen",
    "المؤثرون\nاحمد الجبرين",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAli Almeshaal",
    "المؤثرون\nعلي المشعل",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAljazel - Fars Bin groei",
    "المؤثرون\nالجزيل - فارس بن جروعي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAnas Alrajhi",
    "المؤثرون\nأنس الراجحي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAziz Alroumi",
    "المؤثرون\nعزيز الرومي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nAziz Waleed",
    "المؤثرون\nعزيز وليد",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nBarg",
    "المؤثرون\nبارج",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nBarjis Albarjis",
    "المؤثرون\nبرجس البرجس",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nBaseem",
    "المؤثرون\nبسيم",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nCaqital Trend",
    "المؤثرون\nاتجاه كاكيتال",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nFaisal alyamie",
    "المؤثرون\nفيصل اليامي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nFaris Alturhi",
    "المؤثرون\nفارس الطورحي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nKhaled Alolayan",
    "المؤثرون\nخالد العليان",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nKhaled Alqahtani",
    "المؤثرون\nخالد القحطاني",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nKoora Show",
    "المؤثرون\nعرض كورة",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nLubna Alkhamis - X1 Online Posting via Snapchat",
    "المؤثرون\nلبنى الخميس - X1 النشر عبر الإنترنت عبر Snapchat",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nMohammad Abdulrahman",
    "المؤثرون\nمحمد عبدالرحمن",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nNaif Hamdan",
    "المؤثرون\nنايف حمدان",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nNaseer Alothman",
    "المؤثرون\nناصر العثمان",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nSalman BIN Hethlain",
    "المؤثرون\nسلمان بن حثلين",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nSami Almousa",
    "المؤثرون\nسامي الموسى",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nSaudi Panther - 6",
    "المؤثرون\nالنمر السعودي - 6",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nSultan Almarwani - X1 Online Posting via Snapchat",
    "المؤثرون\nسلطان المرواني - X1 النشر عبر الإنترنت عبر Snapchat",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nThawab Alsobaiee - X1 Online Posting via X",
    "المؤثرون\nثواب السبيعي - X1 النشر عبر الإنترنت عبر X",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nTrend Businees",
    "المؤثرون\nالاتجاه التجاري",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nTrend News - 5",
    "المؤثرون\nأخبار الاتجاه - 5",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nاخبار السعودية",
    "المؤثرون\nاخبار السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nالمؤثرين في التيك توك",
    "المؤثرون\nالمؤثرين في التيك توك",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nالنشرعن طريق الحسابات المؤثرة في منصات التواصل الاجتماعي",
    "المؤثرون\nالنشرعن الطريقة المؤثرة في أجهزة التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nاياد الحمود",
    "المؤثرون\nاياد الحمود",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nتغطية مؤتمر الحج العمرة للمؤثرين",
    "المؤثرون\nجريمة مؤتمر الحج العمرة للمؤثرين",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nثواب السبيعي - كوت تويت",
    "المؤثرون\nثوابت السبيعي - كوت تويت",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nخبر عاجل",
    "المؤثرون\nخبر عاجل",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nخبر مع منشور في منصة x في صحيفة الرياض",
    "المؤثرون\nخبر مع منشور في منصة x في صحيفة الرياض",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nخبر مع منشور في منصة x في صحيفة اليوم",
    "المؤثرون\nخبر مع منشور في منصة x في صحيفة اليوم",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nريم بن صديق",
    "المؤثرون\nريم بن صديق",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nسعود الغربي",
    "المؤثرون\nسعود الغربي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nسلطان المرواني - سناب شات",
    "المؤثرون\nسلطان المرواني - سناب شات",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله",
    "المؤثرون\nعبدالله",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله البرقاوي",
    "المؤثرون\nعبدالله البرقاوي",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله البندر - كوت تويت",
    "المؤثرون\nعبدالله بندر - كوت تويت",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله الخريف",
    "المؤثرون\nعبدالله الربيع",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعبدالله السبع",
    "المؤثرون\nعبدالله السبع",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nعمر فاروق -فيديو انستقرام",
    "المؤثرون\nعمر فاروق - فيديو انستقرام",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nفيصل السيف",
    "المؤثرون\nفيصل السيف",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nفيصل العبدالكريم",
    "المؤثرون\nفيصل العبدالكريم",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nلبني الخميس",
    "المؤثرون\nلبني الخميس",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nلبني الخميس - سناب شات",
    "المؤثرون\nلبني الخميس - سناب شات",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nمؤثر باكستاني",
    "المؤثرون\nمؤثرة باكستانية",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nمحمد الحاجي",
    "المؤثرون\nمحمد الحاج",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nمحمد النحيت",
    "المؤثرون\nمحمد نحيت",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nمشهور الديبان",
    "المؤثرون\nالدبيان الشهير",
    "translate",
    "googletrans"
  ],
  [
    "Influencers\nنايفكو",
    "المؤثرون\nنايفكو",
    "translate",
    "googletrans"
  ],
  [
    "Influencers سللطان المرواني",
    "المؤثرون سلطان المرواني",
    "translate",
    "googletrans"
  ],
  [
    "Influencers ناصر القطامي",
    "المؤثرون ناصر القطامي",
    "translate",
    "googletrans"
  ],
  [
    "Infographic",
    "رسم بياني",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nانفوجرافيك - رسوم بيانية ثابتة",
    "رسم بياني\nالرسوم البيانية - رسوم بيانية ضيقة",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nفيديوغرافيك - فيديو معلوماتي مع نصوص",
    "رسم بياني\nفيديوغرافيك - فيديو معلوماتي مع النصوص",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nمصمم جرافيك",
    "رسم بياني\nمصمم جرافيك",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nمصمم جرافيك\nفني ابداع لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "رسم بياني\nمصمم جرافيك\nفني ابداع لمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "translate",
    "googletrans"
  ],
  [
    "Infographic\nمصمم جرافيك\nلمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "رسم بياني\nمصمم جرافيك\nلمشاريع في سنة 2023\nوالتسديد من عهد فارس في 2025",
    "translate",
    "googletrans"
  ],
  [
    "Internal Communication Support",
    "دعم الاتصالات الداخلية",
    "translate",
    "googletrans"
  ],
  [
    "Internal Communication Support — 12 months, including all benefits.",
    "دعم الاتصالات الداخلية — 12 شهرًا، بما في ذلك جميع المزايا.",
    "translate",
    "googletrans"
  ],
  [
    "Internal Communication Support- Faisal Contract for 6 months.",
    "دعم الاتصالات الداخلية - عقد فيصل لمدة 6 أشهر.",
    "translate",
    "googletrans"
  ],
  [
    "International Flights",
    "الرحلات الدولية",
    "translate",
    "googletrans"
  ],
  [
    "International Flights\nEconomy-class return flights RUH ⇄ CDG for 20pax + travel and medical insurance",
    "الرحلات الدولية\nرحلات ذهاب وعودة من الدرجة الاقتصادية RUH ⇄ CDG لـ 20 شخصًا + تأمين السفر والتأمين الطبي",
    "translate",
    "googletrans"
  ],
  [
    "International Flights\nEconomy-class return flights RUH ⇄ CDG for 20pax + travel and medical insurance.",
    "الرحلات الدولية\nرحلات ذهاب وعودة من الدرجة الاقتصادية RUH ⇄ CDG لـ 20 شخصًا + تأمين السفر والتأمين الطبي.",
    "translate",
    "googletrans"
  ],
  [
    "Inventory Valuation",
    "تقييم المخزون",
    "translate",
    "googletrans"
  ],
  [
    "JAHEZ INTERNATIONAL COMPANY FOR INFORMATION SYSTEMS TECHNOLOGY",
    "شركة جاهز الدولية لتقنية نظم المعلومات",
    "translate",
    "googletrans"
  ],
  [
    "JISR HR HOLDING LTD",
    "جسر للموارد البشرية القابضة المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "Jawlat",
    "جولات",
    "translate",
    "googletrans"
  ],
  [
    "Jeddah",
    "جدة",
    "translate",
    "googletrans"
  ],
  [
    "Jeddah, Saudi Arabia",
    "جدة، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "KEETA TECHNOLOGIES ARABIA COMPANY LIMITED",
    "شركة كيتا تكنولوجيز العربية المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "KEY CAPITAL",
    "رأس المال الرئيسي",
    "translate",
    "googletrans"
  ],
  [
    "KHAMSAT",
    "خمسات",
    "translate",
    "googletrans"
  ],
  [
    "Kaunas",
    "كاوناس",
    "translate",
    "googletrans"
  ],
  [
    "Kaunas, Lithuania",
    "كاوناس، ليتوانيا",
    "translate",
    "googletrans"
  ],
  [
    "Keemart",
    "كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | HR PettyCash *5703 | SAR 289.2 | Txn 31153603",
    "كيمارت | الموارد البشرية النثرية *5703 | ريال سعودي 289.2 | تكسن 31153603",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | HR PettyCash *5703 | SAR 83.2 | Txn 31197896",
    "كيمارت | الموارد البشرية النثرية *5703 | ريال سعودي 83.2 | تكسن 31197896",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | Mohamed Habosha *0357 | SAR -35.77 | Txn 30393098",
    "كيمارت | محمد حبوشة *0357 | ريال سعودي -35.77 | تكسن 30393098",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | Mohamed Habosha *0357 | SAR 1013.04 | Txn 30388984",
    "كيمارت | محمد حبوشة *0357 | ريال سعودي 1013.04 | تكسن 30388984",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | Mohamed Habosha *0357 | SAR 335.05 | Txn 30447654",
    "كيمارت | محمد حبوشة *0357 | ريال سعودي 335.05 | تكسن 30447654",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | Mohamed Habosha *0357 | SAR 35.77 | Txn 30392807",
    "كيمارت | محمد حبوشة *0357 | ريال سعودي 35.77 | تكسن 30392807",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | Mohamed Habosha *0357 | SAR 568.9 | Txn 30084107",
    "كيمارت | محمد حبوشة *0357 | ريال سعودي 568.9 | تكسن 30084107",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | Mohamed Habosha *0357 | SAR 615.4 | Txn 29980426",
    "كيمارت | محمد حبوشة *0357 | ريال سعودي 615.4 | تكسن 29980426",
    "translate",
    "googletrans"
  ],
  [
    "Keemart | Mohamed Habosha *0357 | SAR 908.87 | Txn 30345378",
    "كيمارت | محمد حبوشة *0357 | ريال سعودي 908.87 | تكسن 30345378",
    "translate",
    "googletrans"
  ],
  [
    "Keeta Technologies Ara | Mohamed Habosha *0357 | SAR 601 | Txn 30468086",
    "كيتا تكنولوجيز آرا | محمد حبوشة *0357 | ريال سعودي 601 | تكسن 30468086",
    "translate",
    "googletrans"
  ],
  [
    "Keeta | HR PettyCash *5703 | SAR 174 | Txn 30711775",
    "كيتا | الموارد البشرية النثرية *5703 | ريال سعودي 174 | تكسن 30711775",
    "translate",
    "googletrans"
  ],
  [
    "Keeta | HR PettyCash *5703 | SAR 20 | Txn 30777227",
    "كيتا | الموارد البشرية النثرية *5703 | ريال سعودي 20 | تكسن 30777227",
    "translate",
    "googletrans"
  ],
  [
    "Keeta | HR PettyCash *5703 | SAR 231.5 | Txn 30781091",
    "كيتا | الموارد البشرية النثرية *5703 | ريال سعودي 231.5 | تكسن 30781091",
    "translate",
    "googletrans"
  ],
  [
    "Keeta | HR PettyCash *5703 | SAR 73.54 | Txn 30711774",
    "كيتا | الموارد البشرية النثرية *5703 | ريال سعودي 73.54 | تكسن 30711774",
    "translate",
    "googletrans"
  ],
  [
    "Keeta | Mohamed Habosha *0357 | SAR 170 | Txn 30421774",
    "كيتا | محمد حبوشة *0357 | ريال سعودي 170 | تكسن 30421774",
    "translate",
    "googletrans"
  ],
  [
    "King Abdulaziz Rd",
    "طريق الملك عبد العزيز",
    "translate",
    "googletrans"
  ],
  [
    "King Fahad Al Khamees Road",
    "طريق الملك فهد الخميس",
    "translate",
    "googletrans"
  ],
  [
    "King Fahad Al Khamees Road, Riyadh, Saudi Arabia",
    "طريق الملك فهد الخميس، الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Klavoza Enterprises",
    "شركات كلافوزا",
    "translate",
    "googletrans"
  ],
  [
    "L'Oiseau Blanc",
    "لوازو بلانك",
    "translate",
    "googletrans"
  ],
  [
    "LED screen for main stage size 10 X 4 m",
    "شاشة LED للمسرح الرئيسي مقاس 10 X 4 م",
    "translate",
    "googletrans"
  ],
  [
    "LONDON",
    "لندن",
    "translate",
    "googletrans"
  ],
  [
    "LONDON, United Kingdom",
    "لندن، المملكة المتحدة",
    "translate",
    "googletrans"
  ],
  [
    "LOVART.AI | Hroof-US *0043 | USD 540 | Txn 30014617",
    "LOVART.AI | حروف-US *0043 | دولار أمريكي 540 | تكسن 30014617",
    "translate",
    "googletrans"
  ],
  [
    "LUSHA | Mohamed Habosha *0357 | SAR 1009.31 | Txn 30421773",
    "لوشا | محمد حبوشة *0357 | ريال سعودي 1009.31 | تكسن 30421773",
    "translate",
    "googletrans"
  ],
  [
    "Lamiaa Youssef",
    "لمياء يوسف",
    "translate",
    "googletrans"
  ],
  [
    "Laptops",
    "أجهزة الكمبيوتر المحمولة",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nApple laptops",
    "أجهزة الكمبيوتر المحمولة\nأجهزة الكمبيوتر المحمولة أبل",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nHUAWEI MATEBOOK AI READY",
    "أجهزة الكمبيوتر المحمولة\nهواوي MATEBOOK AI جاهز",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nHawaii LAPTops",
    "أجهزة الكمبيوتر المحمولة\nأجهزة الكمبيوتر المحمولة هاواي",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nLM.SHPCHARGES",
    "أجهزة الكمبيوتر المحمولة\nرسوم على متن السفينة",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nLaptop for the Office-Faris",
    "أجهزة الكمبيوتر المحمولة\nلابتوب للمكتب-فارس",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nLenovo",
    "أجهزة الكمبيوتر المحمولة\nلينوفو",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nLenovo new for Hady zidane Finance",
    "أجهزة الكمبيوتر المحمولة\nلينوفو الجديدة لتمويل هادي زيدان",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nMACBOOK",
    "أجهزة الكمبيوتر المحمولة\nماك بوك",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nMACKBOOK",
    "أجهزة الكمبيوتر المحمولة\nماك بوك",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nMacbook",
    "أجهزة الكمبيوتر المحمولة\nماك بوك",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nMackbook for Omar Designer",
    "أجهزة الكمبيوتر المحمولة\nماك بوك لعمر المصمم",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nNB LEnovo",
    "أجهزة الكمبيوتر المحمولة\nملحوظة: لينوفو",
    "translate",
    "googletrans"
  ],
  [
    "Laptops\nWALL BRACKET FOR TV 32\"-85\"",
    "أجهزة الكمبيوتر المحمولة\nحامل حائط للتلفزيون 32\"-85\"",
    "translate",
    "googletrans"
  ],
  [
    "Large Campaign",
    "حملة كبيرة",
    "translate",
    "googletrans"
  ],
  [
    "Layla Alali",
    "ليلى العلي",
    "translate",
    "googletrans"
  ],
  [
    "Lean Technologies Saudi for Information Technology Company",
    "شركة لين تكنولوجيز السعودية لتقنية المعلومات",
    "translate",
    "googletrans"
  ],
  [
    "Leap Event",
    "حدث القفزة",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn",
    "ينكدين",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn P3097640936 | مؤتمر الابتكار *6502 | USD 174.3 | Txn 31153663",
    "ينكدين P3097640936 | مؤتمر شارك *6502 | دولار أمريكي 174.3 | تكسن 31153663",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn P3099404252 | مؤتمر الابتكار *6502 | USD 152.52 | Txn 31165969",
    "ينكدين P3099404252 | مؤتمر شارك *6502 | دولار أمريكي 152.52 | تكسن 31165969",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn P3100955553 | مؤتمر الابتكار *6502 | USD 173.24 | Txn 31182495",
    "ينكدين P3100955553 | مؤتمر شارك *6502 | دولار أمريكي 173.24 | تكسن 31182495",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn*P3016689191 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 30538453",
    "ينكدين*P3016689191 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 30538453",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn*P3036295928 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 30676150",
    "ينكدين*P3036295928 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 30676150",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn*P3051733538 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 30790844",
    "ينكدين*P3051733538 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 30790844",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn*P3069182390 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 30939617",
    "ينكدين*P3069182390 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 30939617",
    "translate",
    "googletrans"
  ],
  [
    "LinkedIn*P3091264389 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 31106014",
    "ينكدين*P3091264389 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 31106014",
    "translate",
    "googletrans"
  ],
  [
    "LinkedInPreA *01998019 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 30384733",
    "LinkedInPreA *01998019 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 30384733",
    "translate",
    "googletrans"
  ],
  [
    "LinkedInPreA *17967373 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 30283716",
    "LinkedInPreA *17967373 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 30283716",
    "translate",
    "googletrans"
  ],
  [
    "LinkedInPreA *18623813 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 29974890",
    "LinkedInPreA *18623813 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 29974890",
    "translate",
    "googletrans"
  ],
  [
    "LinkedInPreA *79883553 | FARIS HAMDAN *2942 | SAR 99.99 | Txn 30196634",
    "LinkedInPreA *79883553 | فارس حمدان *2942 | ريال سعودي 99.99 | تكسن 30196634",
    "translate",
    "googletrans"
  ],
  [
    "Lisboa",
    "لشبونة",
    "translate",
    "googletrans"
  ],
  [
    "Littleton",
    "ليتلتون",
    "translate",
    "googletrans"
  ],
  [
    "Logistics transportation",
    "النقل اللوجستي",
    "translate",
    "googletrans"
  ],
  [
    "Logistics transportation\n(Slush event)",
    "النقل اللوجستي\n(حدث سلاش)",
    "translate",
    "googletrans"
  ],
  [
    "Los Angeles",
    "لوس أنجلوس",
    "translate",
    "googletrans"
  ],
  [
    "Lovart AI",
    "لوفارت آي",
    "translate",
    "googletrans"
  ],
  [
    "Lusha",
    "لوشا",
    "translate",
    "googletrans"
  ],
  [
    "Luxembourg",
    "لوكسمبورغ",
    "translate",
    "googletrans"
  ],
  [
    "MAF Carrefour KSA",
    "ماف كارفور السعودية",
    "translate",
    "googletrans"
  ],
  [
    "MAGNIFIC BUSINESS | حروف اشتراكات *1791 | USD 1508.64 | Txn 31071391",
    "الأعمال الرائعة | حروف اشتراكات *1791 | دولار أمريكي 1508.64 | تكسن 31071391",
    "translate",
    "googletrans"
  ],
  [
    "MALAGA",
    "ملقة",
    "translate",
    "googletrans"
  ],
  [
    "MANYCHAT",
    "مانيشات",
    "translate",
    "googletrans"
  ],
  [
    "MANYCHAT.COM | Hroof-US *0043 | USD 25 | Txn 29942188",
    "مانيشات.كوم | حروف-US *0043 | دولار أمريكي 25 | تكسن 29942188",
    "translate",
    "googletrans"
  ],
  [
    "MANYCHAT.COM | Hroof-US *0043 | USD 25 | Txn 30124548",
    "مانيشات.كوم | حروف-US *0043 | دولار أمريكي 25 | تكسن 30124548",
    "translate",
    "googletrans"
  ],
  [
    "MBM Services",
    "خدمات إم بي إم",
    "translate",
    "googletrans"
  ],
  [
    "MCIT Project",
    "مشروع وزارة الاتصالات وتكنولوجيا المعلومات",
    "translate",
    "googletrans"
  ],
  [
    "MICROSOFT*STORE | FARIS HAMDAN *2942 | SAR 528.516 | Txn 30224116",
    "متجر مايكروسوفت* | فارس حمدان *2942 | ريال سعودي 528.516 | تكسن 30224116",
    "translate",
    "googletrans"
  ],
  [
    "MICROSOFT*STORE | FARIS HAMDAN *2942 | SAR 529.051 | Txn 30345413",
    "متجر مايكروسوفت* | فارس حمدان *2942 | ريال سعودي 529.051 | تكسن 30345413",
    "translate",
    "googletrans"
  ],
  [
    "MORDEN",
    "موردن",
    "translate",
    "googletrans"
  ],
  [
    "MOYASAR FINANCIAL COMPANY",
    "شركة مويسار المالية",
    "translate",
    "googletrans"
  ],
  [
    "Magnific",
    "رائع",
    "translate",
    "googletrans"
  ],
  [
    "Mailchimp",
    "ميلشيمب",
    "translate",
    "googletrans"
  ],
  [
    "Mailchimp | CODE *6836 | USD 391 | Txn 30027327",
    "ميلشيمب | الكود *6836 | دولار أمريكي 391 | تكسن 30027327",
    "translate",
    "googletrans"
  ],
  [
    "Mailchimp | CODE *6836 | USD 391 | Txn 30124537",
    "ميلشيمب | الكود *6836 | دولار أمريكي 391 | تكسن 30124537",
    "translate",
    "googletrans"
  ],
  [
    "Mailchimp | CODE *6836 | USD 391 | Txn 30267515",
    "ميلشيمب | الكود *6836 | دولار أمريكي 391 | تكسن 30267515",
    "translate",
    "googletrans"
  ],
  [
    "Main stage floor size 14 X 4m with led light",
    "حجم أرضية المسرح الرئيسي 14 X 4m مع إضاءة LED",
    "translate",
    "googletrans"
  ],
  [
    "Management Fee",
    "رسوم الإدارة",
    "translate",
    "googletrans"
  ],
  [
    "Management Fee\n9%",
    "رسوم الإدارة\n9%",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media",
    "إدارة وسائل التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n- خطة ترويجية متكاملة تشمل القنوات الرقمية والاجتماعية.\n- شراء المساحات الإعلانية المدفوعة (Social Media Ads, Google).\n- إدارة حملات الترويج ومتابعة الأداء بشكل يومي.",
    "إدارة وسائل التواصل الاجتماعي\n- النظام يشمل القنوات الاجتماعية الرقمية.\n- شراء الشعارات الإعلانية (Social Media Ads, Google).\n- إدارة حملات استبدال ومتابعة الأداء بشكل يومي.",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank April2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\n1957 Ventures التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض أبريل 2025 التوكيل الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank Aug 2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\n1957 Ventures التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض أغسطس 2025 التوكيل الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank Feb 2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\n1957 Ventures التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض فبراير 2025 التوكيل الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank Jan 2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\nمشاريع 1957 التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض يناير 2025 التوكيل الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank July 2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\nمشاريع 1957 التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض يوليو 2025 التوكيل الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank June 2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\nمشاريع 1957 التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض يونيو 2025 التوكيل الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank Mar 2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\n1957 Ventures التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض مارس 2025 التوكيل الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank May 2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\nمشاريع 1957 التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض مايو 2025 التجنيب الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\n1957 Ventures Digital Marketing & Social Media work Riyad Bank SEP , oct , Nov , Dec 2025 Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\n1957 Ventures التسويق الرقمي والعمل عبر وسائل التواصل الاجتماعي بنك الرياض سبتمبر، أكتوبر، نوفمبر، ديسمبر 2025 التوكيل الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nContent Calendar",
    "إدارة وسائل التواصل الاجتماعي\nتقويم المحتوى",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nCreative Social Media Agency Riyad Bank - From April 2026 to Aug 2026",
    "إدارة وسائل التواصل الاجتماعي\nوكالة التواصل الاجتماعي الإبداعية بنك الرياض - من أبريل 2026 إلى أغسطس 2026",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nCreative Social Media Agency Riyad Bank -Oct 2026",
    "إدارة وسائل التواصل الاجتماعي\nوكالة إبداعية لوسائل التواصل الاجتماعي بنك الرياض -أكتوبر 2026",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nCreative Social Media Agency Riyad Bank -Sep 2026",
    "إدارة وسائل التواصل الاجتماعي\nوكالة إبداعية لوسائل التواصل الاجتماعي بنك الرياض -سبتمبر 2026",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nCreative Social Media Agency Riyad Bank Monthly Retainer",
    "إدارة وسائل التواصل الاجتماعي\nوكالة إبداعية لوسائل التواصل الاجتماعي بنك الرياض التجنيب الشهري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nأعمال الشراء الخاصة بالمساحات الاعلانية في وسائل\nالتواصل الجتماعي والمنشورات المدفوعة لمدة 12 شهر\n(الترويج)",
    "إدارة وسائل التواصل الاجتماعي\nأعمال الشراء الخاصة بالمساحات الإعلانية في وسائل الإعلام\nالتواصل الاجتماعى والمنشورات لـ 12 شهر\n(الترويج)",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإدارة وتنفيذ الحملات الإعلامية",
    "إدارة وسائل التواصل الاجتماعي\nإدارة الولادة",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدار التقرير الخاص بالأزمات",
    "إدارة وسائل التواصل الاجتماعي\nإصدار التقرير الخاص بالأزمات",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدار التقرير الربعي",
    "إدارة وسائل التواصل الاجتماعي\nالإصدار التقريري",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدار تقارير رصد يومية خلال فترة موسم الحج",
    "إدارة وسائل التواصل الاجتماعي\nإصدار تقارير يومية موثقة خلال فترة الحج",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدار تقريرين ختاميين لمشاركة البرنامج إعلاميا خلال موسم رمضان والحج",
    "إدارة وسائل التواصل الاجتماعي\nإصدار تقريرين نهائي لمشاركة البرنامج إعلاميا خلال موسم رمضان والحج",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nإصدارتقرير رصد إسبوعي",
    "إدارة وسائل التواصل الاجتماعي\nتقرير تقرير تقريري أسبوعي",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nالإدارة والنشر",
    "إدارة وسائل التواصل الاجتماعي\nالإدارة والنشر",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nالاشتراك والإدارة لأداة الرصد والتحليل ترصد عن أهم الأخبار المتداولة في المنظومة",
    "إدارة وسائل التواصل الاجتماعي\nالاشتراك والإدارة لأداة الرصد والتحليل لرصد أهم أخبار التداول في المنظومة",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nبناء وتطوير الحتوى لجميع قنوات ومنصات التواصل 1\nالجتماعي الخاصة بالبرنامج ونشرها بي 8 لغات رئيسية. 22 وحدة",
    "إدارة وسائل التواصل الاجتماعي\nبناء وتطوير الحتوى لجميع قنوات ومنصات التواصل 1\nالاجتماعات الخاصة بالبرنامج ونشرها بي 8 لغات رئيسية. وحدة 22",
    "translate",
    "googletrans"
  ],
  [
    "Management Social media\nتقارير الأداء والمستندات التحليلية",
    "إدارة وسائل التواصل الاجتماعي\nتقارير الأداء والمستندات التحليلية",
    "translate",
    "googletrans"
  ],
  [
    "Management, Coordination, and Setup Fee",
    "رسوم الإدارة والتنسيق والإعداد",
    "translate",
    "googletrans"
  ],
  [
    "Management, Coordination, and Setup Fee\n• Contract management and coordination with the team, the resort, and\nWarth\n• Full event setup and preparation from planning through delivery",
    "رسوم الإدارة والتنسيق والإعداد\n• إدارة العقود والتنسيق مع الفريق والمنتجع و\nوارث\n• الإعداد الكامل للحدث والتحضير من التخطيط وحتى التسليم",
    "translate",
    "googletrans"
  ],
  [
    "Maps",
    "خرائط",
    "translate",
    "googletrans"
  ],
  [
    "Maps\nخرائط - خرائط مرتبطة بالاماكن المقدسة",
    "خرائط\nخرائط - خرائط العب بالأماكن المقدسة",
    "translate",
    "googletrans"
  ],
  [
    "Marketing",
    "تسويق",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nLinkedIn",
    "التسويق\nينكدين",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nTikTok",
    "التسويق\nتيك توك",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nX ( Twitter )",
    "التسويق\nاكس ( تويتر )",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nآلية استخدام ودمج المواد التوعوية والمعرفية داخل الهيئة ومع الشركات",
    "التسويق\nآلية استخدام ودمج المواد التوعوية والمعرفية داخل الهيئة ومع الشركات",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nتقارير ورش العمل",
    "التسويق\nتقارير ورش العمل",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nتقرير الأداء ويتضمن تحليل الأثر والتوصيات",
    "التسويق\nتقرير عن التحليل والأثر",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nتقرير مؤشرات الأداء الرئيسية KPIs لقياس تحسين المعرفة والخدمات",
    "التسويق\nتقرير الأداء الرئيسي لمؤشرات الأداء الرئيسية (KPIs) لتحسين الاستخدام",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nتكلفة عمل هوية تجارية للشركة - آمل تحويل 50% من المبلغ الآن للفاتورة المرفقه",
    "التسويق\nتكلفة عمل هوية تجارية للشركة - آمل تحويل 50% من التكلفة الآن للفاتورة المرفقة",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nقائمة شركات إدارة الوجهات المحلية ووكلاء السفر",
    "التسويق\nقائمة شركات إدارة الوجهات المحلية ووكلاء السفر",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nملف يحتوي على الأسئلة الشائعة وأجوبتها",
    "التسويق\nملف يحتوي على الأسئلة الشائعة وأجوبتها",
    "translate",
    "googletrans"
  ],
  [
    "Marketing\nهدايا للعملاء تم سدادها بواسطتي",
    "التسويق\nالهدايا الاخيرة تم ختمها بواسطتي",
    "translate",
    "googletrans"
  ],
  [
    "Marketing Strategic Plan Document",
    "وثيقة الخطة الاستراتيجية للتسويق",
    "translate",
    "googletrans"
  ],
  [
    "Maysara Salah Aldeen",
    "ميسرة صلاح الدين",
    "translate",
    "googletrans"
  ],
  [
    "Media Buying",
    "شراء وسائل الإعلام",
    "translate",
    "googletrans"
  ],
  [
    "Media Buying\n(X) منصة إكس\n4,000,000",
    "شراء وسائل الإعلام\n(X) منصة إكس\n4,000,000",
    "translate",
    "googletrans"
  ],
  [
    "Media Buying\nMeta 4,000,000\nGoogle Ads 4,000,000\nTikTok Ads 1,700,000\nSnapchat 1,700,000",
    "شراء وسائل الإعلام\nميتا 4,000,000\nإعلانات جوجل 4,000,000\nإعلانات TikTok 1,700,000\nسناب شات 1,700,000",
    "translate",
    "googletrans"
  ],
  [
    "Media Buying\nTikTok\n1,000,000",
    "شراء وسائل الإعلام\nتيك توك\n1,000,000",
    "translate",
    "googletrans"
  ],
  [
    "Media Buying\nTikTok Ads 5,300,000\nMeta 13,000,000\nSnapchat 900,000",
    "شراء وسائل الإعلام\nإعلانات التيك توك 5,300,000\nميتا 13,000,000\nسناب شات 900,000",
    "translate",
    "googletrans"
  ],
  [
    "Media Buying\nميزانية الحملات الاعلانية",
    "شراء وسائل الإعلام\nتكلفة الحملات الاعلانية",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage",
    "التغطية الإعلامية",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\n*Paid Media Plan\nGift",
    "التغطية الإعلامية\n* خطة وسائل الإعلام المدفوعة\nهدية",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\n*Paid Media Plan\nGoogle Ads",
    "التغطية الإعلامية\n* خطة وسائل الإعلام المدفوعة\nإعلانات جوجل",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\n*Paid Media Plan\nLinkedin",
    "التغطية الإعلامية\n* خطة وسائل الإعلام المدفوعة\nينكدين",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\n*Paid Media Plan\nTwitter",
    "التغطية الإعلامية\n* خطة وسائل الإعلام المدفوعة\nتويتر",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nAmerican University Visit",
    "التغطية الإعلامية\nزيارة الجامعة الأمريكية",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nCODE Majlis",
    "التغطية الإعلامية\nمجلس الكود",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nPaid Media Plan",
    "التغطية الإعلامية\nخطة وسائل الإعلام المدفوعة",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nPhotographyرواد الألعاب نوفمبر",
    "التغطية الإعلامية\nتصويررواد اللعبه نوفمبر",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nالبرنامج التنفيذي\n(photography)مصور(فوتو، فيديو)",
    "التغطية الإعلامية\nالبرنامج التنفيذي\n(تصوير)مصور(فوتو، فيديو)",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nتصوير فوتوغرافي CODE MEET AND GREET",
    "التغطية الإعلامية\nتصوير فوتوغرافي كود لقاء وترحيب",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nتغطيات الفعاليات من خلال التوثيق الفوتوغرافي",
    "التغطية الإعلامية\nتغطي الفعاليات من خلال الوثيق الافتراضي",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nتغطية إخبارية - تغطية إخبارية مرتبطة بربنامج خدمة ضيوف الرحمن",
    "التغطية الإعلامية\nاستجابةً لدعوى - تحتاج إلى بربنامج لخدمة ضيوف الرحمن",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nجولة مرئية - زيارة مقر الربنامج أو أحد مبادراته لتوثيق العمل هناك",
    "التغطية الإعلامية\nرؤية شاملة - زيارة الربنامج أو أحد واسعه لتوثيق العمل هناك",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nزيارة رئيس جامعة الملك فهد للبترول والمعادن",
    "التغطية الإعلامية\nزيارة رئيس جامعة الملك فهد للبترول",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage\nيوم العروض تحدي التقنية اللوجستية",
    "التغطية الإعلامية\nيوم العروض تحدي التقنية",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage (photography)\n(Slush event)",
    "التغطية الإعلامية (التصوير الفوتوغرافي)\n(حدث سلاش)",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage (photography), 1 day\n(Web summit)",
    "التغطية الإعلامية (التصوير الفوتوغرافي)، يوم 1\n(قمة الويب)",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage (photography، Video)\nBiban24 | بيبان24",
    "التغطية الإعلامية (تصوير، فيديو)\nبيبان24 | بيبان24",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage Photography\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء الخاص بالوكاله",
    "تصوير التغطية الإعلامية\nمشروع توسعة في مركز الكود مع اللقاء الخاص بالوكاله",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage مصور(فوتو، فيديو)\nديوانية كود",
    "تغطية إعلامية مصور(فوتو، فيديو)\nكود الديوانية",
    "translate",
    "googletrans"
  ],
  [
    "Media Coverage مصور(فوتو، فيديو) رواد الألعاب السعودية",
    "تغطية إعلامية مصور(فوتو، فيديو) رواد الألعاب السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Medical Insur",
    "التأمين الطبي",
    "translate",
    "googletrans"
  ],
  [
    "Medium Campaign",
    "حملة متوسطة",
    "translate",
    "googletrans"
  ],
  [
    "Medium Campaign\nIt’s a medium complexity campaign that has up to (5) campaign applications, excluding a video concept. It is suitable for non-video channels campaigns such as OOH, social, radio, etc.",
    "حملة متوسطة\nإنها حملة متوسطة التعقيد تحتوي على ما يصل إلى (5) من تطبيقات الحملات باستثناء مفهوم الفيديو. إنها مناسبة لحملات القنوات غير المرئية مثل OOH، ووسائل التواصل الاجتماعي، والراديو، وما إلى ذلك.",
    "translate",
    "googletrans"
  ],
  [
    "Medium Campaign\nحملة متوسطة (حملة الألعاب)",
    "حملة متوسطة\nحملة متوسطة (حملة الألعاب)",
    "translate",
    "googletrans"
  ],
  [
    "Melkartis",
    "ملكارتيس",
    "translate",
    "googletrans"
  ],
  [
    "Menlo Park",
    "مينلو بارك",
    "translate",
    "googletrans"
  ],
  [
    "Microsoft",
    "مايكروسوفت",
    "translate",
    "googletrans"
  ],
  [
    "Microsoft Way 1",
    "طريقة مايكروسوفت 1",
    "translate",
    "googletrans"
  ],
  [
    "Microsoft Way 1, Redmond 98052, Japan",
    "مايكروسوفت واي 1، ريدموند 98052، اليابان",
    "translate",
    "googletrans"
  ],
  [
    "Millennium Copthorne Middle EST HOL",
    "فندق ميلينيوم كوبثورن ميدل إست هول",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous",
    "متنوع",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nHappy hour",
    "متنوعة\nساعة سعيدة",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nIso",
    "متنوعة\nايزو",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nbusiness card for all employers",
    "متنوعة\nبطاقة عمل لجميع أصحاب العمل",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nmiscellaneous",
    "متنوعة\nمتنوعة",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nتكلفة توصيل مندوب الهدايا",
    "متنوعة\nتكلفة توصيل مندوب للحقائب",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nدعم من الشركة للموظف هادي لزوم النقل من جدة الي الرياض",
    "متنوعة\nدعم من الشركة للموظف هادي لزوم التحديث من جدة الي الرياض",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nعيديات عمال المبني",
    "متنوعة\nعيديات عمال المبني",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nفاتورة شراء من كوفي Happy hour",
    "متنوعة\nفاتورة شراء من كوفي ساعة سعيدة",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nقيمة اعمال خيرية من الشركة",
    "متنوعة\nقيمة خير اعمالية من الشركة",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nمصاريف ترفية الخميس طلال",
    "متنوعة\nمصاريف ترفية الخميس طلال",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nمصاريف ترفية الخميس ل عبير",
    "متنوعة\nمصاريف ترفية الخميس لعبير",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nمصاريف للبوفية",
    "متنوعة\nمصاريف للبوفية",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nمصاريف للهابي اور",
    "متنوعة\nمصاريف للهابي اور",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous\nهدية عيد ميلاد عمر",
    "متنوعة\nهدية عيد ميلاد عمر",
    "translate",
    "googletrans"
  ],
  [
    "Miscellaneous Operations",
    "عمليات متنوعة",
    "translate",
    "googletrans"
  ],
  [
    "Mishari Abdulrahman Al-Harbi",
    "مشاري عبدالرحمن الحربي",
    "translate",
    "googletrans"
  ],
  [
    "Moaiad",
    "مؤيد",
    "translate",
    "googletrans"
  ],
  [
    "Mohamed Aabdelrady Ahmed",
    "محمد عبد الراضي أحمد",
    "translate",
    "googletrans"
  ],
  [
    "Mohamed AbdelRady",
    "محمد عبد الراضي",
    "translate",
    "googletrans"
  ],
  [
    "Mohamed Al-Hamad",
    "محمد الحمد",
    "translate",
    "googletrans"
  ],
  [
    "Mohamed Azaz",
    "محمد عزاز",
    "translate",
    "googletrans"
  ],
  [
    "Mohamed Habosha Petty Cash",
    "محمد حبوشة المصروفات النثرية",
    "translate",
    "googletrans"
  ],
  [
    "Mohammed Noor",
    "محمد نور",
    "translate",
    "googletrans"
  ],
  [
    "Mohammed salman",
    "محمد سلمان",
    "translate",
    "googletrans"
  ],
  [
    "Montage",
    "مونتاج",
    "translate",
    "googletrans"
  ],
  [
    "Montage\nالفيديو الختامي للحاضنة وفيديو سفراء النقل - دقيقتين او دقيقتين\nونصف",
    "مونتاج\nختم الفيديو للحاضنة وفيديو سفراء النسخ - دقيقتين او دقيقتين\nالتكوين",
    "translate",
    "googletrans"
  ],
  [
    "Montage\nفيديو مقابلات برنامج محطتك - دقيقتين ، دقيقتين ونصف",
    "مونتاج\nفيديو تقطعات برنامج محطتك - دقيقتين ، دقيقتين",
    "translate",
    "googletrans"
  ],
  [
    "Montage\nفيديو مقابلات حاضنة محطتك - دقيقتين",
    "مونتاج\nفيديو مقابلات حاضنة محطتك - دقيقتين",
    "translate",
    "googletrans"
  ],
  [
    "Montage\nمونتاج وتلوين حلقات البودكاست",
    "مونتاج\nمونتاج وتلوين حلقات البودكاست",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production",
    "إنتاج الحركات",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\n3 فيديوهات موشن جرافيك مع فويس أوفر.",
    "إنتاج الحركات\nفيديوهات 3 موشن جرافيك مع فويس أوفر.",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nFreelancer",
    "إنتاج الحركات\nمستقل",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nإنتاج فيديو موشن جرافيك",
    "إنتاج الحركات\nإنتاج فيديو موشن جرافيك",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nفيديو موشن جرافيك لليوم الوطني\nالمدة: بحد أقصى 60 ثانية",
    "إنتاج الحركات\nفيديو موشن جرافيك لليوم الوطني\nالمدة: بحد أقصى 60 ثانية",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nكتابة سيناريو وانتاج فيديو موشن وتسجيل صوتي",
    "إنتاج الحركات\nكتابة السيناريو وانتاج فيديو موشن وتسجيل صوتي",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nموشن جرافيك يوضح عمل وإنجازات الجمعية السعودية للمراجعين الداخليين\nخلال العام الحالي 2023م\nالمدة: 50 ثانية\nاللغة العربية\"",
    "إنتاج الحركات\nموشن يوضح العمل وإنجازات الجمعية السعودية للمراجعين الداخليين\nخلال العام الحالي 2023م\nالمدة: 50 ثانية\nاللغة العربية\"",
    "translate",
    "googletrans"
  ],
  [
    "Motions Production\nنتاج فيديو موشن جرافيك",
    "إنتاج الحركات\nنتاج فيديو موشن جرافيك",
    "translate",
    "googletrans"
  ],
  [
    "Mounira Elshmry",
    "منيرة الشمري",
    "translate",
    "googletrans"
  ],
  [
    "Mountain View",
    "ماونتن فيو",
    "translate",
    "googletrans"
  ],
  [
    "Mudad",
    "مداد",
    "translate",
    "googletrans"
  ],
  [
    "Mudad | مؤتمر الابتكار *6502 | USD 122.61 | Txn 31279608",
    "مداد | مؤتمر شارك *6502 | دولار أمريكي 122.61 | تكسن 31279608",
    "translate",
    "googletrans"
  ],
  [
    "Muhammed Habosha",
    "محمد حبوشة",
    "translate",
    "googletrans"
  ],
  [
    "München",
    "ميونيخ",
    "translate",
    "googletrans"
  ],
  [
    "NAJD WINGS TRAVEL & TOURISM",
    "أجنحة نجد للسفر والسياحة",
    "translate",
    "googletrans"
  ],
  [
    "NOB Marketing Solutions",
    "حلول التسويق NOB",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET",
    "نقودليت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Adobe",
    "NQOODLET 2026-01 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Anthropic (Claude)",
    "NQOODLET 2026-01 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - ClickUp",
    "NQOODLET 2026-01 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Contabo",
    "NQOODLET 2026-01 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - DigitalOcean",
    "NQOODLET 2026-01 - المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Form Approvals",
    "NQOODLET 2026-01 - الموافقات على النماذج",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Hostinger",
    "NQOODLET 2026-01 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Keemart",
    "NQOODLET 2026-01 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Lovart AI",
    "NQOODLET 2026-01 - لوفارت AI",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Microsoft Power BI",
    "NQOODLET 2026-01 - مايكروسوفت باور بي آي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Sleek",
    "NQOODLET 2026-01 - أنيق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - Stan (Melal)",
    "NQOODLET 2026-01 - ستان (ميلال)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-01 - WAWebPlus (Paddle)",
    "NQOODLET 2026-01 - WAWebPlus (المجداف)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Adobe",
    "NQOODLET 2026-02 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - ClickUp",
    "NQOODLET 2026-02 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Contabo",
    "NQOODLET 2026-02 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Form Approvals",
    "NQOODLET 2026-02 - الموافقات على النماذج",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Google Ads",
    "NQOODLET 2026-02 - إعلانات جوجل",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Hostinger",
    "NQOODLET 2026-02 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Keemart",
    "NQOODLET 2026-02 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Meta Ads",
    "NQOODLET 2026-02 - الإعلانات التعريفية",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Microsoft",
    "NQOODLET 2026-02 - مايكروسوفت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - Sleek",
    "NQOODLET 2026-02 - أنيق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - TikTok Ads",
    "NQOODLET 2026-02 - إعلانات تيك توك",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - WAWebPlus (Paddle)",
    "NQOODLET 2026-02 - WAWebPlus (المجداف)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-02 - WooCommerce",
    "NQOODLET 2026-02 - ووكومرس",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Adobe",
    "NQOODLET 2026-03 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Anthropic (Claude)",
    "NQOODLET 2026-03 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - ClickUp",
    "NQOODLET 2026-03 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Contabo",
    "NQOODLET 2026-03 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - DigitalOcean",
    "NQOODLET 2026-03 - المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Google Ads",
    "NQOODLET 2026-03 - إعلانات جوجل",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Hostinger",
    "NQOODLET 2026-03 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Keemart",
    "NQOODLET 2026-03 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Meta Ads",
    "NQOODLET 2026-03 - الإعلانات التعريفية",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Microsoft",
    "NQOODLET 2026-03 - مايكروسوفت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Semrush",
    "NQOODLET 2026-03 - سمرش",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - Sleek",
    "NQOODLET 2026-03 - أنيق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - TikTok Ads",
    "NQOODLET 2026-03 - إعلانات تيك توك",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-03 - WAWebPlus (Paddle)",
    "NQOODLET 2026-03 - WAWebPlus (المجداف)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Adobe",
    "NQOODLET 2026-04 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Anthropic (Claude)",
    "NQOODLET 2026-04 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - ClickUp",
    "NQOODLET 2026-04 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Contabo",
    "NQOODLET 2026-04 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - DigitalOcean",
    "NQOODLET 2026-04 - المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Hostinger",
    "NQOODLET 2026-04 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - HungerStation",
    "NQOODLET 2026-04 - هنقرستيشن",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Keemart",
    "NQOODLET 2026-04 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Keeta",
    "NQOODLET 2026-04 - كيتا",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Lusha",
    "NQOODLET 2026-04 - لوشا",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Semrush",
    "NQOODLET 2026-04 - سمرش",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - Sleek",
    "NQOODLET 2026-04 - أنيق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - TikTok Ads",
    "NQOODLET 2026-04 - إعلانات تيك توك",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-04 - WAWebPlus (Paddle)",
    "NQOODLET 2026-04 - WAWebPlus (المجداف)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Adobe",
    "NQOODLET 2026-05 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Anthropic (Claude)",
    "NQOODLET 2026-05 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - ClickUp",
    "NQOODLET 2026-05 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Contabo",
    "NQOODLET 2026-05 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - DigitalOcean",
    "NQOODLET 2026-05 - المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Domino's",
    "NQOODLET 2026-05 - دومينوز",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Figma",
    "NQOODLET 2026-05 - فيجما",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Google Ads",
    "NQOODLET 2026-05 - إعلانات جوجل",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Hostinger",
    "NQOODLET 2026-05 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - HungerStation",
    "NQOODLET 2026-05 - هنقرستيشن",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Meta Ads",
    "NQOODLET 2026-05 - الإعلانات التعريفية",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - Semrush",
    "NQOODLET 2026-05 - سمرش",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-05 - TikTok Ads",
    "NQOODLET 2026-05 - إعلانات تيك توك",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Adobe",
    "NQOODLET 2026-06 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Anthropic (Claude)",
    "NQOODLET 2026-06 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - ClickUp",
    "NQOODLET 2026-06 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Contabo",
    "NQOODLET 2026-06 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Dashlane",
    "NQOODLET 2026-06 - داشلان",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - DigitalOcean",
    "NQOODLET 2026-06 - المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Figma",
    "NQOODLET 2026-06 - فيجما",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - GoDaddy",
    "NQOODLET 2026-06 - جودادي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Hostinger",
    "NQOODLET 2026-06 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - HungerStation",
    "NQOODLET 2026-06 - هنقرستيشن",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Keemart",
    "NQOODLET 2026-06 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Keeta",
    "NQOODLET 2026-06 - كيتا",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - Meta Ads",
    "NQOODLET 2026-06 - الإعلانات التعريفية",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-06 - TikTok Ads",
    "NQOODLET 2026-06 - إعلانات تيك توك",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Adobe",
    "NQOODLET 2026-07 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Anthropic (Claude)",
    "NQOODLET 2026-07 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - ClickUp",
    "NQOODLET 2026-07 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Contabo",
    "NQOODLET 2026-07 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Figma",
    "NQOODLET 2026-07 - فيجما",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Hostinger",
    "NQOODLET 2026-07 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Keemart",
    "NQOODLET 2026-07 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Keeta",
    "NQOODLET 2026-07 - كيتا",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Semrush",
    "NQOODLET 2026-07 - سمرش",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-07 - Snapchat Ads",
    "NQOODLET 2026-07 - إعلانات سناب شات",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Adobe",
    "NQOODLET 2026-08 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Anthropic (Claude)",
    "NQOODLET 2026-08 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - ClickUp",
    "NQOODLET 2026-08 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Contabo",
    "NQOODLET 2026-08 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - DigitalOcean",
    "NQOODLET 2026-08 - المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Figma",
    "NQOODLET 2026-08 - فيجما",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Google Ads",
    "NQOODLET 2026-08 - إعلانات جوجل",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Hostinger",
    "NQOODLET 2026-08 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Keemart",
    "NQOODLET 2026-08 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Meta Ads",
    "NQOODLET 2026-08 - الإعلانات التعريفية",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Semrush",
    "NQOODLET 2026-08 - سمرش",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - Snapchat Ads",
    "NQOODLET 2026-08 - إعلانات سناب شات",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-08 - TikTok Ads",
    "NQOODLET 2026-08 - إعلانات تيك توك",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Adobe",
    "NQOODLET 2026-09 - أدوبي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Anthropic (Claude)",
    "NQOODLET 2026-09 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - ClickUp",
    "NQOODLET 2026-09 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Contabo",
    "NQOODLET 2026-09 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - DigitalOcean",
    "NQOODLET 2026-09 - المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Envato",
    "NQOODLET 2026-09 - إنفاتو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Figma",
    "NQOODLET 2026-09 - فيجما",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - GoDaddy",
    "NQOODLET 2026-09 - جودادي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Hostinger",
    "NQOODLET 2026-09 - هوستنجر",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Keemart",
    "NQOODLET 2026-09 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Magnific",
    "NQOODLET 2026-09 - رائع",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - Meta Ads",
    "NQOODLET 2026-09 - الإعلانات التعريفية",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - TendersAlerts",
    "NQOODLET 2026-09 - تنبيهات المناقصات",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-09 - TikTok Ads",
    "NQOODLET 2026-09 - إعلانات تيك توك",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Anthropic (Claude)",
    "NQOODLET 2026-10 - أنثروبي (كلود)",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - ClickUp",
    "NQOODLET 2026-10 - انقر فوق",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Contabo",
    "NQOODLET 2026-10 - كونتابو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - DigitalOcean",
    "NQOODLET 2026-10 - المحيط الرقمي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Envato",
    "NQOODLET 2026-10 - إنفاتو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Figma",
    "NQOODLET 2026-10 - فيجما",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - GoDaddy",
    "NQOODLET 2026-10 - جودادي",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Google Ads",
    "NQOODLET 2026-10 - إعلانات جوجل",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Keemart",
    "NQOODLET 2026-10 - كيمارت",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Meta Ads",
    "NQOODLET 2026-10 - الإعلانات التعريفية",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Mudad",
    "NQOODLET 2026-10 - مدد",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Odoo",
    "NQOODLET 2026-10 - أودو",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Premium Government",
    "NQOODLET 2026-10 - الحكومة المميزة",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Replit",
    "NQOODLET 2026-10 - إعادة النسخ",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Snapchat Ads",
    "NQOODLET 2026-10 - إعلانات سناب شات",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - TikTok Ads",
    "NQOODLET 2026-10 - إعلانات تيك توك",
    "translate",
    "googletrans"
  ],
  [
    "NQOODLET 2026-10 - Zoom",
    "NQOODLET 2026-10 - تكبير",
    "translate",
    "googletrans"
  ],
  [
    "Najd Travel",
    "نجد للسياحة",
    "translate",
    "googletrans"
  ],
  [
    "Neda Sayed Zakie Hussein",
    "ندا سيد زكي حسين",
    "translate",
    "googletrans"
  ],
  [
    "New Bank",
    "بنك جديد",
    "translate",
    "googletrans"
  ],
  [
    "New York",
    "نيويورك",
    "translate",
    "googletrans"
  ],
  [
    "Nupco | نوبكو",
    "نوبكو | نوكو",
    "translate",
    "googletrans"
  ],
  [
    "ODOO DWC | مؤتمر الابتكار *6502 | USD 324 | Txn 31259930",
    "أودو دي دبليو سي | مؤتمر شارك *6502 | دولار أمريكي 324 | تكسن 31259930",
    "translate",
    "googletrans"
  ],
  [
    "ODOO DWC | مؤتمر الابتكار *6502 | USD 324 | Txn 31264545",
    "أودو دي دبليو سي | مؤتمر شارك *6502 | دولار أمريكي 324 | تكسن 31264545",
    "translate",
    "googletrans"
  ],
  [
    "OPENAI *CHATGPT SUBSCR | Hroof-US *0043 | USD 23 | Txn 30008737",
    "فتح * شاتغبت الاشتراك | حروف-US *0043 | دولار أمريكي 23 | تكسن 30008737",
    "translate",
    "googletrans"
  ],
  [
    "OPENAI *CHATGPT SUBSCR | Hroof-US *0043 | USD 23 | Txn 30258648",
    "فتح * شاتغبت الاشتراك | حروف-US *0043 | دولار أمريكي 23 | تكسن 30258648",
    "translate",
    "googletrans"
  ],
  [
    "OPENAI *CHATGPT SUBSCR | Hroof-US *0043 | USD 23 | Txn 30396590",
    "فتح * شاتغبت الاشتراك | حروف-US *0043 | دولار أمريكي 23 | تكسن 30396590",
    "translate",
    "googletrans"
  ],
  [
    "OPENAI *CHATGPT SUBSCR | Hroof-US *0043 | USD 23 | Txn 30409633",
    "فتح * شاتغبت الاشتراك | حروف-US *0043 | دولار أمريكي 23 | تكسن 30409633",
    "translate",
    "googletrans"
  ],
  [
    "OPENART 6Z8J0OEU | Hroof-US *0043 | USD 56 | Txn 30202126",
    "اوبينارت 6Z8J0OEU | حروف-US *0043 | دولار أمريكي 56 | تكسن 30202126",
    "translate",
    "googletrans"
  ],
  [
    "OPENART AI | Hroof-US *0043 | USD 30 | Txn 30281065",
    "اوبنارت منظمة العفو الدولية | حروف-US *0043 | دولار أمريكي 30 | تكسن 30281065",
    "translate",
    "googletrans"
  ],
  [
    "OPENART AI | Hroof-US *0043 | USD 30 | Txn 30345740",
    "اوبنارت منظمة العفو الدولية | حروف-US *0043 | دولار أمريكي 30 | تكسن 30345740",
    "translate",
    "googletrans"
  ],
  [
    "OPENART AI | Hroof-US *0043 | USD 30 | Txn 30413729",
    "اوبنارت منظمة العفو الدولية | حروف-US *0043 | دولار أمريكي 30 | تكسن 30413729",
    "translate",
    "googletrans"
  ],
  [
    "OPENART AI | Hroof-US *0043 | USD 56 | Txn 30014618",
    "اوبنارت منظمة العفو الدولية | حروف-US *0043 | دولار أمريكي 56 | تكسن 30014618",
    "translate",
    "googletrans"
  ],
  [
    "OPENART AI | Hroof-US *0043 | USD 56 | Txn 30413730",
    "اوبنارت منظمة العفو الدولية | حروف-US *0043 | دولار أمريكي 56 | تكسن 30413730",
    "translate",
    "googletrans"
  ],
  [
    "OPENART AI | حروف اشتراكات *1791 | USD 174 | Txn 30640408",
    "اوبنارت منظمة العفو الدولية | حروف اشتراكات *1791 | دولار أمريكي 174 | تكسن 30640408",
    "translate",
    "googletrans"
  ],
  [
    "OPENART* R8A8SAO9 | Hroof-US *0043 | USD 56 | Txn 30345741",
    "اوبينارت* R8A8SAO9 | حروف-US *0043 | دولار أمريكي 56 | تكسن 30345741",
    "translate",
    "googletrans"
  ],
  [
    "ORPIT TECHNOLOGY EST",
    "مؤسسة أوربت للتكنولوجيا",
    "translate",
    "googletrans"
  ],
  [
    "Odoo",
    "أودو",
    "translate",
    "googletrans"
  ],
  [
    "Office Supplies",
    "اللوازم المكتبية",
    "translate",
    "googletrans"
  ],
  [
    "Office Supplies\nMouse for Faris",
    "اللوازم المكتبية\nالفأرة لفارس",
    "translate",
    "googletrans"
  ],
  [
    "Office Supplies\nلوازم مكتبية",
    "اللوازم المكتبية\nلوازم مكتبية",
    "translate",
    "googletrans"
  ],
  [
    "Office Supplies\nمصاريف للمكتب",
    "اللوازم المكتبية\nمصاريف للمكتب",
    "translate",
    "googletrans"
  ],
  [
    "Office Supplies\nمصاريف مكتب",
    "اللوازم المكتبية\nمكتب مصاريف",
    "translate",
    "googletrans"
  ],
  [
    "Offline & BTL Materials",
    "المواد غير المتصلة بالإنترنت وBTL",
    "translate",
    "googletrans"
  ],
  [
    "Olaya road, Alyasmeen district",
    "طريق العليا حي الياسمين",
    "translate",
    "googletrans"
  ],
  [
    "Olaya road, Alyasmeen district, Riyadh 11416, Saudi Arabia",
    "طريق العليا، حي الياسمين، الرياض 11416، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Omar Alharbi",
    "عمر الحربي",
    "translate",
    "googletrans"
  ],
  [
    "OpenArt AI",
    "أوبن آرت الذكاء الاصطناعي",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities",
    "أنشطة أخرى",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nAditional item اليوم الوطني في المعامل فعاليات داخلية لكود",
    "أنشطة أخرى\nبند إضافي اليوم الوطني في المعامل فعاليات داخلية لكود",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nAditional item فعالية تحديات جازان",
    "أنشطة أخرى\nعنصر إضافي تحديات تحديات جازان",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nCleaners 2",
    "أنشطة أخرى\nعمال النظافة 2",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nElectricity, insurance, and cleaning.",
    "أنشطة أخرى\nالكهرباء والتأمين والنظافة.",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nLighting system",
    "أنشطة أخرى\nنظام الإضاءة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nMan power 2",
    "أنشطة أخرى\nقوة الرجل 2",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nMoving Lights",
    "أنشطة أخرى\nأضواء متحركة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nviolation",
    "أنشطة أخرى\nانتهاك",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nايجار شهر من تاريخ 01 مايو الي نهاية شهر مايو بقيمة 5000 الالاف شهري",
    "أنشطة أخرى\nايجار شهر من تاريخ 01 مايو الي نهاية شهر مايو 5000 الالاف شهري",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nايجار نص شهر من تاريخ 15 ابريل الي نهاية شهر ابريل بقيمة 5000 الالاف شهري",
    "أنشطة أخرى\nايجار نص شهر من تاريخ 15 تصدر الي نهاية الشهر الأسترالي 5000 الالاف شهري",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nبوكية ورد وطاولة كوكتيل",
    "أنشطة أخرى\nبوكية وطاولة كوكتيل وكوكية",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتحويل المبلغ الى حسابي ليتم شراء المتطلبات خلال اليوم",
    "أنشطة أخرى\nالتحويل النقدي إلى حسابي لشراء المتطلبات خلال اليوم",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتحويل المبلغ في حسابي البنكي ليتم شراء المتطلبات خلال اليوم",
    "أنشطة أخرى\nالتحويل النقدي في حساب البنكي لشراء المتطلبات خلال اليوم",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتصميم و تنفيذ وتوريد مواد تعريفية وتذكارية عبارة عن طائرة داكوتا",
    "أنشطة أخرى\nتصميم وتنفيذ وتوريد مواد تعريفية وتذكرية للطائرة في داكوتا",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتصميم و تنفيذ وتوريد مواد تعريفية وتذكارية مستلهمة من المملكة",
    "أنشطة أخرى\nتصميم وتنفيذ وتوريد مواد تعريفية وتذكرية مستلهمة من المملكة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتنفيذ فعاليات البرامج والمعامل",
    "أنشطة أخرى\nتنفيذ فعاليات البرامج والمعامل",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتوفير ملفات جلد للتوقيع علي الاتفاقيات بالهوية الجديدة",
    "أنشطة أخرى\nتوفير ملفات جلد للتوقيع علي التوافقات بالهوية الجديدة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nتوفيراعلام مكتبية للدول",
    "أنشطة أخرى\nتوفيراعلام مكتبية سهلة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nجهاز كمبيوتر مع شاشة",
    "أنشطة أخرى\nجهاز كمبيوتر مع شاشة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nحجز قاعة اجتماعات لعدد 12 شخص (بشكل مجلس) مع تجهيزها بالصور الملكية واستراحة قهوة بنفس المكان",
    "أنشطة أخرى\nهل هناك قاعة مخصصة لعدد 12 شخص (بشكل مجلس) مع تجهيزاتها بالشخص الملكي واستراحة القهوة بنفس المكان",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nرحلة عملة مشروع سنغافورة",
    "أنشطة أخرى\nرحلة طيران سنغافورة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nشاشة عرض لا تقل 2*3LED",
    "أنشطة أخرى\nشاشة عرض لا تقل 2*3LED",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nشبة انترنت لاسكلي عالي السرعة 300 ميغا بالسرعة",
    "أنشطة أخرى\nشبكة انترنت لاسلكي عالي السرعة 300 ميغا بالسرعة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nعازف",
    "أنشطة أخرى\nعازف",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nفعاليات كود London and Paris Roadshow",
    "أنشطة أخرى\nفعاليات كود لندن وباريس الحملة الترويجية",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nكاونتر تسجيل خاشبي امام باب القاعة بحجم 2*1 بشعار الهيئة",
    "أنشطة أخرى\nكاونتر تسجيل خاشبي امام باب القاعة بحجم 2*1 بشعار الهيئة",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nمكينة تصوير ليزر",
    "أنشطة أخرى\nماكينة تصوير بالليزر",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nميكرفون لاسلكي علي الطاولة الرئيسية 20 u-shape",
    "أنشطة أخرى\nميكروفون لاسلكي علي الطاولة الرئيسية 20 u-shape",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities\nميكرفون يدوي لاسلكي",
    "أنشطة أخرى\nميكروفون لاسلكي",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities حفل افتتاح مشروع التوسعة في مركز كود مع اللقاء الخاص بالوكاله\nتفعيلات للموظفين",
    "أنشطة أخرى افتتاح المشروع التوسعة في مركز الكود مع اللقاء الخاص بالوكاله\nتفعيلات لك",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities طاولات\nرواد الألعاب السعودية",
    "جداول الأنشطة الأخرى\nرواد السعودية الألعاب",
    "translate",
    "googletrans"
  ],
  [
    "Other Activities نقل رواد الألعاب السعودية",
    "أنشطة أخرى نقل رواد الألعاب السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Othman Bin Affan Street",
    "شارع عثمان بن عفان",
    "translate",
    "googletrans"
  ],
  [
    "P.O. Box 301,Near King Abdulaziz Center for National Dialogue",
    "ص.ب. صندوق 301، بالقرب من مركز الملك عبد العزيز للحوار الوطني",
    "translate",
    "googletrans"
  ],
  [
    "P.O. Box: 96190",
    "ص.ب. الصندوق: 96190",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE",
    "مجداف",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE.NET* WAWEBPLUS | Hroof-US *0043 | USD 17.24 | Txn 29901225",
    "PADDLE.NET* WAWEBPLUS | حروف-US *0043 | دولار أمريكي 17.24 | تكسن 29901225",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE.NET* WAWEBPLUS | Hroof-US *0043 | USD 17.24 | Txn 29901226",
    "PADDLE.NET* WAWEBPLUS | حروف-US *0043 | دولار أمريكي 17.24 | تكسن 29901226",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE.NET* WAWEBPLUS | Hroof-US *0043 | USD 17.24 | Txn 30100856",
    "PADDLE.NET* WAWEBPLUS | حروف-US *0043 | دولار أمريكي 17.24 | تكسن 30100856",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE.NET* WAWEBPLUS | Hroof-US *0043 | USD 17.24 | Txn 30100857",
    "PADDLE.NET* WAWEBPLUS | حروف-US *0043 | دولار أمريكي 17.24 | تكسن 30100857",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE.NET* WAWEBPLUS | Hroof-US *0043 | USD 17.24 | Txn 30254810",
    "PADDLE.NET* WAWEBPLUS | حروف-US *0043 | دولار أمريكي 17.24 | تكسن 30254810",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE.NET* WAWEBPLUS | Hroof-US *0043 | USD 17.24 | Txn 30254811",
    "PADDLE.NET* WAWEBPLUS | حروف-US *0043 | دولار أمريكي 17.24 | تكسن 30254811",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE.NET* WAWEBPLUS | Hroof-US *0043 | USD 17.24 | Txn 30405843",
    "PADDLE.NET* WAWEBPLUS | حروف-US *0043 | دولار أمريكي 17.24 | تكسن 30405843",
    "translate",
    "googletrans"
  ],
  [
    "PADDLE.NET* WAWEBPLUS | Hroof-US *0043 | USD 17.24 | Txn 30405844",
    "PADDLE.NET* WAWEBPLUS | حروف-US *0043 | دولار أمريكي 17.24 | تكسن 30405844",
    "translate",
    "googletrans"
  ],
  [
    "PAYPAL",
    "باي بال",
    "translate",
    "googletrans"
  ],
  [
    "PAYPAL *DIGITALOCEA | Hroof Tech *3988 | USD 14.65 | Txn 31160463",
    "باي بال * ديجيتالوسيا | حروف تك *3988 | دولار أمريكي 14.65 | تكسن 31160463",
    "translate",
    "googletrans"
  ],
  [
    "PAYPAL *DIGITALOCEA | Hroof Tech *3988 | USD 5.21 | Txn 30462877",
    "باي بال * ديجيتالوسيا | حروف تك *3988 | دولار أمريكي 5.21 | تكسن 30462877",
    "translate",
    "googletrans"
  ],
  [
    "PIPO Europe Limited",
    "بيبو أوروبا المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "PIPO Europe Limited | SBC 3 *3252 | USD 2847.88 | Txn 31019043",
    "بيبو أوروبا المحدودة | SBC 3 *3252 | دولار أمريكي 2847.88 | تكسن 31019043",
    "translate",
    "googletrans"
  ],
  [
    "POS A",
    "نقطة البيع أ",
    "translate",
    "googletrans"
  ],
  [
    "POWER BI FOR EVERYONE | ضيوف الرحمن *7783 | SAR 217.5 | Txn 30008244",
    "باور بي للجميع | ضيوف الرحمن *7783 | ريال سعودي 217.5 | تكسن 30008244",
    "translate",
    "googletrans"
  ],
  [
    "PR\nSponsored Content: Online Special Reports\nPrint Advertising in HBR Arabia",
    "العلاقات العامة\nالمحتوى المدعوم: التقارير الخاصة عبر الإنترنت\nطباعة الإعلانات في HBR Arabia",
    "translate",
    "googletrans"
  ],
  [
    "PREMIUM GOVERNMENT | ضيوف الرحمن *7783 | SAR 65665 | Txn 31182483",
    "الحكومة المتميزة | ضيوف الرحمن *7783 | ريال سعودي 65665 | تكسن 31182483",
    "translate",
    "googletrans"
  ],
  [
    "PURESPECTRUM UK LIMITED",
    "بيورسبيكتروم المملكة المتحدة المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "Pack of 6",
    "حزمة من 6",
    "translate",
    "googletrans"
  ],
  [
    "Parameter wall back of stage size 21mW X 1 5mH, with branding\nside fences size 14+14+21m X 1mH, with 3 branding and 3 DCut design & led light",
    "معلمة الجدار الخلفي لحجم المسرح 21 ميجاوات × 1 5 ميجاوات، مع العلامة التجارية\nحجم الأسوار الجانبية 14+14+21m X 1mH، مع العلامة التجارية 3 وتصميم 3 DCut وإضاءة LED",
    "translate",
    "googletrans"
  ],
  [
    "Paris",
    "باريس",
    "translate",
    "googletrans"
  ],
  [
    "People Matter FZE",
    "بيبول ماتر FZE",
    "translate",
    "googletrans"
  ],
  [
    "Perihan Ismail",
    "بيريهان اسماعيل",
    "translate",
    "googletrans"
  ],
  [
    "Phase 1: Foundation (Strategic Positioning )",
    "المرحلة 1: الأساس (التموضع الاستراتيجي)",
    "translate",
    "googletrans"
  ],
  [
    "Phase 1: Market & Influencer Strategy",
    "المرحلة 1: استراتيجية السوق والمؤثرين",
    "translate",
    "googletrans"
  ],
  [
    "Phase 1: Market & Influencer Strategy\n1 strategy workshop\nIdentification of 2 priority markets\nInfluencer tiering framework\nDevelopment of partnership value proposition",
    "المرحلة 1: استراتيجية السوق والمؤثرين\nورشة عمل استراتيجية 1\nتحديد الأسواق ذات الأولوية 2\nإطار عمل طبقات المؤثرين\nتطوير مقترح قيمة الشراكة",
    "translate",
    "googletrans"
  ],
  [
    "Phase 1: Market & Influencer Strategy\n1 strategy workshop\nIdentification of 2 priority markets\nInfluencer tiering framework\nDevelopment of partnership value proposition\nCommission and incentive structure model",
    "المرحلة 1: استراتيجية السوق والمؤثرين\nورشة عمل استراتيجية 1\nتحديد الأسواق ذات الأولوية 2\nإطار عمل طبقات المؤثرين\nتطوير مقترح قيمة الشراكة\nنموذج هيكل العمولات والحوافز",
    "translate",
    "googletrans"
  ],
  [
    "Phase 1: Strategic Development",
    "المرحلة 1: التطوير الاستراتيجي",
    "translate",
    "googletrans"
  ],
  [
    "Phase 1: Strategic Development\n1 strategic workshop\nDevelopment of positioning statement\nCultural identity narrative articulation\nTone of voice framework\nLight audience segmentation analysis",
    "المرحلة 1: التطوير الاستراتيجي\nورشة عمل 1 الإستراتيجية\nتطوير بيان تحديد المواقع\nصياغة الهوية الثقافية\nنبرة الصوت الإطار\nتحليل تجزئة الجمهور الخفيف",
    "translate",
    "googletrans"
  ],
  [
    "Phase 2: Asset Development",
    "المرحلة 2: تطوير الأصول",
    "translate",
    "googletrans"
  ],
  [
    "Phase 2: Asset Development\nWebsite conversion optimization recommendations\nDevelopment of 1 case study narrative (e.g., AlUla trip)\nScript development for 1 hero video (production not included)\nDevelopment of 6 core content pillars\n90-day tactical activation roadmap",
    "المرحلة 2: تطوير الأصول\nتوصيات لتحسين تحويل موقع الويب\nتطوير سرد دراسة الحالة 1 (على سبيل المثال، رحلة العلا)\nتطوير البرنامج النصي للفيديو البطل 1 (لا يشمل الإنتاج)\nتطوير ركائز المحتوى الأساسية لـ 6\nخريطة طريق التنشيط التكتيكي لـ 90-day",
    "translate",
    "googletrans"
  ],
  [
    "Phase 2: Influencer Sales Kit Development",
    "المرحلة 2: تطوير مجموعة أدوات مبيعات المؤثرين",
    "translate",
    "googletrans"
  ],
  [
    "Phase 2: Influencer Sales Kit Development\nInfluencer partnership presentation deck\nSales FAQ & objection-handling guide\n5 ready-to-use promotional scripts\n5 social media copy templates\nIncentive & rewards framework",
    "المرحلة 2: تطوير مجموعة أدوات مبيعات المؤثرين\nمجموعة عرض شراكة المؤثرين\nالأسئلة الشائعة حول المبيعات ودليل التعامل مع الاعتراضات\n5 نصوص ترويجية جاهزة للاستخدام\nقوالب نسخ الوسائط الاجتماعية 5\nإطار الحوافز والمكافآت",
    "translate",
    "googletrans"
  ],
  [
    "Phase 2: Social Media Strategy Framework",
    "المرحلة 2: إطار إستراتيجية وسائل التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Phase 2: Social Media Strategy Framework\nDefinition of 4 content pillars\nPlatform prioritization strategy\n3-month strategic roadmap\nDevelopment of 12 sample post concepts\nKPI & performance measurement framework",
    "المرحلة 2: إطار إستراتيجية وسائل التواصل الاجتماعي\nتعريف ركائز محتوى 4\nاستراتيجية تحديد أولويات المنصة\n3 خريطة الطريق الاستراتيجية\nتطوير مفاهيم مشاركة عينة 12\nمؤشرات الأداء الرئيسية وإطار قياس الأداء",
    "translate",
    "googletrans"
  ],
  [
    "Phase 3: Pilot Activation Blueprint",
    "المرحلة 3: مخطط التنشيط التجريبي",
    "translate",
    "googletrans"
  ],
  [
    "Phase 3: Pilot Activation Blueprint\nInfluencer onboarding framework\nBooking funnel outline\n60-day pilot activation roadmap\nPerformance tracking & reporting framework",
    "المرحلة 3: مخطط التنشيط التجريبي\nإطار تأهيل المؤثرين\nالخطوط العريضة لعملية الحجز\nخريطة طريق التنشيط التجريبي لـ 60-day\nإطار تتبع الأداء وإعداد التقارير",
    "translate",
    "googletrans"
  ],
  [
    "Phase 3: Social Media Governance Guide",
    "المرحلة 3: دليل إدارة وسائل التواصل الاجتماعي",
    "translate",
    "googletrans"
  ],
  [
    "Phase 3: Social Media Governance Guide\nResponse and engagement protocol\nBasic crisis communication guidelines\nContent approval workflow\nVisual direction references",
    "المرحلة 3: دليل إدارة وسائل التواصل الاجتماعي\nبروتوكول الاستجابة والمشاركة\nالمبادئ التوجيهية الأساسية للاتصالات في الأزمات\nسير عمل الموافقة على المحتوى\nمراجع الاتجاه البصري",
    "translate",
    "googletrans"
  ],
  [
    "Phase 4: Mini Brand Guidelines Development (Based on existing brand identity assets)",
    "المرحلة 4: تطوير إرشادات العلامة التجارية المصغرة (استنادًا إلى أصول هوية العلامة التجارية الحالية)",
    "translate",
    "googletrans"
  ],
  [
    "Phase 4: Mini Brand Guidelines Development (Based on existing brand identity assets)\nLogo usage rules (clear space, sizing, incorrect usage examples)\nColor palette definition with usage guidance\nTypography recommendations\nVisual style direction (imagery, graphic treatment, layout cues)\nSocial media visual consistency recommendations\nBasic digital layout examples\nVerbal Identity Guidelines\nTone of voice definition\nWriting style principles\nMessaging consistency cues\n“This scope includes development of a mini brand guideline based on existing brand assets. Full brand identity creation or rebranding is not included and may be quoted separately if required.”",
    "المرحلة 4: تطوير إرشادات العلامة التجارية المصغرة (استنادًا إلى أصول هوية العلامة التجارية الحالية)\nقواعد استخدام الشعار (مساحة فارغة، تغيير الحجم، أمثلة استخدام غير صحيحة)\nتعريف لوحة الألوان مع إرشادات الاستخدام\nتوصيات الطباعة\nاتجاه النمط البصري (الصور، المعالجة الرسومية، إشارات التخطيط)\nتوصيات الاتساق البصري لوسائل التواصل الاجتماعي\nأمثلة التخطيط الرقمي الأساسي\nإرشادات الهوية اللفظية\nلهجة تعريف الصوت\nمبادئ أسلوب الكتابة\nإشارات اتساق الرسائل\n\"يتضمن هذا النطاق تطوير إرشادات مصغرة للعلامة التجارية استنادًا إلى أصول العلامة التجارية الحالية. لا يتم تضمين إنشاء هوية العلامة التجارية الكاملة أو إعادة تسمية العلامة التجارية وقد يتم اقتباسها بشكل منفصل إذا لزم الأمر.\"",
    "translate",
    "googletrans"
  ],
  [
    "Photo & Video Coverage",
    "تغطية الصور والفيديو",
    "translate",
    "googletrans"
  ],
  [
    "Photo & Video Coverage\nLead photographer + videographer + daily social cuts + 1–3 min hero recap film + curated photo gallery + press coordination & portfolio.",
    "تغطية الصور والفيديو\nمصور فوتوغرافي رئيسي + مصور فيديو + مقاطع اجتماعية يومية + 1 – 3 فيلم ملخص البطل الصغير + معرض صور منسق + تنسيق صحفي ومحفظة.",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nتحدي التقنية اللوجستية",
    "التصوير الفوتوغرافي\nتحدي التقنية التقنية",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nحفل افتتاح مشروع التوسعة في مركز كود مع اللقاء الخاص بالوكاله",
    "التصوير الفوتوغرافي\nمشروع توسعة في مركز الكود مع اللقاء الخاص بالوكاله",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nشبكة المواهب الرقميه",
    "التصوير الفوتوغرافي\nشبكة المواهب الرقمية",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nملتقى ريادة ملهمه",
    "التصوير الفوتوغرافي\nملتقى ريادة ملهمه",
    "translate",
    "googletrans"
  ],
  [
    "Photography\nهاكثون حائل",
    "التصوير الفوتوغرافي\nهاكثون حائل",
    "translate",
    "googletrans"
  ],
  [
    "Photography Production",
    "إنتاج التصوير الفوتوغرافي",
    "translate",
    "googletrans"
  ],
  [
    "Photography Production\nVideography",
    "إنتاج التصوير الفوتوغرافي\nتصوير بالفيديو",
    "translate",
    "googletrans"
  ],
  [
    "Photography Production\nتغطية مصوره",
    "إنتاج التصوير الفوتوغرافي\nتغطية مصوّرة",
    "translate",
    "googletrans"
  ],
  [
    "Photography Production\nمصور عند الطلب (Call-On (عدد (7) زيارات / فيديو + فوتوغرافي",
    "إنتاج التصوير الفوتوغرافي\nصور عند الطلب (Call-On (عدد (7) زيارات / فيديو + فوتوغرافي",
    "translate",
    "googletrans"
  ],
  [
    "Physical Marketing",
    "التسويق المادي",
    "translate",
    "googletrans"
  ],
  [
    "Physical Marketing\nحسب توجيه أ/ سلطان الدفع من حساب الاكادمية",
    "التسويق المادي\nحسب توجيه أ/ سلطان الدفع من الحساب الاكاديمي",
    "translate",
    "googletrans"
  ],
  [
    "Pipedrive",
    "محرك الأنابيب",
    "translate",
    "googletrans"
  ],
  [
    "PitchBook",
    "بيتشبوك",
    "translate",
    "googletrans"
  ],
  [
    "Pitchbook Data, Inc.",
    "بيانات بيتشبوك، وشركة",
    "translate",
    "googletrans"
  ],
  [
    "Pivotx LLC",
    "بيفوتكس ذ.م.م",
    "translate",
    "googletrans"
  ],
  [
    "Please note that in case of requesting celebrities or promotional services, a 15% markup will be added to the value of these services.",
    "يرجى ملاحظة أنه في حالة طلب المشاهير أو الخدمات الترويجية، سيتم إضافة علامة 15% إلى قيمة هذه الخدمات.",
    "translate",
    "googletrans"
  ],
  [
    "Podcast",
    "بودكاست",
    "translate",
    "googletrans"
  ],
  [
    "Podcast\nبودكاست - برنامج \"روح مكان\" اعداد ثالث حلقات مرتبطة بالاماكن المقدسة",
    "بودكاست\nبودكاست - برنامج \"روح مكان\" إعدادات ثالث أبواب العبودية بالأماكن المقدسة",
    "translate",
    "googletrans"
  ],
  [
    "Premium Government",
    "الحكومة المتميزة",
    "translate",
    "googletrans"
  ],
  [
    "Prince Faisal Ibn Turki Ibn Abdulaziz",
    "الأمير فيصل بن تركي بن ​​عبد العزيز",
    "translate",
    "googletrans"
  ],
  [
    "Prince Faisal Ibn Turki Ibn Abdulaziz, Riyadh 12612, Saudi Arabia",
    "الأمير فيصل بن تركي بن ​​عبد العزيز، الرياض 12612، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Prince Muhammad Bin Abdulaziz Road",
    "طريق الأمير محمد بن عبد العزيز",
    "translate",
    "googletrans"
  ],
  [
    "Printed Materials and Event Branding",
    "المواد المطبوعة والعلامات التجارية للحدث",
    "translate",
    "googletrans"
  ],
  [
    "Printed Materials and Event Branding\n• Preparation of 288 bags and 50 kraft sheets branded with the Warth identity\n• Provision of one wooden information standees, 122×140 cm",
    "المواد المطبوعة والعلامات التجارية للحدث\n• إعداد أكياس 288 وألواح الكرافت 50 التي تحمل علامة Warth\n• توفير حامل معلومات خشبي واحد، 122×140 سم",
    "translate",
    "googletrans"
  ],
  [
    "Printing",
    "الطباعة",
    "translate",
    "googletrans"
  ],
  [
    "Printing\nطباعة",
    "الطباعة\nطباعة",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service",
    "الخدمة المهنية",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nInternal Communication\nSupport",
    "الخدمة المهنية\nالتواصل الداخلي\nالدعم",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nTikTok Content Creators (2 Resources)",
    "الخدمة المهنية\nمنشئو محتوى TikTok (موارد 2)",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nwebsite edits and issues was in the website approved by sultan already",
    "الخدمة المهنية\nلقد كانت تعديلات ومشاكل الموقع موجودة في الموقع المعتمد من قبل السلطان بالفعل",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nإصدار تقارير خاصة بالأزمات",
    "الخدمة المهنية\nإصدار تقارير خاصة بأزمات",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nإصدار تقرير رصد أسبوعي",
    "الخدمة المهنية\nتقرير تقرير أسبوعي",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاستراتيجية تطوير المنهج وخطة التنفيذ",
    "الخدمة المهنية\nاستراتيجية تطوير الخطوات التخطيطية",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاشتراك قوي لاكاديمية الاعلام",
    "الخدمة المهنية\nاشتراك قوي لاكاديمية الاعلام",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاشتراك نظام محاسبي لاكاديميةالاعلام",
    "الخدمة المهنية\nنظام اشتراك محاسبي لأكاديمية الإعلام",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاصدار التقارير الربعي",
    "الخدمة المهنية\nاصدار التقارير الدورية",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاصدار تقارير يومية خلال فترة موسم الحج",
    "الخدمة المهنية\nاصدار تقارير يومية خلال فترة الحج",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nاصدار تقريرين ختاميين لمشاركة البرنامج إعلاميا خلال موسعي رمضان والحج",
    "الخدمة المهنية\nنهائيا لمشاركة البرنامج إعلاميا خلال موسعي رمضان والحج",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nتقارير الأداء والمستندات التحليلية",
    "الخدمة المهنية\nتقارير التقرير والمستندات التحليلية",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nقيمة برنامج تدريبي",
    "الخدمة المهنية\nقيمة برنامج التدريبي",
    "translate",
    "googletrans"
  ],
  [
    "Professional Service\nمشتريات اكاديمية الاعلام السعوديه آمل تحويل المبلغ لحسابي",
    "الخدمة المهنية\nمشتريات اكاديمية الاعلام السعوديه آمل تحويل المبلغ التراكمي",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee",
    "الرسوم المهنية",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nإصدار تقارير خاصة بالأزمات",
    "الرسوم المهنية\nإصدار تقارير خاصة بأزمات",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nاصدار التقارير الربعي",
    "الرسوم المهنية\nاصدار التقارير الدورية",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nاصدار تقريرين ختاميين لمشاركة البرنامج إعلاميا خلال موسعي رمضان والحج",
    "الرسوم المهنية\nنهائيا لمشاركة البرنامج إعلاميا خلال موسعي رمضان والحج",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nتصميم ثري دي لمناقصة هيئة الطيران المدني",
    "الرسوم المهنية\nتصميم ثري دي لمناقصة هيئة الطيران المدني",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nخدمات استشارية",
    "الرسوم المهنية\nخدمات استشارية",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nدفعة اولى من العقد تحت الحساب الى حين صدور الشهادة",
    "الرسوم المهنية\nاولى من العقد تحت الحساب الى حين صدوره",
    "translate",
    "googletrans"
  ],
  [
    "Professional fee\nرحلة عمل البتول",
    "الرسوم المهنية\nرحلة عمل البتول",
    "translate",
    "googletrans"
  ],
  [
    "Program Design",
    "تصميم البرنامج",
    "translate",
    "googletrans"
  ],
  [
    "Program Design - Pre -Trip",
    "تصميم البرنامج – ما قبل الرحلة",
    "translate",
    "googletrans"
  ],
  [
    "Program Design - Pre -Trip\nPre-Trip End-to-end programmed design and readiness build covering objective-setting, day-by-day agenda architecture, outreach to ~25 investment funds and ecosystem partners, and full preparation of the 20 startups with pitch materials and per-founder curated meeting sheets.",
    "تصميم البرنامج – ما قبل الرحلة\nالتصميم المبرمج والجاهزية قبل الرحلة من البداية إلى النهاية يغطي تحديد الأهداف، وهندسة جدول الأعمال يومًا بعد يوم، والتواصل مع صناديق الاستثمار ~25 وشركاء النظام البيئي، والإعداد الكامل لشركات 20 الناشئة بمواد العرض التقديمي وأوراق الاجتماعات المنسقة لكل مؤسس.",
    "translate",
    "googletrans"
  ],
  [
    "Program Design Post-Trip",
    "تصميم البرنامج بعد الرحلة",
    "translate",
    "googletrans"
  ],
  [
    "Program Design Post-Trip\nPost-Trip Structured 90-day conversion follow-through including CRM finalization, wave-based investor and corporate follow-ups, due-diligence and pilot facilitation support, and delivery of a final impact report alongside a reusable playbook.",
    "تصميم البرنامج بعد الرحلة\nمتابعة التحويل المنظمة بعد الرحلة لمدة 90 لمدة يوم بما في ذلك الانتهاء من إدارة علاقات العملاء (CRM)، ومتابعة المستثمرين والشركات على أساس الموجة، والعناية الواجبة ودعم تسهيل الطيار، وتسليم تقرير التأثير النهائي جنبًا إلى جنب مع قواعد اللعبة القابلة لإعادة الاستخدام.",
    "translate",
    "googletrans"
  ],
  [
    "Program Design Trip",
    "رحلة تصميم البرنامج",
    "translate",
    "googletrans"
  ],
  [
    "Program Design Trip\nTrip Seven days of on-ground execution in Paris with a full delivery team (Programmed Director, sector pod leads, on-site coordinators, AR/EN/FR interpreter) managing VivaTech activities, ecosystem visits (Station F, HEC, LVMH), 1:1 investor meeting, and daily media coverage.",
    "رحلة تصميم البرنامج\nرحلة سبعة أيام من التنفيذ على الأرض في باريس مع فريق توصيل كامل (مدير مبرمج، قادة قطاع، منسقون في الموقع، مترجم AR/EN/FR) يديرون أنشطة VivaTech، وزيارات النظام البيئي (Station F، HEC، LVMH)، اجتماع المستثمرين 1:1، والتغطية الإعلامية اليومية.",
    "translate",
    "googletrans"
  ],
  [
    "Pullman Paris Montparnasse",
    "بولمان باريس مونبارناس",
    "translate",
    "googletrans"
  ],
  [
    "QR CODE GENERATOR PRO S.L.",
    "مولد رمز الاستجابة السريعة PRO S.L.",
    "translate",
    "googletrans"
  ],
  [
    "QR Code Generator",
    "مولد رمز الاستجابة السريعة",
    "translate",
    "googletrans"
  ],
  [
    "Qiwa",
    "قيوا",
    "translate",
    "googletrans"
  ],
  [
    "Qote",
    "اقتباس",
    "translate",
    "googletrans"
  ],
  [
    "Qote | Mohamed Habosha *0357 | SAR 138 | Txn 30357444",
    "إقتباس | محمد حبوشة *0357 | ريال سعودي 138 | تكسن 30357444",
    "translate",
    "googletrans"
  ],
  [
    "RC HOTELS (PTE) LTD",
    "فنادق آر سي (بي تي إي) المحدودة",
    "translate",
    "googletrans"
  ],
  [
    "REPLIT INC. | حروف اشتراكات *1791 | USD 20.81 | Txn 31294500",
    "شركة ريبليت | حروف اشتراكات *1791 | دولار أمريكي 20.81 | تكسن 31294500",
    "translate",
    "googletrans"
  ],
  [
    "REWAA TECHNOLOGY CO. FOR IT",
    "شركة رواء للتكنولوجيا لتكنولوجيا المعلومات",
    "translate",
    "googletrans"
  ],
  [
    "RH",
    "ر.س",
    "translate",
    "googletrans"
  ],
  [
    "RSMG",
    "آر إس إم جي",
    "translate",
    "googletrans"
  ],
  [
    "Radix Technologies",
    "راديكس تكنولوجيز",
    "translate",
    "googletrans"
  ],
  [
    "Rahmat",
    "رحمت",
    "translate",
    "googletrans"
  ],
  [
    "Rautour",
    "راتور",
    "translate",
    "googletrans"
  ],
  [
    "Ravintola Shelter",
    "مأوى رافينتولا",
    "translate",
    "googletrans"
  ],
  [
    "Redmond",
    "ريدموند",
    "translate",
    "googletrans"
  ],
  [
    "Reem AL Zahrani",
    "ريم الزهراني",
    "translate",
    "googletrans"
  ],
  [
    "Rehab Alzohaifi",
    "رحاب الزهيفي",
    "translate",
    "googletrans"
  ],
  [
    "Render by Aladdin",
    "تقديم علاء الدين",
    "translate",
    "googletrans"
  ],
  [
    "Repair",
    "بصلح",
    "translate",
    "googletrans"
  ],
  [
    "Replit",
    "إعادة",
    "translate",
    "googletrans"
  ],
  [
    "Report",
    "تقرير",
    "translate",
    "googletrans"
  ],
  [
    "Report\nتصميم التقرير السنوي للأمانة العامة للجان الفصل في المنازعات والمخالفات التأمينية",
    "تقرير\nشرح تفسير الفصل العام للجان الفصل في المنازعات والمخالفات التأمينية",
    "translate",
    "googletrans"
  ],
  [
    "Report\nتقارير معمقة - تحقيقات مطولة تتناول موضوعا مرتبطا بالحج",
    "تقرير\nتقارير معمقة - تحقيقات مطولة وموضوعا مرتبطا بالحج",
    "translate",
    "googletrans"
  ],
  [
    "Restaurant",
    "مطعم",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/02/00026, Credit Pol",
    "عكس: BILL/2024/02/00026، Credit Pol",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/03/0002, refund",
    "عكس: BILL/2024/03/0002، استرداد الأموال",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/05/0018, خصم",
    "عكس: BILL/2024/05/0018، خصم",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/05/0034, Credit Pol",
    "عكس: BILL/2024/05/0034، Credit Pol",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/06/0021, Credit Opl",
    "عكس: BILL/2024/06/0021، Credit Opl",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/06/0021, Credit Pol",
    "عكس: BILL/2024/06/0021، Credit Pol",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/06/0021, credit Pol",
    "عكس: BILL/2024/06/0021، الائتمان Pol",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/11/0029, Refund",
    "عكس: BILL/2024/11/0029، استرداد الأموال",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/11/0041, Refund not yet received",
    "عكس: BILL/2024/11/0041، لم يتم استلام المبلغ المسترد بعد",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/12/0057, Refund",
    "عكس: BILL/2024/12/0057، استرداد الأموال",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/12/0058, Refund",
    "عكس: BILL/2024/12/0058، استرداد الأموال",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2024/12/0065, Refund",
    "عكس: BILL/2024/12/0065، استرداد الأموال",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2025/01/0068, Refund",
    "عكس: BILL/2025/01/0068، استرداد الأموال",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2025/07/0082, Reverse",
    "عكس: BILL/2025/07/0082، عكس",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2025/08/0051, Cancel Trip",
    "عكس: BILL/2025/08/0051، إلغاء الرحلة",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2025/10/0056, Cancel Trip",
    "عكس: BILL/2025/10/0056، إلغاء الرحلة",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: BILL/2026/02/0036",
    "عكس: BILL/2026/02/0036",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00009, استرداد جزء من الفاتورة",
    "عكس: INV/2024/00009، مقتطف من أغنية",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00012, اشعار الغاء",
    "عكس: INV/2024/00012, اشعار الغاء",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00013, أشعار ألغاء",
    "عكس: INV/2024/00013، شعار ألغو",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00016, أشعار ألغاء",
    "عكس: INV/2024/00016، شعار ألغو",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00017, Credit Note for cancel deliverables",
    "عكس: INV/2024/00017، إشعار دائن لإلغاء التسليمات",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00021, أشعار ألغاء",
    "عكس: INV/2024/00021، شعار ألغو",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2024/00026, ألغاء إشعار",
    "عكس: INV/2024/00026، ألغام إشعار",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2025/00017, Cancel",
    "عكس: INV/2025/00017، إلغاء",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2025/00018, Cancel",
    "عكس: INV/2025/00018، إلغاء",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2026/00008",
    "عكس: INV/2026/00008",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2026/00010",
    "عكس: INV/2026/00010",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2026/00018",
    "عكس: INV/2026/00018",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2026/00022",
    "عكس: INV/2026/00022",
    "translate",
    "googletrans"
  ],
  [
    "Reversal of: INV/2026/00023",
    "عكس: INV/2026/00023",
    "translate",
    "googletrans"
  ],
  [
    "Reza Tawfiq",
    "رضا توفيق",
    "translate",
    "googletrans"
  ],
  [
    "Riyad Bank",
    "بنك الرياض",
    "translate",
    "googletrans"
  ],
  [
    "Riyadh",
    "الرياض",
    "translate",
    "googletrans"
  ],
  [
    "Riyadh 11564, Saudi Arabia",
    "الرياض 11564، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Riyadh 13241, Saudi Arabia",
    "الرياض 13241، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Riyadh bank",
    "بنك الرياض",
    "translate",
    "googletrans"
  ],
  [
    "Riyadh, Saudi Arabia",
    "الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Riydah",
    "الرياض",
    "translate",
    "googletrans"
  ],
  [
    "Riydah, Saudi Arabia",
    "الرياض، المملكة العربية السعودية",
    "translate",
    "googletrans"
  ],
  [
    "Rose Wood",
    "روز وود",
    "translate",
    "googletrans"
  ],
  [
    "Ryiadh",
    "الرياض",
    "translate",
    "googletrans"
  ],
  [
    "SADQ FOR INFORMATION TECHNOLOGY CO LLC",
    "شركة صادق لتقنية المعلومات ذ.م.م",
    "translate",
    "googletrans"
  ],
  [
    "SAIP",
    "سايب",
    "translate",
    "googletrans"
  ],
  [
    "SALLA APP EST",
    "مؤسسة صلا للتطبيقات",
    "translate",
    "googletrans"
  ],
  [
    "SANT CUGAT DEL VALLES",
    "سانت كوجات ديل فاليس",
    "translate",
    "googletrans"
  ],
  [
    "SARURA",
    "سارورا",
    "translate",
    "googletrans"
  ],
  [
    "SASU Melkartis",
    "ساسو ملكارتيس",
    "translate",
    "googletrans"
  ],
  [
    "SAUDI ORGANIZATION FOR CHARTERED AND PROFESSIONAL ACCOUNTANT",
    "المنظمة السعودية للمحاسبين القانونيين والمهنيين",
    "translate",
    "googletrans"
  ],
  [
    "SAUDI PHARMACEUTICAL INDUSTRIES AND MEDICAL APPLIANCES CORPORATION",
    "الشركة السعودية للصناعات الدوائية والمستلزمات الطبية",
    "translate",
    "googletrans"
  ],
  [
    "SEMRUSH | Mohamed Habosha *0357 | SAR 112.578 | Txn 30571342",
    "سمروش | محمد حبوشة *0357 | ريال سعودي 112.578 | تكسن 30571342",
    "translate",
    "googletrans"
  ],
  [
    "SEMRUSH | Mohamed Habosha *0357 | SAR 34.917 | Txn 30447653",
    "سمروش | محمد حبوشة *0357 | ريال سعودي 34.917 | تكسن 30447653",
    "translate",
    "googletrans"
  ],
  [
    "SGS Logistice",
    "إس جي إس اللوجستية",
    "translate",
    "googletrans"
  ],
  [
    "SLA",
    "جيش تحرير السودان",
    "translate",
    "googletrans"
  ],
  [
    "SLA\n10 days",
    "جيش تحرير السودان\nأيام 10",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nFrance Event visa\nأدوات تحليل مواقع التواصل و رواتب فري لانسر",
    "جيش تحرير السودان\nتأشيرة الحدث فرنسا\nأدوات تحليل مواقع التواصل وبدء فري لانسر",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nSLA Part time",
    "جيش تحرير السودان\nجيش تحرير السودان بدوام جزئي",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nSLA Part time accountant",
    "جيش تحرير السودان\nSLA محاسب بدوام جزئي",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nTEABOY SALARY",
    "جيش تحرير السودان\nراتب تيبوي",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nتحويل مكافآت لمتدربي الأكاديمية حسب طلب العميل",
    "جيش تحرير السودان\nتعديل مكافآت الأكاديمية حسب طلب العملاء",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nتنظيم السيستم",
    "جيش تحرير السودان\nتنظيم النظام",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nراتب كتابة المحتوي لضيوف الرحمن",
    "جيش تحرير السودان\nراتب كتابة المحتوي لضيوف الرحمن",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nرواتب فري لانسر",
    "جيش تحرير السودان\nبداية فري لانسر",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nرواتب فري لانسر\nمصممين",
    "جيش تحرير السودان\nبداية فري لانسر\nمصممين",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nرواتب فري لانسر مصممين",
    "جيش تحرير السودان\nبدء تشغيل فري لانسر مصممين",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nمخالصة ابراهيم الحمود",
    "جيش تحرير السودان\nمخالصة ابراهيم حمود",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nمكافأة تدريب",
    "جيش تحرير السودان\nشكرا للتدريب",
    "translate",
    "googletrans"
  ],
  [
    "SLA\nمكافأة تدريب عن شهر ديسمبر و6 ايام من شهر نوفمبر",
    "جيش تحرير السودان\nهدية تهنئة لشهر ديسمبر و6 ايام من شهر نوفمبر",
    "translate",
    "googletrans"
  ],
  [
    "SLEEK | Hroof-US *0043 | USD 24.99 | Txn 30409632",
    "أنيق | حروف-US *0043 | دولار أمريكي 24.99 | تكسن 30409632",
    "translate",
    "googletrans"
  ],
  [
    "SLEEK.DESIGN | Hroof-US *0043 | USD 24.99 | Txn 30003370",
    "تصميم أنيق | حروف-US *0043 | دولار أمريكي 24.99 | تكسن 30003370",
    "translate",
    "googletrans"
  ],
  [
    "SLEEK.DESIGN | Hroof-US *0043 | USD 24.99 | Txn 30192211",
    "تصميم أنيق | حروف-US *0043 | دولار أمريكي 24.99 | تكسن 30192211",
    "translate",
    "googletrans"
  ],
  [
    "SLEEK.DESIGN | Hroof-US *0043 | USD 24.99 | Txn 30304236",
    "تصميم أنيق | حروف-US *0043 | دولار أمريكي 24.99 | تكسن 30304236",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 0.038 | Txn 30772907",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 0.038 | تكسن 30772907",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 145.524 | Txn 30956041",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 145.524 | تكسن 30956041",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 161.674 | Txn 30883770",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 161.674 | تكسن 30883770",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 166.062 | Txn 30781095",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 166.062 | تكسن 30781095",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 166.062 | Txn 30787126",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 166.062 | تكسن 30787126",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 166.079 | Txn 30791645",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 166.079 | تكسن 30791645",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 166.088 | Txn 30767037",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 166.088 | تكسن 30767037",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 187.755 | Txn 30767035",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 187.755 | تكسن 30767035",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 187.755 | Txn 30767036",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 187.755 | تكسن 30767036",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 187.755 | Txn 30767311",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 187.755 | تكسن 30767311",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 277.788 | Txn 30924530",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 277.788 | تكسن 30924530",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 281.152 | Txn 30915437",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 281.152 | تكسن 30915437",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 284.614 | Txn 30929622",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 284.614 | تكسن 30929622",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 307.989 | Txn 30879380",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 307.989 | تكسن 30879380",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 312.85 | Txn 30903043",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 312.85 | تكسن 30903043",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 329.854 | Txn 30893179",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 329.854 | تكسن 30893179",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 339.237 | Txn 30919895",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 339.237 | تكسن 30919895",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 340.721 | Txn 30908239",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 340.721 | تكسن 30908239",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 346.334 | Txn 30911999",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 346.334 | تكسن 30911999",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 367.345 | Txn 30898164",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 367.345 | تكسن 30898164",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 376.091 | Txn 30874900",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 376.091 | تكسن 30874900",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 407.134 | Txn 30888487",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 407.134 | تكسن 30888487",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 550.445 | Txn 30801197",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 550.445 | تكسن 30801197",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 550.592 | Txn 30796524",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 550.592 | تكسن 30796524",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 631.753 | Txn 30869906",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 631.753 | تكسن 30869906",
    "translate",
    "googletrans"
  ],
  [
    "SNAP *SNAP ADS | Tasami Project *5165 | SAR 891.312 | Txn 30865100",
    "سناب * إعلانات سناب | مشروع تسامي *5165 | ريال سعودي 891.312 | تكسن 30865100",
    "translate",
    "googletrans"
  ],
  [
    "SNAP INC SNAP SNAP ADS | Tasami 2Project *7112 | SAR 6780.92 | Txn 31207700",
    "SNAP INC SNAP SNAP ADS | مشروع تسامي 2 *7112 | ريال سعودي 6780.92 | تكسن 31207700",
    "translate",
    "googletrans"
  ],
  [
    "SOLID DESIGN ARTS ROOFTOPS COMPANY",
    "شركة تصميم الأسطح الصلبة",
    "translate",
    "googletrans"
  ],
  [
    "STAN MELAL* CH9QM6 | Hroof-US *0043 | USD 11.62 | Txn 29998002",
    "ستان ميلال* CH9QM6 | حروف-US *0043 | دولار أمريكي 11.62 | تكسن 29998002",
    "translate",
    "googletrans"
  ],
  [
    "STRATEGYZER AG | حروف اشتراكات *1791 | USD 598 | Txn 31049801",
    "استراتيجي AG | حروف اشتراكات *1791 | دولار أمريكي 598 | تكسن 31049801",
    "translate",
    "googletrans"
  ]
]


def run_seed(env):
    Cache = env['hroof.translation.cache'].sudo().with_context(hroof_auto_cache=True)

    existing_keys = set(
        Cache.search([('source_lang', '=', 'en'), ('target_lang', '=', 'ar')]).mapped(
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
            'source_lang': 'en',
            'target_lang': 'ar',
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
    total_now = Cache.search_count([('source_lang', '=', 'en'), ('target_lang', '=', 'ar')])
    print(f'[HROOF EN->AR SEED] Done! inserted={inserted}, skipped_existing={skipped}, total_en_ar_rows={total_now}')


# Auto-execute when piped into `odoo-bin shell`
if 'env' in globals():
    run_seed(env)
