# -*- coding: utf-8 -*-
"""Turkish version of ui_basics_content.py (same slides, same visuals,
same references). Used by:  python build_ui_basics.py <template> <out> tr

Citation numbers follow the English deck, so [n] means the same source in
both decks. The reference list itself stays in English (IEEE style).
"""
from speech_script import SPEECH as _S
import re

import ui_basics_content as EN

SUBTITLE = "Mobil Uygulamalar için Kullanıcı Arayüzü Tasarımı"
TITLE = "Kullanıcı arayüzü (UI) nedir? Sadelik, bilişsel yük ve görsel hiyerarşi"

COVER_NOTE = ("Bu bölüm UI'ın temellerini anlatıyor: UI nedir, sadelik, bilişsel yük ve görsel hiyerarşi. "
              "'" + SUBTITLE + "' konusunun ayrı bir parçasıdır. Bu, İngilizce sunumun Türkçe çevirisidir.")

OUTLINE = [
    (0, "Kullanıcı arayüzü nedir?"),
    (0, "Bilişsel yük ve küçük hafızamız"),
    (0, "Sade ekranlar daha hızlı kullanılır"),
    (0, "Görsel hiyerarşi gözü yönlendirir"),
    (0, "Kullanıcılar nereye dokunuyor ve nereye bakıyor"),
]

_TR = [
dict(
 title="Kullanıcı arayüzü nedir?",
 caption="Tanım: NIST Bilgisayar Güvenliği Kaynak Merkezi (CSRC) Sözlüğü {nist}. Diyagram: kendi çizimimiz.",
 bullets=[
  'ABD Ulusal Standartlar ve Teknoloji Enstitüsü (NIST), kullanıcı arayüzünü (UI) insanların bir sistemle etkileşim kurduğu fiziksel veya mantıksal araç olarak tanımlar {nist}.',
  'Telefonda ekran fiziksel kısımdır, ekrandaki menüler ve ikonlar ise mantıksal kısımdır.',
  'Kullanıcı deneyimi (UX) bir ürünle yaşanan deneyimin tamamıdır ve UI bunun bir parçasıdır.',
 ],
 script=_S[2]["tr"],
),
dict(
 title="Bilişsel yük ve küçük hafızamız",
 caption="Veri: Miller, 1956 {miller}; Cowan, 2001 {cowan}. Telefon numarası örneği bize ait.",
 bullets=[
  'Bilişsel yük, bir uygulamayı kullanmak için harcadığımız zihinsel çabadır {whitenton}.',
  'Görevin kendisi biraz çaba ister, ama karışık bir ekran tasarımcının kaldırabileceği fazladan bir çaba ekler {whitenton}.',
  "Miller aklımızda yaklaşık 7 şey tutabildiğimizi söyledi {miller}, ama Cowan bu sınırın 4'e daha yakın olduğunu buldu {cowan}.",
 ],
 script=_S[3]["tr"],
),
dict(
 title="Sade ekranlar daha hızlı kullanılır",
 caption="Veri: Tuch vd., 2012 {tuch}; Hick, 1952 {hick}; öneriler: Whitenton, 2013 {whitenton}. Ekranlar: kendi çizimimiz.",
 bullets=[
  'İnsanlar bir web sitesinin ne kadar kalabalık olduğuna saniyenin onda birinden kısa sürede karar verir ve en çok sade, tanıdık düzenleri beğenir {tuch}.',
  'Seçenek arttıkça karar vermek uzar (Hick Yasası) {hick}.',
  'İyi bir uygulama insanların bildiği düzenleri kullanır ve bilgileri kullanıcı yerine hatırlar {whitenton}.',
 ],
 script=_S[4]["tr"],
),
dict(
 title="Görsel hiyerarşi gözü yönlendirir",
 caption="Tanım ve araçlar: Gordon, Nielsen Norman Group (NN/g), 2021 {gordon}. Ekran: kendi çizimimiz.",
 bullets=[
  'Görsel hiyerarşi, gözümüzün bir ekranı okuduğu sıradır {gordon}.',
  'Büyük şeyler daha önemli görünür, güçlü kontrast gözü çeker ve birbirine yakın şeyler tek grup gibi görünür {gordon}.',
  'Bir tasarımı test etmek için gözlerinizi kısın ve hâlâ neyin göründüğüne bakın {gordon}.',
 ],
 script=_S[5]["tr"],
),
dict(
 title="Kullanıcılar en iyi ve en kötü nereye dokunuyor",
 caption="Veri: Hoober, UXmatters, 2013 {hoober13b} ve 2017 {hoober17c}; Henze vd., 2011 {henze}. Şematik bölgeleri bu değerlerle biz çizdik, ölçülmüş bir ısı haritası değildir.",
 bullets=[
  'Ekrana dokunan insanların neredeyse yarısı (%49) tek elini kullandı {hoober13}.',
  'İnsanlar ekranın ortasını tercih eder {hoober17a}. Ortada 7 milimetrelik (mm) bir buton yeterlidir, köşelerde ise yaklaşık 12 mm gerekir {hoober17c}.',
  'Üst ve alt kenarlara dokunmak yanlardan daha zordur {hoober13b} ve hata oranı ekrandaki yere göre değişir {henze}. Bu yüzden ana butonlar ortada olmalıdır.',
 ],
 script=_S[6]["tr"],
),
dict(
 title="Kullanıcılar bir web sayfasında nereye bakıyor",
 caption="Veri: Fessenden, Nielsen Norman Group, 2018 {fessenden}, masaüstü ekranlarla (1920×1080) göz izleme çalışması. Telefon için çıkarım bizim yorumumuz.",
 bullets=[
  "2018'deki bir göz izleme çalışmasında insanlar zamanlarının %57'sini ilk ekranda, sadece %17'sini ikinci ekranda geçirdi {fessenden}.",
  "İnsanlar 2010'a göre daha çok kaydırıyor ama sayfanın üstü hâlâ en çok dikkati çekiyor {fessenden}.",
  'Çalışmada masaüstü ekranlar kullanıldı. Telefon ekranı daha küçük olduğu için bizce en önemli içerik en üstte olmalıdır.',
 ],
 script=_S[7]["tr"],
),
]

