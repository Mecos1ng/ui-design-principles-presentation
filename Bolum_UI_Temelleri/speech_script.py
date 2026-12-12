# -*- coding: utf-8 -*-
"""Slide-by-slide speech for the UI basics part, in English and Turkish.

One entry per slide of UI_Basics_Part.pptx (slides 1-8; the two reference
slides are not spoken). Used by build_ui_basics.py (speaker notes),
build_speech_doc.py (Konusma_Metni.docx) and the coach site (../index.html).
"""

SPEECH = [
dict(
 slide=1, en_title="Cover", tr_title="Kapak",
 tip="Gülümse, sınıfa bak, konuyu ve adını söyle. Acele etme.",
 en="""Hi everyone I am Mustafa Emir. Our topic today is user interface design principles for mobile applications and I will start with the basics.""",
 tr="""Herkese merhaba, ben Mustafa Emir. Bugünkü konumuz mobil uygulamalar için kullanıcı arayüzü tasarım ilkeleri ve ben temellerden başlayacağım.""",
),
dict(
 slide=2, en_title="Outline of this part", tr_title="Bu bölümün planı",
 tip="Bu slaytta kısa kal. Üç konuyu sayarken parmağınla 1, 2, 3 say. Sanzhar ve Ege'nin bölümlerini söylerken slayttaki 2. ve 3. kutuyu elinle göster.",
 en="""My part has three steps. First, what a user interface, or UI. Second, why simple screens are easier to use. And third, how a good screen guides our eyes and our fingers. After me, Sanzhar will talk about clear screens: grouping, consistency and feedback. Then Ege will talk about making apps safe for everyone: preventing errors, using colour well, and accessibility.""",
 tr="""Benim bölümüm üç adımdan oluşuyor. Birincisi, kullanıcı arayüzünün, yani UI'ın ne olduğu. İkincisi, sade ekranların neden daha kolay kullanıldığı. Üçüncüsü, iyi bir ekranın gözümüzü ve parmaklarımızı nasıl yönlendirdiği. Benden sonra Sanzhar net ekranlardan bahsedecek: gruplama, tutarlılık ve geri bildirim. Ardından Ege, uygulamaları herkes için güvenli hale getirmekten bahsedecek: hataları önlemek, rengi doğru kullanmak ve erişilebilirlik.""",
),
dict(
 slide=3, en_title="What is a user interface?", tr_title="Kullanıcı arayüzü nedir?",
 tip="Şema kendiliğinden gelir; sayfa numarasının sağındaki mor sayaca bak. 0s: konuşmaya başla, 'Let me show you with my phone' derken telefonu cebinden çıkar ve kumanda sayfasını aç. 7s: SARI butona bas (User kutusu ve UX elipsi gelir). 14s: MAVİ butona bas (UI kutusu, 1 sn sonra App and data ve dönüş okları gelir). Sunumdaki şema 7. ve 14. saniyede kendiliğinden gelir; butona basma cümlelerine o saniyelerde yetişmek için ilk kısmı hızlı söyle. Sonra telefonu bırak, elinle kutuları göster.",
 en="""So, what is a user interface? Let me show you with my phone. First, I will press the yellow button you see at the top, and part of the diagram will appear. This yellow button activated the diagrams. Then I will press the blue button you see at the bottom, and the unfinished UI process will be complete. In the middle is the user interface, and behind it, the app and its data. In fact, this is what we call a UI: the user taps a button on the screen, something happens in the background, and the result is shown back to the user.

A standard definition says that a UI is the physical or logical way people interact with a system. On a phone, the physical part is the screen we touch. The logical part is what we see on it: the menus, icons and buttons. For example, when we order food in an app, the menu and the "Order" button are both part of the UI. And the UX is the whole experience with the product.""",
 tr="""Peki, kullanıcı arayüzü nedir? Size telefonumla göstereyim. İlk olarak bu gördüğünüz üstteki sarı butona basacağım ve şemanın bir kısmı görünecek. Bu sarı buton, şemaları aktif hale getirdi. Ardından bu gördüğünüz alttaki mavi butona basacağım ve yarım kalan UI süreci tamamlanacak. Ortada kullanıcı arayüzü, onun arkasında da uygulama ve verileri var. Aslında UI dediğimiz şey budur: kullanıcının ekrandaki butona tıklaması, arka planda bir şeylerin olması ve sonucun kullanıcıya yansıtılması.

Standart bir tanıma göre UI, insanların bir sistemle etkileşim kurduğu fiziksel veya mantıksal yoldur. Bir telefonda fiziksel kısım, dokunduğumuz ekrandır. Mantıksal kısım ise üzerinde gördüklerimizdir: menüler, ikonlar ve butonlar. Örneğin bir uygulamadan yemek sipariş ederken menü de "Sipariş ver" butonu da UI'ın parçasıdır. UX ise ürünle yaşanan deneyimin tamamıdır.""",
),
dict(
 slide=4, en_title="Cognitive load and our small memory", tr_title="Bilişsel yük ve küçük hafızamız",
 tip="Önce 7 ve 4 daireyi, sonra alttaki iki telefon numarasını göster.",
 en="""Now, why do simple screens matter? The answer is cognitive load: how hard our brain works when we use an app. A confusing screen adds extra work, and good design can remove it.

Our short-term memory is also small. We can keep only about four to seven things in mind at once. Look at the phone number on the slide. Eleven digits in a row are hard to remember, but four small groups are easy. Good apps do the same: they show information in small groups.""",
 tr="""Peki sade ekranlar neden önemli? Cevap bilişsel yük: bir uygulamayı kullanırken beynimizin ne kadar çalıştığı. Karışık bir ekran fazladan iş ekler ve iyi bir tasarım bunu kaldırabilir.

Kısa süreli hafızamız da küçüktür. Aynı anda aklımızda yalnızca yaklaşık dört ile yedi şey tutabiliriz. Slayttaki telefon numarasına bakın. Art arda on bir rakamı hatırlamak zordur, ama dört küçük grubu hatırlamak kolaydır. İyi uygulamalar da aynısını yapar: bilgiyi küçük gruplar hâlinde gösterir.""",
),
dict(
 slide=5, en_title="Simple screens are faster to use", tr_title="Sade ekranlar daha hızlı kullanılır",
 tip="'Look at the two screens' derken önce soldaki kalabalık ekranı, sonra sağdaki sade ekranı göster.",
 en="""So, we should show less. In one study, people judged a website in under a tenth of a second and liked simple, familiar pages most. On a small phone screen, this matters even more.

Hick's Law tells us why: more choices make us slower. Look at the two screens. The first one has nine buttons, and we don't know where to start. The second one has one big button, so the next step is easy to see.""",
 tr="""Yani daha az göstermeliyiz. Bir çalışmada insanlar bir web sitesini saniyenin onda birinden kısa sürede değerlendirdi ve en çok sade, tanıdık sayfaları beğendi. Küçük bir telefon ekranında bu daha da önemli.

Hick Yasası bunun nedenini söyler: seçenekler arttıkça yavaşlarız. İki ekrana bakın. Birincisinde dokuz buton var ve nereden başlayacağımızı bilmiyoruz. İkincisinde tek bir büyük buton var, bu yüzden bir sonraki adım kolayca görülüyor.""",
),
dict(
 slide=6, en_title="Visual hierarchy guides the eye", tr_title="Görsel hiyerarşi gözü yönlendirir",
 tip="Telefondaki 1, 2, 3 numaralarını sırayla göster. Göz kısma testini sınıfla birlikte yap.",
 en="""A simple screen is a good start, but we also need to guide the eye. This is visual hierarchy: the order in which we read a screen. It has three rules. Big things look more important. Strong contrast catches our eye. And things that are close together look like one group.

On this screen, we read the big title first, then we see the purple button, and the small details come last. Try this test: close your eyes a little. The things you can still see are the most important ones. That was the eye.""",
 tr="""Sade bir ekran iyi bir başlangıç, ama gözü yönlendirmemiz de gerekir. Bu görsel hiyerarşidir: bir ekranı okuduğumuz sıra. Üç kuralı var. Büyük şeyler daha önemli görünür. Güçlü kontrast gözümüzü çeker. Birbirine yakın şeyler de tek bir grup gibi görünür.

Bu ekranda önce büyük başlığı okuyoruz, sonra mor butonu görüyoruz ve küçük detaylar en sona kalıyor. Şu testi deneyin: gözlerinizi biraz kısın. Hâlâ görebildiğiniz şeyler en önemli olanlardır. Göz kısmı buydu.""",
),
dict(
 slide=7, en_title="Where users tap best and worst", tr_title="Kullanıcılar en iyi ve en kötü nereye dokunuyor",
 tip="Isı haritasında önce yeşil ortayı, sonra kırmızı köşeleri göster.",
 en="""But on a phone, we also use our fingers, so where do people really tap? Almost half of people use their phone with only one hand.

On this map, the centre is where people tap most accurately. In the centre, a button of about seven millimetres is enough, but in the corners a button needs about twelve millimetres. So the main buttons should be in the middle, away from the corners. For example, in a shopping app, the \"Buy\" button should be big and easy to reach, not small in a corner. If a button is hard to tap, people miss it and get frustrated.""",
 tr="""Ama telefonda parmaklarımızı da kullanırız; peki insanlar gerçekte nereye dokunuyor? İnsanların neredeyse yarısı telefonunu tek elle kullanıyor.

Bu haritada en isabetli dokunuşların yapıldığı yer orta. Ortada yaklaşık yedi milimetrelik bir buton yeterli, ama köşelerde yaklaşık on iki milimetre gerekiyor. Bu yüzden ana butonlar köşelerden uzakta, ortada olmalı. Örneğin bir alışveriş uygulamasında \"Satın al\" butonu köşede küçük değil, büyük ve kolay ulaşılır olmalı. Bir butona dokunmak zorsa insanlar ıskalar ve sinirlenir.""",
),
dict(
 slide=8, en_title="Questions", tr_title="Sorular",
 tip="Üç fikri söylerken slayttaki 1, 2, 3 kutularını göster. Teşekkür et ve bekle. Soru gelmezse 'UI ile UX farkı' sorusunu kendin hatırlatabilirsin.",
 en="""To sum up my part: keep the screen simple, guide the eye, and put important things where people look and tap. Thank you for listening. I am happy to answer your questions.""",
 tr="""Bölümümü özetlersem: ekranı sade tutun, gözü yönlendirin ve önemli şeyleri insanların baktığı ve dokunduğu yere koyun. Dinlediğiniz için teşekkürler. Sorularınızı memnuniyetle yanıtlarım.""",
),
]

# Part 1 of the team talk ends with a handover instead of questions (used by export_to_site.py).
HANDOVER = dict(
 en_title="Closing and handover", tr_title="Kapanış ve söz devri",
 tip="Üç fikri özetle, sonra 2. konuşmacıya dön ve elinle göster. Sorular 3. part'tan sonra alınacak.",
 en="""To sum up my part: keep the screen simple, guide the eye, and put important things where people look and tap. Thank you. Now Sanzhar will continue by talking about clear screens and grouping.""",
 tr="""Bölümümü özetlersem: ekranı sade tutun, gözü yönlendirin ve önemli şeyleri insanların baktığı ve dokunduğu yere koyun. Teşekkürler. Şimdi Sanzhar, net ekranlardan ve gruplamadan bahsederek devam edecek."""
)

def words(lang="en"):
    import re
    return sum(len(re.findall(r"\S+", s[lang])) for s in SPEECH)


if __name__ == "__main__":
    n = words()
    print(n, "English words ~", round(n / 120, 1), "min at 120 words/min")
