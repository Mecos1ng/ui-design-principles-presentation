# -*- coding: utf-8 -*-
"""Content of the stand-alone part: What is UI? Simplicity, cognitive load,
visual hierarchy (with touch / attention data for mobile screens).

Used by build_ui_basics.py. This part is separate from the 3-presenter deck
in the parent folder (presentation_content.py) and does not change it.
Write {key} for a citation; [n] numbers are assigned in order of first use.
"""
from speech_script import SPEECH as _S

TITLE = "What is a user interface (UI)? Simplicity, cognitive load and visual hierarchy"
SUBTITLE = "User Interface Design for Mobile Applications"

REFERENCES = {
    'nist': 'National Institute of Standards and Technology (NIST), "User interface (UI)," Computer Security Resource Center (CSRC) Glossary (source: NIST Special Publication (SP) 800-152). Accessed: Nov. 28, 2026. [Online]. Available: https://csrc.nist.gov/glossary/term/ui',
    'tuch': 'A. N. Tuch, E. E. Presslaber, M. Stöcklin, K. Opwis, and J. A. Bargas-Avila, "The role of visual complexity and prototypicality regarding first impression of websites: Working towards understanding aesthetic judgments," Int. J. Human-Comput. Stud., vol. 70, no. 11, pp. 794–811, 2012, doi: 10.1016/j.ijhcs.2012.06.003.',
    'whitenton': 'K. Whitenton, "Minimize cognitive load to maximize usability," Nielsen Norman Group, Dec. 22, 2013. Accessed: Nov. 28, 2026. [Online]. Available: https://www.nngroup.com/articles/minimize-cognitive-load/',
    'miller': 'G. A. Miller, "The magical number seven, plus or minus two: Some limits on our capacity for processing information," Psychol. Rev., vol. 63, no. 2, pp. 81–97, 1956, doi: 10.1037/h0043158.',
    'cowan': 'N. Cowan, "The magical number 4 in short-term memory: A reconsideration of mental storage capacity," Behav. Brain Sci., vol. 24, no. 1, pp. 87–114, 2001, doi: 10.1017/S0140525X01003922.',
    'hick': 'W. E. Hick, "On the rate of gain of information," Quart. J. Exp. Psychol., vol. 4, no. 1, pp. 11–26, 1952, doi: 10.1080/17470215208416600.',
    'gordon': 'K. Gordon, "Visual hierarchy in UX: Definition," Nielsen Norman Group, Jan. 17, 2021. Accessed: Nov. 28, 2026. [Online]. Available: https://www.nngroup.com/articles/visual-hierarchy-ux-definition/',
    'hoober13': 'S. Hoober, "How do users really hold mobile devices?," UXmatters, Feb. 18, 2013. Accessed: Nov. 28, 2026. [Online]. Available: https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php',
    'hoober17a': 'S. Hoober, "Design for fingers, touch, and people, part 1," UXmatters, Mar. 6, 2017. Accessed: Nov. 28, 2026. [Online]. Available: https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php',
    'hoober17c': 'S. Hoober, "Design for fingers, touch, and people, part 3," UXmatters, Jul. 10, 2017. Accessed: Nov. 28, 2026. [Online]. Available: https://www.uxmatters.com/mt/archives/2017/07/design-for-fingers-touch-and-people-part-3.php',
    'hoober13b': 'S. Hoober, "Design for fingers and thumbs instead of touch," UXmatters, Nov. 11, 2013. Accessed: Nov. 28, 2026. [Online]. Available: https://www.uxmatters.com/mt/archives/2013/11/design-for-fingers-and-thumbs-instead-of-touch.php',
    'henze': 'N. Henze, E. Rukzio, and S. Boll, "100,000,000 taps: Analysis and improvement of touch performance in the large," in Proc. 13th Int. Conf. Human-Comput. Interact. Mobile Devices Services (MobileHCI \'11), Stockholm, Sweden, 2011, pp. 133–142, doi: 10.1145/2037373.2037395.',
    'fessenden': 'T. Fessenden, "Scrolling and attention," Nielsen Norman Group, Apr. 15, 2018. Accessed: Nov. 28, 2026. [Online]. Available: https://www.nngroup.com/articles/scrolling-and-attention/',
}

OUTLINE = [
    (0, "What is a user interface?"),
    (0, "Cognitive load and our small memory"),
    (0, "Simple screens are faster to use"),
    (0, "Visual hierarchy guides the eye"),
    (0, "Where users tap and where they look"),
]

