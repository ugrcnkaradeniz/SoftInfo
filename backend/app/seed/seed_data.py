"""Run with: python -m app.seed.seed_data"""

from sqlalchemy import select

from app.core.database import Base, SessionLocal, engine
from app.models.interview_question import InterviewQuestion, QuestionDifficulty
from app.models.topic import Topic, TopicCategory

TOPICS = [
    {
        "category": TopicCategory.ISTQB,
        "slug": "sdlc-nedir",
        "order_index": 1,
        "title_tr": "SDLC (Yazılım Geliştirme Yaşam Döngüsü) Nedir?",
        "title_en": "What is SDLC (Software Development Life Cycle)?",
        "summary_tr": "Bir yazılımın fikir aşamasından bakım aşamasına kadar geçirdiği aşamaların tümü.",
        "summary_en": "The full set of phases a software product goes through from idea to maintenance.",
        "content_tr": (
            "SDLC (Yazılım Geliştirme Yaşam Döngüsü), bir yazılımın fikir aşamasından bakıma kadar "
            "geçirdiği aşamaların bütünüdür. Temel aşamalar ve her birinde yapılanlar şöyledir:\n\n"
            "1. Gereksinim Analizi: Müşteri ve kullanıcı ihtiyaçları toplanır, netleştirilir ve "
            "'ne yapılacağı' belgelenir; test ekibi bu aşamada da gereksinimlerin test edilebilir ve "
            "net olup olmadığını kontrol eder.\n\n"
            "2. Tasarım: Sistem mimarisi, veritabanı yapısı ve arayüzler tasarlanır; test uzmanları "
            "bu aşamada test senaryolarının temelini oluşturacak test koşullarını çıkarmaya başlayabilir.\n\n"
            "3. Geliştirme (Kodlama): Yazılımcılar tasarıma göre kodu yazar; genellikle unit testler "
            "de bu aşamada geliştirici tarafından yazılır.\n\n"
            "4. Test: Yazılan kod; fonksiyonel, entegrasyon, sistem ve kabul testleri gibi farklı "
            "seviyelerde doğrulanır, bulunan hatalar raporlanıp düzeltilir.\n\n"
            "5. Dağıtım (Deployment): Test edilip onaylanan yazılım, canlı (production) ortama "
            "veya kullanıcıya sunulur.\n\n"
            "6. Bakım (Maintenance): Yayınlanan yazılımda ortaya çıkan hatalar düzeltilir, küçük "
            "iyileştirmeler ve ortam değişikliklerine uyum sağlanır; bu aşamada da regresyon testi "
            "kritik önem taşır.\n\n"
            "Şelale (Waterfall), V-Model, Agile/Scrum ve DevOps gibi farklı SDLC modelleri bu "
            "aşamaları farklı sırada/şekilde uygular. Test ekipleri için önemli olan nokta, testin "
            "sadece 'geliştirme bitince başlayan' bir aşama değil, gereksinim analizinden itibaren "
            "tüm sürece dahil edilmesi gerektiğidir (Shift-Left Testing)."
        ),
        "content_en": (
            "SDLC (Software Development Life Cycle) is the full set of phases a software product "
            "goes through from idea to maintenance. The main phases, explained individually, are:\n\n"
            "1. Requirements Analysis: Customer and user needs are gathered and clarified into a "
            "document of 'what' will be built; testers also check here whether requirements are "
            "clear and testable.\n\n"
            "2. Design: System architecture, database structure and interfaces are designed; testers "
            "can start deriving the test conditions that will later become test cases.\n\n"
            "3. Development (Coding): Developers write the code according to the design; unit tests "
            "are usually written by developers during this phase as well.\n\n"
            "4. Testing: The code is verified at different levels — functional, integration, system "
            "and acceptance testing — and any defects found are reported and fixed.\n\n"
            "5. Deployment: Software that has been tested and approved is released to production or "
            "to end users.\n\n"
            "6. Maintenance: Defects found after release are fixed, small improvements are made, and "
            "the software is adapted to environment changes; regression testing is critical in this "
            "phase.\n\n"
            "Different SDLC models — Waterfall, V-Model, Agile/Scrum, DevOps — apply these phases in "
            "different orders or styles. The key idea for test professionals is that testing should "
            "not start only after development is done — it should be involved from the requirements "
            "phase onward (Shift-Left Testing)."
        ),
        "real_world_example_tr": (
            "Bir e-ticaret şirketinde Scrum kullanan bir ekipte, her sprint planlamasında test "
            "mühendisleri de gereksinimleri tartışmaya katılır; böylece 'kabul kriterleri' net olmayan "
            "bir user story sprint'e alınmadan önce yakalanır."
        ),
        "real_world_example_en": (
            "At an e-commerce company using Scrum, test engineers join sprint planning discussions "
            "from the start, so a user story with unclear acceptance criteria gets caught before it "
            "even enters the sprint."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-nedir-temel-prensipler",
        "order_index": 2,
        "title_tr": "Test Nedir? Yazılım Testinin 7 Temel Prensibi",
        "title_en": "What is Testing? The 7 Fundamental Principles",
        "summary_tr": "ISTQB'ye göre testin amacı ve testi yönlendiren 7 temel prensip.",
        "summary_en": "The purpose of testing and the 7 fundamental principles that guide it, per ISTQB.",
        "content_tr": (
            "Test, bir yazılımın beklentileri karşılayıp karşılamadığını değerlendirmek ve hataları "
            "erken bulmak için yapılan sistematik bir faaliyettir. ISTQB'nin 7 temel prensibi ve her "
            "birinin anlamı şöyledir:\n\n"
            "1. Test hataların varlığını gösterir, yokluğunu değil: Testler yazılımda hata bulunduğunu "
            "kanıtlayabilir, ancak hiç hata kalmadığını asla ispatlayamaz; test hata bulamasa bile "
            "yazılımın kusursuz olduğu anlamına gelmez, sadece bulunan test koşullarında hata "
            "görülmediği anlamına gelir.\n\n"
            "2. Kapsamlı (%100) test imkânsızdır: Girdi, çıktı ve yol kombinasyonlarının sayısı çoğu "
            "sistemde pratik olarak sonsuzdur; bu yüzden risk analizi ve önceliklendirme kullanılarak "
            "hangi senaryoların test edileceğine karar verilir.\n\n"
            "3. Erken test yapmak zaman ve para kazandırır: Bir hata gereksinim veya tasarım "
            "aşamasında bulunursa düzeltmesi çok ucuzdur; aynı hata üretime kadar fark edilmezse "
            "düzeltme maliyeti kat kat artar (Shift-Left Testing bu prensibe dayanır).\n\n"
            "4. Hatalar kümelenir (Pareto prensibi): Deneyimler gösteriyor ki hataların büyük "
            "çoğunluğu (yaklaşık %80'i) modüllerin küçük bir kısmında (yaklaşık %20'sinde) yoğunlaşır; "
            "bu nedenle geçmişte çok hata çıkan modüllere test efor'unun daha fazla ayrılması mantıklıdır.\n\n"
            "5. Pestisit paradoksu: Aynı test senaryoları defalarca tekrarlanırsa, yazılım o testlere "
            "karşı 'bağışıklık kazanır' ve testler yeni hata bulmaz hale gelir; bu yüzden test "
            "senaryolarının düzenli olarak gözden geçirilip güncellenmesi, yeni ve farklı testlerin "
            "eklenmesi gerekir.\n\n"
            "6. Test bağlama bağlıdır: Bir bankacılık uygulaması güvenlik ve doğruluğa odaklanarak, "
            "bir mobil oyun ise kullanıcı deneyimi ve performansa odaklanarak farklı şekilde test "
            "edilir; test yaklaşımı, tekniği ve yoğunluğu test edilen sistemin bağlamına göre seçilmelidir.\n\n"
            "7. Hata yokluğu yanılgısı: Yazılım teknik olarak hatasız çalışsa bile, kullanıcının "
            "gerçek ihtiyacını karşılamıyorsa ya da kullanılabilir değilse yine de başarısız sayılır; "
            "bu yüzden test sadece 'hata bulmak' değil, doğru ürünün geliştirildiğinden emin olmakla da ilgilidir."
        ),
        "content_en": (
            "Testing is a systematic activity to evaluate whether software meets expectations and to "
            "find defects early. ISTQB's 7 principles, each explained individually, are:\n\n"
            "1. Testing shows the presence of defects, not their absence: Tests can prove that bugs "
            "exist, but they can never prove that no bugs remain; even if testing finds nothing, that "
            "only means no defects were found under the conditions tested.\n\n"
            "2. Exhaustive testing is impossible: The number of possible input, output and path "
            "combinations is practically infinite for most systems, so risk analysis and prioritization "
            "are used to decide which scenarios actually get tested.\n\n"
            "3. Early testing saves time and money: A defect found during requirements or design is "
            "cheap to fix; the same defect found after release costs far more to fix (this is the "
            "basis of Shift-Left Testing).\n\n"
            "4. Defects cluster (Pareto principle): Experience shows that most defects (roughly 80%) "
            "tend to concentrate in a small number of modules (roughly 20%), so it makes sense to "
            "focus more test effort on modules that have historically been defect-prone.\n\n"
            "5. Pesticide paradox: If the same test cases are repeated over and over, the software "
            "becomes 'immune' to them and they stop finding new defects; test cases need to be "
            "regularly reviewed, updated, and supplemented with new and different tests.\n\n"
            "6. Testing is context dependent: A banking application is tested with a focus on "
            "security and correctness, while a mobile game is tested with a focus on user experience "
            "and performance; the testing approach, techniques and intensity should match the context "
            "of the system under test.\n\n"
            "7. Absence-of-errors fallacy: Even if software works technically without errors, it can "
            "still be considered a failure if it doesn't meet the user's real needs or isn't usable; "
            "testing is not only about finding defects but also about making sure the right product "
            "is being built."
        ),
        "real_world_example_tr": (
            "Bir QA ekibi, önceki sürümlerde en çok hatanın ödeme modülünde çıktığını fark edip "
            "(hata kümelenmesi), yeni sürümde test efor'unun büyük kısmını bilinçli olarak ödeme "
            "akışına ayırır."
        ),
        "real_world_example_en": (
            "A QA team notices that most defects in previous releases came from the payment module "
            "(defect clustering), so they deliberately allocate most of their test effort to the "
            "payment flow in the new release."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-seviyeleri",
        "order_index": 3,
        "title_tr": "Test Seviyeleri: Unit, Integration, System, Acceptance",
        "title_en": "Test Levels: Unit, Integration, System, Acceptance",
        "summary_tr": "Yazılımın farklı katmanlarında yapılan dört temel test seviyesi.",
        "summary_en": "The four fundamental test levels applied at different layers of software.",
        "content_tr": (
            "Yazılım farklı katmanlarda dört temel test seviyesinden geçer; her seviyenin amacı ve "
            "kapsamı farklıdır:\n\n"
            "1. Unit Test (Birim Testi): Tek bir fonksiyon veya metodun, diğer parçalardan izole "
            "şekilde doğru çalıştığının test edilmesidir; genellikle o kodu yazan geliştirici "
            "tarafından yazılır ve çalıştırılır.\n\n"
            "2. Integration Test (Entegrasyon Testi): Ayrı ayrı doğru çalışan modüllerin bir araya "
            "geldiğinde de birlikte doğru çalıştığının doğrulanmasıdır; modüller arası veri akışı ve "
            "arayüzlerdeki hatalar bu seviyede ortaya çıkar.\n\n"
            "3. System Test (Sistem Testi): Tüm sistemin, gerçek üretim ortamına yakın koşullarda "
            "uçtan uca test edilmesidir; fonksiyonel ve fonksiyonel olmayan (performans, güvenlik "
            "gibi) gereksinimlerin tamamı bu seviyede değerlendirilir.\n\n"
            "4. Acceptance Test (Kabul Testi): Sistemin, iş/kullanıcı gereksinimlerini gerçekten "
            "karşılayıp karşılamadığının, genellikle müşteri veya iş birimi tarafından doğrulanmasıdır "
            "(User Acceptance Testing - UAT); bu, yazılımın canlıya alınmadan önceki son onay adımıdır."
        ),
        "content_en": (
            "Software passes through four fundamental test levels at different layers; each level "
            "has its own goal and scope:\n\n"
            "1. Unit Test: Testing a single function or method in isolation from the rest of the "
            "system; it is usually written and run by the developer who wrote that piece of code.\n\n"
            "2. Integration Test: Verifying that modules which work correctly on their own also work "
            "correctly when combined; defects in data flow and interfaces between modules surface at "
            "this level.\n\n"
            "3. System Test: End-to-end testing of the entire system in an environment close to "
            "production; both functional and non-functional requirements (performance, security, "
            "etc.) are evaluated at this level.\n\n"
            "4. Acceptance Test: Verifying that the system truly meets business/user requirements, "
            "usually validated by the customer or business side (User Acceptance Testing - UAT); this "
            "is the final sign-off step before the software goes live."
        ),
        "real_world_example_tr": (
            "Bir bankacılık uygulamasında geliştirici 'faiz hesaplama' fonksiyonuna unit test yazar, "
            "QA ekibi 'hesap açma + faiz hesaplama + bildirim gönderme' modüllerinin birlikte çalışmasını "
            "integration test ile, ürün sahibi ise nihai UAT'ta gerçek senaryolarla sistemi onaylar."
        ),
        "real_world_example_en": (
            "In a banking app, a developer unit-tests the 'interest calculation' function, QA runs an "
            "integration test to confirm 'account creation + interest calculation + notification' work "
            "together, and the product owner signs off in UAT with real-world scenarios."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "black-box-test-tasarim-teknikleri",
        "order_index": 4,
        "title_tr": "Black-Box Test Tasarım Teknikleri",
        "title_en": "Black-Box Test Design Techniques",
        "summary_tr": "Denklik Sınıfları ve Sınır Değer Analizi ile daha az testle daha çok hata bulma.",
        "summary_en": "Equivalence Partitioning and Boundary Value Analysis to find more bugs with fewer tests.",
        "content_tr": (
            "Black-box test tasarımında girdi/çıktı davranışına odaklanan iki temel teknik vardır:\n\n"
            "1. Equivalence Partitioning (Denklik Sınıfları): Girdileri, sistemin aynı şekilde "
            "davranması beklenen gruplara (sınıflara) ayırıp, her sınıftan yalnızca bir temsilci "
            "değer test ederek tüm sınıfı temsil etmiş sayılır; bu, gereksiz tekrar eden testleri "
            "elimine eder.\n\n"
            "2. Boundary Value Analysis (Sınır Değer Analizi): Hataların büyük çoğunluğunun sınır "
            "değerlerde (bir aralığın minimumu, maksimumu, min-1 ve max+1 gibi) ortaya çıktığı "
            "gözlemine dayanır; bu yüzden denklik sınıflarının sınırlarındaki değerler özellikle "
            "test edilir.\n\n"
            "Bu iki teknik genellikle birlikte kullanılır: önce denklik sınıfları belirlenir, sonra "
            "her sınıfın sınırındaki değerler sınır değer analiziyle test edilir; böylece test sayısı "
            "azalırken hata bulma olasılığı artar."
        ),
        "content_en": (
            "Black-box test design relies on two fundamental techniques focused on input/output "
            "behavior:\n\n"
            "1. Equivalence Partitioning: Dividing inputs into groups (partitions) expected to be "
            "handled the same way by the system, then testing only one representative value from "
            "each partition; this eliminates redundant, repetitive tests.\n\n"
            "2. Boundary Value Analysis: Based on the observation that most defects occur at boundary "
            "values (the minimum, maximum, min-1 and max+1 of a range); these boundary points of each "
            "equivalence partition are specifically tested.\n\n"
            "The two techniques are usually combined: equivalence partitions are identified first, "
            "then the boundaries of each partition are tested with boundary value analysis — reducing "
            "the number of test cases while increasing the chance of finding defects."
        ),
        "real_world_example_tr": (
            "Yaş girişi 18-65 arası kabul eden bir formda; 17, 18, 65, 66 değerleri sınır değer analizi "
            "ile test edilir, 5 ve 40 gibi değerler ise 'geçerli aralık' denklik sınıfını temsil eder."
        ),
        "real_world_example_en": (
            "For a form accepting ages 18-65, boundary value analysis tests 17, 18, 65, 66, while a "
            "value like 40 represents the 'valid range' equivalence class."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "defect-life-cycle",
        "order_index": 5,
        "title_tr": "Defect (Bug) Life Cycle Nedir?",
        "title_en": "What is the Defect (Bug) Life Cycle?",
        "summary_tr": "Bir hatanın bulunmasından kapanmasına kadar geçtiği durumlar.",
        "summary_en": "The states a defect goes through from discovery to closure.",
        "content_tr": (
            "Bir hata, bulunduğu andan kapatıldığı ana kadar birkaç durumdan (state) geçer; bu "
            "durumların anlamı şöyledir:\n\n"
            "1. New (Yeni): Hata yeni raporlanmıştır, henüz kimse tarafından incelenmemiştir.\n\n"
            "2. Assigned (Atandı): Hata incelenip geçerli bulunmuş ve düzeltmesi için bir "
            "geliştiriciye atanmıştır.\n\n"
            "3. Open (Açık): Geliştirici hata üzerinde aktif olarak çalışmaktadır.\n\n"
            "4. Fixed (Düzeltildi): Geliştirici düzeltmeyi tamamlamış ve test edilmek üzere test "
            "ekibine geri göndermiştir.\n\n"
            "5. Retest (Yeniden Test): Test uzmanı, düzeltmenin sorunu gerçekten çözüp çözmediğini "
            "doğrulamak için hatayı tekrar test eder.\n\n"
            "6. Verified/Closed (Doğrulandı/Kapatıldı): Düzeltme doğrulanmıştır ve hata kaydı "
            "kapatılır; eğer düzeltme sorunu çözmemişse hata 'Reopened' (Yeniden Açıldı) durumuna "
            "döner ve süreç tekrar başlar.\n\n"
            "Bunlara ek olarak 'Duplicate' (başka bir kayıtla aynı hata), 'Rejected' (incelendiğinde "
            "hata olarak kabul edilmeyen) ve 'Deferred' (geçerli ama sonraki bir sürüme ertelenen) "
            "gibi özel durumlar da kullanılır."
        ),
        "content_en": (
            "A defect passes through several states from the moment it is found until it is closed; "
            "these states mean the following:\n\n"
            "1. New: The defect has just been reported and has not yet been reviewed by anyone.\n\n"
            "2. Assigned: The defect has been reviewed, confirmed as valid, and assigned to a "
            "developer to fix.\n\n"
            "3. Open: The developer is actively working on the defect.\n\n"
            "4. Fixed: The developer has completed the fix and sent it back to the test team for "
            "verification.\n\n"
            "5. Retest: The tester re-tests the defect to confirm whether the fix actually resolved "
            "the issue.\n\n"
            "6. Verified/Closed: The fix has been confirmed and the defect record is closed; if the "
            "fix did not resolve the issue, the defect goes back to 'Reopened' and the cycle starts "
            "again.\n\n"
            "In addition, special states like 'Duplicate' (same as an existing report), 'Rejected' "
            "(not accepted as a valid defect after review) and 'Deferred' (valid but postponed to a "
            "later release) are also used."
        ),
        "real_world_example_tr": (
            "Bir test mühendisi giriş ekranında bulduğu hatayı Jira'da 'New' olarak açar, geliştiriciye "
            "atanır, düzeltme sonrası 'Retest' aşamasında tekrar test edilir; sorun devam ederse "
            "'Reopened' yapılır."
        ),
        "real_world_example_en": (
            "A test engineer logs a login-screen bug as 'New' in Jira, it gets assigned to a developer, "
            "after the fix it moves to 'Retest', and if the issue persists it's marked 'Reopened'."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-surec-aktiviteleri",
        "order_index": 6,
        "title_tr": "Test Süreci: 7 Temel Aktivite",
        "title_en": "The Test Process: 7 Core Activities",
        "summary_tr": "Test planlamadan test tamamlamaya kadar test sürecini oluşturan yedi aktivite grubu.",
        "summary_en": "The seven activity groups that make up the test process, from planning to completion.",
        "content_tr": (
            "ISTQB'ye göre test süreci yedi temel aktiviteden oluşur; her biri farklı bir amaca "
            "hizmet eder:\n\n"
            "1. Test Planlama: Test hedeflerinin, kapsamının ve yaklaşımın belirlendiği, gerekli "
            "kaynakların ve zaman çizelgesinin planlandığı aktivitedir.\n\n"
            "2. Test Gözetimi ve Kontrolü: Test ilerlemesinin sürekli izlendiği, planla gerçekleşen "
            "arasında sapma olduğunda düzeltici aksiyonların alındığı aktivitedir.\n\n"
            "3. Test Analizi: Gereksinimlerin incelenip 'neyin test edileceğine' karar verildiği ve "
            "somut test koşullarının çıkarıldığı aktivitedir.\n\n"
            "4. Test Tasarımı: Test koşullarından yola çıkarak somut test senaryolarının, test "
            "verilerinin ve beklenen sonuçların oluşturulduğu aktivitedir.\n\n"
            "5. Test Uyarlama (Implementation): Test senaryolarının çalıştırılabilir test "
            "prosedürlerine/paketlerine (test suite) dönüştürüldüğü, test ortamının kurulup hazır "
            "hale getirildiği aktivitedir.\n\n"
            "6. Test Koşumu (Execution): Test prosedürlerinin gerçekten çalıştırıldığı, sonuçların "
            "kaydedildiği ve beklenenle gerçekleşenin karşılaştırılarak hataların raporlandığı "
            "aktivitedir.\n\n"
            "7. Test Tamamlama: Bir test döngüsünün sonunda öğrenilenlerin kayıt altına alındığı, "
            "test malzemelerinin gelecekte kullanılmak üzere arşivlendiği ve bir özet raporun "
            "yazıldığı aktivitedir.\n\n"
            "Bu yedi aktivite katı bir sırayla değil, çoğunlukla birbiriyle örtüşen ve yinelenen "
            "(iteratif) bir şekilde yürütülür."
        ),
        "content_en": (
            "Per ISTQB, the test process consists of seven core activities, each serving a different "
            "purpose:\n\n"
            "1. Test Planning: Defining test objectives, scope and approach, and planning the "
            "necessary resources and schedule.\n\n"
            "2. Test Monitoring & Control: Continuously tracking test progress and taking corrective "
            "action whenever there is a deviation between the plan and actual progress.\n\n"
            "3. Test Analysis: Reviewing requirements to decide 'what' will be tested and deriving "
            "concrete test conditions from them.\n\n"
            "4. Test Design: Turning test conditions into concrete test cases, test data and expected "
            "results.\n\n"
            "5. Test Implementation: Turning test cases into executable test procedures/suites and "
            "setting up and preparing the test environment.\n\n"
            "6. Test Execution: Actually running the test procedures, recording the results, and "
            "reporting defects by comparing actual vs. expected outcomes.\n\n"
            "7. Test Completion: At the end of a test cycle, capturing lessons learned, archiving "
            "testware for future reuse, and writing a summary report.\n\n"
            "These seven activities aren't strictly sequential — they usually overlap and repeat "
            "iteratively."
        ),
        "real_world_example_tr": (
            "Bir sprint sonunda test tamamlama aktivitesi kapsamında ekip, hangi test senaryolarının "
            "gelecek sprintte otomatikleştirilmeye değer olduğunu not eder ve test ortamındaki tekrar "
            "eden bir sorunu retrospektife taşır."
        ),
        "real_world_example_en": (
            "At the end of a sprint, as part of test completion, the team notes which test cases are "
            "worth automating next sprint and raises a recurring test-environment issue in the "
            "retrospective."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-is-urunleri",
        "order_index": 7,
        "title_tr": "Test Çalışma Ürünleri (Test Work Products)",
        "title_en": "Test Work Products",
        "summary_tr": "Test sürecinin her aktivitesinde ortaya çıkan doküman ve çıktılar.",
        "summary_en": "The documents and outputs produced by each activity of the test process.",
        "content_tr": (
            "Test sürecinin her aktivitesi kendine özgü çalışma ürünleri (doküman/çıktı) üretir:\n\n"
            "1. Planlama aktivitesinin ürünleri: test planı ve risk kayıtları; hedefleri, kapsamı ve "
            "riskleri belgeler.\n\n"
            "2. Analiz aktivitesinin ürünü: test koşulları; gereksinimlerden türetilen 'nelerin test "
            "edileceği' listesidir.\n\n"
            "3. Tasarım aktivitesinin ürünleri: test senaryoları ve test verisi gereksinimleri; test "
            "koşullarının somut adımlara dönüştürülmüş halidir.\n\n"
            "4. Uyarlama aktivitesinin ürünleri: test prosedürleri, test paketleri (test suite) ve "
            "test koşum çizelgesi; hangi testin ne zaman, hangi sırayla çalıştırılacağını tanımlar.\n\n"
            "5. Koşum aktivitesinin ürünleri: test kayıtları (log) ve hata raporları; testlerin "
            "sonuçlarını ve bulunan sapmaları belgeler.\n\n"
            "6. Tamamlama aktivitesinin ürünleri: test özet raporu ve aksiyon maddeleri; sürecin "
            "genel değerlendirmesini ve gelecekteki iyileştirme önerilerini içerir.\n\n"
            "Gereksinim ↔ test koşulu ↔ test senaryosu arasındaki izlenebilirlik (traceability), bir "
            "gereksinim değiştiğinde veya test kapsamında bir boşluk oluştuğunda bunu erken görmeyi "
            "sağlar."
        ),
        "content_en": (
            "Each activity of the test process produces its own specific work products:\n\n"
            "1. Products of Planning: the test plan and risk register; document objectives, scope "
            "and risks.\n\n"
            "2. Product of Analysis: test conditions; the list of 'what' will be tested, derived from "
            "requirements.\n\n"
            "3. Products of Design: test cases and test data requirements; the concrete, step-by-step "
            "form of test conditions.\n\n"
            "4. Products of Implementation: test procedures, test suites and the test execution "
            "schedule; define which test runs when and in what order.\n\n"
            "5. Products of Execution: test logs and defect reports; document test results and any "
            "deviations found.\n\n"
            "6. Products of Completion: the test summary report and action items; capture an overall "
            "assessment and suggestions for future improvement.\n\n"
            "Traceability between requirement ↔ test condition ↔ test case helps spot coverage gaps "
            "early, especially when a requirement changes."
        ),
        "real_world_example_tr": (
            "Bir test yönetim aracında (ör. Xray/TestRail) her test senaryosu ilgili user story'e "
            "bağlanır; bir gereksinim değiştiğinde, hangi test senaryolarının etkilendiği tek "
            "tıkla görülebilir."
        ),
        "real_world_example_en": (
            "In a test management tool (e.g. Xray/TestRail), every test case is linked to its user "
            "story, so when a requirement changes, the affected test cases are visible with a single "
            "click."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-psikolojisi",
        "order_index": 8,
        "title_tr": "Testin Psikolojisi ve Doğrulama Yanlılığı",
        "title_en": "The Psychology of Testing and Confirmation Bias",
        "summary_tr": "Neden geliştiriciler kendi kodundaki hataları görmekte zorlanır ve bağımsızlık neden yardımcı olur.",
        "summary_en": "Why developers struggle to see bugs in their own code, and why independence helps.",
        "content_tr": (
            "İnsan zihni, kendi varsayımlarını doğrulayan bilgiyi arama eğilimindedir (doğrulama "
            "yanlılığı). Bir kodu yazan kişi, kodun 'doğru çalıştığına' dair zihinsel bir model "
            "kurduğu için, o modelin dışındaki senaryoları test etmekte zorlanır; bu yüzden farklı "
            "bir kişi (test uzmanı) tarafından yapılan bağımsız test, farklı türde hatalar bulma "
            "olasılığını artırır. İyi bir test uzmanının sahip olması gereken beş temel nitelik "
            "şunlardır:\n\n"
            "1. Merak (Curiosity): Sistemin neden bu şekilde davrandığını sorgulama ve 'ya şöyle "
            "olsaydı' diye düşünme eğilimidir; sıradan kullanıcıların denemeyeceği senaryoları akla "
            "getirir.\n\n"
            "2. Profesyonel Kötümserlik (Professional Pessimism): Bir şeyin çalıştığını varsaymak "
            "yerine 'nerede bozulabilir?' diye yaklaşmaktır; bu, hataları proaktif olarak aramayı "
            "sağlar.\n\n"
            "3. Eleştirel Göz (Critical Eye): Sunulan bilgiyi veya sonucu sorgulamadan kabul "
            "etmeyip, kanıtla doğrulama alışkanlığıdır.\n\n"
            "4. Detaylara Dikkat (Attention to Detail): Küçük tutarsızlıkları veya beklenmeyen "
            "davranışları fark edebilme yeteneğidir; birçok kritik hata görünüşte önemsiz "
            "ayrıntılarda gizlidir.\n\n"
            "5. İyi İletişim Becerisi: Bulunan hatayı, geliştiriciyi savunmaya geçirmeden, net ve "
            "yapıcı biçimde raporlayabilme becerisidir.\n\n"
            "Hata bulmak ve raporlamak kişisel bir eleştiri değildir; bu algının hem raporlayan hem "
            "de raporu alan tarafından anlaşılması takım ilişkilerini korur."
        ),
        "content_en": (
            "The human mind tends to seek information that confirms its own assumptions "
            "(confirmation bias). Someone who wrote a piece of code has already built a mental model "
            "of it 'working correctly', making it hard to test scenarios outside that model; this is "
            "why independent testing by a different person tends to find different kinds of defects. "
            "A good tester needs five key traits:\n\n"
            "1. Curiosity: The tendency to question why the system behaves a certain way and to ask "
            "'what if', surfacing scenarios ordinary users would never try.\n\n"
            "2. Professional Pessimism: Approaching the system with 'where could this break?' rather "
            "than assuming it works, which drives proactive defect-hunting.\n\n"
            "3. A Critical Eye: The habit of verifying claims and results with evidence instead of "
            "accepting them at face value.\n\n"
            "4. Attention to Detail: The ability to notice small inconsistencies or unexpected "
            "behavior, since many critical defects hide in seemingly minor details.\n\n"
            "5. Good Communication: The ability to report a defect clearly and constructively without "
            "putting the developer on the defensive.\n\n"
            "Finding and reporting defects is not a personal criticism — both the reporter and the "
            "recipient need to internalize that to keep team relationships healthy."
        ),
        "real_world_example_tr": (
            "Bir geliştirici, para transferi fonksiyonunu yazarken hep pozitif tutarlarla test eder "
            "çünkü zihninde 'kullanıcı negatif tutar girmez' varsayımı vardır; bağımsız bir test "
            "uzmanı ise tam da bu varsayımı sorgulayıp -100 TL girerek kritik bir hatayı ortaya çıkarır."
        ),
        "real_world_example_en": (
            "A developer writing a money-transfer function only tests with positive amounts because "
            "of an unconscious assumption that 'users won't enter a negative amount'; an independent "
            "tester questions exactly that assumption and finds a critical bug by entering -100."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-turleri",
        "order_index": 9,
        "title_tr": "Test Çeşitleri: Fonksiyonel, Fonksiyonel Olmayan, White-Box, Değişiklikle İlgili",
        "title_en": "Test Types: Functional, Non-Functional, White-Box, Change-Related",
        "summary_tr": "Her test seviyesinde uygulanabilen dört temel test çeşidi.",
        "summary_en": "The four fundamental test types applicable at every test level.",
        "content_tr": (
            "Her test seviyesinde (unit'ten kabul testine kadar) uygulanabilen dört temel test "
            "çeşidi vardır:\n\n"
            "1. Fonksiyonel Testler: Sistemin 'ne yaptığını', yani gereksinimlerde tanımlanan "
            "fonksiyonların doğru çalışıp çalışmadığını değerlendirir.\n\n"
            "2. Fonksiyonel Olmayan Testler: Sistemin işlevlerini 'ne kadar iyi' yaptığını ölçer "
            "(performans, kullanılabilirlik, güvenlik gibi ISO 25010 kalite özellikleri); erken ve "
            "sık yapılmazsa proje sonunda ciddi risklere yol açar.\n\n"
            "3. White-Box (Yapısal) Testler: Sistemin iç yapısına — kod, mimari, veri akışı — dayanır "
            "ve kodun hangi kısımlarının çalıştırıldığını (kapsam/coverage) değerlendirir.\n\n"
            "4. Değişiklikle İlgili Testler: İki alt türden oluşur — onaylama testi (confirmation "
            "testing), düzeltilen bir hatanın gerçekten çözüldüğünü doğrular; regresyon testi ise bir "
            "değişikliğin sistemin başka bir yerini bozmadığını doğrular.\n\n"
            "Bu dört çeşit birbirinin alternatifi değildir; genellikle aynı özellik farklı çeşitlerle "
            "birlikte test edilir."
        ),
        "content_en": (
            "There are four fundamental test types that apply at every test level, from unit to "
            "acceptance:\n\n"
            "1. Functional Tests: Evaluate 'what' the system does — whether the functions defined in "
            "requirements work correctly.\n\n"
            "2. Non-Functional Tests: Measure 'how well' the system performs its functions "
            "(performance, usability, security — the ISO 25010 quality characteristics); skipping "
            "these early leads to serious risk late in a project.\n\n"
            "3. White-Box (Structural) Tests: Based on the system's internal structure — code, "
            "architecture, data flow — and evaluate which parts of the code are actually exercised "
            "(coverage).\n\n"
            "4. Change-Related Tests: Made up of two sub-types — confirmation testing, which verifies "
            "a fixed defect is truly resolved, and regression testing, which verifies a change hasn't "
            "broken something else.\n\n"
            "These four types are not alternatives to each other; the same feature is usually tested "
            "with a combination of them."
        ),
        "real_world_example_tr": (
            "Bir bankacılık uygulamasında: faiz hesaplamasının doğruluğu fonksiyonel testle, aynı "
            "hesaplamanın CPU maliyeti fonksiyonel olmayan (performans) testle, hesaplama fonksiyonunun "
            "komut/karar kapsamı white-box testle, hata düzeltildikten sonra aynı senaryonun tekrar "
            "koşulması ise onaylama testiyle kontrol edilir."
        ),
        "real_world_example_en": (
            "In a banking app: interest calculation correctness is checked with a functional test, its "
            "CPU cost with a non-functional (performance) test, its statement/decision coverage with a "
            "white-box test, and re-running the same scenario after a fix is a confirmation test."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "bakim-testi",
        "order_index": 10,
        "title_tr": "Bakım Testleri (Maintenance Testing) ve Etki Analizi",
        "title_en": "Maintenance Testing and Impact Analysis",
        "summary_tr": "Canlıya alınmış bir sistemde yapılan değişikliklerin test edilmesi.",
        "summary_en": "Testing changes made to a system that's already live in production.",
        "content_tr": (
            "Bakım testleri, üretime alınmış bir sistemde yapılan değişiklikleri ve bu değişikliklerin "
            "etkilemediği düşünülen kısımları (regresyon riski) test eder. Bakımı tetikleyen beş "
            "durum şunlardır:\n\n"
            "1. Planlı İyileştirmeler: Yeni bir özellik eklemek veya mevcut bir özelliği geliştirmek "
            "amacıyla yapılan, önceden planlanmış değişikliklerdir.\n\n"
            "2. Acil Düzeltmeler (Hotfix): Üretimde ortaya çıkan kritik bir hatayı hızla çözmek için "
            "yapılan, genellikle test süresinin kısıtlı olduğu değişikliklerdir.\n\n"
            "3. Ortam Değişiklikleri: İşletim sistemi veya veritabanı yükseltmesi gibi, uygulama "
            "kodu değişmese bile sistemi etkileyebilecek altyapı güncellemeleridir.\n\n"
            "4. Üçüncü Parti Yazılım Güncellemeleri: Kullanılan bir kütüphane, API veya harici "
            "servisin güncellenmesi sonucu ortaya çıkan, entegrasyon noktalarının yeniden test "
            "edilmesini gerektiren değişikliklerdir.\n\n"
            "5. Sistemin Kullanımdan Kaldırılması (Retirement): Bir sistemin tamamen kapatılması "
            "durumunda, verilerin arşivlenmesi ve gerektiğinde geri yüklenebilmesi test edilmelidir.\n\n"
            "Etki analizi (impact analysis), bir değişikliğin hangi alanları etkileyebileceğini "
            "önceden belirleyip regresyon testinin kapsamını daraltmaya yardımcı olur; gereksinimler "
            "güncel değilse veya izlenebilirlik zayıfsa etki analizi zorlaşır."
        ),
        "content_en": (
            "Maintenance testing covers changes made to a live system as well as the parts assumed "
            "unaffected (regression risk). There are five triggers for maintenance:\n\n"
            "1. Planned Enhancements: Pre-planned changes made to add a new feature or improve an "
            "existing one.\n\n"
            "2. Emergency Fixes (Hotfixes): Changes made to quickly resolve a critical defect found "
            "in production, usually under tight time pressure with limited testing.\n\n"
            "3. Environment Changes: Infrastructure updates such as OS or database upgrades that can "
            "affect the system even without any change to the application code.\n\n"
            "4. Third-Party Software Updates: Changes triggered by an update to a library, API, or "
            "external service, requiring the integration points to be re-tested.\n\n"
            "5. System Retirement: When a system is fully decommissioned, data archiving and, where "
            "needed, data retrieval/restoration must be tested.\n\n"
            "Impact analysis identifies which areas a change might affect ahead of time, helping scope "
            "the regression test effort; it becomes harder when requirements are outdated or "
            "traceability is weak."
        ),
        "real_world_example_tr": (
            "Bir e-ticaret şirketi veritabanı sürümünü yükselttiğinde, doğrudan değişmeyen 'sipariş "
            "geçmişi' özelliğinin de bozulmadığını doğrulamak için etki analizine dayanan hedefli bir "
            "regresyon test paketi çalıştırılır."
        ),
        "real_world_example_en": (
            "When an e-commerce company upgrades its database version, an impact-analysis-driven "
            "regression suite is run to confirm the untouched 'order history' feature still works "
            "correctly."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "statik-test-temelleri",
        "order_index": 11,
        "title_tr": "Statik Test Nedir? Statik Testin Faydaları",
        "title_en": "What is Static Testing? Benefits of Static Testing",
        "summary_tr": "Kodu çalıştırmadan, doküman ve kodu doğrudan inceleyerek hata bulma.",
        "summary_en": "Finding defects by directly examining documents and code without executing them.",
        "content_tr": (
            "Statik testler, bir çalışma ürününü (gereksinim dokümanı, tasarım, kod, test senaryosu) "
            "çalıştırmadan doğrudan inceler; dinamik testler ise ürünü çalıştırmayı gerektirir. Statik "
            "testin dört temel faydası şunlardır:\n\n"
            "1. Erken ve Ucuz Hata Bulma: Hatalar kod çalıştırılmadan, hatta çoğu zaman kod "
            "yazılmadan önce bulunduğu için düzeltme maliyeti dinamik testten çok daha düşüktür.\n\n"
            "2. Dinamik Testin Bulamayacağı Hataları Yakalama: Gereksinimlerdeki boşluklar, tasarım "
            "kusurları, kullanılmayan değişkenler, güvenlik açıkları ve tutarsız arayüzler gibi "
            "hatalar, programı çalıştırarak değil doğrudan inceleyerek fark edilir.\n\n"
            "3. Paydaşlar Arası İletişimi Geliştirme: Bir review veya walkthrough toplantısı, "
            "geliştirici, test uzmanı ve iş analistinin aynı dokümanı farklı bakış açılarıyla "
            "tartışmasını sağlayarak ortak anlayışı güçlendirir.\n\n"
            "4. Geliştirme Sürecinde Verimliliği Artırma: Erken bulunan bir hata, ilerleyen "
            "aşamalarda tekrar tekrar ortaya çıkıp zaman kaybettirecek bir soruna dönüşmeden "
            "engellenmiş olur.\n\n"
            "Statik testler kod yazılmadan önce bile (gereksinim/tasarım aşamasında) uygulanabildiği "
            "için 'shift-left' yaklaşımının temel araçlarından biridir."
        ),
        "content_en": (
            "Static testing examines a work product (requirements doc, design, code, test case) "
            "directly without executing it; dynamic testing requires execution. Static testing has "
            "four key benefits:\n\n"
            "1. Finding Defects Earlier and More Cheaply: Defects are found without running the code "
            "— often even before code is written — so the cost of fixing them is much lower than with "
            "dynamic testing.\n\n"
            "2. Catching Defects Dynamic Testing Cannot: Requirement gaps, design flaws, unused "
            "variables, security vulnerabilities, and inconsistent interfaces are noticed by direct "
            "inspection rather than by running the program.\n\n"
            "3. Improving Communication Among Stakeholders: A review or walkthrough meeting lets "
            "developers, testers and business analysts discuss the same document from different "
            "perspectives, building shared understanding.\n\n"
            "4. Increasing Development Efficiency: A defect caught early is prevented from turning "
            "into a recurring, time-consuming problem later in the process.\n\n"
            "Since static testing can be applied even before code exists (at the requirements/design "
            "stage), it's a core tool of the 'shift-left' approach."
        ),
        "real_world_example_tr": (
            "Bir gereksinim dokümanı kodlama başlamadan önce gözden geçirilir ve 'kullanıcı şifresini "
            "kaç kez yanlış girebilir' gibi belirsiz bir kabul kriteri tespit edilir; bu, kodlandıktan "
            "sonra bulunsaydı hem geliştirme hem test emeğinin boşa gitmesine neden olacaktı."
        ),
        "real_world_example_en": (
            "A requirements document is reviewed before coding starts, catching an ambiguous "
            "acceptance criterion like 'how many times can the user enter a wrong password' — finding "
            "this after coding would have wasted both development and testing effort."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "review-turleri-ve-teknikleri",
        "order_index": 12,
        "title_tr": "Gözden Geçirme (Review) Türleri ve Teknikleri",
        "title_en": "Review Types and Techniques",
        "summary_tr": "Gayri resmiden en resmi seviyeye dört review türü ve beş review tekniği.",
        "summary_en": "Four review types from informal to most formal, and five review techniques.",
        "content_tr": (
            "Resmi bir review süreci planlama, başlatma, bireysel inceleme, bulguların tartışılması, "
            "düzeltme ve raporlama aşamalarından oluşur; roller arasında yazar, moderatör, gözden "
            "geçirme lideri, gözden geçiriciler ve yazıcı (scribe) bulunur. Gayri resmiden en resmiye "
            "doğru dört review türü vardır:\n\n"
            "1. Gayri Resmi (Informal) Review: Tanımlı bir süreç yoktur, düşük maliyetlidir; örneğin "
            "pair programming veya bir meslektaşa hızlıca göz attırmak bu türe girer.\n\n"
            "2. Üzerinden Geçme (Walkthrough): Toplantıyı dokümanın yazarı yönetir; amaç genellikle "
            "farklı bakış açıları toplamak ve konsensüs sağlamaktır, keşif odaklıdır.\n\n"
            "3. Teknik Review: Eğitimli bir moderatör tarafından yönetilir, genellikle bir kontrol "
            "listesi kullanılır ve teknik kaliteye (mimari, tasarım kararları) odaklanır.\n\n"
            "4. Teftiş (Inspection): En resmi review türüdür; tanımlı roller, net giriş/çıkış "
            "kriterleri ve metrik toplama (bulunan hata sayısı, harcanan süre gibi) içerir.\n\n"
            "Ayrıca beş review tekniği kullanılabilir: kurgusuz (ad hoc), kontrol listesine dayalı, "
            "senaryo ve provalara dayalı, role dayalı ve bakış açısına dayalı (perspective-based) — "
            "her biri gözden geçiricilerin dokümanı farklı bir sistematikle incelemesini sağlar."
        ),
        "content_en": (
            "A formal review process consists of planning, kick-off, individual review, "
            "examination/discussion, and rework & follow-up; roles include the author, moderator, "
            "review leader, reviewers, and scribe. There are four review types, from informal to "
            "most formal:\n\n"
            "1. Informal Review: No defined process, low cost; e.g. pair programming or a quick "
            "look by a colleague falls into this category.\n\n"
            "2. Walkthrough: The meeting is led by the document's author; the goal is usually to "
            "gather different viewpoints and build consensus, and it is exploratory in nature.\n\n"
            "3. Technical Review: Led by a trained moderator, usually uses a checklist, and focuses "
            "on technical quality (architecture, design decisions).\n\n"
            "4. Inspection: The most formal review type, with defined roles, clear entry/exit "
            "criteria, and metrics collection (number of defects found, time spent, etc.).\n\n"
            "In addition, five review techniques can be used: ad hoc, checklist-based, scenario/"
            "dry-run-based, role-based, and perspective-based — each giving reviewers a different "
            "systematic way to examine the document."
        ),
        "real_world_example_tr": (
            "Bir ekip, yeni bir API tasarım dokümanını backend lider'in moderatörlüğünde kontrol "
            "listesine dayalı bir teknik review'dan geçirir ve uygulama öncesi tutarsız bir hata kodu "
            "şemasını yakalar."
        ),
        "real_world_example_en": (
            "A team runs a checklist-based technical review of a new API design document, moderated by "
            "the backend lead, and catches an inconsistent error-code scheme before implementation "
            "begins."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "karar-tablosu-ve-durum-gecisi",
        "order_index": 13,
        "title_tr": "Karar Tablosu Testi ve Durum Geçişi Testi",
        "title_en": "Decision Table Testing and State Transition Testing",
        "summary_tr": "Karmaşık iş kurallarını ve durum bazlı davranışları sistematik test etme teknikleri.",
        "summary_en": "Systematic techniques for testing complex business rules and state-based behavior.",
        "content_tr": (
            "Karmaşık iş kurallarını ve durum bazlı davranışları sistematik test etmek için iki temel "
            "teknik kullanılır:\n\n"
            "1. Karar Tablosu Testi: Karmaşık iş kurallarını koşullar (üstteki satırlar) ve aksiyonlar "
            "(alttaki satırlar) olarak modeller; her sütun, koşulların benzersiz bir kombinasyonuna "
            "karşılık gelen bir karar kuralıdır. Asgari kapsam kuralı, her karar kuralı için en az bir "
            "test senaryosu yazılmasıdır; bu teknik aynı zamanda gereksinimlerdeki boşlukları (ele "
            "alınmamış koşul kombinasyonlarını) bulmakta da güçlüdür.\n\n"
            "2. Durum Geçişi Testi: Bir sistemin, geçmiş durumuna bağlı olarak aynı olaya farklı tepki "
            "vermesini modeller. Durum geçiş diyagramı yalnızca geçerli geçişleri gösterirken, durum "
            "geçiş tablosu hem geçerli hem de geçersiz (normalde olmaması gereken) geçişleri gösterir; "
            "bu yüzden tablo, hataları bulmada diyagramdan daha güçlüdür. Menü bazlı uygulamalarda ve "
            "gömülü yazılımlarda yaygın olarak kullanılır."
        ),
        "content_en": (
            "Two fundamental techniques are used to systematically test complex business rules and "
            "state-based behavior:\n\n"
            "1. Decision Table Testing: Models complex business rules as conditions (rows on top) and "
            "actions (rows below); each column is a decision rule representing a unique combination of "
            "condition values. The minimum coverage rule is at least one test case per decision rule; "
            "this technique is also strong at finding gaps in requirements (condition combinations "
            "that were never addressed).\n\n"
            "2. State Transition Testing: Models a system responding differently to the same event "
            "depending on its past state. A state transition diagram shows only valid transitions, "
            "while a state transition table shows both valid and invalid (should-never-happen) "
            "transitions — making the table stronger at finding defects than the diagram. It's "
            "commonly used for menu-based applications and embedded software."
        ),
        "real_world_example_tr": (
            "Bir kredi başvuru sisteminde 'kredi notu > 700', 'mevcut müşteri mi', 'borç oranı < %40' "
            "koşullarından oluşan bir karar tablosu her kural için bir test senaryosu üretir; bir "
            "sipariş yaşam döngüsünde ise 'Kargoya Verildi' durumundan doğrudan 'Ödendi' durumuna "
            "geçersiz bir geçiş test edilir."
        ),
        "real_world_example_en": (
            "A loan application system's decision table with conditions 'credit score > 700', "
            "'existing customer', 'debt ratio < 40%' produces one test case per rule; for an order "
            "lifecycle, an invalid transition from 'Shipped' straight back to 'Paid' is tested."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "white-box-test-teknikleri",
        "order_index": 14,
        "title_tr": "White-Box Test Teknikleri: Komut ve Karar Kapsamı",
        "title_en": "White-Box Test Techniques: Statement and Decision Coverage",
        "summary_tr": "Kodun ne kadarının test edildiğini ölçen iki temel yapısal kapsam metriği.",
        "summary_en": "Two fundamental structural coverage metrics that measure how much of the code is tested.",
        "content_tr": (
            "Kodun ne kadarının test edildiğini ölçmek için iki temel yapısal kapsam (coverage) "
            "metriği kullanılır:\n\n"
            "1. Komut (Statement) Kapsamı: Koddaki çalıştırılabilir komutların üzerinden geçilmesini "
            "ölçer; kapsam oranı, çalıştırılan komutların toplam komut sayısına bölünmesiyle "
            "hesaplanır.\n\n"
            "2. Karar (Decision) Kapsamı: Koddaki karar noktalarının (if, case gibi) hem doğru hem "
            "yanlış çıktılarının çalıştırılmasını ölçer; kapsam oranı, çalıştırılan karar çıktılarının "
            "toplam karar çıktısına bölünmesiyle hesaplanır.\n\n"
            "%100 karar kapsamına ulaşmak otomatik olarak %100 komut kapsamını da garanti eder, ama "
            "tersi doğru değildir — bu yüzden karar kapsamı genellikle daha güçlü ve güvenilir bir "
            "ölçüttür. Bu teknikler en yaygın olarak unit test seviyesinde kullanılır."
        ),
        "content_en": (
            "Two fundamental structural coverage metrics measure how much of the code has been "
            "tested:\n\n"
            "1. Statement Coverage: Measures whether the executable statements in the code have been "
            "exercised; the coverage ratio is the number of executed statements divided by the total "
            "number of statements.\n\n"
            "2. Decision Coverage: Measures whether both the true and false outcomes of decision "
            "points (if, case, etc.) in the code have been exercised; the coverage ratio is the number "
            "of exercised decision outcomes divided by the total number of decision outcomes.\n\n"
            "Reaching 100% decision coverage automatically guarantees 100% statement coverage, but not "
            "the reverse — which is why decision coverage is generally the stronger, more reliable "
            "measure. These techniques are most commonly used at the unit test level."
        ),
        "real_world_example_tr": (
            "VIP müşteriler için indirim uygulayan bir if/else bloğunda, sadece 'VIP' dalını test eden "
            "bir paket %100 komut kapsamına yakın görünebilir ama 'else' (VIP olmayan) dalı hiç "
            "çalıştırılmadığı için karar kapsamı eksik kalır ve orada gizli bir hata kaçabilir."
        ),
        "real_world_example_en": (
            "In an if/else block applying a discount for VIP customers, a suite that only tests the "
            "'VIP' branch might look close to 100% statement coverage, but the 'else' (non-VIP) branch "
            "never runs — decision coverage is incomplete, and a hidden bug can slip through there."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "deneyime-dayali-teknikler",
        "order_index": 15,
        "title_tr": "Deneyime Dayalı Test Teknikleri",
        "title_en": "Experience-Based Test Techniques",
        "summary_tr": "Hata tahminleme, keşif testleri ve kontrol listesine dayalı test.",
        "summary_en": "Error guessing, exploratory testing, and checklist-based testing.",
        "content_tr": (
            "Deneyime dayalı test teknikleri, test uzmanının bilgi ve sezgisinden faydalanır; üç "
            "temel teknik vardır:\n\n"
            "1. Hata Tahminleme (Error Guessing): Test uzmanı, uygulamanın geçmişte nasıl başarısız "
            "olduğuna ve yazılımcıların hangi hatalara eğilimli olduğuna dair bilgisine dayanarak "
            "olası hata/arıza listesi oluşturur ve doğrudan bunları hedefleyen testler tasarlar.\n\n"
            "2. Keşif Testleri (Exploratory Testing): Testlerin koşum sırasında gayri resmi olarak "
            "tasarlanıp koşturulduğu, öğrenme ve test tasarımının eş zamanlı ilerlediği bir "
            "yaklaşımdır; genellikle bir test tüzüğü (charter) ile belirli bir zaman diliminde "
            "(session-based) yürütülür ve gereksinimler eksikken veya zaman baskısı varken çok işe "
            "yarar.\n\n"
            "3. Kontrol Listesine Dayalı Test: Test uzmanının önceden hazırlanmış bir kontrol "
            "listesindeki koşulları kapsayacak şekilde test tasarlamasıdır; ayrıntılı test senaryosu "
            "olmadığında rehberlik sağlar, ancak sonuçların kişiden kişiye değişebilmesi nedeniyle "
            "tekrarlanabilirliği daha düşüktür."
        ),
        "content_en": (
            "Experience-based test techniques rely on the tester's knowledge and intuition; there are "
            "three fundamental techniques:\n\n"
            "1. Error Guessing: The tester builds a list of likely faults and failures based on "
            "knowledge of how the application has failed in the past and what mistakes developers "
            "tend to make, then designs tests that directly target them.\n\n"
            "2. Exploratory Testing: An approach where tests are informally designed, executed, and "
            "evaluated on the fly, with learning and test design happening simultaneously; it's often "
            "run session-based with a test charter within a fixed time box, and is especially useful "
            "when requirements are sparse or time is tight.\n\n"
            "3. Checklist-Based Testing: Designing tests to cover the conditions in a predefined "
            "checklist; it provides guidance when detailed test cases aren't available, at the cost of "
            "lower repeatability since results can vary from person to person."
        ),
        "real_world_example_tr": (
            "Deneyimli bir test uzmanı, bir tarih seçici bileşeninin 29 Şubat (artık yıl) ve saat "
            "dilimi geçişlerinde hata verebileceğini tahmin ederek doğrudan bu senaryoları test eder; "
            "yeni bir 'karanlık mod' özelliği için 1 saatlik keşif testi seansında hiçbir gereksinimde "
            "yer almayan okunamaz bir metin sorunu bulunur."
        ),
        "real_world_example_en": (
            "An experienced tester guesses a date picker will fail on Feb 29 (leap year) and timezone "
            "transitions, and tests exactly those scenarios directly; a 1-hour exploratory session on a "
            "new 'dark mode' feature uncovers an unreadable-text issue that appears in no requirement."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-organizasyonu",
        "order_index": 16,
        "title_tr": "Test Organizasyonu: Bağımsızlık, Test Yöneticisi ve Test Uzmanı Rolleri",
        "title_en": "Test Organization: Independence, Test Manager and Tester Roles",
        "summary_tr": "Test bağımsızlığının fayda/sakıncaları ve iki temel test rolünün görevleri.",
        "summary_en": "The pros and cons of test independence, and the responsibilities of the two core test roles.",
        "content_tr": (
            "Test bağımsızlığı düşükten yükseğe doğru beş seviyede sıralanır:\n\n"
            "1. Yazılımcı kendi kodunu test eder: Bağımsızlık yoktur; hızlıdır ama doğrulama "
            "yanlılığı (confirmation bias) riski en yüksektir.\n\n"
            "2. Başka bir yazılımcı test eder: Az miktarda bağımsızlık sağlar; kod hâlâ ekip içinde "
            "değerlendirilir.\n\n"
            "3. Kurum içi bağımsız bir test ekibi test eder: Orta düzey bağımsızlık sağlar; farklı "
            "bir bakış açısıyla, ancak yine de şirket kültürüne aşina bir ekip test yapar.\n\n"
            "4. Uzmanlaşmış bağımsız test uzmanları test eder (ör. güvenlik, performans "
            "uzmanları): Yüksek bağımsızlık ve derin teknik uzmanlık sağlar.\n\n"
            "5. Kurum dışı bağımsız test uzmanları test eder: En yüksek bağımsızlık seviyesidir; "
            "şirket içi varsayımlardan tamamen bağımsız bir bakış açısı sunar.\n\n"
            "Bağımsızlığın faydası, farklı bakış açısıyla farklı hata türlerini bulmak ve "
            "varsayımları sorgulamaktır; sakıncası ise geliştirme ekibinden kopukluk, geç geri "
            "bildirim ve darboğaz olarak algılanma riskidir. İki temel test rolü de şöyle özetlenir: "
            "Test Yöneticisi test stratejisi/planı oluşturur, ilerlemeyi izler, rapor hazırlar ve "
            "araç/kaynak yönetimini yapar; Test Uzmanı ise gereksinim analizi yapar, test tasarlar/"
            "koşturur, test ortamını kurar ve sonuçları raporlar. Agile'da test uzmanı genellikle "
            "geliştirme ekibinin içinde yer alır."
        ),
        "content_en": (
            "Test independence is ranked across five levels, from low to high:\n\n"
            "1. Developers test their own code: No independence; fast, but the highest risk of "
            "confirmation bias.\n\n"
            "2. Another developer tests it: A small amount of independence; the code is still "
            "evaluated within the same team.\n\n"
            "3. An in-house independent test team tests it: Medium independence; a different "
            "perspective, though still familiar with company culture.\n\n"
            "4. Specialized independent testers test it (e.g. security or performance "
            "specialists): High independence combined with deep technical expertise.\n\n"
            "5. Independent testers from outside the organization test it: The highest level of "
            "independence, offering a perspective entirely free of internal assumptions.\n\n"
            "The benefit of independence is finding different types of defects and challenging "
            "assumptions through a different perspective; the drawback is disconnect from the dev "
            "team, delayed feedback, and the risk of being seen as a bottleneck. The two core test "
            "roles can be summarized as: the Test Manager builds test strategy/plans, monitors "
            "progress, prepares reports, and manages tools/resources; the Tester analyzes "
            "requirements, designs/executes tests, sets up the test environment, and reports "
            "results. In Agile, the tester is usually embedded within the development team."
        ),
        "real_world_example_tr": (
            "Bir agile ekipte, ekip içindeki test uzmanı geliştiricilerle günlük test yapar (düşük "
            "bağımsızlık, yüksek bağlam bilgisi), büyük sürümlerden önce ise ayrı bir güvenlik test "
            "ekibi bağımsız penetrasyon testleri yürütür (yüksek bağımsızlık, daha az bağlam bilgisi)."
        ),
        "real_world_example_en": (
            "In an agile squad, the embedded tester does daily testing alongside developers (low "
            "independence, high context), while a separate security testing team runs independent "
            "penetration tests before major releases (high independence, less context)."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-planlama-ve-strateji",
        "order_index": 17,
        "title_tr": "Test Planı, Test Stratejisi ve Giriş/Çıkış Kriterleri",
        "title_en": "Test Plan, Test Strategy, and Entry/Exit Criteria",
        "summary_tr": "Test yaklaşımını yönlendiren belgeler ve bir test aktivitesinin ne zaman başlayıp bittiğini tanımlayan kriterler.",
        "summary_en": "The documents that guide the test approach, and the criteria defining when a test activity starts and ends.",
        "content_tr": (
            "Test stratejisi, kurum/ürün genelinde geçerli genel bir yaklaşımdır. Yaygın yedi test "
            "stratejisi türü ve her birinin ne anlama geldiği şöyledir (genellikle birkaçı bir arada "
            "kullanılır):\n\n"
            "1. Analitik Strateji: Risk analizi veya gereksinim analizi gibi somut bir analize dayanır; "
            "en yaygın örneği risk bazlı test stratejisidir, test efor'u en riskli alanlara yönlendirilir.\n\n"
            "2. Model Bazlı Strateji: Sistemin veya girdilerinin belirli bir modelini (ör. iş "
            "süreci diyagramı, durum modeli) oluşturup testleri bu modelden türetir.\n\n"
            "3. Metodik Strateji: Önceden tanımlanmış, standart bir test yaklaşımını (ör. bir kalite "
            "özellikleri listesini veya sektöre özgü bir kontrol listesini) sistematik olarak uygular.\n\n"
            "4. Süreç Uyumlu (Standart Uyumlu) Strateji: Testleri, dış bir standarda veya "
            "düzenleyici gereksinime (ör. tıbbi cihaz yazılımı standartları) uygun şekilde yürütür.\n\n"
            "5. Yönlendirmeli (Directed) Strateji: Testler, iş bilgisi ve paydaşların ya da alan "
            "uzmanlarının tavsiyeleri doğrultusunda yönlendirilir.\n\n"
            "6. Regresyon Hassasiyetli Strateji: Değişikliklerin mevcut işlevselliği bozmadığından "
            "emin olmaya odaklanır; genellikle yüksek oranda otomasyon içerir.\n\n"
            "7. Tepkisel (Reactive) Strateji: Testler önceden ayrıntılı planlanmaz, sistemin gerçek "
            "davranışına ve o an ortaya çıkan risklere tepki olarak (ör. keşif testleriyle) tasarlanır.\n\n"
            "Test planı ise belirli bir proje/sürüm için kapsam, hedefler, riskler ve yaklaşımı "
            "somutlaştıran bir belgedir ve proje ilerledikçe sürekli güncellenir. Giriş kriterleri "
            "(çevik'te 'Hazır Tanımı'), bir test faaliyetinin başlaması için gereken ön koşulları "
            "(test edilebilir gereksinimler, hazır ortam, gerekli araçlar) tanımlar; çıkış kriterleri "
            "('Tamamlandı Tanımı') ise bir test aktivitesinin bittiğini gösteren koşulları (planlanan "
            "testlerin koşulması, hedef kapsam seviyesi, kabul edilebilir açık hata sayısı) tanımlar."
        ),
        "content_en": (
            "Test strategy is a general approach applied across an organization/product. There are "
            "seven common test strategy types, each explained individually (usually several are "
            "combined):\n\n"
            "1. Analytical Strategy: Based on a concrete analysis such as risk analysis or "
            "requirements analysis; the most common example is risk-based testing, which directs "
            "test effort toward the highest-risk areas.\n\n"
            "2. Model-Based Strategy: Builds a specific model of the system or its inputs (e.g. a "
            "business process diagram or a state model) and derives tests from that model.\n\n"
            "3. Methodical Strategy: Systematically applies a predefined, standard test approach "
            "(e.g. a quality-characteristics checklist or an industry-specific checklist).\n\n"
            "4. Process-Compliant (Standard-Compliant) Strategy: Executes tests in compliance with "
            "an external standard or regulatory requirement (e.g. medical device software "
            "standards).\n\n"
            "5. Directed (Consultative) Strategy: Tests are directed based on the advice of "
            "stakeholders or domain/business experts.\n\n"
            "6. Regression-Averse Strategy: Focuses on making sure changes don't break existing "
            "functionality; usually relies heavily on automation.\n\n"
            "7. Reactive Strategy: Tests are not planned in detail in advance; they are designed in "
            "reaction to the system's actual behavior and risks that emerge in the moment (e.g. via "
            "exploratory testing).\n\n"
            "A test plan is a concrete document for a specific project/release, covering scope, "
            "objectives, risks, and approach, and is continuously updated as the project progresses. "
            "Entry criteria (the 'Definition of Ready' in Agile) define the preconditions for a test "
            "activity to start (testable requirements, ready environment, required tools); exit "
            "criteria (the 'Definition of Done') define when a test activity is considered complete "
            "(planned tests executed, target coverage reached, acceptable count of open defects)."
        ),
        "real_world_example_tr": (
            "Bir fintech projesi, kritik ödeme akışları için risk bazlı (analitik) bir strateji ile "
            "yeni bir onboarding ekranı için keşif testine dayalı (tepkisel) bir stratejiyi bir arada "
            "kullanır; sürüm onayı için çıkış kriteri olarak '0 açık kritik hata ve %95 gereksinim "
            "kapsamı' şartı konur."
        ),
        "real_world_example_en": (
            "A fintech project combines a risk-based (analytical) strategy for critical payment flows "
            "with an exploratory-driven (reactive) strategy for a new onboarding screen; the release "
            "exit criteria require '0 open critical defects and 95% requirement coverage'."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-tahminleme-ve-onceliklendirme",
        "order_index": 18,
        "title_tr": "Test Tahminleme Teknikleri ve Test Koşum Önceliklendirmesi",
        "title_en": "Test Estimation Techniques and Test Execution Prioritization",
        "summary_tr": "Test efor'unu tahmin etme yöntemleri ve test senaryolarını koşturma sırası.",
        "summary_en": "Methods for estimating test effort and how to sequence test case execution.",
        "content_tr": (
            "Test eforunu etkileyen faktörler arasında ürün riskleri/karmaşıklığı, süreç olgunluğu, "
            "ekibin becerisi ve önceki test sonuçları (bulunan hata sayısı) bulunur. Test eforu "
            "tahmini için iki temel teknik kullanılır:\n\n"
            "1. Metrik Bazlı Tahmin: Önceki benzer projelerden toplanan somut verilere dayanır (ör. "
            "burndown tabloları, geçmiş hata düzeltme modelleri); geçmiş veri ne kadar güvenilirse "
            "tahmin de o kadar isabetli olur.\n\n"
            "2. Uzman Bazlı Tahmin: Testi fiilen yapacak kişilerin tecrübesine ve sezgisine dayanır "
            "(ör. planning poker veya Wideband Delphi tekniği); ekip üyeleri bağımsız tahminlerini "
            "paylaşıp tartışarak ortak bir sonuca varır.\n\n"
            "Test koşum çizelgesi oluşturulurken test senaryoları genellikle önceliğe göre sıralanır, "
            "ancak bağımlılıklar varsa önce düşük öncelikli ama bağımlı olunan senaryo koşulmalıdır; "
            "hızlı geri bildirim sağladıkları için onaylama ve regresyon testlerine de öncelik verilir."
        ),
        "content_en": (
            "Factors affecting test effort include product risk/complexity, process maturity, team "
            "skill, and prior test results (defect counts). Two core techniques are used to estimate "
            "test effort:\n\n"
            "1. Metric-Based Estimation: Relies on concrete data gathered from similar past projects "
            "(e.g. burndown charts, historical defect-fix models); the more reliable the historical "
            "data, the more accurate the estimate.\n\n"
            "2. Expert-Based Estimation: Relies on the experience and intuition of the people who "
            "will actually do the work (e.g. planning poker or the Wideband Delphi technique); team "
            "members share independent estimates and discuss them to reach a consensus.\n\n"
            "When building a test execution schedule, test cases are usually ordered by priority, but "
            "if dependencies exist, the lower-priority dependency must run first; confirmation and "
            "regression tests are also prioritized since they provide fast feedback."
        ),
        "real_world_example_tr": (
            "Bir ekip yeni bir özelliğin test eforunu planning poker (uzman bazlı) ile tahmin ederken, "
            "benzer bir özellikteki geçmiş hata düzeltme verilerini (metrik bazlı) referans alarak "
            "tahmini sağlamasını yapar; bağımlı olduğu bir API testi henüz geçmediği için yüksek "
            "öncelikli bir test senaryosu bilinçli olarak sona bırakılır."
        ),
        "real_world_example_en": (
            "A team estimates test effort for a new feature using planning poker (expert-based), while "
            "cross-checking against historical defect-fix data (metric-based) from a similar past "
            "feature; a high-priority test case is deliberately deferred because the API test it "
            "depends on hasn't passed yet."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-gozetimi-ve-raporlama",
        "order_index": 19,
        "title_tr": "Test Gözetimi, Metrikler ve Test Raporlama",
        "title_en": "Test Monitoring, Metrics, and Test Reporting",
        "summary_tr": "Test ilerlemesini izlemek için kullanılan metrikler ve iki tür test raporu.",
        "summary_en": "The metrics used to track test progress, and the two types of test reports.",
        "content_tr": (
            "Test gözetimi, test faaliyetleri hakkında bilgi toplayıp ilerlemeyi çıkış kriterlerine "
            "göre değerlendirmektir; test kontrolü ise bu bilgilere dayanarak alınan düzeltici "
            "aksiyonlardır (ör. testleri yeniden önceliklendirmek, zaman çizelgesini değiştirmek). "
            "Gözetimde en yaygın kullanılan dört metrik grubu şunlardır:\n\n"
            "1. Koşulan/Geçen/Başarısız Test Senaryosu Yüzdesi: Test koşumunun ne kadar ilerlediğini "
            "ve mevcut kalite seviyesini gösteren en temel ilerleme göstergesidir.\n\n"
            "2. Hata Yoğunluğu (Defect Density): Bir modül veya bileşen başına düşen hata sayısını "
            "ölçer; hangi alanların daha riskli/kırılgan olduğunu gösterir.\n\n"
            "3. Gereksinim/Risk/Kod Kapsamı: Testlerin gereksinimlerin, belirlenen risklerin veya "
            "kodun ne kadarını kapsadığını ölçer; kapsam boşluklarını görünür kılar.\n\n"
            "4. Test Maliyeti: Test faaliyetlerine harcanan zaman ve kaynağı ölçer; bütçe ve "
            "zaman çizelgesi planlamasında kullanılır.\n\n"
            "Test ilerleme raporu, bir faaliyet sırasında düzenli olarak hazırlanır (durum, engeller, "
            "sıradaki planlar); test özet raporu ise çıkış kriterleri karşılandığında hazırlanan, "
            "yapılan testlerin genel özetidir. Rapor içeriği hedef kitleye göre uyarlanır: teknik ekip "
            "için ayrıntılı hata verisi, yönetim için üst seviye durum özeti."
        ),
        "content_en": (
            "Test monitoring is gathering information about test activities and assessing progress "
            "against exit criteria; test control is the corrective action taken based on that "
            "information (e.g. re-prioritizing tests, changing the schedule). The four most common "
            "metric groups used in monitoring are:\n\n"
            "1. % of Test Cases Executed/Passed/Failed: The most basic progress indicator, showing "
            "how far test execution has advanced and the current quality level.\n\n"
            "2. Defect Density: Measures the number of defects per module or component, showing "
            "which areas are riskier or more fragile.\n\n"
            "3. Requirement/Risk/Code Coverage: Measures how much of the requirements, identified "
            "risks, or code the tests actually cover, making coverage gaps visible.\n\n"
            "4. Cost of Testing: Measures the time and resources spent on test activities, used for "
            "budget and schedule planning.\n\n"
            "A test progress report is prepared regularly during an activity (status, blockers, "
            "upcoming plans); a test summary report is produced once exit criteria are met, "
            "summarizing the overall testing done. Report content is tailored to the audience: "
            "detailed defect data for a technical team, a high-level status summary for management."
        ),
        "real_world_example_tr": (
            "Sprint ortasında ekibe verilen test ilerleme raporu, test ortamının çöktüğü bir engeli öne "
            "çıkarırken, sürüm sonunda paydaşlara sunulan test özet raporu kalan riskleri ve hata "
            "eğilimlerini yönetici dostu bir formatta özetler."
        ),
        "real_world_example_en": (
            "Mid-sprint, the test progress report shared with the team flags a blocker where the test "
            "environment went down, while the end-of-release test summary report given to stakeholders "
            "summarizes remaining risks and defect trends in an executive-friendly format."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "konfigurasyon-yonetimi",
        "order_index": 20,
        "title_tr": "Testlerde Yapılandırma Yönetimi (Configuration Management)",
        "title_en": "Configuration Management in Testing",
        "summary_tr": "Test edilen sistem ile test yazılımı arasındaki bütünlüğü korumak.",
        "summary_en": "Maintaining integrity between the system under test and the test software.",
        "content_tr": (
            "Yapılandırma yönetiminin amacı, birim/sistemin ve test yazılımının, proje ve ürün yaşam "
            "döngüsü boyunca birbiriyle olan ilişkisinin bütünlüğünü korumaktır. Bunu sağlamak için: "
            "tüm test öğeleri benzersiz şekilde tanımlanır ve versiyonlanır, değişiklikleri izlenir; "
            "test için yazılan tüm yazılım (otomasyon betikleri dâhil) test edilen öğenin versiyonuyla "
            "eşleştirilerek izlenebilirlik korunur. Yapılandırma yönetimi altyapısı ve prosedürleri "
            "test planlama aşamasında belirlenmelidir."
        ),
        "content_en": (
            "The purpose of configuration management is to maintain the integrity of the relationship "
            "between the unit/system under test and the test software throughout the project and "
            "product life cycle. This requires: uniquely identifying and version-controlling every "
            "test item and tracking its changes; and linking all software written for testing "
            "(including automation scripts) to the version of the item under test, preserving "
            "traceability. Configuration management infrastructure and procedures should be defined "
            "during test planning."
        ),
        "real_world_example_tr": (
            "Bir QA ekibi, her otomatik regresyon paketini test edildiği uygulama sürümüyle "
            "eşleştirerek etiketler; bu sayede bir sürüm geri alındığında (rollback), hangi test "
            "paketi versiyonunun kullanılması gerektiği net olur."
        ),
        "real_world_example_en": (
            "A QA team tags each automated regression suite with the exact application version it was "
            "validated against, so any rollback can be paired with the correct suite version without "
            "guesswork."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "risk-yonetimi",
        "order_index": 21,
        "title_tr": "Risk Bazlı Test: Ürün Riski ve Proje Riski",
        "title_en": "Risk-Based Testing: Product Risk and Project Risk",
        "summary_tr": "Test eforunu riskin olasılığına ve etkisine göre odaklamak.",
        "summary_en": "Focusing test effort based on the likelihood and impact of risk.",
        "content_tr": (
            "Risk, olumsuz bir olayın gerçekleşme olasılığıdır; risk seviyesi olasılık ve etki "
            "(zarar) ile belirlenir. Ürün riski (kalite riski), bir çalışma ürününün paydaş "
            "ihtiyaçlarını karşılamama ihtimalidir (ör. yanlış hesaplama, yetersiz performans). Proje "
            "riski ise projenin hedeflerine ulaşmasını tehdit eden durumlardır (kaynak yetersizliği, "
            "personel sorunları, gereksinimlerin belirsizliği, tedarikçi sorunları). Risk bazlı test, "
            "ürün risk analizini (riskleri belirleme, olasılık/etki değerlendirmesi) kullanarak hangi "
            "tekniklerin, seviyelerin ve çeşitlerin kullanılacağına, testlerin önceliğine ve kapsamına "
            "karar verir; kritik hataları mümkün olduğunca erken bulmayı hedefler."
        ),
        "content_en": (
            "Risk is the probability of an undesirable event occurring; risk level is determined by "
            "likelihood and impact (harm). Product risk (quality risk) is the possibility that a work "
            "product fails to meet stakeholder needs (e.g. incorrect calculations, poor performance). "
            "Project risk covers conditions that threaten the project's ability to meet its objectives "
            "(insufficient resources, staffing problems, unclear requirements, supplier issues). "
            "Risk-based testing uses product risk analysis (identifying risks, assessing likelihood/"
            "impact) to decide which techniques, levels, and types of testing to use, and how to "
            "prioritize and scope tests — aiming to find critical defects as early as possible."
        ),
        "real_world_example_tr": (
            "Bir e-ticaret sitesinde 'ödeme geçidinin zaman aşımına uğraması' yüksek olasılık/yüksek "
            "etki taşıyan bir ürün riski olarak belirlenip bu akış için erkenden kapsamlı hata enjeksiyon "
            "testleri yapılırken, düşük riskli kozmetik özellikler daha hafif test edilir."
        ),
        "real_world_example_en": (
            "In an e-commerce site, 'payment gateway timeout' is identified as a high-probability, "
            "high-impact product risk, so extensive fault-injection testing is run on that flow early, "
            "while low-risk cosmetic features get lighter coverage."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "hata-yonetimi-ve-raporu",
        "order_index": 22,
        "title_tr": "Hata Yönetimi ve İyi Bir Hata Raporu Nasıl Yazılır?",
        "title_en": "Defect Management and Writing a Good Defect Report",
        "summary_tr": "Bir hata raporunun amacı, içeriği ve yanlış pozitiflerle başa çıkma.",
        "summary_en": "The purpose and content of a defect report, and dealing with false positives.",
        "content_tr": (
            "Hata raporlarının amacı; olumsuz olayın etkilerini ve yeniden oluşturma adımlarını "
            "geliştiricilere iletmek, test yöneticisine ürün kalitesini izleme imkânı vermek ve süreç "
            "iyileştirme fikirleri sunmaktır. İyi bir hata raporu şu altı bilgi grubunu içermelidir:\n\n"
            "1. Kimlik Bilgileri: Seri numarası (ID), başlık/özet, tarih ve raporu yazan kişi; hatanın "
            "tekil olarak tanımlanmasını ve takip edilmesini sağlar.\n\n"
            "2. Bağlam Bilgisi: Test edilen öğe/sürüm, test ortamı ve hatanın hangi test aşamasında "
            "bulunduğu; hatanın hangi koşullarda ortaya çıktığını netleştirir.\n\n"
            "3. Yeniden Oluşturma Adımları: Hatayı tekrar üretmek için izlenmesi gereken adım adım "
            "tanımlama, mümkünse log ve ekran görüntüleriyle desteklenmiş biçimde; geliştiricinin "
            "hatayı hızlıca bulmasını sağlar.\n\n"
            "4. Beklenen vs. Gerçekleşen Sonuç: Sistemin ne yapması gerektiği ile fiilen ne yaptığı "
            "arasındaki fark; hatanın gerçekten bir hata olup olmadığını netleştirir.\n\n"
            "5. Önem Derecesi ve Öncelik: Severity (hatanın sisteme verdiği zararın büyüklüğü) ve "
            "priority (hatanın ne kadar acil düzeltilmesi gerektiği) ayrı ayrı belirtilir; bu ikisi "
            "her zaman birbiriyle örtüşmez.\n\n"
            "6. Durum ve Değişiklik Geçmişi: Hatanın güncel durumu (açık/ertelendi/kapandı) ve "
            "üzerinde yapılan tüm işlemlerin kaydı; hatanın yaşam döngüsünü izlenebilir kılar.\n\n"
            "Yanlış pozitifler (aslında bir hatadan kaynaklanmayan test başarısızlıkları, ör. ağ "
            "kopması) ayrıca araştırılmalı ve sayıları en aza indirilmelidir."
        ),
        "content_en": (
            "The purpose of defect reports is to communicate the effects and reproduction steps of a "
            "problem to developers, give test managers visibility into product quality, and offer "
            "process-improvement insights. A good defect report should include six groups of "
            "information:\n\n"
            "1. Identification Info: ID, title/summary, date, and author; allows the defect to be "
            "uniquely identified and tracked.\n\n"
            "2. Context Info: The item/version tested, test environment, and the test phase in which "
            "the defect was found; clarifies the exact conditions under which it occurred.\n\n"
            "3. Reproduction Steps: A step-by-step description of how to reproduce the defect, "
            "ideally supported with logs and screenshots; lets the developer find the problem "
            "quickly.\n\n"
            "4. Expected vs. Actual Result: The gap between what the system should do and what it "
            "actually does; clarifies whether this is truly a defect.\n\n"
            "5. Severity and Priority: Severity (how much damage the defect causes to the system) "
            "and priority (how urgently it needs to be fixed) are stated separately, since the two "
            "don't always align.\n\n"
            "6. Status and Change History: The defect's current status (open/deferred/closed) and a "
            "record of all actions taken on it; makes the defect's lifecycle traceable.\n\n"
            "False positives (test failures not caused by an actual defect, e.g. a dropped network "
            "connection) should be investigated separately and minimized."
        ),
        "real_world_example_tr": (
            "'20 karakterden uzun promosyon kodu girildiğinde ödeme ekranı çöküyor' başlıklı bir hata "
            "raporu; adımları, stack trace ekran görüntüsünü, önem derecesini (Yüksek) ve önceliğini "
            "(Orta, nadir görülen bir uç durum olduğu için) içerir — geliştiriciye ek soru sormadan "
            "işe başlama imkânı verir."
        ),
        "real_world_example_en": (
            "A report titled 'Checkout crashes when promo code exceeds 20 characters' includes "
            "reproduction steps, a stack trace screenshot, severity (High), and priority (Medium, since "
            "it's a rare edge case) — giving the developer everything needed to start without "
            "back-and-forth."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-araclari-ve-otomasyon",
        "order_index": 23,
        "title_tr": "Test Araçları Kategorileri ve Otomasyonun Fayda/Riskleri",
        "title_en": "Test Tool Categories and the Benefits/Risks of Automation",
        "summary_tr": "Test sürecini destekleyen araç kategorileri ve doğru araç seçimi için temel prensipler.",
        "summary_en": "The tool categories that support the test process, and core principles for choosing the right tool.",
        "content_tr": (
            "Test araçları, destekledikleri faaliyete göre altı kategoriye ayrılır:\n\n"
            "1. Yönetim Araçları: Test yönetimi/ALM, hata yönetimi, yapılandırma yönetimi ve CI "
            "araçlarını kapsar; test sürecinin genel koordinasyonunu ve izlenebilirliğini sağlar.\n\n"
            "2. Statik Test Araçları: Gözden geçirme sürecini destekleyen araçlar ve statik analiz "
            "araçlarını kapsar; kod veya dokümanı çalıştırmadan hata bulmaya yardımcı olur.\n\n"
            "3. Test Tasarım Araçları: Model bazlı test tasarım araçları ile ATDD/BDD/TDD araçlarını "
            "kapsar; test senaryolarının gereksinimlerden/modellerden sistematik olarak türetilmesini "
            "sağlar.\n\n"
            "4. Test Koşumu ve Kayıt Araçları: Test koşum araçları, kapsam (coverage) araçları ve "
            "unit test çerçevelerini (framework) kapsar; testlerin otomatik çalıştırılmasını ve "
            "sonuçların kaydını sağlar.\n\n"
            "5. Performans/Dinamik Analiz Araçları: Sistemin yük altındaki davranışını ve çalışma "
            "zamanındaki iç durumunu (bellek sızıntısı gibi) ölçen araçlardır.\n\n"
            "6. Özel İhtiyaçlara Yönelik Araçlar: Güvenlik, erişilebilirlik ve yerelleştirme gibi "
            "belirli test türlerine özgü araçlardır.\n\n"
            "Test otomasyonunun faydaları arasında zaman tasarrufu, tutarlılık ve daha objektif "
            "değerlendirme bulunurken; riskleri arasında gerçekçi olmayan beklentiler, bakım "
            "maliyetinin hafife alınması ve araca aşırı bağımlılık yer alır. Araç seçiminde kurumun "
            "ihtiyaçlarını, mevcut teknolojiyle uyumu ve bir kavram kanıtlama (proof of concept/pilot "
            "proje) sürecini dikkate almak önemlidir."
        ),
        "content_en": (
            "Test tools fall into six categories based on the activity they support:\n\n"
            "1. Management Tools: Cover test management/ALM, defect management, configuration "
            "management, and CI tools; provide overall coordination and traceability of the test "
            "process.\n\n"
            "2. Static Testing Tools: Cover tools that support the review process and static "
            "analysis tools; help find defects without executing code or documents.\n\n"
            "3. Test Design Tools: Cover model-based test design tools and ATDD/BDD/TDD tools; allow "
            "test cases to be systematically derived from requirements/models.\n\n"
            "4. Test Execution and Logging Tools: Cover test runners, coverage tools, and unit test "
            "frameworks; enable automated test execution and result logging.\n\n"
            "5. Performance/Dynamic Analysis Tools: Measure the system's behavior under load and its "
            "internal runtime state (e.g. memory leaks).\n\n"
            "6. Tools for Specialized Needs: Tools specific to particular test types such as "
            "security, accessibility, and localization testing.\n\n"
            "Benefits of test automation include time savings, consistency, and more objective "
            "assessment; risks include unrealistic expectations, underestimating maintenance cost, "
            "and over-reliance on the tool. When selecting a tool, it's important to consider "
            "organizational needs, compatibility with existing technology, and running a "
            "proof-of-concept/pilot project."
        ),
        "real_world_example_tr": (
            "Bir ekip statik analiz için SonarQube, performans testi için JMeter kullanır; ancak "
            "JMeter'ın kendi loglama yükünün yanıt sürelerini hafifçe etkilediğini (gözlemci etkisi) "
            "fark edip sonuçları buna göre yorumlar. Ayrıca yeni bir aracı tüm ekibe yaymadan önce tek "
            "bir takımda pilot proje olarak dener."
        ),
        "real_world_example_en": (
            "A team uses SonarQube for static analysis and JMeter for performance testing, but notices "
            "JMeter's own logging overhead slightly skews response times (the observer effect) and "
            "interprets results accordingly. They also pilot a new tool on a single team before rolling "
            "it out organization-wide."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-vs-hata-ayiklama",
        "order_index": 24,
        "title_tr": "Yazılım Testi ve Hata Ayıklama Arasındaki Fark",
        "title_en": "The Difference Between Testing and Debugging",
        "summary_tr": "Test etme ile hata ayıklamanın (debugging) farklı aktiviteler olduğunu ve süreçteki rolleri anlamak.",
        "summary_en": "Understanding that testing and debugging are distinct activities, and their respective roles in the process.",
        "content_tr": (
            "Test etme ve hata ayıklama sıkça karıştırılan fakat birbirinden farklı aktivitelerdir. "
            "Testlerin yürütülmesi, yazılımdaki hataların neden olduğu arızaları ortaya çıkarır. Hata "
            "ayıklama ise bu arızaların arkasındaki hataları (kusurları) bulma, kök nedenini analiz "
            "etme ve düzeltme faaliyetidir; ardından yapılan onaylama testleri (confirmation testing) "
            "düzeltmenin işe yarayıp yaramadığını doğrular. Klasik iş bölümünde test uzmanları arızaları "
            "tespit edip raporlar, geliştiriciler ise hata ayıklama ve ilgili birim testlerini "
            "gerçekleştirir. Ancak çevik yazılım geliştirme gibi bazı yaşam döngülerinde test uzmanları "
            "da hata ayıklama ve birim testlerine dahil olabilir; bu iş bölümü sabit değildir ve "
            "kuruma/projeye göre değişebilir."
        ),
        "content_en": (
            "Testing and debugging are often confused but are distinct activities. Executing tests "
            "reveals the failures that defects in the software cause. Debugging is the development "
            "activity of finding the defect behind a failure, analyzing its root cause, and fixing it; "
            "the confirmation testing that follows then verifies whether the fix actually worked. In "
            "the classic division of labor, testers detect and report failures while developers debug "
            "and run the related unit tests. However, in some life cycles — such as agile development "
            "— testers may also be involved in debugging and unit testing; this split is not fixed and "
            "can vary by organization or project."
        ),
        "real_world_example_tr": (
            "Bir test uzmanı, ödeme ekranında 'kupon kodu uygulanınca toplam tutar negatif oluyor' "
            "arızasını bulup detaylı adımlarla raporlar (test); geliştirici loglara ve koda bakarak "
            "indirim hesaplamasındaki bir işaret (sign) hatasını bulup düzeltir (hata ayıklama); test "
            "uzmanı ardından aynı senaryoyu tekrar koşarak düzeltmeyi doğrular (onaylama testi)."
        ),
        "real_world_example_en": (
            "A tester finds and reports, with detailed steps, that 'applying a coupon code makes the "
            "total go negative' on the checkout screen (testing); the developer examines the logs and "
            "code to find and fix a sign error in the discount calculation (debugging); the tester then "
            "reruns the same scenario to confirm the fix works (confirmation testing)."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "hata-ariza-kok-neden-ve-kalite-guvence",
        "order_index": 25,
        "title_tr": "Hata, Arıza, Kök Neden ve Kalite Güvence İlişkisi",
        "title_en": "Error, Defect, Failure, Root Cause, and the Relationship with Quality Assurance",
        "summary_tr": "İnsan hatasının nasıl hata ve arızaya dönüştüğü, kök neden analizinin değeri ve testin kalite güvencesiyle ilişkisi.",
        "summary_en": "How human error turns into a defect and then a failure, the value of root cause analysis, and how testing relates to quality assurance.",
        "content_tr": (
            "Bir kişinin yaptığı hata (insan hatası/yanlışlık), kodda veya başka bir çalışma ürününde "
            "bir hataya (kusura) yol açabilir; hatalı kod çalıştırıldığında bu her zaman değil ama bazen "
            "bir arızaya (failure) neden olur — bazı hatalar yalnızca çok özel girdilerle veya nadir "
            "koşullarda tetiklenir. İnsan hatalarının beş yaygın nedeni şunlardır:\n\n"
            "1. Zaman Baskısı: Son teslim tarihine yetişme kaygısı, geliştiricinin veya test "
            "uzmanının kod/senaryoyu yeterince dikkatli incelememesine yol açar.\n\n"
            "2. Deneyimsizlik: Bir teknoloji veya iş alanına yeni olan kişiler, deneyimli kişilerin "
            "otomatik olarak fark edeceği uç durumları gözden kaçırabilir.\n\n"
            "3. Ekip İçi Yanlış İletişim: Gereksinimin veya tasarım kararının ekip üyeleri arasında "
            "farklı yorumlanması, birbiriyle tutarsız kod parçalarının yazılmasına neden olabilir.\n\n"
            "4. Karmaşıklık: Sistem veya iş kuralı ne kadar karmaşıksa, bir kişinin tüm senaryoları "
            "zihninde doğru şekilde canlandırması o kadar zorlaşır.\n\n"
            "5. Yeni/Tecrübesiz Teknolojiler: Ekibin yeni tanıştığı bir framework veya araç, "
            "beklenmeyen davranışlara ve yanlış kullanım kaynaklı hatalara yol açabilir.\n\n"
            "Bunlara ek olarak radyasyon veya elektromanyetik girişim gibi çevresel koşullar da "
            "arızalara yol açabilir. Yanlış pozitif, gerçekte hata olmadığı halde hata olarak "
            "raporlanan durumdur; yanlış negatif ise var olan bir hatanın testler tarafından "
            "yakalanamamasıdır. Kök neden analizi, hataların en belirgin nedenlerine odaklanarak "
            "benzer hataların gelecekte tekrar ortaya çıkma olasılığını azaltan süreç iyileştirmeleri "
            "sağlar. Test, gereksinimlerin ve kullanıcı hikayelerinin gözden geçirilmesine katılım, "
            "tasarımcılarla/geliştiricilerle işbirliği ve canlıya almadan önce doğrulama yoluyla "
            "yazılımın başarısına katkıda bulunur. Kalite güvence (KG) ile test farklı ama ilişkili "
            "kavramlardır: KG, doğru süreçlere bağlı kalınacağına dair güven sağlamaya odaklanan, "
            "kuruma yönelik bir faaliyettir; test ise KG'nin desteklediği kalite kontrol "
            "faaliyetlerinden biridir ve doğrudan test nesnesinin kalitesini değerlendirir."
        ),
        "content_en": (
            "A person's mistake (human error) can introduce a defect into code or another work "
            "product; when the faulty code is executed, this sometimes — but not always — causes a "
            "failure, since some defects are only triggered by very specific inputs or rare "
            "conditions. There are five common causes of human error:\n\n"
            "1. Time Pressure: The stress of meeting a deadline leads developers or testers to review "
            "code/scenarios less carefully than they should.\n\n"
            "2. Inexperience: People new to a technology or business domain can miss edge cases that "
            "an experienced person would catch automatically.\n\n"
            "3. Miscommunication Within the Team: A requirement or design decision interpreted "
            "differently by different team members can result in inconsistent pieces of code.\n\n"
            "4. Complexity: The more complex a system or business rule is, the harder it becomes for "
            "a single person to correctly picture every scenario.\n\n"
            "5. New or Unfamiliar Technologies: A framework or tool the team is new to can produce "
            "unexpected behavior and defects caused by misuse.\n\n"
            "In addition, environmental conditions such as radiation or electromagnetic interference "
            "can also cause failures. A false positive is a defect reported when none actually "
            "exists; a false negative is an existing defect that testing fails to catch. Root cause "
            "analysis focuses on the most significant causes of defects to drive process improvements "
            "that reduce the likelihood of similar defects recurring. Testing contributes to success "
            "by participating in requirements and user story reviews, collaborating with designers "
            "and developers, and validating the software before it goes live. Quality assurance (QA) "
            "and testing are related but distinct: QA is an organization-focused activity aimed at "
            "providing confidence that the right processes are being followed, while testing is one "
            "of the quality control activities that QA supports, directly assessing the quality of "
            "the test object."
        ),
        "real_world_example_tr": (
            "Bir sigorta şirketinde 'yanlış prim hesaplama' arızasına yol açan hatanın kök nedeni "
            "araştırıldığında, asıl sorunun ürün sahibinin kullanıcı hikayesini net yazmaması (insan "
            "hatası) olduğu ortaya çıkar; bu bulgu üzerine ürün sahipleri için ek bir gözden geçirme "
            "adımı sürece eklenir ve benzer hatalar önlenir."
        ),
        "real_world_example_en": (
            "At an insurance company, investigating the root cause of a 'wrong premium calculation' "
            "failure reveals that the real issue was the product owner writing an unclear user story "
            "(human error); based on this finding, an extra review step is added to the process for "
            "product owners, preventing similar defects."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "sdlc-modelleri-detay",
        "order_index": 26,
        "title_tr": "Sıralı ve Artımlı Yazılım Geliştirme Yaşam Döngüsü Modelleri",
        "title_en": "Sequential and Iterative/Incremental Software Development Life Cycle Models",
        "summary_tr": "Şelale ve V-Model gibi sıralı modeller ile RUP, Scrum ve Kanban gibi artımlı modellerin test açısından karşılaştırılması ve model seçim kriterleri.",
        "summary_en": "Comparing sequential models like Waterfall and V-Model with iterative/incremental models like RUP, Scrum, and Kanban from a testing perspective, and the criteria for choosing a model.",
        "content_tr": (
            "Yazılım geliştirme yaşam döngüsü modelleri genel olarak sıralı ve döngüsel/artımlı "
            "modeller olarak ikiye ayrılır. Altı temel model ve testle ilişkisi şöyledir:\n\n"
            "1. Şelale (Waterfall): Gereksinim, tasarım, kodlama ve test aşamaları birbiri ardına, "
            "geriye dönüşü olmayacak şekilde tamamlanır; test faaliyetleri yalnızca diğer tüm "
            "geliştirme faaliyetleri bittikten sonra başlar, bu da hataların geç bulunması riskini "
            "artırır.\n\n"
            "2. V-Model: Şelale'nin sıralı yapısını korur ama her geliştirme aşamasına karşılık gelen "
            "bir test seviyesi tanımlar (ör. gereksinime karşılık kabul testi, tasarıma karşılık "
            "sistem testi); bu sayede erken test prensibini sürece entegre eder.\n\n"
            "3. RUP (Rational Unified Process): Yazılım özellikleri, görece uzun (2-3 ay) yinelemeli "
            "döngüler halinde geliştirilip test edilir; her döngü kendi içinde küçük bir şelale gibi "
            "işler.\n\n"
            "4. Scrum: Kısa (genellikle birkaç haftalık) sprintler halinde çalışır; her sprint "
            "sonunda potansiyel olarak yayınlanabilir bir artış üretilir ve test, sprint içine tam "
            "olarak entegre edilir.\n\n"
            "5. Kanban: Sabit uzunlukta döngü yoktur; işler sürekli bir akış halinde geliştirilir ve "
            "test edilir, iş öğeleri hazır oldukça teker teker canlıya alınabilir.\n\n"
            "6. Spiral/Prototipleme: Risk analizine dayalı, yinelemeli bir yaklaşımdır; her döngüde "
            "bir prototip oluşturulup değerlendirilir, özellikle belirsizliğin yüksek olduğu "
            "projelerde tercih edilir.\n\n"
            "İyi bir test pratiğinde her geliştirme aktivitesine karşılık gelen bir test aktivitesi "
            "bulunur, her test seviyesinin kendine özgü hedefleri vardır ve test uzmanları "
            "gereksinim/tasarım gibi çalışma ürünlerinin gözden geçirilmesine erken aşamada dahil "
            "olur. Model seçimi; ürünün türü, kurumun önceliği, ürün ve proje riskleri ile ekip/kültür "
            "yapısına göre yapılmalı ve gerekirse aynı proje içinde farklı bileşenler için farklı "
            "modeller birleştirilebilmelidir."
        ),
        "content_en": (
            "SDLC models generally fall into two categories: sequential and iterative/incremental "
            "models. Here are six fundamental models and how each relates to testing:\n\n"
            "1. Waterfall: Requirements, design, coding, and testing are completed one after another "
            "with no going back; testing only begins once all other development activities are done, "
            "increasing the risk of defects being found late.\n\n"
            "2. V-Model: Keeps Waterfall's sequential structure but defines a test level "
            "corresponding to each development phase (e.g. acceptance testing maps to requirements, "
            "system testing maps to design), integrating the early-testing principle into the "
            "process.\n\n"
            "3. RUP (Rational Unified Process): Software features are developed and tested in "
            "relatively long (2-3 month) iterative cycles; each cycle behaves like a small waterfall "
            "on its own.\n\n"
            "4. Scrum: Works in short (usually a few weeks) sprints; each sprint produces a "
            "potentially releasable increment, and testing is fully integrated into the sprint.\n\n"
            "5. Kanban: Has no fixed-length cycle; work is developed and tested in a continuous flow, "
            "and items can be released individually as soon as they're ready.\n\n"
            "6. Spiral/Prototyping: A risk-analysis-driven, iterative approach; each cycle produces a "
            "prototype that gets evaluated, making it especially suitable for projects with high "
            "uncertainty.\n\n"
            "Good testing practice means having a test activity corresponding to each development "
            "activity, giving each test level its own specific objectives, and involving testers "
            "early in reviewing work products such as requirements and design. Model selection should "
            "be based on the type of product, organizational priorities, product and project risks, "
            "and team/culture — and different models can even be combined for different components "
            "within the same project when appropriate."
        ),
        "real_world_example_tr": (
            "Bir IoT şirketi, güvenlik açısından kritik olan cihazın gömülü yazılımını erken test "
            "prensibini zorunlu kılan V-Model ile geliştirirken, aynı ürünün eşlik eden mobil "
            "uygulamasını Scrum ile iki haftalık sprintler halinde geliştirip test eder."
        ),
        "real_world_example_en": (
            "An IoT company develops the security-critical embedded firmware of its device using "
            "V-Model, which enforces the early-testing principle, while developing and testing the "
            "companion mobile app for the same product using Scrum with two-week sprints."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "test-teknikleri-kategorileri-ve-secimi",
        "order_index": 27,
        "title_tr": "Test Tekniklerinin Kategorileri ve Seçim Faktörleri",
        "title_en": "Categories of Test Techniques and the Factors Influencing Their Selection",
        "summary_tr": "Kara kutu, beyaz kutu ve tecrübeye dayalı tekniklerin ortak özellikleri ile doğru tekniği seçerken dikkate alınması gereken faktörler.",
        "summary_en": "The common characteristics of black-box, white-box, and experience-based techniques, and the factors to weigh when choosing the right technique.",
        "content_tr": (
            "Test tasarım teknikleri üç ana kategoriye ayrılır:\n\n"
            "1. Kara Kutu (Davranışsal) Teknikler: Gereksinim dokümanları, spesifikasyonlar, kullanım "
            "senaryoları veya kullanıcı hikayeleri gibi bir 'test esasının' analizine dayanır; test "
            "nesnesinin iç yapısını dikkate almadan hem fonksiyonel hem fonksiyonel olmayan testlere "
            "uygulanabilir ve kapsamı test esasındaki ögelere göre ölçülür (ör. denklik sınıfları, "
            "karar tablosu).\n\n"
            "2. Beyaz Kutu (Yapısal) Teknikler: Test nesnesinin mimarisi, ayrıntılı tasarımı veya "
            "kodunun analizine dayanır; iç yapı ve işlemlere odaklanır ve kapsamı seçilen bir yapı "
            "(kod, mimari) içindeki test edilen ögelere göre ölçülür (ör. komut/karar kapsamı).\n\n"
            "3. Tecrübeye Dayalı Teknikler: Test uzmanlarının, geliştiricilerin, kullanıcıların ve "
            "diğer paydaşların bilgi ve tecrübesinden yararlanır (ör. hata tahminleme, keşif "
            "testleri); genellikle diğer iki kategoriyle birlikte kullanılır.\n\n"
            "Hangi tekniğin seçileceği birçok faktöre bağlıdır; en önemli beş faktör şunlardır:\n\n"
            "1. Birim/Sistem Tipi ve Karmaşıklığı: Basit bir form ile karmaşık bir iş kuralı motoru "
            "farklı tekniklere ihtiyaç duyar.\n\n"
            "2. Yasal Standartlar ve Sözleşme Gereksinimleri: Bazı sektörlerde (ör. sağlık, finans) "
            "belirli tekniklerin kullanılması düzenleyici kurumlarca zorunlu tutulabilir.\n\n"
            "3. Risk Seviyesi ve Çeşitleri: Riski yüksek alanlarda daha kapsamlı ve resmi teknikler "
            "(ör. karar tablosu, kapsam analizi) tercih edilir.\n\n"
            "4. Mevcut Kaynaklar: Test uzmanının bilgi/becerisi, kullanılabilir araçlar, süre ve "
            "bütçe hangi tekniklerin pratikte uygulanabilir olduğunu belirler.\n\n"
            "5. SDLC Modeli ve Ekip Deneyimi: Çevik bir ortamda hafif/hızlı teknikler tercih "
            "edilirken, sıralı bir modelde daha resmi teknikler uygulanabilir; ekibin bir teknikle "
            "geçmiş deneyimi de seçimi etkiler.\n\n"
            "En iyi sonuçlar genellikle bu tekniklerin birbiriyle kombine edilmesiyle elde edilir."
        ),
        "content_en": (
            "Test design techniques fall into three main categories:\n\n"
            "1. Black-Box (Behavioral) Techniques: Based on analyzing a 'test basis' such as "
            "requirements documents, specifications, use cases, or user stories; can be applied to "
            "both functional and non-functional testing without considering the internal structure "
            "of the test object, and coverage is measured against elements of the test basis (e.g. "
            "equivalence partitioning, decision tables).\n\n"
            "2. White-Box (Structural) Techniques: Based on analyzing the architecture, detailed "
            "design, or code of the test object; focus on internal structure and processing, and "
            "coverage is measured against elements within a chosen structure such as code or "
            "architecture (e.g. statement/decision coverage).\n\n"
            "3. Experience-Based Techniques: Draw on the knowledge and experience of testers, "
            "developers, users, and other stakeholders (e.g. error guessing, exploratory testing); "
            "usually combined with the other two categories.\n\n"
            "Which technique to choose depends on many factors; the five most important are:\n\n"
            "1. Type and Complexity of the Unit/System: A simple form and a complex business-rule "
            "engine call for different techniques.\n\n"
            "2. Legal Standards and Contractual Requirements: In some industries (e.g. healthcare, "
            "finance), regulators may mandate the use of specific techniques.\n\n"
            "3. Risk Level and Types: Higher-risk areas call for more thorough, formal techniques "
            "(e.g. decision tables, coverage analysis).\n\n"
            "4. Available Resources: The tester's knowledge/skills, available tools, time, and "
            "budget determine which techniques are practically feasible.\n\n"
            "5. SDLC Model and Team Experience: An agile environment favors lightweight, fast "
            "techniques, while a sequential model can accommodate more formal ones; the team's past "
            "experience with a technique also shapes the choice.\n\n"
            "The best results are usually achieved by combining these techniques."
        ),
        "real_world_example_tr": (
            "Bir bankacılık uygulamasında yasal uyumluluk gereksinimleri nedeniyle karma faiz/komisyon "
            "kuralları için karar tablosu testi (kara kutu) zorunlu tutulurken, ödeme motorunun kritik "
            "hesaplama modülü için ayrıca karar kapsamı (beyaz kutu) hedeflenir; deneyimli bir test "
            "uzmanı da geçmiş üretim arızalarına dayanarak hata tahminleme (tecrübeye dayalı) uygular."
        ),
        "real_world_example_en": (
            "In a banking application, decision table testing (black-box) is mandated for complex "
            "interest/commission rules due to regulatory requirements, while decision coverage "
            "(white-box) is additionally targeted for the payment engine's critical calculation "
            "module; an experienced tester also applies error guessing (experience-based) based on "
            "past production failures."
        ),
    },
    {
        "category": TopicCategory.ISTQB,
        "slug": "kullanim-senaryosu-testi",
        "order_index": 28,
        "title_tr": "Kullanım Senaryosu Testi (Use Case Testing)",
        "title_en": "Use Case Testing",
        "summary_tr": "Aktörler ve sistem arasındaki etkileşimleri modelleyen kullanım senaryolarından test senaryoları türetme tekniği.",
        "summary_en": "A technique for deriving test cases from use cases that model the interactions between actors and the system.",
        "content_tr": (
            "Kullanım senaryosu testi, farklı profildeki kullanıcıların (aktörlerin) yazılımla "
            "etkileşimlerini modellemek için kullanılan kullanım senaryolarından test senaryoları elde "
            "eden bir kara kutu tekniğidir. Bir kullanım senaryosu, bir aktörün (kullanıcı, harici "
            "donanım veya başka bir sistem) sistemle işbirliği içinde gerçekleştirebileceği bazı "
            "davranışları; ön koşullar, ardışık etkileşimler/aktiviteler ve artkoşullar ile birlikte, "
            "doğal bir dille tanımlar. Her kullanım senaryosu, temel (normal) davranışın yanı sıra "
            "alternatif ve istisnai davranışları (hata durumlarını) da içerecek şekilde tasarlanır; "
            "test senaryoları bu tanımlanmış davranış varyasyonlarının (temel, alternatif, istisnai) "
            "her birini denemek için oluşturulur. Kapsam, test edilen kullanım senaryosu "
            "davranışlarının (senaryo adımlarının) sayısının toplam davranış sayısına bölünmesiyle "
            "ölçülür ve normalde yüzde olarak ifade edilir. Bu teknik özellikle iş süreçlerini uçtan "
            "uca test etmek ve kabul testlerinde gerçek kullanıcı akışlarını doğrulamak için değerlidir."
        ),
        "content_en": (
            "Use case testing is a black-box technique that derives test cases from use cases, which "
            "model the interactions between different types of users (actors) and the system. A use "
            "case describes, in natural language, some behavior that an actor (a user, external "
            "hardware, or another system) can carry out in collaboration with the system, along with "
            "its preconditions, the sequence of interactions/activities, and postconditions. Each use "
            "case is designed to cover not only the basic (normal) behavior but also alternative and "
            "exceptional behaviors (error handling); test cases are created to exercise each of these "
            "defined behavior variations (basic, alternative, exceptional). Coverage is measured as the "
            "number of use case behaviors (scenario steps) tested divided by the total number of "
            "behaviors, usually expressed as a percentage. This technique is especially valuable for "
            "testing business processes end-to-end and for validating real user flows during acceptance "
            "testing."
        ),
        "real_world_example_tr": (
            "Bir e-ticaret sitesinde 'sipariş verme' kullanım senaryosu için temel akış (ürün seç, "
            "sepete ekle, ödeme yap, sipariş onayı al) test edilirken; alternatif akış olarak 'kupon "
            "kodu uygulama', istisnai akış olarak da 'stokta ürün kalmaması' veya 'ödeme reddi' "
            "senaryoları ayrı test senaryolarıyla doğrulanır."
        ),
        "real_world_example_en": (
            "For the 'place an order' use case on an e-commerce site, the basic flow (select product, "
            "add to cart, pay, receive order confirmation) is tested, while an alternative flow such as "
            "'apply a coupon code' and exceptional flows such as 'item out of stock' or 'payment "
            "declined' are each verified with separate test cases."
        ),
    },
    {
        "category": TopicCategory.SOFT_SKILLS,
        "slug": "etkili-iletisim",
        "order_index": 1,
        "title_tr": "Test Ekiplerinde Etkili İletişim",
        "title_en": "Effective Communication in Test Teams",
        "summary_tr": "Bir bug raporunu geliştiriciyle tartışırken savunmacı değil, net ve veri odaklı olmak.",
        "summary_en": "Being clear and data-driven — not defensive — when discussing a bug report with a developer.",
        "content_tr": (
            "Test mühendisleri sık sık 'kötü haber' iletir (bulunan hatalar). Etkili iletişim; suçlayıcı "
            "değil açıklayıcı dil kullanmayı ('bu buggy' yerine 'şu adımlarda şu davranışı gözlemledim'), "
            "adım adım tekrar edilebilir senaryo sunmayı ve geliştiricinin bakış açısını dinlemeyi içerir. "
            "Yazılı iletişimde (bug raporu, Slack mesajı) netlik, sözlü iletişimde ise empati kritik önem "
            "taşır."
        ),
        "content_en": (
            "Testers often deliver 'bad news' (found defects). Effective communication means using "
            "descriptive, non-blaming language ('here's what I observed with these steps' instead of "
            "'this is buggy'), providing a clear reproducible scenario, and listening to the developer's "
            "perspective. Clarity matters in written communication (bug reports, Slack), empathy matters "
            "in verbal communication."
        ),
        "real_world_example_tr": (
            "Bir test mühendisi, geliştiriciye 'kodun çalışmıyor' demek yerine ekran görüntüsü, adımlar "
            "ve beklenen/gerçekleşen davranışı içeren bir bug raporu paylaşarak tartışmayı verimli "
            "kılar."
        ),
        "real_world_example_en": (
            "Instead of telling a developer 'your code doesn't work', a tester shares a bug report with "
            "a screenshot, reproduction steps, and expected vs. actual behavior — keeping the discussion "
            "productive."
        ),
    },
    {
        "category": TopicCategory.SOFT_SKILLS,
        "slug": "geri-bildirim-verme-alma",
        "order_index": 2,
        "title_tr": "Geri Bildirim Verme ve Alma",
        "title_en": "Giving and Receiving Feedback",
        "summary_tr": "Code review ve retrospektiflerde yapıcı geri bildirim verme sanatı.",
        "summary_en": "The art of giving constructive feedback in code reviews and retrospectives.",
        "content_tr": (
            "Yapıcı geri bildirim; kişiyi değil davranışı hedef alır, somut örnek verir ve iyileştirme "
            "önerisiyle biter (SBI modeli: Situation-Behavior-Impact). Geri bildirim alırken savunmaya "
            "geçmeden dinlemek ve 'teşekkür ederim, düşüneceğim' diyebilmek de aynı derecede önemli bir "
            "beceridir."
        ),
        "content_en": (
            "Constructive feedback targets the behavior, not the person, gives a concrete example, and "
            "ends with a suggestion (SBI model: Situation-Behavior-Impact). Receiving feedback without "
            "becoming defensive, and being able to say 'thanks, let me think about that', is an equally "
            "important skill."
        ),
        "real_world_example_tr": (
            "Sprint retrospektifinde bir test mühendisi 'geçen sprintte test ortamı geç hazır olduğu "
            "için (durum) test süremiz kısaldı (etki), önümüzdeki sprintte ortamı bir gün önce "
            "hazırlayabilir miyiz (öneri)?' diyerek yapıcı geri bildirim verir."
        ),
        "real_world_example_en": (
            "In a sprint retrospective, a tester says: 'Last sprint the test environment was ready late "
            "(situation), which shortened our testing time (impact) — could we prepare it a day earlier "
            "next sprint (suggestion)?' — a constructive feedback example."
        ),
    },
    {
        "category": TopicCategory.SOFT_SKILLS,
        "slug": "zaman-yonetimi",
        "order_index": 3,
        "title_tr": "Test Sürecinde Zaman Yönetimi ve Önceliklendirme",
        "title_en": "Time Management and Prioritization in Testing",
        "summary_tr": "Sınırlı sprint süresinde riske dayalı test önceliklendirmesi yapmak.",
        "summary_en": "Doing risk-based test prioritization within a limited sprint timeframe.",
        "content_tr": (
            "Zaman her zaman kısıtlıdır; her şeyi test etmek mümkün değildir. Risk bazlı test "
            "önceliklendirmesi; 'bu özellik ne kadar sık kullanılıyor' ve 'hata çıkarsa etkisi ne kadar "
            "büyük' sorularına göre test efor'unu dağıtır. Pomodoro gibi teknikler ve net bir test "
            "planı, dağınıklığı önler."
        ),
        "content_en": (
            "Time is always limited; testing everything is not possible. Risk-based test prioritization "
            "allocates effort based on 'how often is this feature used' and 'how big is the impact if it "
            "fails'. Techniques like Pomodoro and a clear test plan prevent scattered effort."
        ),
        "real_world_example_tr": (
            "Sprint sonuna 1 gün kala, test mühendisi az kullanılan 'profil fotoğrafı çerçevesi' "
            "özelliği yerine, tüm kullanıcıları etkileyen 'ödeme akışı' regresyon testlerine öncelik "
            "verir."
        ),
        "real_world_example_en": (
            "With one day left before sprint end, a tester prioritizes regression testing of the "
            "'checkout flow' (affects all users) over the rarely used 'profile picture frame' feature."
        ),
    },
    {
        "category": TopicCategory.SOFT_SKILLS,
        "slug": "takim-calismasi-agile",
        "order_index": 4,
        "title_tr": "Agile Ortamda Takım Çalışması",
        "title_en": "Teamwork in an Agile Environment",
        "summary_tr": "Test mühendisinin daily stand-up ve sprint planlamalarında proaktif rolü.",
        "summary_en": "The tester's proactive role in daily stand-ups and sprint planning.",
        "content_tr": (
            "Agile'da test, sprint sonunda değil sprint boyunca sürekli yapılır. Test mühendisinin "
            "takım çalışmasındaki rolü; daily stand-up'ta blokajları erken paylaşmak, geliştiricilerle "
            "'testability' (test edilebilirlik) konusunda önceden konuşmak ve 'definition of done' "
            "içine test kriterlerini dahil etmektir."
        ),
        "content_en": (
            "In Agile, testing happens continuously throughout the sprint, not just at the end. The "
            "tester's role in teamwork includes surfacing blockers early in daily stand-ups, discussing "
            "'testability' with developers ahead of time, and making sure test criteria are part of the "
            "'definition of done'."
        ),
        "real_world_example_tr": (
            "Bir test mühendisi, sprint planlamasında 'bu API için test ortamında mock veri "
            "sağlanmazsa test edemem' diyerek testability engelini geliştirme başlamadan önce ortaya "
            "çıkarır."
        ),
        "real_world_example_en": (
            "During sprint planning, a tester flags: 'I can't test this API without mock data in the "
            "test environment' — surfacing a testability blocker before development even starts."
        ),
    },
    {
        "category": TopicCategory.SOFT_SKILLS,
        "slug": "elestirel-dusunme",
        "order_index": 5,
        "title_tr": "Eleştirel Düşünme ve Meraklı Zihniyet",
        "title_en": "Critical Thinking and a Curious Mindset",
        "summary_tr": "İyi bir test mühendisini ayıran en önemli zihniyet: 'Peki ya...?' diye sorabilmek.",
        "summary_en": "The mindset that sets great testers apart: being able to ask 'What if...?'.",
        "content_tr": (
            "İyi bir test mühendisi, gereksinimi olduğu gibi kabul etmek yerine 'peki kullanıcı bunu "
            "yanlış sırada yaparsa?', 'ya internet bağlantısı test ortasında koparsa?' gibi sorular "
            "sorar. Bu eleştirel düşünme becerisi, sistemin dokümante edilmemiş varsayımlarını ortaya "
            "çıkarır."
        ),
        "content_en": (
            "A great tester doesn't just accept requirements at face value — they ask 'what if the user "
            "does this out of order?' or 'what if the connection drops mid-test?'. This critical "
            "thinking skill surfaces undocumented assumptions in the system."
        ),
        "real_world_example_tr": (
            "Bir mobil bankacılık uygulamasında test mühendisi, para transferi sırasında uygulamayı "
            "arka plana alıp tekrar öne getirerek işlemin durumunu kontrol eder ve dokümante edilmemiş "
            "bir 'çift işlem' hatasını bulur."
        ),
        "real_world_example_en": (
            "In a mobile banking app, a tester backgrounds and re-opens the app mid-transfer to check "
            "the transaction state, uncovering an undocumented 'double transaction' bug."
        ),
    },
]

INTERVIEW_QUESTIONS = [
    {
        "difficulty": QuestionDifficulty.JUNIOR,
        "order_index": 1,
        "tags": "sdlc,fundamentals",
        "question_tr": "SDLC nedir ve aşamaları nelerdir?",
        "question_en": "What is SDLC and what are its phases?",
        "answer_tr": (
            "SDLC (Software Development Life Cycle), bir yazılımın fikir aşamasından bakıma kadar "
            "geçtiği süreçtir: Gereksinim Analizi, Tasarım, Geliştirme, Test, Dağıtım, Bakım. "
            "Mülakatta hangi SDLC modelini (Waterfall, Agile, V-Model) kullandığınızı ve test "
            "ekibinin her aşamadaki rolünü örnekle anlatmanız beklenir."
        ),
        "answer_en": (
            "SDLC (Software Development Life Cycle) is the process software goes through from idea to "
            "maintenance: Requirements, Design, Development, Testing, Deployment, Maintenance. In an "
            "interview, be ready to name which model you used (Waterfall, Agile, V-Model) and describe "
            "the test team's role at each phase with an example."
        ),
        "real_world_example_tr": (
            "'Önceki şirketimde Scrum kullanıyorduk, ben her sprint planlamada gereksinimleri "
            "gözden geçirip test edilebilirlik açısından erken geri bildirim veriyordum' şeklinde "
            "kişisel deneyimle desteklemek cevabı güçlendirir."
        ),
        "real_world_example_en": (
            "Strengthen your answer with real experience: 'At my previous company we used Scrum, and I "
            "reviewed requirements during sprint planning to give early feedback on testability.'"
        ),
    },
    {
        "difficulty": QuestionDifficulty.JUNIOR,
        "order_index": 2,
        "tags": "black-box,white-box",
        "question_tr": "Black-box testing ile White-box testing arasındaki fark nedir?",
        "question_en": "What is the difference between black-box and white-box testing?",
        "answer_tr": (
            "Black-box testing, iç kod yapısı bilinmeden sadece girdi/çıktı davranışına bakarak yapılır "
            "(fonksiyonel testler genelde böyledir). White-box testing ise kodun iç yapısını, mantığını "
            "ve yollarını (code path) bilerek yapılır (genelde unit test yazan geliştiriciler kullanır). "
            "Gray-box testing ise ikisinin karışımıdır."
        ),
        "answer_en": (
            "Black-box testing is done without knowledge of internal code, based only on input/output "
            "behavior (typical for functional testing). White-box testing is done with knowledge of the "
            "internal code structure and logic (typically done by developers writing unit tests). "
            "Gray-box testing combines both."
        ),
        "real_world_example_tr": (
            "Bir QA mühendisi login ekranını black-box olarak test ederken sadece 'doğru/yanlış şifre "
            "girince ne oluyor' sorusuyla ilgilenir; geliştirici ise şifre hash'leme fonksiyonunun iç "
            "mantığını white-box test eder."
        ),
        "real_world_example_en": (
            "A QA engineer black-box tests the login screen by only checking 'what happens with a "
            "correct/incorrect password', while a developer white-box tests the internal logic of the "
            "password hashing function."
        ),
    },
    {
        "difficulty": QuestionDifficulty.JUNIOR,
        "order_index": 3,
        "tags": "test-case,test-scenario",
        "question_tr": "Test case ile test scenario arasındaki fark nedir?",
        "question_en": "What is the difference between a test case and a test scenario?",
        "answer_tr": (
            "Test scenario, test edilecek yüksek seviye bir konudur ('kullanıcı giriş yapabilmeli'). "
            "Test case ise bu senaryoyu doğrulamak için adım adım yazılmış, girdi/beklenen çıktı içeren "
            "somut bir test birimidir. Bir senaryodan birden fazla test case türetilebilir."
        ),
        "answer_en": (
            "A test scenario is a high-level item to be tested ('user should be able to log in'). A "
            "test case is a concrete, step-by-step test unit with inputs and expected outputs that "
            "verifies that scenario. Multiple test cases can be derived from a single scenario."
        ),
        "real_world_example_tr": (
            "'Kullanıcı giriş yapabilmeli' senaryosundan, 'doğru bilgilerle giriş', 'yanlış şifreyle "
            "giriş', 'boş alanla giriş' gibi ayrı test case'ler türetilir."
        ),
        "real_world_example_en": (
            "From the scenario 'user should be able to log in', separate test cases are derived: "
            "'login with valid credentials', 'login with wrong password', 'login with empty field'."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 4,
        "tags": "regression",
        "question_tr": "Regression testing nedir ve ne zaman yapılır?",
        "question_en": "What is regression testing and when is it performed?",
        "answer_tr": (
            "Regression testing, yapılan bir kod değişikliğinin (bug fix, yeni özellik) mevcut "
            "işlevselliği bozup bozmadığını kontrol etmek için önceden var olan testlerin tekrar "
            "çalıştırılmasıdır. Her sürümden önce, özellikle CI/CD pipeline'ında otomatikleştirilerek "
            "sık sık çalıştırılır."
        ),
        "answer_en": (
            "Regression testing re-runs existing tests to verify that a code change (bug fix, new "
            "feature) hasn't broken existing functionality. It's typically run before every release, "
            "and often automated as part of a CI/CD pipeline for frequent execution."
        ),
        "real_world_example_tr": (
            "Ödeme yöntemine 'Apple Pay' eklendiğinde, ekip mevcut 'kredi kartı ile ödeme' ve 'kapıda "
            "ödeme' akışlarının hâlâ çalıştığını doğrulamak için regresyon test paketini otomatik "
            "olarak çalıştırır."
        ),
        "real_world_example_en": (
            "When 'Apple Pay' is added as a payment method, the team runs the automated regression "
            "suite to confirm existing 'credit card' and 'cash on delivery' flows still work."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 5,
        "tags": "smoke,sanity",
        "question_tr": "Smoke testing ve Sanity testing arasındaki fark nedir?",
        "question_en": "What is the difference between smoke testing and sanity testing?",
        "answer_tr": (
            "Smoke testing, yeni bir build alındığında sistemin temel işlevlerinin ('uygulama açılıyor "
            "mu, giriş yapılabiliyor mu') çalışıp çalışmadığını hızlıca kontrol eder — daha derin teste "
            "geçmeye değip değmediğine karar verilir. Sanity testing ise küçük bir değişiklik/fix "
            "sonrası, ilgili spesifik alanın mantıklı çalıştığını hızlıca doğrulayan dar kapsamlı bir "
            "testtir."
        ),
        "answer_en": (
            "Smoke testing quickly checks that a new build's core functions work ('does the app launch, "
            "can you log in') to decide whether deeper testing is worthwhile. Sanity testing is a "
            "narrow, quick check that a specific area works logically after a small change or fix."
        ),
        "real_world_example_tr": (
            "Yeni bir build QA'ya geldiğinde önce smoke test yapılır (uygulama açılıyor mu); şifre "
            "sıfırlama hatası düzeltildiğinde ise sadece o akış sanity test ile hızlıca kontrol edilir."
        ),
        "real_world_example_en": (
            "When a new build arrives, QA first runs a smoke test (does the app launch); after a "
            "password-reset bug fix, only that flow is quickly checked with a sanity test."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 6,
        "tags": "test-plan,test-strategy",
        "question_tr": "Test Plan ile Test Strategy arasındaki fark nedir?",
        "question_en": "What is the difference between a Test Plan and a Test Strategy?",
        "answer_tr": (
            "Test Strategy, organizasyon veya proje genelinde geçerli olan yüksek seviye, genelde "
            "değişmeyen test yaklaşımını tanımlar (hangi test seviyeleri kullanılacak, otomasyon "
            "yaklaşımı vb.). Test Plan ise belirli bir proje/sürüm için kapsam, zaman çizelgesi, "
            "kaynaklar, riskler ve giriş/çıkış kriterlerini içeren somut bir belgedir."
        ),
        "answer_en": (
            "A Test Strategy defines the high-level, generally stable testing approach across an "
            "organization or project (which test levels to use, automation approach, etc). A Test Plan "
            "is a concrete document for a specific project/release covering scope, schedule, resources, "
            "risks, and entry/exit criteria."
        ),
        "real_world_example_tr": (
            "Şirketin test strateji dokümanı 'tüm API'lar için otomatik regresyon testi zorunludur' "
            "derken, bir sürümün test planı 'bu sürümde 3 yeni API endpoint'i test edilecek, süre 5 "
            "gün, sorumlu kişi X' gibi somut detayları içerir."
        ),
        "real_world_example_en": (
            "The company's test strategy states 'automated regression testing is mandatory for all "
            "APIs', while a release's test plan gives concrete details: '3 new API endpoints to test "
            "this release, 5-day timeline, owner: X'."
        ),
    },
    {
        "difficulty": QuestionDifficulty.SENIOR,
        "order_index": 7,
        "tags": "test-pyramid,automation",
        "question_tr": "Test Pyramid (Test Piramidi) nedir ve neden önemlidir?",
        "question_en": "What is the Test Pyramid and why does it matter?",
        "answer_tr": (
            "Test Piramidi; en altta çok sayıda hızlı ve ucuz Unit Test, ortada daha az sayıda "
            "Integration/API Test, en üstte ise az sayıda yavaş ve pahalı UI/E2E Test (örn. Selenium) "
            "olması gerektiğini savunan bir modeldir. Amaç, hataları mümkün olduğunca erken ve ucuz "
            "katmanda yakalamaktır. Piramidin tersine dönmesi ('ice cream cone' anti-pattern) yavaş, "
            "kırılgan test paketlerine yol açar."
        ),
        "answer_en": (
            "The Test Pyramid model argues for many fast, cheap Unit Tests at the base, fewer "
            "Integration/API Tests in the middle, and few slow, expensive UI/E2E Tests (e.g. Selenium) "
            "at the top. The goal is to catch defects as early and cheaply as possible. An inverted "
            "pyramid ('ice cream cone' anti-pattern) leads to slow, fragile test suites."
        ),
        "real_world_example_tr": (
            "Bir ekip, tüm mantığı Selenium ile UI üzerinden test ettiği için test paketi 3 saat "
            "sürüyordu; kritik iş mantığını unit ve API testlere taşıyınca süre 20 dakikaya indi ve "
            "flaky testler azaldı."
        ),
        "real_world_example_en": (
            "A team's test suite took 3 hours because all logic was tested through the UI with "
            "Selenium; after moving critical business logic to unit and API tests, the suite dropped to "
            "20 minutes with far fewer flaky tests."
        ),
    },
    {
        "difficulty": QuestionDifficulty.SENIOR,
        "order_index": 8,
        "tags": "flaky-test,automation",
        "question_tr": "Flaky test nedir ve nasıl ele alınmalıdır?",
        "question_en": "What is a flaky test and how should it be handled?",
        "answer_tr": (
            "Flaky test, kod değişmediği halde bazen geçen bazen başarısız olan testtir. Genellikle "
            "zamanlama sorunları (yetersiz bekleme/senkronizasyon), test verisi izolasyonu eksikliği, "
            "paralel test çalıştırmadaki kaynak çakışmaları veya dış servislere olan bağımlılıklardan "
            "kaynaklanır. Çözüm: sabit sleep yerine explicit wait/polling kullanmak, testleri birbirinden "
            "izole etmek, dış servisleri mock'lamak ve flaky testleri karantinaya alıp kök nedeni "
            "araştırmak."
        ),
        "answer_en": (
            "A flaky test is one that sometimes passes and sometimes fails without any code change. "
            "Common causes: timing issues (insufficient waits/synchronization), lack of test data "
            "isolation, resource contention in parallel runs, or dependencies on external services. "
            "Fixes: use explicit waits/polling instead of hard sleeps, isolate tests from each other, "
            "mock external services, and quarantine flaky tests while investigating the root cause."
        ),
        "real_world_example_tr": (
            "Bir Selenium test paketinde 'Thread.sleep(2000)' kullanan bir test, yavaş CI sunucusunda "
            "zaman zaman başarısız oluyordu; explicit WebDriverWait ile elementin görünür olmasını "
            "beklemeye geçilince flaky davranış ortadan kalktı."
        ),
        "real_world_example_en": (
            "A Selenium test using 'Thread.sleep(2000)' occasionally failed on a slower CI server; "
            "switching to an explicit WebDriverWait for element visibility eliminated the flaky "
            "behavior."
        ),
    },
    {
        "difficulty": QuestionDifficulty.JUNIOR,
        "order_index": 9,
        "tags": "test-process,fundamentals",
        "question_tr": "Test sürecinin temel aktiviteleri nelerdir?",
        "question_en": "What are the core activities of the test process?",
        "answer_tr": (
            "ISTQB'ye göre test süreci test planlama, test gözetimi ve kontrolü, test analizi, test "
            "tasarımı, test uyarlama, test koşumu ve test tamamlama aktivitelerinden oluşur. Bu "
            "aktiviteler sıralı değil, sıklıkla birbiriyle örtüşen ve tekrar eden bir şekilde yürütülür."
        ),
        "answer_en": (
            "Per ISTQB, the test process consists of test planning, test monitoring & control, test "
            "analysis, test design, test implementation, test execution, and test completion. These "
            "activities aren't strictly sequential — they often overlap and repeat."
        ),
        "real_world_example_tr": (
            "'Önceki projemde test tamamlama aktivitesinde, otomatikleştirmeye değer test senaryolarını "
            "not alıp bir sonraki sprint'e taşıyorduk' demek, sürecin sadece koşum ile bitmediğini "
            "anladığınızı gösterir."
        ),
        "real_world_example_en": (
            "Saying 'In my last project, during test completion we noted which cases were worth "
            "automating and carried that into the next sprint' shows you understand the process doesn't "
            "end at execution."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 10,
        "tags": "psychology,independence",
        "question_tr": "Neden geliştiriciler kendi kodlarındaki hataları bulmakta zorlanır?",
        "question_en": "Why do developers struggle to find bugs in their own code?",
        "answer_tr": (
            "Doğrulama yanlılığı (confirmation bias) nedeniyle, kodu yazan kişi zihninde 'doğru "
            "çalışıyor' varsayımını kurar ve bu varsayımın dışındaki senaryoları test etmekte "
            "zorlanır. Bağımsız bir test uzmanı farklı bir bakış açısıyla, dokümante edilmemiş "
            "varsayımları sorgulayarak farklı türde hatalar bulabilir. Ancak tam bağımsızlık her zaman "
            "en iyisi değildir; bağlam bilgisi kaybı gibi sakıncaları da vardır."
        ),
        "answer_en": (
            "Due to confirmation bias, the person who wrote the code has already built a mental model "
            "of it 'working correctly' and struggles to test outside that model. An independent tester, "
            "with a different perspective, can question undocumented assumptions and find different "
            "kinds of defects. Full independence isn't always ideal, though — it comes with drawbacks "
            "like losing context."
        ),
        "real_world_example_tr": (
            "'Bir geliştirici para transferi fonksiyonunu hep pozitif tutarlarla test etti çünkü "
            "negatif tutar girileceğini düşünmemişti; ben test ederken -100 girip kritik bir hata "
            "buldum' örneği, doğrulama yanlılığını somutlaştırır."
        ),
        "real_world_example_en": (
            "'A developer only tested a transfer function with positive amounts because they never "
            "considered a negative input; I tried -100 and found a critical bug' — a concrete example "
            "of confirmation bias in action."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 11,
        "tags": "test-types,non-functional",
        "question_tr": "Fonksiyonel test ile fonksiyonel olmayan test arasındaki fark nedir?",
        "question_en": "What is the difference between functional and non-functional testing?",
        "answer_tr": (
            "Fonksiyonel testler sistemin 'ne yaptığını', yani gereksinimlerde tanımlanan işlevleri "
            "doğru yerine getirip getirmediğini kontrol eder. Fonksiyonel olmayan testler ise bunu "
            "'ne kadar iyi' yaptığını ölçer: performans, kullanılabilirlik, güvenlik, taşınabilirlik "
            "gibi. Fonksiyonel olmayan testlerin geç yapılması, projenin sonunda ciddi ve pahalı "
            "risklere yol açabilir, bu yüzden erken ve her seviyede yapılmalıdır."
        ),
        "answer_en": (
            "Functional tests check 'what' the system does — whether it correctly implements the "
            "functions defined in requirements. Non-functional tests measure 'how well' it does that: "
            "performance, usability, security, portability, etc. Leaving non-functional testing too "
            "late can create serious, costly risk near the end of a project, so it should happen early "
            "and at every level."
        ),
        "real_world_example_tr": (
            "Bir arama özelliğinin doğru sonuçları döndürmesi fonksiyonel test, 10.000 eş zamanlı "
            "kullanıcı altında 2 saniyede yanıt vermesi ise fonksiyonel olmayan (performans) test "
            "konusudur."
        ),
        "real_world_example_en": (
            "A search feature returning correct results is a functional test concern; it responding "
            "within 2 seconds under 10,000 concurrent users is a non-functional (performance) test "
            "concern."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 12,
        "tags": "maintenance,impact-analysis",
        "question_tr": "Bakım testi (maintenance testing) nedir ve etki analizinin rolü nedir?",
        "question_en": "What is maintenance testing and what role does impact analysis play?",
        "answer_tr": (
            "Bakım testi, üretimde olan bir sistemde yapılan değişiklikleri (hata düzeltme, yeni "
            "özellik, ortam güncellemesi) ve bu değişikliklerin dokunmadığı düşünülen kısımları test "
            "etmektir. Etki analizi, bir değişikliğin hangi alanları etkileyebileceğini önceden "
            "belirleyerek regresyon test kapsamının doğru şekilde daraltılmasını sağlar; gereksinimler "
            "güncel değilse veya izlenebilirlik zayıfsa bu analiz zorlaşır."
        ),
        "answer_en": (
            "Maintenance testing covers changes made to a live system (bug fixes, new features, "
            "environment updates) as well as the parts assumed to be unaffected. Impact analysis "
            "identifies which areas a change might affect ahead of time, helping properly scope the "
            "regression test effort; it becomes harder when requirements are outdated or traceability "
            "is weak."
        ),
        "real_world_example_tr": (
            "'Veritabanı sürümünü yükselttiğimizde etki analiziyle hangi modüllerin risk altında "
            "olduğunu belirleyip regresyon testlerimizi o modüllere odakladık' demek, hem kavramı hem "
            "pratik uygulamayı gösterir."
        ),
        "real_world_example_en": (
            "'When we upgraded our database version, impact analysis told us which modules were at "
            "risk, so we focused regression testing there' demonstrates both the concept and practical "
            "application."
        ),
    },
    {
        "difficulty": QuestionDifficulty.JUNIOR,
        "order_index": 13,
        "tags": "static-testing",
        "question_tr": "Statik test ile dinamik test arasındaki fark nedir?",
        "question_en": "What is the difference between static and dynamic testing?",
        "answer_tr": (
            "Statik test, bir çalışma ürününü (doküman, kod) çalıştırmadan doğrudan inceleyerek "
            "(gözden geçirme, statik analiz) hata bulur. Dinamik test ise yazılımı gerçekten "
            "çalıştırarak test eder. Statik testler, dinamik testin bulamayacağı hataları (gereksinim "
            "boşlukları, tasarım kusurları) çok daha erken ve ucuza bulabilir."
        ),
        "answer_en": (
            "Static testing finds defects by examining a work product (document, code) directly "
            "without executing it (reviews, static analysis). Dynamic testing actually runs the "
            "software. Static testing can catch defects dynamic testing can't (requirement gaps, "
            "design flaws) much earlier and more cheaply."
        ),
        "real_world_example_tr": (
            "'Kodlama başlamadan önce gereksinim dokümanını gözden geçirip belirsiz bir kabul kriterini "
            "erkenden yakaladık, bu sayede boşa geliştirme yapılmadı' örneği statik testin faydasını "
            "gösterir."
        ),
        "real_world_example_en": (
            "'We reviewed the requirements doc before coding started and caught an ambiguous acceptance "
            "criterion early, avoiding wasted development effort' illustrates the value of static "
            "testing."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 14,
        "tags": "review,inspection",
        "question_tr": "Walkthrough, technical review ve inspection arasındaki fark nedir?",
        "question_en": "What is the difference between a walkthrough, a technical review, and an inspection?",
        "answer_tr": (
            "Walkthrough, yazarın toplantıyı yönettiği, gayri resmi ve keşif odaklı bir review "
            "türüdür. Technical review, eğitimli bir moderatör tarafından yönetilen, genelde kontrol "
            "listesi kullanan ve teknik kaliteye odaklanan daha resmi bir türdür. Inspection ise en "
            "resmi review türüdür; tanımlı roller, giriş/çıkış kriterleri ve metrik toplama içerir."
        ),
        "answer_en": (
            "A walkthrough is an author-led, informal, exploration-focused review type. A technical "
            "review is more formal, led by a trained moderator, usually checklist-driven, and focused "
            "on technical quality. An inspection is the most formal review type, with defined roles, "
            "entry/exit criteria, and metrics collection."
        ),
        "real_world_example_tr": (
            "Küçük bir özellik için ekip hızlı bir walkthrough yaparken, kritik bir güvenlik "
            "modülünün kodu için tanımlı rollerle tam bir inspection süreci uygulanır."
        ),
        "real_world_example_en": (
            "For a small feature, the team runs a quick walkthrough, while a critical security module's "
            "code goes through a full inspection process with defined roles."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 15,
        "tags": "decision-table,state-transition",
        "question_tr": "Karar tablosu testi ne zaman kullanılır, bir örnek verir misiniz?",
        "question_en": "When would you use decision table testing? Give an example.",
        "answer_tr": (
            "Karar tablosu testi, sistemin davranışının birden fazla koşulun kombinasyonuna bağlı "
            "olduğu karmaşık iş kurallarını test etmek için kullanılır. Koşullar üstte, aksiyonlar "
            "altta yer alır; her sütun benzersiz bir koşul kombinasyonuna karşılık gelen bir karar "
            "kuralıdır. Asgari kapsam, her kural için en az bir test senaryosu yazmaktır."
        ),
        "answer_en": (
            "Decision table testing is used to test complex business rules where behavior depends on "
            "a combination of multiple conditions. Conditions go on top, actions below; each column is "
            "a decision rule for a unique combination of condition values. Minimum coverage is one test "
            "case per rule."
        ),
        "real_world_example_tr": (
            "Bir kredi başvuru sisteminde 'kredi notu', 'mevcut müşteri' ve 'borç oranı' koşullarının "
            "kombinasyonlarına göre 'onayla/reddet/manuel incele' aksiyonlarını belirleyen bir karar "
            "tablosu her kural için ayrı bir test senaryosu üretir."
        ),
        "real_world_example_en": (
            "In a loan application system, a decision table combining 'credit score', 'existing "
            "customer', and 'debt ratio' to decide 'approve/reject/manual review' produces one test "
            "case per rule."
        ),
    },
    {
        "difficulty": QuestionDifficulty.SENIOR,
        "order_index": 16,
        "tags": "white-box,coverage",
        "question_tr": "%100 komut kapsamı elde etmek yeterli midir? Neden?",
        "question_en": "Is achieving 100% statement coverage enough? Why or why not?",
        "answer_tr": (
            "Hayır. %100 komut kapsamı, koddaki tüm çalıştırılabilir satırların en az bir kez "
            "çalıştığını gösterir ama tüm karar çıktılarının (if'in hem doğru hem yanlış dalının) test "
            "edildiğini garanti etmez. %100 karar kapsamı ise hem doğru hem yanlış çıktıyı test eder ve "
            "%100 karar kapsamına ulaşmak otomatik olarak %100 komut kapsamını da sağlar, ama tersi "
            "geçerli değildir."
        ),
        "answer_en": (
            "No. 100% statement coverage means every executable line ran at least once, but it doesn't "
            "guarantee every decision outcome (both the true and false branch of an if) was tested. "
            "100% decision coverage tests both outcomes and automatically implies 100% statement "
            "coverage — but not the reverse."
        ),
        "real_world_example_tr": (
            "VIP indirimi uygulayan bir if/else bloğunda sadece 'VIP' dalı test edilirse komut kapsamı "
            "yüksek görünebilir ama 'else' dalındaki bir hata karar kapsamı testine kadar fark "
            "edilmeyebilir."
        ),
        "real_world_example_en": (
            "If only the 'VIP' branch of a discount if/else is tested, statement coverage can look "
            "high while a bug in the 'else' branch stays hidden until decision coverage testing is "
            "done."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 17,
        "tags": "exploratory,error-guessing",
        "question_tr": "Keşif testleri (exploratory testing) ile hata tahminleme (error guessing) arasındaki fark nedir?",
        "question_en": "What is the difference between exploratory testing and error guessing?",
        "answer_tr": (
            "Hata tahminleme, test uzmanının geçmiş tecrübesine dayanarak olası hata/arıza listesi "
            "çıkarıp bunları hedefleyen spesifik testler tasarlamasıdır. Keşif testleri ise daha geniş "
            "bir yaklaşımdır; test tasarımı, koşumu ve öğrenme eş zamanlı ilerler, genelde bir test "
            "tüzüğü (charter) ile session-based olarak yürütülür ve hata tahminleme de bu süreç "
            "içinde kullanılan tekniklerden biri olabilir."
        ),
        "answer_en": (
            "Error guessing means a tester drafts a list of likely faults/failures based on past "
            "experience and designs specific tests to target them. Exploratory testing is a broader "
            "approach where test design, execution, and learning happen simultaneously, usually run "
            "session-based with a test charter — and error guessing can be one of the techniques used "
            "within it."
        ),
        "real_world_example_tr": (
            "Bir test uzmanı tarih seçicide 29 Şubat'ın hata vereceğini tahmin edip doğrudan test eder "
            "(hata tahminleme); yeni bir 'karanlık mod' özelliği için ise 1 saatlik açık uçlu bir keşif "
            "seansı düzenler ve hiç beklenmeyen bir okunabilirlik sorunu bulur."
        ),
        "real_world_example_en": (
            "A tester guesses a date picker will fail on Feb 29 and tests it directly (error guessing); "
            "for a new 'dark mode' feature, they instead run an open-ended 1-hour exploratory session "
            "and find an unexpected readability issue."
        ),
    },
    {
        "difficulty": QuestionDifficulty.SENIOR,
        "order_index": 18,
        "tags": "risk-based-testing",
        "question_tr": "Risk bazlı test yaklaşımını nasıl uygularsınız?",
        "question_en": "How would you apply a risk-based testing approach?",
        "answer_tr": (
            "Önce ürün risk analizi yaparak olası riskleri belirlerim ve her birinin gerçekleşme "
            "olasılığını ve etkisini değerlendiririm. Yüksek olasılık/yüksek etkili alanlara test "
            "eforumun büyük kısmını erken aşamada yönlendiririm; düşük riskli alanlara ise daha az "
            "kaynak ayırırım. Bu yaklaşım, hangi test tekniklerinin ve seviyelerinin kullanılacağına "
            "da rehberlik eder."
        ),
        "answer_en": (
            "I'd start with a product risk analysis to identify potential risks and assess each one's "
            "likelihood and impact. I'd direct most of my test effort early toward high-probability, "
            "high-impact areas, and allocate less to low-risk areas. This approach also guides which "
            "test techniques and levels to use."
        ),
        "real_world_example_tr": (
            "Bir e-ticaret sitesinde 'ödeme geçidi zaman aşımı' yüksek riskli bir alan olarak "
            "belirlenip erkenden kapsamlı hata enjeksiyon testleri yapılırken, arka planda kalan "
            "kozmetik bir özellik daha az test kaynağı alır."
        ),
        "real_world_example_en": (
            "In an e-commerce site, 'payment gateway timeout' is flagged as high-risk and gets "
            "extensive fault-injection testing early on, while a minor cosmetic feature receives lighter "
            "coverage."
        ),
    },
    {
        "difficulty": QuestionDifficulty.JUNIOR,
        "order_index": 19,
        "tags": "defect-report",
        "question_tr": "İyi bir hata (bug) raporu neler içermelidir?",
        "question_en": "What should a good defect (bug) report include?",
        "answer_tr": (
            "İyi bir hata raporu; başlık/özet, ortam bilgisi, adım adım yeniden oluşturma senaryosu, "
            "beklenen ve gerçekleşen sonuç, ekran görüntüsü/log, önem derecesi (severity) ve öncelik "
            "(priority) içermelidir. Amaç, geliştiricinin ek soru sormadan sorunu anlayıp "
            "çözebilmesini sağlamaktır."
        ),
        "answer_en": (
            "A good defect report should include a title/summary, environment info, step-by-step "
            "reproduction, expected vs. actual results, a screenshot/log, severity, and priority. The "
            "goal is for the developer to understand and fix the issue without needing to ask "
            "follow-up questions."
        ),
        "real_world_example_tr": (
            "'20 karakterden uzun promosyon kodu girildiğinde ödeme ekranı çöküyor' başlıklı, adımları "
            "ve stack trace görüntüsünü içeren bir rapor, geliştiriciye ekstra soru sordurmadan işe "
            "başlama imkânı verir."
        ),
        "real_world_example_en": (
            "A report titled 'Checkout crashes when promo code exceeds 20 characters', with steps and a "
            "stack trace screenshot, lets the developer start fixing without asking follow-up "
            "questions."
        ),
    },
    {
        "difficulty": QuestionDifficulty.JUNIOR,
        "order_index": 20,
        "tags": "traceability,test-work-products",
        "question_tr": "İzlenebilirlik (traceability) nedir ve neden önemlidir?",
        "question_en": "What is traceability and why does it matter?",
        "answer_tr": (
            "İzlenebilirlik, gereksinim, test koşulu ve test senaryosu gibi test çalışma ürünleri "
            "arasındaki bağlantıdır. Bir gereksinim değiştiğinde hangi test senaryolarının etkilendiğini "
            "hızlıca görmeyi sağlar ve kapsam eksikliklerinin erken fark edilmesine yardımcı olur."
        ),
        "answer_en": (
            "Traceability is the linkage between test work products like requirements, test "
            "conditions, and test cases. It lets you quickly see which test cases are affected when a "
            "requirement changes, and helps surface coverage gaps early."
        ),
        "real_world_example_tr": (
            "Bir test yönetim aracında her test senaryosu ilgili user story'e bağlanır; bir gereksinim "
            "güncellendiğinde etkilenen test senaryoları tek tıkla listelenir."
        ),
        "real_world_example_en": (
            "In a test management tool, every test case is linked to its user story, so when a "
            "requirement is updated, the affected test cases can be listed with a single click."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 21,
        "tags": "test-organization,independence",
        "question_tr": "Test yöneticisi ile test uzmanının görevleri arasındaki temel fark nedir?",
        "question_en": "What is the key difference between a test manager's and a tester's responsibilities?",
        "answer_tr": (
            "Test yöneticisi; test stratejisi/planı oluşturma, ilerlemeyi izleme, rapor hazırlama ve "
            "kaynak/araç yönetiminden sorumludur. Test uzmanı ise gereksinim analizi, test tasarımı ve "
            "koşumu, test ortamı kurulumu ve sonuçların raporlanması gibi günlük operasyonel işleri "
            "yürütür. Agile'da bu roller genelde aynı ekip içinde daha iç içe geçmiş şekilde bulunur."
        ),
        "answer_en": (
            "A test manager is responsible for building the test strategy/plan, monitoring progress, "
            "preparing reports, and managing resources/tools. A tester handles the day-to-day "
            "operational work: requirement analysis, test design/execution, environment setup, and "
            "reporting results. In Agile, these roles are often more intertwined within the same team."
        ),
        "real_world_example_tr": (
            "Bir projede test yöneticisi haftalık test ilerleme raporunu paydaşlara sunarken, test "
            "uzmanı o hafta yeni eklenen ödeme özelliğinin test senaryolarını yazıp koşturmaya devam "
            "eder."
        ),
        "real_world_example_en": (
            "On a project, the test manager presents the weekly test progress report to stakeholders, "
            "while the tester keeps writing and executing test cases for the payment feature added that "
            "week."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 22,
        "tags": "entry-exit-criteria,test-strategy",
        "question_tr": "Giriş ve çıkış kriterleri (entry/exit criteria) nedir, bir örnek verir misiniz?",
        "question_en": "What are entry and exit criteria? Can you give an example?",
        "answer_tr": (
            "Giriş kriterleri, bir test faaliyetinin başlaması için gereken ön koşullardır (ör. test "
            "edilebilir gereksinimler, hazır test ortamı). Çıkış kriterleri ise o faaliyetin "
            "tamamlandığını gösteren koşullardır (ör. planlanan testlerin koşulması, kabul edilebilir "
            "açık hata sayısı). Çevik ekiplerde bunlara sırasıyla 'Hazır Tanımı' ve 'Tamamlandı Tanımı' "
            "denir."
        ),
        "answer_en": (
            "Entry criteria are the preconditions required to start a test activity (e.g. testable "
            "requirements, a ready test environment). Exit criteria define when that activity is "
            "considered complete (e.g. planned tests executed, an acceptable count of open defects). "
            "In Agile teams these map to the 'Definition of Ready' and 'Definition of Done'."
        ),
        "real_world_example_tr": (
            "Bir sürümün çıkış kriteri '0 açık kritik hata ve %95 gereksinim kapsamı' olarak "
            "belirlenir; bu koşullar sağlanmadan sürüm onaylanmaz."
        ),
        "real_world_example_en": (
            "A release's exit criteria are set as '0 open critical defects and 95% requirement "
            "coverage' — the release isn't approved until these conditions are met."
        ),
    },
    {
        "difficulty": QuestionDifficulty.SENIOR,
        "order_index": 23,
        "tags": "estimation",
        "question_tr": "Test eforunu nasıl tahmin edersiniz?",
        "question_en": "How would you estimate test effort?",
        "answer_tr": (
            "İki temel yaklaşım kullanırım: metrik bazlı (önceki benzer projelerin verilerine, ör. "
            "geçmiş hata düzeltme sürelerine dayanarak) ve uzman bazlı (planning poker gibi tekniklerle "
            "testi yapacak kişilerin tecrübesine dayanarak). Ürün riski, karmaşıklık ve ekip becerisi "
            "gibi faktörleri de tahmine dahil ederim."
        ),
        "answer_en": (
            "I use two core approaches: metric-based (relying on data from similar past projects, e.g. "
            "historical defect-fix times) and expert-based (using techniques like planning poker based "
            "on the experience of the people doing the work). I also factor in product risk, "
            "complexity, and team skill."
        ),
        "real_world_example_tr": (
            "Yeni bir özelliğin test eforunu planning poker ile tahmin ederken, benzer bir özellikteki "
            "geçmiş hata verilerini referans alarak tahminimi sağlamasını yaparım."
        ),
        "real_world_example_en": (
            "When estimating test effort for a new feature with planning poker, I sanity-check the "
            "number against historical defect data from a similar past feature."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 24,
        "tags": "test-metrics,reporting",
        "question_tr": "Test ilerleme raporu ile test özet raporu arasındaki fark nedir?",
        "question_en": "What is the difference between a test progress report and a test summary report?",
        "answer_tr": (
            "Test ilerleme raporu, bir test faaliyeti sırasında düzenli olarak hazırlanır ve o anki "
            "durumu, engelleri ve sıradaki planları içerir. Test özet raporu ise çıkış kriterleri "
            "karşılandığında hazırlanan, yapılan tüm testlerin genel bir özetidir ve genellikle "
            "sürüm onayı için paydaşlara sunulur."
        ),
        "answer_en": (
            "A test progress report is prepared regularly during a test activity and covers current "
            "status, blockers, and upcoming plans. A test summary report is produced once exit criteria "
            "are met, summarizing all testing done, and is typically presented to stakeholders for "
            "release sign-off."
        ),
        "real_world_example_tr": (
            "Sprint ortasında ekibe verilen ilerleme raporu bir test ortamı sorununu öne çıkarırken, "
            "sürüm sonunda hazırlanan özet rapor kalan riskleri yönetici dostu bir formatta sunar."
        ),
        "real_world_example_en": (
            "Mid-sprint, the progress report shared with the team flags a test environment issue, while "
            "the end-of-release summary report presents remaining risks in an executive-friendly "
            "format."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 25,
        "tags": "configuration-management",
        "question_tr": "Yapılandırma yönetimi (configuration management) testleri nasıl destekler?",
        "question_en": "How does configuration management support testing?",
        "answer_tr": (
            "Yapılandırma yönetimi, test edilen sistemin ve test yazılımının (test senaryoları, "
            "otomasyon betikleri) benzersiz şekilde tanımlanmasını, versiyonlanmasını ve birbiriyle "
            "izlenebilir olmasını sağlar. Böylece bir hata veya sonuç, tam olarak hangi sistem ve test "
            "versiyonuyla ilişkili olduğu net bir şekilde bilinir."
        ),
        "answer_en": (
            "Configuration management ensures the system under test and the test software (test cases, "
            "automation scripts) are uniquely identified, version-controlled, and traceable to each "
            "other. This makes it clear exactly which system and test version a defect or result is "
            "tied to."
        ),
        "real_world_example_tr": (
            "Bir ekip her otomatik regresyon paketini test ettiği uygulama sürümüyle etiketleyerek, "
            "bir sürüm geri alındığında hangi test paketinin kullanılması gerektiğini net tutar."
        ),
        "real_world_example_en": (
            "A team tags each automated regression suite with the exact application version it "
            "validated, so a rollback is always paired with the correct suite version."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 26,
        "tags": "test-tools,automation",
        "question_tr": "Bir test otomasyon aracı seçerken nelere dikkat edersiniz?",
        "question_en": "What do you consider when selecting a test automation tool?",
        "answer_tr": (
            "Kurumun ihtiyaçlarını ve mevcut teknoloji yığınıyla uyumu, ücretsiz deneme süresini, "
            "tedarikçi/topluluk desteğini, lisanslama modelini ve ekibin araçla ilgili eğitim "
            "ihtiyacını değerlendiririm. Son adım olarak, aracı geniş çaplı kullanıma almadan önce "
            "küçük bir pilot proje ile kavram kanıtlaması (proof of concept) yaparım."
        ),
        "answer_en": (
            "I evaluate organizational needs and compatibility with the existing tech stack, "
            "availability of a free trial, vendor/community support, licensing model, and the team's "
            "training needs. As a final step, I run a proof-of-concept with a small pilot project "
            "before rolling the tool out broadly."
        ),
        "real_world_example_tr": (
            "Yeni bir test otomasyon aracını tüm ekiplere yaymadan önce tek bir takımda pilot proje "
            "olarak deneyip, aracın gerçek fayda/maliyet oranını ölçtükten sonra genişletme kararı "
            "alırım."
        ),
        "real_world_example_en": (
            "Before rolling out a new automation tool to every team, I pilot it with a single team "
            "first, measure its real cost/benefit, and only then decide to expand it."
        ),
    },
    {
        "difficulty": QuestionDifficulty.JUNIOR,
        "order_index": 27,
        "tags": "fundamentals,debugging",
        "question_tr": "Test etme ile hata ayıklama (debugging) arasındaki fark nedir?",
        "question_en": "What is the difference between testing and debugging?",
        "answer_tr": (
            "Test etme, yazılımdaki hataların neden olduğu arızaları ortaya çıkarmaya yönelik bir "
            "faaliyettir; genellikle test uzmanları tarafından yürütülür. Hata ayıklama ise bir "
            "arızanın arkasındaki hatayı bulma, kök nedenini analiz etme ve düzeltme faaliyetidir; "
            "genellikle geliştiriciler tarafından yapılır. Düzeltme sonrası yapılan onaylama testi, "
            "hatanın gerçekten giderilip giderilmediğini doğrular."
        ),
        "answer_en": (
            "Testing is the activity of revealing failures caused by defects in the software, usually "
            "carried out by testers. Debugging is the activity of finding the defect behind a failure, "
            "analyzing its root cause, and fixing it, usually done by developers. The confirmation "
            "testing that follows the fix verifies whether the defect was actually resolved."
        ),
        "real_world_example_tr": (
            "Bir test uzmanı ödeme sayfasında bir hesaplama hatası bulup raporlar; geliştirici kodda "
            "hata ayıklama yaparak sorunu bulup düzeltir; test uzmanı aynı senaryoyu tekrar çalıştırıp "
            "düzeltmeyi doğrular."
        ),
        "real_world_example_en": (
            "A tester finds and reports a calculation bug on the checkout page; a developer debugs the "
            "code to find and fix it; the tester then reruns the same scenario to confirm the fix."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 28,
        "tags": "fundamentals,quality-assurance",
        "question_tr": "Kalite güvence (QA) ile test arasındaki ilişki nedir?",
        "question_en": "What is the relationship between quality assurance (QA) and testing?",
        "answer_tr": (
            "Kalite güvence, bir kurumun doğru süreçlere bağlı kalınacağına dair güven sağlamaya "
            "odaklanan, sürece yönelik bir faaliyettir. Test ise kalite kontrolün bir parçasıdır ve "
            "doğrudan bir çalışma ürününün veya sistemin kalitesini değerlendirir. Yani KG süreç "
            "odaklıdır, test ise ürün odaklıdır; iyi işleyen süreçler genellikle daha az hatalı "
            "çalışma ürünlerine yol açar."
        ),
        "answer_en": (
            "Quality assurance is a process-oriented activity focused on providing confidence that the "
            "right processes are being followed within an organization. Testing is part of quality "
            "control and directly assesses the quality of a work product or system. In short, QA is "
            "process-focused while testing is product-focused; well-functioning processes generally "
            "lead to fewer defective work products."
        ),
        "real_world_example_tr": (
            "Bir kurumda KG ekibi, kod inceleme sürecinin her pull request için zorunlu olmasını "
            "sağlar (süreç); test ekibi ise her sürümde bu süreçten geçen kodun gerçekten hatasız "
            "çalışıp çalışmadığını doğrudan test eder (ürün)."
        ),
        "real_world_example_en": (
            "A QA team ensures that a code review step is mandatory for every pull request (process); "
            "the test team then directly verifies that the code passing through this process actually "
            "works correctly in each release (product)."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 29,
        "tags": "sdlc,models",
        "question_tr": "V-Model ile Şelale (Waterfall) modeli arasındaki temel fark nedir?",
        "question_en": "What is the key difference between the V-Model and the Waterfall model?",
        "answer_tr": (
            "Her ikisi de sıralı modellerdir ve geliştirme faaliyetleri birbiri ardına tamamlanır. "
            "Ancak Şelale'de test faaliyetleri diğer tüm geliştirme aşamaları bittikten sonra "
            "yapılırken, V-Model her geliştirme aşamasına (gereksinim, tasarım, kodlama vb.) karşılık "
            "gelen bir test seviyesi tanımlayarak erken test prensibini sürece entegre eder — örneğin "
            "gereksinim analizi aşamasında kabul testleri hazırlanmaya başlanır."
        ),
        "answer_en": (
            "Both are sequential models where development activities are completed one after another. "
            "In Waterfall, however, testing only happens after all other development phases are done, "
            "while V-Model defines a test level corresponding to each development phase (requirements, "
            "design, coding, etc.), integrating the early-testing principle — for example, acceptance "
            "tests start being prepared during the requirements phase."
        ),
        "real_world_example_tr": (
            "Güvenlik açısından kritik bir gömülü sistem projesinde ekip V-Model kullanır; sistem "
            "test seviyesi sistem tasarımı aşamasıyla, kabul testi seviyesi ise gereksinim analizi "
            "aşamasıyla eş zamanlı hazırlanmaya başlanır."
        ),
        "real_world_example_en": (
            "In a safety-critical embedded systems project, the team uses V-Model; system-level test "
            "preparation starts alongside the system design phase, and acceptance test preparation "
            "starts alongside the requirements analysis phase."
        ),
    },
    {
        "difficulty": QuestionDifficulty.SENIOR,
        "order_index": 30,
        "tags": "test-design,technique-selection",
        "question_tr": "Bir proje için hangi test tekniklerini kullanacağınıza nasıl karar verirsiniz?",
        "question_en": "How do you decide which test techniques to use on a project?",
        "answer_tr": (
            "Birim/sistem tipi ve karmaşıklığı, yasal standartlar, müşteri/sözleşme gereksinimleri, "
            "risk seviyeleri ve çeşitleri, mevcut dokümantasyon, ekibin bilgi ve becerileri, "
            "kullanılabilir araçlar, süre/bütçe ve SDLC modeli gibi faktörleri değerlendiririm. "
            "Genellikle kara kutu, beyaz kutu ve tecrübeye dayalı teknikleri birbiriyle kombine ederek "
            "en iyi kapsamı en verimli şekilde elde etmeye çalışırım."
        ),
        "answer_en": (
            "I weigh factors such as the type and complexity of the unit/system, legal standards, "
            "customer/contractual requirements, risk levels and types, available documentation, the "
            "team's knowledge and skills, available tools, time/budget, and the SDLC model. I usually "
            "combine black-box, white-box, and experience-based techniques to achieve the best coverage "
            "as efficiently as possible."
        ),
        "real_world_example_tr": (
            "Yasal uyumluluk gereken bir finans modülünde karar tablosu testi (kara kutu) zorunlu "
            "tutulurken, kritik hesaplama fonksiyonu için ayrıca karar kapsamı (beyaz kutu) hedeflenir "
            "ve deneyimli bir test uzmanı geçmiş arızalara dayanarak hata tahminleme uygular."
        ),
        "real_world_example_en": (
            "In a finance module with regulatory requirements, decision table testing (black-box) is "
            "mandatory, decision coverage (white-box) is additionally targeted for a critical "
            "calculation function, and an experienced tester applies error guessing based on past "
            "production failures."
        ),
    },
    {
        "difficulty": QuestionDifficulty.MID,
        "order_index": 31,
        "tags": "test-design,use-case-testing",
        "question_tr": "Kullanım senaryosu testi (use case testing) nedir ve ne zaman kullanılır?",
        "question_en": "What is use case testing and when is it used?",
        "answer_tr": (
            "Kullanım senaryosu testi, bir aktörün sistemle işbirliği içinde gerçekleştirdiği "
            "davranışları (ön koşullar, adımlar, artkoşullar) tanımlayan kullanım senaryolarından test "
            "senaryoları türeten bir kara kutu tekniğidir. Temel (normal) akışın yanı sıra alternatif "
            "ve istisnai akışları da kapsayacak şekilde tasarlanır. Özellikle uçtan uca iş süreçlerini "
            "ve kabul testlerinde gerçek kullanıcı akışlarını doğrulamak için kullanılır."
        ),
        "answer_en": (
            "Use case testing is a black-box technique that derives test cases from use cases, which "
            "define the behavior an actor performs in collaboration with the system (preconditions, "
            "steps, postconditions). It's designed to cover the basic flow as well as alternative and "
            "exceptional flows. It's especially useful for validating end-to-end business processes and "
            "real user flows during acceptance testing."
        ),
        "real_world_example_tr": (
            "Bir e-ticaret sitesinde 'sipariş verme' kullanım senaryosunun temel akışı (ürün seç, "
            "sepete ekle, ödeme yap) test edilirken, 'kupon kodu uygulama' alternatif akış, 'stokta "
            "ürün kalmaması' ise istisnai akış olarak ayrı test senaryolarıyla doğrulanır."
        ),
        "real_world_example_en": (
            "On an e-commerce site, the basic flow of the 'place an order' use case (select product, "
            "add to cart, pay) is tested, while 'apply a coupon code' is verified as an alternative flow "
            "and 'item out of stock' as an exceptional flow, each with separate test cases."
        ),
    },
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        existing_topics = {t.slug: t for t in db.execute(select(Topic)).scalars().all()}
        inserted_topics = 0
        updated_topics = 0
        for data in TOPICS:
            existing = existing_topics.get(data["slug"])
            if existing is None:
                db.add(Topic(**data))
                inserted_topics += 1
            else:
                changed = False
                for key, value in data.items():
                    if getattr(existing, key) != value:
                        setattr(existing, key, value)
                        changed = True
                if changed:
                    updated_topics += 1

        existing_questions = {
            q.question_en: q for q in db.execute(select(InterviewQuestion)).scalars().all()
        }
        inserted_questions = 0
        updated_questions = 0
        for data in INTERVIEW_QUESTIONS:
            existing = existing_questions.get(data["question_en"])
            if existing is None:
                db.add(InterviewQuestion(**data))
                inserted_questions += 1
            else:
                changed = False
                for key, value in data.items():
                    if getattr(existing, key) != value:
                        setattr(existing, key, value)
                        changed = True
                if changed:
                    updated_questions += 1

        db.commit()
        print(
            f"Seed complete: topics inserted={inserted_topics} updated={updated_topics} "
            f"(total {len(TOPICS)}); interview questions inserted={inserted_questions} "
            f"updated={updated_questions} (total {len(INTERVIEW_QUESTIONS)})."
        )
    finally:
        db.close()


if __name__ == "__main__":
    seed()
