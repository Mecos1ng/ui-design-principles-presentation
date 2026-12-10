# Kaynak Rehberi – What is a user interface (UI)? Simplicity, cognitive load and visual hierarchy

Bu dosya ayrı (bağımsız) bölümün kaynak rehberidir: What is UI, sadelik ve bilişsel yük, görsel hiyerarşi.
Önceki 3 konuşmacılı desteden (`../Mobile_UI_Design_Presentation.pptx`) ayrıdır; o desteye dokunulmadı.
Tüm slayt metinleri kaynaklardan kendi cümlelerimizle yazıldı. Köşeli parantezdeki numaralar ([1], [2] …) References slaytındaki numaralardır.
Her slaytın sağındaki görselin altında da kaynağı yazıyor ("Data: …" / "Source: …"). Grafikler ve ısı haritası kaynaktaki sayılarla bizim tarafımızdan çizildi; kaynakların kendi resimleri kopyalanmadı.

Konuşma süresi: 473 kelime ≈ 3.9 dk (~120 kelime/dk).

## Slayt slayt kaynaklar

### Slayt 3 – What is a user interface?

Tanım NIST'in (ABD Ulusal Standartlar ve Teknoloji Enstitüsü) çevrimiçi sözlüğünden alındı [1]. 'Fiziksel kısım ekran ve tuşlar, mantıksal kısım ekrana çizilen menü, ikon ve yazılar' açıklaması bizim, tanımı somutlaştırmak için ekledik. Diyagram ve UI/UX farkı da bizim açıklamamız. Hoca sorarsa: 'Tanım NIST sözlüğünden, örnekleri biz verdik.'

**Görselin altındaki kaynak satırı:** Definition: NIST Computer Security Resource Center (CSRC) Glossary [1]. Diagram: our own illustration.

**Kaynak detayı:**

- [1] NIST CSRC Glossary, term 'user interface (UI)': 'The physical or logical means by which users interact with a system, device or process' (source cited there: NIST SP 800-152).
- The physical/logical examples, the diagram and the UI/UX sentence are our own explanation of the definition.

**Slayttaki maddeler:**

- The National Institute of Standards and Technology (NIST) defines a user interface (UI) as the physical or logical means by which people interact with a system [1].
- On a phone, the screen is the physical part, and the menus and icons on it are the logical part.
- User experience (UX) is the whole experience with a product, and the UI is one part of it.

**Konuşma metni (İngilizce):**

> So, what is a user interface? A standard definition is short: it is the physical or logical way people interact with a system. On a phone, the physical part is the screen we touch. The logical part is what we see on it: the menus, icons and buttons.
> UX means user experience. It is the whole experience with a product, and the UI is the part of it that we see and touch.

### Slayt 4 – Cognitive load and our small memory

Bilişsel yük tanımı Nielsen Norman Group yazısından [2]. Yazı iki tür yükten bahsediyor: görevin kendi yükü (intrinsic) ve kötü arayüzün eklediği gereksiz yük (extraneous). Tasarımcı ikincisini kaldırabilir. 7±2 değeri Miller'ın 1956 makalesinde [3], 'yaklaşık 4 parça' değeri Cowan'ın 2001 makalesinde [4]. Görseldeki daireler bu iki değeri gösteriyor (Miller: 7, aralık 5–9; Cowan: 4, aralık 3–5). Telefon numarası örneği bizim.

**Görselin altındaki kaynak satırı:** Data: Miller, 1956 [3]; Cowan, 2001 [4]. Phone-number example: our own.

**Kaynak detayı:**

- [2] Whitenton (NN/g, 2013): cognitive load = 'the amount of mental resources that is required to operate the system'; intrinsic load (the task) vs. extraneous load (the interface), which designers should eliminate or minimise.
- [3] Miller (1956): span of immediate memory about seven, plus or minus two.
- [4] Cowan (2001): central capacity limit of about four chunks.
- Phone-number example: our own.

**Slayttaki maddeler:**

- Cognitive load is the mental effort we need to use an app [2].
- The task itself needs some effort, but a confusing screen adds extra effort that designers can remove [2].
- Miller said we can hold about 7 items in mind [3], but Cowan later found that the limit is closer to 4 [4].

**Konuşma metni (İngilizce):**