# visual: name of a drawing function in build_ui_basics.py
# caption: source line printed under the visual on the slide
SLIDES = [
dict(
 title="What is a user interface?",
 visual="ui_diagram",
 caption="Definition: NIST Computer Security Resource Center (CSRC) Glossary {nist}. Diagram: our own illustration.",
 bullets=[
  (0, 'The National Institute of Standards and Technology (NIST) defines a user interface (UI) as the physical or logical means by which people interact with a system {nist}.'),
  (0, 'On a phone, the screen is the physical part, and the menus and icons on it are the logical part.'),
  (0, 'User experience (UX) is the whole experience with a product, and the UI is one part of it.'),
 ],
 script=_S[2]["en"],
 sources=["{nist} NIST CSRC Glossary, term 'user interface (UI)': 'The physical or logical means by which users interact with a system, device or process' (source cited there: NIST SP 800-152).",
          "The physical/logical examples, the diagram and the UI/UX sentence are our own explanation of the definition."],
 tr="Tanım NIST'in (ABD Ulusal Standartlar ve Teknoloji Enstitüsü) çevrimiçi sözlüğünden alındı {nist}. 'Fiziksel kısım ekran ve tuşlar, mantıksal kısım ekrana çizilen menü, ikon ve yazılar' açıklaması bizim, tanımı somutlaştırmak için ekledik. Diyagram ve UI/UX farkı da bizim açıklamamız. Hoca sorarsa: 'Tanım NIST sözlüğünden, örnekleri biz verdik.'",
),
dict(
 title="Cognitive load and our small memory",
 visual="memory_chart",
 caption="Data: Miller, 1956 {miller}; Cowan, 2001 {cowan}. Phone-number example: our own.",
 bullets=[
  (0, 'Cognitive load is the mental effort we need to use an app {whitenton}.'),
  (0, 'The task itself needs some effort, but a confusing screen adds extra effort that designers can remove {whitenton}.'),
  (0, 'Miller said we can hold about 7 items in mind {miller}, but Cowan later found that the limit is closer to 4 {cowan}.'),
 ],
 script=_S[3]["en"],
 sources=["{whitenton} Whitenton (NN/g, 2013): cognitive load = 'the amount of mental resources that is required to operate the system'; intrinsic load (the task) vs. extraneous load (the interface), which designers should eliminate or minimise.",
          "{miller} Miller (1956): span of immediate memory about seven, plus or minus two.",
          "{cowan} Cowan (2001): central capacity limit of about four chunks.",
          "Phone-number example: our own."],
 tr="Bilişsel yük tanımı Nielsen Norman Group yazısından {whitenton}. Yazı iki tür yükten bahsediyor: görevin kendi yükü (intrinsic) ve kötü arayüzün eklediği gereksiz yük (extraneous). Tasarımcı ikincisini kaldırabilir. 7±2 değeri Miller'ın 1956 makalesinde {miller}, 'yaklaşık 4 parça' değeri Cowan'ın 2001 makalesinde {cowan}. Görseldeki daireler bu iki değeri gösteriyor (Miller: 7, aralık 5–9; Cowan: 4, aralık 3–5). Telefon numarası örneği bizim.",
),
dict(
 title="Simple screens are faster to use",
 visual="before_after",
 caption="Data: Tuch et al., 2012 {tuch}; Hick, 1952 {hick}; tips: Whitenton, 2013 {whitenton}. Screens: our own illustration.",
 bullets=[
  (0, 'People judge how busy a website looks in less than a tenth of a second, and they like simple, familiar layouts most {tuch}.'),
  (0, "More choices make decisions slower (Hick's Law) {hick}."),
  (0, 'A good app uses layouts people know and remembers things for the user {whitenton}.'),
 ],
 script=_S[4]["en"],
 sources=["{tuch} Tuch et al. (2012): 119 website screenshots; effects of visual complexity on aesthetic ratings within 50 ms (study 1) and 17 ms (study 2); low complexity + high prototypicality rated as highly appealing.",
          "{hick} Hick (1952): decision time grows with the number of choices.",
          "{whitenton} Whitenton (NN/g, 2013): 'Build on existing mental models' and 'Offload tasks'.",
          "The before/after screens and the address example: our own."],
 tr="17–50 milisaniye bilgisi Tuch ve arkadaşlarının 2012 makalesinden {tuch}; çalışmayı Basel Üniversitesi ve Google araştırmacıları yaptı ve 119 gerçek web sitesinin ekran görüntüsünü kullandı. 'Sade ve alışılmış düzendeki sayfalar en çok beğenildi' sonucu da aynı makalede. Not: çalışma web siteleriyle yapıldı, biz bunu telefon ekranına uyguluyoruz. Hick Yasası 1952 makalesinden {hick}. 'Bilinen düzenleri kullan' ve 'işi uygulamaya bırak' önerileri NN/g yazısından {whitenton}. Önce/sonra ekranları bizim çizimimiz, gerçek bir uygulama değil.",
),
dict(
 title="Visual hierarchy guides the eye",
 visual="hierarchy_phone",
 caption="Definition and tools: Gordon, Nielsen Norman Group (NN/g), 2021 {gordon}. Screen: our own illustration.",
 bullets=[
  (0, 'Visual hierarchy is the order in which our eyes read a screen {gordon}.'),
  (0, 'Big things look more important, strong contrast catches the eye, and things close together look like one group {gordon}.'),
  (0, 'To test a design, half close your eyes and see what is still visible {gordon}.'),
 ],
 script=_S[5]["en"],
 sources=["{gordon} Gordon (NN/g, 2021): definition ('the eye is guided to consume each design element in the order of intended importance'); sections Color and Contrast, Scale ('no more than 3 sizes'), Grouping (proximity, common regions) and Squint Test.",
          "The numbered phone screen: our own illustration."],
 tr="Görsel hiyerarşi tanımı, üç araç (renk ve kontrast, boyut, gruplama), 'en fazla 3 yazı boyutu' kuralı ve gözleri kısma testi (squint test) Kelley Gordon'un NN/g yazısından {gordon}. Sağdaki numaralı telefon ekranı bizim çizimimiz: 1 en büyük yazı, 2 tek canlı renk, 3 tek kartta toplanmış detaylar.",
),
dict(
 title="Where users tap best and worst",
 visual="touch_heatmap",
 caption="Data: Hoober, UXmatters, 2013 {hoober13b} and 2017 {hoober17c}; Henze et al., 2011 {henze}. Schematic zones drawn by us from these values, not a measured heat map.",
 bullets=[
  (0, 'Almost half of the people who touched their screen (49 %) used one hand {hoober13}.'),
  (0, 'People prefer the centre of the screen {hoober17a}, where a 7 millimetre (mm) button is enough, while corners need about 12 mm {hoober17c}.'),
  (0, 'The top and bottom edges are harder to tap than the sides {hoober13b}, and error rates change with screen position {henze}. So main buttons belong in the middle.'),
 ],
 script=_S[6]["en"],
 sources=["{hoober13} Hoober (2013): 1,333 observations; of 780 people touching the screen, 49 % one-handed, 36 % cradled, 15 % two-handed.",
          "{hoober17a} Hoober (2017, part 1): 'They prefer to view and touch the center of the screen.'",
          "{hoober17c} Hoober (2017, part 3): accuracy varies from 7 mm at the centre to 12 mm at the corners; carrying a bag in one hand can make far-corner accuracy 'over 30mm'; main actions in the 'middle half to two-thirds of the screen'; secondary actions along the top and bottom edges.",
          "{hoober13b} Hoober (2013b): 'the top and bottom edges are much worse than the sides'; spacing between elements at the top and bottom edges 'should be 10–12 mm'.",
          "{henze} Henze, Rukzio and Boll (2011): 91,731 installations, 120,626,225 touch events; error rates for different target sizes and screen locations.",
          "Zone drawing: our own schematic of the values above, not a measured heat map."],
 tr="Kullanıcının en rahat ve en isabetli dokunduğu yer ekranın ORTASI; en az isabetli olduğu yerler KÖŞELER ve üst/alt kenarlar. %49 tek el bilgisi Hoober'ın 2013 gözleminden {hoober13}: 1.333 gözlem, ekrana dokunan 780 kişi. 'Ortaya bakmayı ve dokunmayı tercih ediyorlar' cümlesi Hoober 2017 1. bölümde {hoober17a}. 7 mm (orta) ve 12 mm (köşe) değerleri Hoober 2017 3. bölümde {hoober17c}. 'Üst ve alt kenarlar yanlardan çok daha kötü' ifadesi Hoober'ın 2013 Kasım yazısında {hoober13b}. 120 milyon dokunuş Henze ve arkadaşlarının 2011 çalışmasından {henze}: bir telefon oyunuyla 91.731 kurulumdan 120.626.225 dokunuş toplandı. Isı haritasını bu sayılarla biz çizdik. Yan kenarlar için kaynak kesin bir mm değeri vermiyor, bu yüzden oraya sayı yazmadık.",
),
dict(
 title="Where users look on a web page",
 visual="attention_chart",
 caption="Data: Fessenden, Nielsen Norman Group, 2018 {fessenden}, eye-tracking study on desktop screens (1920×1080). The phone conclusion is our interpretation.",
 bullets=[
  (0, 'In a 2018 eye-tracking study, people spent 57 % of their time on the first screen and only 17 % on the second {fessenden}.'),
  (0, 'People scroll more than in 2010, but the top still gets the most attention {fessenden}.'),
  (0, 'The study used desktop screens. A phone screen is smaller, so we think the most important content should be at the top.'),
 ],
 script=_S[7]["en"],
 sources=["{fessenden} Fessenden (NN/g, 2018): 57 % of page-viewing time above the fold; second screenful 17 %; 81 % in the first three screenfuls; 2010: 80 % above the fold. The study used 1920×1080 desktop screens.",
          "The phone conclusion is our own interpretation."],
 tr="%57, %17 ve %81 değerleri Nielsen Norman Group'un 2018 göz izleme (eye-tracking) çalışmasından {fessenden}; 2010'daki değer %80. Grafikteki 'Rest of page' dilimi %26 = 100 − 57 − 17. Önemli: çalışma masaüstü ekranlarla yapıldı. Telefona uyarlamayı biz yapıyoruz; hoca sorarsa bunu açıkça söyleyin.",
),
]