QA = [
    ("UI ile UX arasındaki fark nedir?",
     "UI, kullanıcı arayüzü demektir. Gördüğümüz, dokunduğumuz ve duyduğumuz şeylerdir: ekranlar, düğmeler ve sesler. UX, kullanıcı deneyimi demektir ve ürünle yaşanan deneyimin tamamıdır. İyi bir UI, iyi bir UX'in bir parçasıdır."),
    ("Kullanıcılar telefon ekranında en çok nereye dokunuyor?",
     "Steven Hoober'a göre insanlar ekranın ortasına bakmayı ve oraya dokunmayı tercih ediyor ve en isabetli oldukları yer de orası. Ortada yaklaşık 7 milimetre yetiyor. Köşeler en az isabetli yer, orada yaklaşık 12 milimetre gerekiyor."),
    ("Neden 7 değil de 4 parça diyorsunuz?",
     "Miller'ın yedi artı eksi iki değeri 1956'dan. Nelson Cowan 2001'de yeni araştırmaları inceledi ve sınırın yaklaşık dört parça olduğunu buldu. Slaytta iki değeri de gösteriyoruz."),
    ("%57 değeri telefonlar için de geçerli mi?",
     "Nielsen Norman Group çalışması masaüstü ekranlarla yapıldı. Biz bunu genel bir eğilim olarak kullanıyoruz: sayfanın üstü en çok dikkati alıyor. Telefonda ilk ekran daha da az içerik gösteriyor."),
    ("Gözleri kısma testi (squint test) nedir?",
     "Gözlerinizi yarı kapatıp ekrana bakarsınız. Hâlâ görebildiğiniz şeyler görsel hiyerarşinin en üstündedir. Bu test Kelley Gordon'un Nielsen Norman Group yazısında anlatılıyor."),
    ("Birçok uygulamada ana buton altta. Bu yanlış mı?",
     "Hayır. Alttaki buton büyükse ve köşelerden uzaksa iyi çalışabilir. Hoober'ın verisi insanların ne kadar isabetli dokunduğuyla ilgili."),
    ("17 milisaniye çalışması mobil uygulamalarla mı yapıldı?",
     "Hayır. Gerçek web sitelerinin ekran görüntüleri kullanıldı. Aynı etkinin uygulama ekranlarında da olduğunu düşünüyoruz, ama çalışma uygulamaları test etmedi."),
]