> Now, why do simple screens matter? The answer is cognitive load: how hard our brain works when we use an app. A confusing screen adds extra work, and good design can remove it.
> Our short-term memory is also small. We can keep only about four to seven things in mind at once. Look at the phone number on the slide. Eleven digits in a row are hard to remember, but four small groups are easy. Good apps do the same: they show information in small groups.

### Slayt 5 – Simple screens are faster to use

17–50 milisaniye bilgisi Tuch ve arkadaşlarının 2012 makalesinden [5]; çalışmayı Basel Üniversitesi ve Google araştırmacıları yaptı ve 119 gerçek web sitesinin ekran görüntüsünü kullandı. 'Sade ve alışılmış düzendeki sayfalar en çok beğenildi' sonucu da aynı makalede. Not: çalışma web siteleriyle yapıldı, biz bunu telefon ekranına uyguluyoruz. Hick Yasası 1952 makalesinden [6]. 'Bilinen düzenleri kullan' ve 'işi uygulamaya bırak' önerileri NN/g yazısından [2]. Önce/sonra ekranları bizim çizimimiz, gerçek bir uygulama değil.

**Görselin altındaki kaynak satırı:** Data: Tuch et al., 2012 [5]; Hick, 1952 [6]; tips: Whitenton, 2013 [2]. Screens: our own illustration.

**Kaynak detayı:**

- [5] Tuch et al. (2012): 119 website screenshots; effects of visual complexity on aesthetic ratings within 50 ms (study 1) and 17 ms (study 2); low complexity + high prototypicality rated as highly appealing.
- [6] Hick (1952): decision time grows with the number of choices.
- [2] Whitenton (NN/g, 2013): 'Build on existing mental models' and 'Offload tasks'.
- The before/after screens and the address example: our own.

**Slayttaki maddeler:**