QA = [
    ("What is the difference between UI and UX?",
     "UI means user interface. It is what we see, touch and hear: screens, buttons and sounds. UX means user experience. It is the whole experience with the product. A good UI is one part of a good UX."),
    ("Where do users tap most on a phone screen?",
     "Steven Hoober found that people prefer to look at and touch the centre of the screen, and they are most accurate there. About 7 millimetres is enough in the centre. The corners are the least accurate area, about 12 mm."),
    ("Why do you say 4 chunks and not 7?",
     "Miller's seven plus or minus two is from 1956. Nelson Cowan reviewed newer research in 2001 and found that the limit is about four chunks. We show both numbers on the slide."),
    ("Is the 57 percent figure valid for phones?",
     "The Nielsen Norman Group study used desktop screens. We use it as a general pattern: the top of the page gets the most attention. A phone shows even less on the first screen."),
    ("What is the squint test?",
     "You half close your eyes and look at the screen. The things you can still see are at the top of the visual hierarchy. It is described in Kelley Gordon's article for the Nielsen Norman Group."),
    ("Many apps have the main button at the bottom. Is that wrong?",
     "No. A bottom button can work well if it is big and away from the corners. Hoober's data is about how accurately people tap."),
    ("Was the 17 millisecond study done with mobile apps?",
     "No. It used screenshots of real websites. We think the same effect applies to app screens, but the study itself did not test apps."),
]


def _resolve():
    import re
    global REFERENCES, ORDER
    order = []

    def scan(t):
        for k in re.findall(r"\{(\w+)\}", t):
            if k not in order:
                order.append(k)
    for d in SLIDES:
        for _, t in d["bullets"]:
            scan(t)
        scan(d["caption"])
    for d in SLIDES:
        for x in d["sources"] + [d["tr"]]:
            scan(x)
    missing = [k for k in REFERENCES if k not in order]
    assert not missing, f"references never cited: {missing}"
    num = {k: i for i, k in enumerate(order, 1)}
    fix = lambda t: re.sub(r"\{(\w+)\}", lambda m: f"[{num[m.group(1)]}]", t)
    for d in SLIDES:
        d["bullets"] = [(l, fix(t)) for l, t in d["bullets"]]
        for key in ("caption", "tr", "script"):
            d[key] = fix(d[key])
        d["sources"] = [fix(x) for x in d["sources"]]
    ORDER = order
    REFERENCES = [REFERENCES[k] for k in order]


_resolve()