# Text drawn inside the visuals (English text -> Turkish text)
LABELS = {
    # cover, outline, notes, end slides
    "Presenter:": "Sunan:",
    "Outline of this part": "Bu bölümün planı",
    # outline_cards, closing
    "The basics": "Temeller", "Simplicity": "Sadelik", "Visual hierarchy": "Görsel hiyerarşi",
    "Keep the screen simple": "Ekranı sade tut", "Guide the eye": "Gözü yönlendir",
    "Put key things where people look and tap": "Önemli şeyleri bakılan ve dokunulan yere koy",
    "SCRIPT": "KONUŞMA METNİ",
    "SOURCES FOR THIS SLIDE": "BU SLAYTIN KAYNAKLARI",
    "Summary and questions": "Özet ve sorular",
    "Thank you for listening!": "Dinlediğiniz için teşekkürler!",
    "Do you have any questions?": "Sorunuz var mı?",
    "Possible questions and short answers:": "Olası sorular ve kısa cevaplar:",
    "Q": "S", "A": "C",
    "References": "Kaynakça",
    "References (cont.)": "Kaynakça (devamı)",
    # ui_diagram
    "User": "Kullanıcı",
    "«actor»": "«aktör»", "«boundary»": "«sınır»", "«system»": "«sistem»",
    "sees": "görür", "touches, types, speaks": "dokunur, yazar, konuşur", "listens and feels": "duyar ve hisseder",
    "User interface (UI)": "Kullanıcı arayüzü (UI)", "physical: screen, buttons": "fiziksel: ekran, tuşlar",
    "logical: menus, icons, text": "mantıksal: menü, ikon, yazı", "sound and vibration": "ses ve titreşim",
    "App and data": "Uygulama ve veri", "processes the input": "girdiyi işler", "stores the data": "veriyi saklar",
    "returns a result": "sonucu döndürür",
    "input": "girdi", "output": "çıktı", "request": "istek", "response": "yanıt",
    "User experience (UX)\nthe whole experience": "Kullanıcı deneyimi (UX)\ndeneyimin tamamı",
    "UI\none part of it": "UI\nbir parçası",
    # memory_chart
    "How many items can we keep in mind?": "Aklımızda kaç şey tutabiliriz?",
    "7 ± 2 items": "7 ± 2 şey",
    "about 4 chunks": "yaklaşık 4 parça",
    "Grouping makes a phone number easier to remember": "Gruplamak, telefon numarasını hatırlamayı kolaylaştırır",
    "11 separate digits": "11 ayrı rakam",
    "4 chunks, easier": "4 parça, daha kolay",
    "Filled: typical limit. Empty: top of the range (5–9 and 3–5).": "Dolu: tipik sınır. Boş: aralığın üstü (5–9 ve 3–5).",
    # before_after
    "9 choices": "9 seçenek", "slower decision": "daha yavaş karar",
    "1 main action": "1 ana işlem", "faster decision": "daha hızlı karar",
    "Book": "Bilet", "Hotels": "Oteller", "Offers": "Fırsat", "Cars": "Araçlar", "Map": "Harita",
    "Tips": "İpucu", "Help": "Yardım", "News": "Haber", "Login": "Giriş",
    "Where to?": "Nereye?",
    "Istanbul → Ankara": "İstanbul → Ankara",
    "Fri, 4 Dec · 1 adult": "Cum, 4 Ara · 1 kişi",
    "Search trips": "Sefer ara",
    "More options": "Diğer seçenekler",
    # hierarchy_phone
    "Your trip to Ankara": "Ankara yolculuğunuz",
    "Fri, 4 Dec · 09:30": "Cum, 4 Ara · 09:30",
    "Seat 12A · Bus 214": "Koltuk 12A · Otobüs 214",
    "Arrival 14:10": "Varış 14:10",
    "Pay now": "Şimdi öde",
    "Size": "Boyut", "the biggest text is read first": "en büyük yazı ilk okunur",
    "Contrast": "Kontrast", "the only bright colour stands out": "tek canlı renk öne çıkar",
    "Grouping": "Gruplama", "related details sit in one card": "ilgili detaylar tek kartta durur",
    # touch_heatmap
    "7 mm\n\nmost\npreferred,\nmost\naccurate": "7 mm\n\nen çok\ntercih\nedilen,\nen\nisabetli",
    "Centre, about 7 mm": "Orta, yaklaşık 7 mm",
    "preferred, most accurate": "tercih edilen, en isabetli",
    "Sides": "Yanlar", "less accurate than the centre": "ortadan daha az isabetli",
    "Top and bottom edges": "Üst ve alt kenarlar", "10–12 mm between buttons": "butonlar arası 10–12 mm", "10–12 mm\napart": "10–12 mm\naralık", "Size and spacing for accurate taps": "Doğru dokunuş için boyut ve aralık",
    "Corners, about 12 mm": "Köşeler, yaklaşık 12 mm", "least accurate area": "en az isabetli bölge",
    "side": "yan",
    # attention_chart
    "57 %": "%57", "17 %": "%17", "26 %": "%26",
    "1st screen": "1. ekran", "2nd screen": "2. ekran", "Rest of page": "Sayfanın geri kalanı",
    "Share of viewing time (2018)": "Bakma süresinin payı (2018)",
    "Share of viewing time on a page (2018)": "Sayfada bakma süresinin dağılımı (2018)",
    "81 % of the time was on the first three screens.\nIn 2010 the first screen got 80 %.": "Zamanın %81'i ilk üç ekranda geçti.\n2010'da ilk ekran %80 alıyordu.",
}

# ---- build SLIDES from the English slides (same visuals and sources) ----
_num = {k: i for i, k in enumerate(EN.ORDER, 1)}
_fix = lambda t: re.sub(r"\{(\w+)\}", lambda m: f"[{_num[m.group(1)]}]", t)

SLIDES = []
for en, tr in zip(EN.SLIDES, _TR):
    d = dict(en)
    d["title"] = tr["title"]
    d["caption"] = _fix(tr["caption"])
    d["bullets"] = [(0, _fix(b)) for b in tr["bullets"]]
    d["script"] = tr["script"]
    SLIDES.append(d)

REFERENCES = EN.REFERENCES
