# -*- coding: utf-8 -*-
"""Slide-by-slide speech for the UI basics part, in English and Turkish.

One entry per slide of UI_Basics_Part.pptx (slides 1-9; the two reference
slides are not spoken). Used by build_ui_basics.py (speaker notes),
build_speech_doc.py (Konusma_Metni.docx) and the coach site (../index.html).
"""

SPEECH = [
dict(
 slide=1, en_title="Cover", tr_title="Kapak",
 tip="Gülümse, sınıfa bak ve adını söyle. Acele etme.",
 en="""Hello everyone. My name is [Your Name]. My part is about the basics of user interface design.""",
 tr="""Herkese merhaba. Benim adım [Adın]. Benim bölümüm kullanıcı arayüzü tasarımının temelleri hakkında.""",
),
dict(
 slide=2, en_title="Outline of this part", tr_title="Bu bölümün planı",
 tip="Bu slaytta kısa kal. Sadece üç konuyu say.",
 en="""I have three topics. First, what a user interface, or UI, is. Second, why simple screens are easier to use. Third, how a screen guides our eyes and fingers.""",
 tr="""Üç konum var. Birincisi, kullanıcı arayüzünün, yani UI'ın ne olduğu. İkincisi, sade ekranların neden daha kolay kullanıldığı. Üçüncüsü, bir ekranın gözümüzü ve parmağımızı nasıl yönlendirdiği.""",
),
dict(
 slide=3, en_title="What is a user interface?", tr_title="Kullanıcı arayüzü nedir?",
 tip="'Physical' derken diyagramdaki telefona, 'logical' derken ekrandaki menülere işaret et.",
 en="""The National Institute of Standards and Technology, or NIST, is a standards institute in the United States. NIST says that a user interface is the physical or logical way people interact with a system. On a phone, the screen is the physical part. The menus and icons on the screen are the logical part.

UX means user experience. It is the whole experience with a product, and the UI is only one part of it.""",
 tr="""ABD Ulusal Standartlar ve Teknoloji Enstitüsü, yani NIST, Amerika'da bir standart kurumudur. NIST'e göre kullanıcı arayüzü, insanların bir sistemle etkileşim kurduğu fiziksel veya mantıksal yoldur. Bir telefonda ekran fiziksel kısımdır. Ekrandaki menüler ve ikonlar ise mantıksal kısımdır.

UX, kullanıcı deneyimi demektir. Bir ürünle yaşanan deneyimin tamamıdır ve UI bunun sadece bir parçasıdır.""",
),
dict(
 slide=4, en_title="Cognitive load and our small memory", tr_title="Bilişsel yük ve küçük hafızamız",
 tip="Telefon numarası örneğinde grafiğin altındaki iki numarayı göster.",
 en="""Now, cognitive load. This means how hard our brain works when we use an app. The task itself needs some work, but a confusing screen adds extra work, and designers can remove it.

Our short-term memory is also small. In 1956, Miller said we can keep about seven things in mind. In 2001, Cowan said the real number is closer to four. Look at the phone number on the slide. Eleven digits in a row are hard to remember, but four small groups are easy.""",
 tr="""Şimdi bilişsel yük. Bu, bir uygulamayı kullanırken beynimizin ne kadar çalıştığı demektir. Görevin kendisi biraz çaba ister, ama karışık bir ekran fazladan iş ekler ve tasarımcılar bunu kaldırabilir.

Kısa süreli hafızamız da küçüktür. 1956'da Miller, aklımızda yaklaşık yedi şey tutabildiğimizi söyledi. 2001'de Cowan gerçek sayının dörde daha yakın olduğunu söyledi. Slayttaki telefon numarasına bakın. Art arda on bir rakamı hatırlamak zordur, ama dört küçük grubu hatırlamak kolaydır.""",
),
dict(
 slide=5, en_title="Simple screens are faster to use", tr_title="Sade ekranlar daha hızlı kullanılır",
 tip="'Look at the two screens' derken önce soldaki kalabalık ekranı, sonra sağdaki sade ekranı göster.",
 en="""So how can we make the work easier? We can show less. In 2012, researchers from Google and the University of Basel showed websites to people very quickly. People decided in less than a tenth of a second if a page looked busy, and they liked simple and familiar pages the most.

Hick's Law tells us that more choices make us slower. Look at the two screens. The first one has nine buttons, and we don't know where to start. The second one has one big button, so the next step is easy to see.""",
 tr="""Peki işi nasıl kolaylaştırabiliriz? Daha az şey gösterebiliriz. 2012'de Google ve Basel Üniversitesi'nden araştırmacılar insanlara web sitelerini çok kısa süre gösterdi. İnsanlar bir sayfanın kalabalık görünüp görünmediğine saniyenin onda birinden kısa sürede karar verdi ve en çok sade ve tanıdık sayfaları beğendi.

Hick Yasası bize seçenekler arttıkça yavaşladığımızı söyler. İki ekrana bakın. Birincisinde dokuz buton var ve nereden başlayacağımızı bilmiyoruz. İkincisinde tek bir büyük buton var, bu yüzden bir sonraki adım kolayca görülüyor.""",
),
dict(
 slide=6, en_title="Visual hierarchy guides the eye", tr_title="Görsel hiyerarşi gözü yönlendirir",
 tip="Telefondaki 1, 2, 3 numaralarını sırayla göster. Göz kısma testini sınıfla birlikte yap.",
 en="""My next topic is visual hierarchy. This is the order in which our eyes read a screen. Kelley Gordon from the Nielsen Norman Group gives three simple rules. We see strong contrast first. Big things look more important. And things that are close together look like one group.

On this screen, we read the big title first, then we see the blue button, and the small details come last. Here is an easy test. Close your eyes a little. The things you can still see are the most important ones.""",
 tr="""Sıradaki konum görsel hiyerarşi. Bu, gözümüzün bir ekranı okuduğu sıradır. Nielsen Norman Group'tan Kelley Gordon üç basit kural veriyor. Önce güçlü kontrastı görürüz. Büyük şeyler daha önemli görünür. Birbirine yakın şeyler de tek bir grup gibi görünür.

Bu ekranda önce büyük başlığı okuyoruz, sonra mavi butonu görüyoruz ve küçük detaylar en sona kalıyor. Kolay bir test var. Gözlerinizi biraz kısın. Hâlâ görebildiğiniz şeyler en önemli olanlardır.""",
),
dict(
 slide=7, en_title="Where users tap best and worst", tr_title="Kullanıcılar en iyi ve en kötü nereye dokunuyor",
 tip="Isı haritasında önce yeşil ortayı, sonra kırmızı köşeleri göster.",
 en="""Now, where do people really tap? Steven Hoober made more than one thousand three hundred observations of people using their phones. Almost half of the people who touched the screen used only one hand.

Look at the map of the screen. People like the centre most, and they tap most accurately there. In the centre, a button of seven millimetres is enough, but in the corners it needs about twelve. So the main buttons should be in the middle, away from the corners.""",
 tr="""Peki insanlar gerçekte nereye dokunuyor? Steven Hoober, telefonlarını kullanan insanlar üzerinde bin üç yüzden fazla gözlem yaptı. Ekrana dokunanların neredeyse yarısı tek elini kullanıyordu.

Ekranın haritasına bakın. İnsanlar en çok ortayı seviyor ve en isabetli dokunuşları da orada yapıyor. Ortada yedi milimetrelik bir buton yeterli, ama köşelerde yaklaşık on iki milimetre gerekiyor. Bu yüzden ana butonlar köşelerden uzakta, ortada olmalı.""",
),
dict(
 slide=8, en_title="Where users look on a web page", tr_title="Kullanıcılar bir web sayfasında nereye bakıyor",
 tip="%57'lik büyük çubuğu göster. 'Computer screens' derken yavaşla, bu önemli bir not.",
 en="""Finally, where do people look? In 2018, the Nielsen Norman Group followed people's eyes while they read web pages. People spent fifty-seven percent of their time on the first screen, and only seventeen percent on the second.

This study used computer screens. A phone screen is even smaller, so we think the most important information should be at the top.""",
 tr="""Son olarak, insanlar nereye bakıyor? 2018'de Nielsen Norman Group, insanlar web sayfalarını okurken gözlerini takip etti. İnsanlar zamanlarının yüzde elli yedisini ilk ekranda, sadece yüzde on yedisini ikinci ekranda geçirdi.

Bu çalışmada bilgisayar ekranları kullanıldı. Telefon ekranı daha da küçük, bu yüzden bizce en önemli bilgi en üstte olmalı.""",
),
dict(
 slide=9, en_title="Questions", tr_title="Sorular",
 tip="Teşekkür et ve bekle. Soru gelmezse 'UI ile UX farkı' sorusunu kendin hatırlatabilirsin.",
 en="""So, keep the screen simple, guide the eye, and put important things where people look and tap. Thank you for listening. Do you have any questions?""",
 tr="""Yani ekranı sade tutun, gözü yönlendirin ve önemli şeyleri insanların baktığı ve dokunduğu yere koyun. Dinlediğiniz için teşekkürler. Sorunuz var mı?""",
),
]


def words(lang="en"):
    import re
    return sum(len(re.findall(r"\S+", s[lang])) for s in SPEECH)


if __name__ == "__main__":
    n = words()
    print(n, "English words ~", round(n / 120, 1), "min at 120 words/min")