- People judge how busy a website looks in less than a tenth of a second, and they like simple, familiar layouts most [5].
- More choices make decisions slower (Hick's Law) [6].
- A good app uses layouts people know and remembers things for the user [2].

**Konuşma metni (İngilizce):**

> So, we should show less. In one study, people judged a website in less than a tenth of a second, and they liked simple, familiar pages the most.
> Hick's Law tells us why: more choices make us slower. Look at the two screens. The first one has nine buttons, and we don't know where to start. The second one has one big button, so the next step is easy to see.

### Slayt 6 – Visual hierarchy guides the eye

Görsel hiyerarşi tanımı, üç araç (renk ve kontrast, boyut, gruplama), 'en fazla 3 yazı boyutu' kuralı ve gözleri kısma testi (squint test) Kelley Gordon'un NN/g yazısından [7]. Sağdaki numaralı telefon ekranı bizim çizimimiz: 1 en büyük yazı, 2 tek canlı renk, 3 tek kartta toplanmış detaylar.

**Görselin altındaki kaynak satırı:** Definition and tools: Gordon, Nielsen Norman Group (NN/g), 2021 [7]. Screen: our own illustration.

**Kaynak detayı:**

- [7] Gordon (NN/g, 2021): definition ('the eye is guided to consume each design element in the order of intended importance'); sections Color and Contrast, Scale ('no more than 3 sizes'), Grouping (proximity, common regions) and Squint Test.
- The numbered phone screen: our own illustration.

**Slayttaki maddeler:**

- Visual hierarchy is the order in which our eyes read a screen [7].
- Big things look more important, strong contrast catches the eye, and things close together look like one group [7].
- To test a design, half close your eyes and see what is still visible [7].

**Konuşma metni (İngilizce):**

> A simple screen is a good start, but we also need to guide the eye. This is visual hierarchy: the order in which we read a screen. It has three rules. Big things look more important. Strong contrast catches our eye. And things that are close together look like one group.
> On this screen, we read the big title first, then we see the purple button, and the small details come last. Try this test: close your eyes a little. The things you can still see are the most important ones.

### Slayt 7 – Where users tap best and worst

Kullanıcının en rahat ve en isabetli dokunduğu yer ekranın ORTASI; en az isabetli olduğu yerler KÖŞELER ve üst/alt kenarlar. %49 tek el bilgisi Hoober'ın 2013 gözleminden [8]: 1.333 gözlem, ekrana dokunan 780 kişi. 'Ortaya bakmayı ve dokunmayı tercih ediyorlar' cümlesi Hoober 2017 1. bölümde [9]. 7 mm (orta) ve 12 mm (köşe) değerleri Hoober 2017 3. bölümde [10]. 'Üst ve alt kenarlar yanlardan çok daha kötü' ifadesi Hoober'ın 2013 Kasım yazısında [11]. 120 milyon dokunuş Henze ve arkadaşlarının 2011 çalışmasından [12]: bir telefon oyunuyla 91.731 kurulumdan 120.626.225 dokunuş toplandı. Isı haritasını bu sayılarla biz çizdik. Yan kenarlar için kaynak kesin bir mm değeri vermiyor, bu yüzden oraya sayı yazmadık.

**Görselin altındaki kaynak satırı:** Data: Hoober, UXmatters, 2013 [11] and 2017 [10]; Henze et al., 2011 [12]. Schematic zones drawn by us from these values, not a measured heat map.

**Kaynak detayı:**

- [8] Hoober (2013): 1,333 observations; of 780 people touching the screen, 49 % one-handed, 36 % cradled, 15 % two-handed.
- [9] Hoober (2017, part 1): 'They prefer to view and touch the center of the screen.'
- [10] Hoober (2017, part 3): accuracy varies from 7 mm at the centre to 12 mm at the corners; carrying a bag in one hand can make far-corner accuracy 'over 30mm'; main actions in the 'middle half to two-thirds of the screen'; secondary actions along the top and bottom edges.
- [11] Hoober (2013b): 'the top and bottom edges are much worse than the sides'; spacing between elements at the top and bottom edges 'should be 10–12 mm'.
- [12] Henze, Rukzio and Boll (2011): 91,731 installations, 120,626,225 touch events; error rates for different target sizes and screen locations.
- Zone drawing: our own schematic of the values above, not a measured heat map.

**Slayttaki maddeler:**

- Almost half of the people who touched their screen (49 %) used one hand [8].
- People prefer the centre of the screen [9], where a 7 millimetre (mm) button is enough, while corners need about 12 mm [10].
- The top and bottom edges are harder to tap than the sides [11], and error rates change with screen position [12]. So main buttons belong in the middle.

**Konuşma metni (İngilizce):**

> That was the eye. But on a phone, we also use our fingers, so where do people really tap? Almost half of people use their phone with only one hand.
> On this map, the centre is where people tap most accurately. In the centre, a button of about seven millimetres is enough, but in the corners a button needs about twelve millimetres. So the main buttons should be in the middle, away from the corners.

### Slayt 8 – Where users look on a web page

%57, %17 ve %81 değerleri Nielsen Norman Group'un 2018 göz izleme (eye-tracking) çalışmasından [13]; 2010'daki değer %80. Grafikteki 'Rest of page' dilimi %26 = 100 − 57 − 17. Önemli: çalışma masaüstü ekranlarla yapıldı. Telefona uyarlamayı biz yapıyoruz; hoca sorarsa bunu açıkça söyleyin.

**Görselin altındaki kaynak satırı:** Data: Fessenden, Nielsen Norman Group, 2018 [13], eye-tracking study on desktop screens (1920×1080). The phone conclusion is our interpretation.

**Kaynak detayı:**

- [13] Fessenden (NN/g, 2018): 57 % of page-viewing time above the fold; second screenful 17 %; 81 % in the first three screenfuls; 2010: 80 % above the fold. The study used 1920×1080 desktop screens.
- The phone conclusion is our own interpretation.

**Slayttaki maddeler:**

- In a 2018 eye-tracking study, people spent 57 % of their time on the first screen and only 17 % on the second [13].
- People scroll more than in 2010, but the top still gets the most attention [13].
- The study used desktop screens. A phone screen is smaller, so we think the most important content should be at the top.

**Konuşma metni (İngilizce):**

> We know where people tap. Finally, where do they look? One eye-tracking study looked at web pages. People spent fifty-seven percent of their time on the first screen, before they scrolled. The second screen got only seventeen percent.
> That study used computer screens, but we think the lesson is even more important for mobile apps. A phone screen is much smaller, so the most important information should be near the top, where people see it without scrolling.

## Olası sorular ve cevaplar

- **What is the difference between UI and UX?**  
  UI means user interface. It is what we see, touch and hear: screens, buttons and sounds. UX means user experience. It is the whole experience with the product. A good UI is one part of a good UX.
- **Where do users tap most on a phone screen?**  
  Steven Hoober found that people prefer to look at and touch the centre of the screen, and they are most accurate there. About 7 millimetres is enough in the centre. The corners are the least accurate area, about 12 mm.
- **Why do you say 4 chunks and not 7?**  
  Miller's seven plus or minus two is from 1956. Nelson Cowan reviewed newer research in 2001 and found that the limit is about four chunks. We show both numbers on the slide.
- **Is the 57 percent figure valid for phones?**  
  The Nielsen Norman Group study used desktop screens. We use it as a general pattern: the top of the page gets the most attention. A phone shows even less on the first screen.
- **What is the squint test?**  
  You half close your eyes and look at the screen. The things you can still see are at the top of the visual hierarchy. It is described in Kelley Gordon's article for the Nielsen Norman Group.
- **Many apps have the main button at the bottom. Is that wrong?**  
  No. A bottom button can work well if it is big and away from the corners. Hoober's data is about how accurately people tap.
- **Was the 17 millisecond study done with mobile apps?**  
  No. It used screenshots of real websites. We think the same effect applies to app screens, but the study itself did not test apps.

## References (IEEE)

1. [1] National Institute of Standards and Technology (NIST), "User interface (UI)," Computer Security Resource Center (CSRC) Glossary (source: NIST Special Publication (SP) 800-152). Accessed: Nov. 28, 2026. [Online]. Available: https://csrc.nist.gov/glossary/term/ui
2. [2] K. Whitenton, "Minimize cognitive load to maximize usability," Nielsen Norman Group, Dec. 22, 2013. Accessed: Nov. 28, 2026. [Online]. Available: https://www.nngroup.com/articles/minimize-cognitive-load/
3. [3] G. A. Miller, "The magical number seven, plus or minus two: Some limits on our capacity for processing information," Psychol. Rev., vol. 63, no. 2, pp. 81–97, 1956, doi: 10.1037/h0043158.
4. [4] N. Cowan, "The magical number 4 in short-term memory: A reconsideration of mental storage capacity," Behav. Brain Sci., vol. 24, no. 1, pp. 87–114, 2001, doi: 10.1017/S0140525X01003922.
5. [5] A. N. Tuch, E. E. Presslaber, M. Stöcklin, K. Opwis, and J. A. Bargas-Avila, "The role of visual complexity and prototypicality regarding first impression of websites: Working towards understanding aesthetic judgments," Int. J. Human-Comput. Stud., vol. 70, no. 11, pp. 794–811, 2012, doi: 10.1016/j.ijhcs.2012.06.003.
6. [6] W. E. Hick, "On the rate of gain of information," Quart. J. Exp. Psychol., vol. 4, no. 1, pp. 11–26, 1952, doi: 10.1080/17470215208416600.
7. [7] K. Gordon, "Visual hierarchy in UX: Definition," Nielsen Norman Group, Jan. 17, 2021. Accessed: Nov. 28, 2026. [Online]. Available: https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
8. [8] S. Hoober, "How do users really hold mobile devices?," UXmatters, Feb. 18, 2013. Accessed: Nov. 28, 2026. [Online]. Available: https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php
9. [9] S. Hoober, "Design for fingers, touch, and people, part 1," UXmatters, Mar. 6, 2017. Accessed: Nov. 28, 2026. [Online]. Available: https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php
10. [10] S. Hoober, "Design for fingers, touch, and people, part 3," UXmatters, Jul. 10, 2017. Accessed: Nov. 28, 2026. [Online]. Available: https://www.uxmatters.com/mt/archives/2017/07/design-for-fingers-touch-and-people-part-3.php
11. [11] S. Hoober, "Design for fingers and thumbs instead of touch," UXmatters, Nov. 11, 2013. Accessed: Nov. 28, 2026. [Online]. Available: https://www.uxmatters.com/mt/archives/2013/11/design-for-fingers-and-thumbs-instead-of-touch.php
12. [12] N. Henze, E. Rukzio, and S. Boll, "100,000,000 taps: Analysis and improvement of touch performance in the large," in Proc. 13th Int. Conf. Human-Comput. Interact. Mobile Devices Services (MobileHCI '11), Stockholm, Sweden, 2011, pp. 133–142, doi: 10.1145/2037373.2037395.
13. [13] T. Fessenden, "Scrolling and attention," Nielsen Norman Group, Apr. 15, 2018. Accessed: Nov. 28, 2026. [Online]. Available: https://www.nngroup.com/articles/scrolling-and-attention/
