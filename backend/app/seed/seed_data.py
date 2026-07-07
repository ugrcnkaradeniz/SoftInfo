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
            "SDLC; Gereksinim Analizi, Tasarım, Geliştirme, Test, Dağıtım (Deployment) ve Bakım "
            "(Maintenance) aşamalarından oluşur. Şelale (Waterfall), V-Model, Agile/Scrum ve DevOps "
            "gibi farklı SDLC modelleri vardır. Test ekipleri için önemli olan nokta, testin sadece "
            "'Geliştirme bitince başlayan' bir aşama değil, gereksinim analizinden itibaren tüm sürece "
            "dahil edilmesi gerektiğidir (Shift-Left Testing)."
        ),
        "content_en": (
            "SDLC consists of Requirements Analysis, Design, Development, Testing, Deployment and "
            "Maintenance phases. Common models include Waterfall, V-Model, Agile/Scrum and DevOps. "
            "For test professionals, the key idea is that testing should not start only after "
            "development is done — it should be involved from the requirements phase onward "
            "(Shift-Left Testing)."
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
            "erken bulmak için yapılan sistematik bir faaliyettir. ISTQB'nin 7 temel prensibi: "
            "1) Test, hataların varlığını gösterir, yokluğunu değil. 2) Kapsamlı (%100) test imkânsızdır. "
            "3) Erken test yapmak zaman ve para kazandırır. 4) Hatalar kümelenir (Pareto prensibi: %80 "
            "hata %20 modülde çıkar). 5) Pestisit paradoksu: aynı testleri tekrarlamak yeni hata bulmayı "
            "zorlaştırır. 6) Test bağlama bağlıdır (bir bankacılık uygulaması ile bir oyun farklı test "
            "edilir). 7) Hata yokluğu yanılgısı: yazılım hatasız olsa bile kullanıcı ihtiyacını "
            "karşılamıyorsa başarısızdır."
        ),
        "content_en": (
            "Testing is a systematic activity to evaluate whether software meets expectations and to "
            "find defects early. ISTQB's 7 principles: 1) Testing shows the presence of defects, not "
            "their absence. 2) Exhaustive testing is impossible. 3) Early testing saves time and money. "
            "4) Defects cluster (Pareto principle: ~80% of defects in ~20% of modules). 5) Pesticide "
            "paradox: repeating the same tests stops finding new bugs. 6) Testing is context dependent "
            "(a banking app and a game are tested differently). 7) Absence-of-errors fallacy: bug-free "
            "software can still fail if it doesn't meet user needs."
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
            "Unit Test: Tek bir fonksiyon/metodun izole test edilmesi (genelde geliştirici yazar). "
            "Integration Test: Birden fazla modülün birlikte doğru çalıştığının test edilmesi. "
            "System Test: Uçtan uca, gerçek ortama yakın koşullarda tüm sistemin test edilmesi. "
            "Acceptance Test: Sistemin iş gereksinimlerini karşılayıp karşılamadığının, genelde "
            "müşteri/iş birimi tarafından doğrulanması (UAT)."
        ),
        "content_en": (
            "Unit Test: testing a single function/method in isolation (usually written by developers). "
            "Integration Test: verifying multiple modules work correctly together. "
            "System Test: end-to-end testing of the whole system in a near-production environment. "
            "Acceptance Test: verifying the system meets business requirements, usually validated by "
            "the customer/business side (UAT)."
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
            "Equivalence Partitioning (Denklik Sınıfları): Girdileri, aynı şekilde davranması beklenen "
            "gruplara ayırıp her gruptan tek bir temsilci test etmek. Boundary Value Analysis (Sınır "
            "Değer Analizi): Hataların çoğu sınır değerlerde (min, max, min-1, max+1) oluştuğu için bu "
            "noktaların test edilmesi. Bu teknikler test sayısını azaltırken hata bulma olasılığını "
            "artırır."
        ),
        "content_en": (
            "Equivalence Partitioning: dividing inputs into groups expected to behave the same way and "
            "testing one representative from each group. Boundary Value Analysis: testing edge values "
            "(min, max, min-1, max+1) since most defects occur at boundaries. Together these techniques "
            "reduce the number of test cases while increasing the chance of finding bugs."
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
            "Tipik akış: New → Assigned → Open (geliştirici üzerinde çalışıyor) → Fixed → Retest → "
            "Verified/Closed. Eğer düzeltme sorunu çözmezse Reopened durumuna döner. Ayrıca 'Duplicate', "
            "'Rejected' (hata değil) ve 'Deferred' (sonraki sürüme ertelendi) gibi durumlar da vardır."
        ),
        "content_en": (
            "Typical flow: New → Assigned → Open (developer working on it) → Fixed → Retest → "
            "Verified/Closed. If the fix doesn't resolve the issue, it goes back to Reopened. There are "
            "also states like 'Duplicate', 'Rejected' (not a bug) and 'Deferred' (postponed to a later "
            "release)."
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
            "ISTQB'ye göre test süreci şu aktivitelerden oluşur: 1) Test Planlama (hedefleri ve "
            "yaklaşımı belirlemek), 2) Test Gözetimi ve Kontrolü (ilerlemeyi izlemek, sapmalarda "
            "düzeltici aksiyon almak), 3) Test Analizi (ne test edileceğini belirlemek, test "
            "koşullarını çıkarmak), 4) Test Tasarımı (test senaryolarını ve verilerini oluşturmak), "
            "5) Test Uyarlama (test prosedürlerini/paketlerini hazırlamak, ortamı kurmak), 6) Test "
            "Koşumu (testleri çalıştırıp sonuçları kaydetmek), 7) Test Tamamlama (öğrenilenleri "
            "kayıt altına almak, test malzemelerini arşivlemek, özet rapor yazmak). Bu aktiviteler "
            "sıralı değil, çoğunlukla birbiriyle örtüşen ve yinelenen (iteratif) bir şekilde yürütülür."
        ),
        "content_en": (
            "Per ISTQB, the test process consists of: 1) Test Planning (defining objectives and "
            "approach), 2) Test Monitoring & Control (tracking progress, taking corrective action on "
            "deviations), 3) Test Analysis (deciding what to test, deriving test conditions), 4) Test "
            "Design (creating test cases and data), 5) Test Implementation (preparing test procedures/"
            "suites, setting up the environment), 6) Test Execution (running tests and logging "
            "results), 7) Test Completion (capturing lessons learned, archiving testware, writing a "
            "summary report). These activities aren't strictly sequential — they usually overlap and "
            "repeat iteratively."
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
            "Her test aktivitesi kendi çalışma ürünlerini üretir: Planlama → test planı, risk "
            "kayıtları; Analiz → test koşulları; Tasarım → test senaryoları, test verisi "
            "gereksinimleri; Uyarlama → test prosedürleri, test paketleri (test suite), test koşum "
            "çizelgesi; Koşum → test kayıtları (log), hata raporları; Tamamlama → test özet raporu, "
            "aksiyon maddeleri. Gereksinim ↔ test koşulu ↔ test senaryosu arasındaki izlenebilirlik "
            "(traceability), kapsam eksikliklerini erken görmeyi sağlar."
        ),
        "content_en": (
            "Each test activity produces its own work products: Planning → test plan, risk register; "
            "Analysis → test conditions; Design → test cases, test data requirements; Implementation "
            "→ test procedures, test suites, test execution schedule; Execution → test logs, defect "
            "reports; Completion → test summary report, action items. Traceability between "
            "requirement ↔ test condition ↔ test case helps spot coverage gaps early."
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
            "kurduğu için, o modelin dışındaki senaryoları test etmekte zorlanır. Bu nedenle farklı "
            "bir kişi (test uzmanı) tarafından yapılan bağımsız test, farklı türde hatalar bulma "
            "olasılığını artırır. İyi bir test uzmanının sahip olması gereken nitelikler: meraklı, "
            "profesyonel kötümserlik (professional pessimism), eleştirel göz, detaylara dikkat ve "
            "iyi iletişim becerisi. Hata bulmak ve raporlamak kişisel bir eleştiri değildir; bu "
            "algının hem raporlayan hem de raporu alan tarafından anlaşılması takım ilişkilerini korur."
        ),
        "content_en": (
            "The human mind tends to seek information that confirms its own assumptions "
            "(confirmation bias). Someone who wrote a piece of code has already built a mental model "
            "of it 'working correctly', making it hard to test scenarios outside that model. This is "
            "why independent testing by a different person tends to find different kinds of defects. "
            "Traits of a good tester include curiosity, professional pessimism, a critical eye, "
            "attention to detail, and good communication. Finding and reporting defects is not a "
            "personal criticism — both the reporter and the recipient need to internalize that to "
            "keep team relationships healthy."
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
            "Fonksiyonel testler, sistemin 'ne yaptığını' (gereksinimlerde tanımlanan fonksiyonları) "
            "değerlendirir. Fonksiyonel olmayan testler, sistemin bunu 'ne kadar iyi' yaptığını "
            "ölçer (performans, kullanılabilirlik, güvenlik gibi ISO 25010 kalite özellikleri); erken "
            "ve sık yapılmazsa proje sonunda ciddi risklere yol açar. White-box (yapısal) testler, iç "
            "yapıya (kod, mimari, veri akışı) dayanır. Değişiklikle ilgili testler ise onaylama "
            "testleri (confirmation - düzeltilen hatanın gerçekten çözüldüğünü doğrular) ve regresyon "
            "testlerinden (bir değişikliğin başka bir yeri bozmadığını doğrular) oluşur. Bu dört "
            "çeşidin tümü unit'ten kabul testine kadar her seviyede uygulanabilir."
        ),
        "content_en": (
            "Functional tests evaluate 'what' the system does (functions defined in requirements). "
            "Non-functional tests measure 'how well' it does that (performance, usability, security — "
            "the ISO 25010 quality characteristics); skipping these early leads to serious risk late "
            "in a project. White-box (structural) tests are based on internal structure (code, "
            "architecture, data flow). Change-related tests consist of confirmation testing (verifying "
            "a fixed defect is truly resolved) and regression testing (verifying a change hasn't broken "
            "something else). All four types apply at every level, from unit to acceptance."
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
            "Bakım testleri, üretime alınmış bir sistemde yapılan değişiklikleri (hata düzeltme, yeni "
            "fonksiyon, ortam güncellemesi) ve bu değişikliklerin etkilemediği düşünülen kısımları "
            "(regresyon riski) test eder. Bakım tetikleyicileri: planlı iyileştirmeler, acil "
            "düzeltmeler, ortam değişiklikleri (işletim sistemi/veritabanı yükseltmesi), üçüncü parti "
            "yazılım güncellemeleri ve sistemin kullanımdan kaldırılması (bu durumda veri arşivleme/geri "
            "yükleme testleri gerekir). Etki analizi (impact analysis), bir değişikliğin hangi alanları "
            "etkileyebileceğini önceden belirleyip regresyon testinin kapsamını daraltmaya yardımcı "
            "olur; gereksinimler güncel değilse veya izlenebilirlik zayıfsa etki analizi zorlaşır."
        ),
        "content_en": (
            "Maintenance testing covers changes made to a live system (bug fixes, new functionality, "
            "environment updates) as well as the parts assumed unaffected (regression risk). Triggers "
            "include planned enhancements, emergency fixes, environment changes (OS/database upgrades), "
            "third-party software updates, and system retirement (which requires data archiving/"
            "retrieval tests). Impact analysis identifies which areas a change might affect ahead of "
            "time, helping scope the regression test effort; it becomes harder when requirements are "
            "outdated or traceability is weak."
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
            "testin faydaları: hataları dinamik testten çok daha erken ve ucuza bulmak, dinamik "
            "testin bulamayacağı hataları (gereksinimlerdeki boşluklar, tasarım kusurları, kullanılmayan "
            "değişkenler, güvenlik açıkları, tutarsız arayüzler) yakalamak, paydaşlar arasında "
            "iletişimi geliştirmek ve geliştirme sürecindeki verimliliği artırmak. Statik testler, "
            "kod yazılmadan önce bile (gereksinim/tasarım aşamasında) uygulanabildiği için 'shift-left' "
            "yaklaşımının temel araçlarından biridir."
        ),
        "content_en": (
            "Static testing examines a work product (requirements doc, design, code, test case) "
            "directly without executing it; dynamic testing requires execution. Benefits of static "
            "testing: finding defects much earlier and more cheaply than dynamic testing, catching "
            "defects dynamic testing can't (requirement gaps, design flaws, unused variables, security "
            "vulnerabilities, inconsistent interfaces), improving communication among stakeholders, and "
            "increasing development efficiency. Since it can be applied even before code exists (at the "
            "requirements/design stage), it's a core tool of the 'shift-left' approach."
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
            "Resmi bir review süreci: planlama, başlatma, bireysel inceleme, bulguların tartışılması, "
            "düzeltme ve raporlama aşamalarından oluşur; roller arasında yazar, moderatör, gözden "
            "geçirme lideri, gözden geçiriciler ve yazıcı (scribe) bulunur. 4 review türü: 1) Gayri "
            "resmi (informal) — tanımlı bir süreç yok, düşük maliyetli (ör. pair programming); 2) "
            "Üzerinden geçme (walkthrough) — yazar toplantıyı yönetir, keşif odaklı; 3) Teknik review "
            "— eğitimli bir moderatör yönetir, kontrol listesi kullanılır, teknik kaliteye odaklanır; "
            "4) Teftiş (inspection) — en resmi türdür, tanımlı roller, giriş/çıkış kriterleri ve "
            "metrik toplama içerir. 5 review tekniği: kurgusuz, kontrol listesine dayalı, senaryo ve "
            "provalara dayalı, role dayalı, bakış açısına dayalı (perspective-based)."
        ),
        "content_en": (
            "A formal review process consists of planning, kick-off, individual review, "
            "examination/discussion, and rework & follow-up; roles include the author, moderator, "
            "review leader, reviewers, and scribe. The 4 review types: 1) Informal — no defined "
            "process, low-cost (e.g. pair programming); 2) Walkthrough — author-led, exploratory; 3) "
            "Technical review — led by a trained moderator, uses a checklist, focuses on technical "
            "quality; 4) Inspection — the most formal type, with defined roles, entry/exit criteria, "
            "and metrics collection. The 5 review techniques: ad hoc, checklist-based, scenario/"
            "dry-run-based, role-based, and perspective-based."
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
            "Karar tablosu testi, karmaşık iş kurallarını koşullar (satırlarda üstte) ve aksiyonlar "
            "(altta) olarak modeller; her sütun benzersiz bir koşul kombinasyonuna karşılık gelen bir "
            "karar kuralıdır. Asgari kapsam: her karar kuralı için en az bir test senaryosu. Bu teknik "
            "gereksinimlerdeki boşlukları bulmakta da güçlüdür. Durum geçişi testi ise bir sistemin "
            "geçmiş durumuna bağlı olarak aynı olaya farklı tepki vermesini modeller; durum geçiş "
            "diyagramı geçerli geçişleri, durum geçiş tablosu ise hem geçerli hem geçersiz geçişleri "
            "gösterir. Menü bazlı uygulamalarda ve gömülü yazılımlarda yaygın olarak kullanılır."
        ),
        "content_en": (
            "Decision table testing models complex business rules as conditions (rows on top) and "
            "actions (rows below); each column is a decision rule representing a unique combination of "
            "condition values. Minimum coverage: at least one test case per decision rule. This "
            "technique is also strong at finding gaps in requirements. State transition testing models "
            "a system responding differently to the same event depending on its past state; a state "
            "transition diagram shows valid transitions while a state transition table shows both "
            "valid and invalid transitions. It's commonly used for menu-based applications and embedded "
            "software."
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
            "Komut (statement) testi, koddaki çalıştırılabilir komutların üzerinden geçer; kapsam, "
            "çalıştırılan komutların toplam komutlara oranıdır. Karar (decision) testi ise koddaki "
            "karar noktalarının (if, case) hem doğru hem yanlış çıktılarını çalıştırır; kapsam, "
            "çalıştırılan karar çıktılarının toplam karar çıktılarına oranıdır. %100 karar kapsamına "
            "ulaşmak %100 komut kapsamını garanti eder, ama tersi doğru değildir — bu yüzden karar "
            "kapsamı genellikle daha güçlü bir ölçüttür. Bu teknikler en yaygın olarak unit test "
            "seviyesinde kullanılır."
        ),
        "content_en": (
            "Statement testing exercises the executable statements in the code; coverage is the ratio "
            "of executed statements to total statements. Decision testing exercises both the true and "
            "false outcomes of decision points (if, case) in the code; coverage is the ratio of "
            "exercised decision outcomes to total decision outcomes. Reaching 100% decision coverage "
            "guarantees 100% statement coverage, but not the reverse — which is why decision coverage "
            "is generally the stronger measure. These techniques are most commonly used at the unit "
            "test level."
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
            "Hata tahminleme (error guessing), test uzmanının uygulamanın geçmişte nasıl başarısız "
            "olduğu ve yazılımcıların hangi hatalara eğilimli olduğu bilgisine dayanarak olası hata/"
            "arıza listesi oluşturup bunları hedefleyen testler tasarlamasıdır. Keşif testleri "
            "(exploratory testing), testlerin koşum sırasında gayri resmi olarak tasarlanıp "
            "koşturulduğu, öğrenme ve test tasarımının eş zamanlı ilerlediği bir yaklaşımdır; "
            "genellikle bir test tüzüğü (charter) ile belirli bir zaman diliminde (session-based) "
            "yürütülür ve gereksinimler eksikken veya zaman baskısı varken çok işe yarar. Kontrol "
            "listesine dayalı test ise test uzmanının önceden hazırlanmış bir kontrol listesindeki "
            "koşulları kapsayacak şekilde test tasarlamasıdır; ayrıntılı test senaryosu olmadığında "
            "rehberlik sağlar ama tekrarlanabilirliği daha düşüktür."
        ),
        "content_en": (
            "Error guessing is when a tester builds a list of likely faults and failures based on "
            "knowledge of how the application has failed in the past and what mistakes developers tend "
            "to make, then designs tests to target them. Exploratory testing is an approach where tests "
            "are informally designed, executed, and evaluated on the fly, with learning and test design "
            "happening simultaneously; it's often run session-based with a test charter within a fixed "
            "time box, and is especially useful when requirements are sparse or time is tight. "
            "Checklist-based testing means designing tests to cover the conditions in a predefined "
            "checklist — it provides guidance when detailed test cases aren't available, at the cost of "
            "lower repeatability."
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
            "Test bağımsızlığı düşükten yükseğe doğru sıralanır: yazılımcı kendi kodunu test eder → "
            "başka bir yazılımcı test eder → kurum içi bağımsız test ekibi → uzmanlaşmış bağımsız test "
            "uzmanları (güvenlik, performans vb.) → kurum dışı bağımsız test uzmanları. Faydası: farklı "
            "bakış açısıyla farklı hata türlerini bulma ve varsayımları sorgulama. Sakıncası: "
            "geliştirme ekibinden kopukluk, geç geri bildirim, darboğaz algısı. Test yöneticisinin "
            "görevleri arasında test stratejisi/planı oluşturma, ilerlemeyi izleme, rapor hazırlama ve "
            "araç/kaynak yönetimi yer alır; test uzmanının görevleri arasında ise gereksinim analizi, "
            "test tasarımı/koşumu, test ortamı kurulumu ve sonuçların raporlanması bulunur. Agile'da "
            "test uzmanı genellikle geliştirme ekibinin içinde yer alır."
        ),
        "content_en": (
            "Test independence ranges from low to high: developers testing their own code → another "
            "developer testing it → an in-house independent test team → specialized independent "
            "testers (security, performance, etc.) → independent testers from outside the "
            "organization. Benefit: different perspectives find different defect types and challenge "
            "assumptions. Drawback: disconnect from the dev team, delayed feedback, being seen as a "
            "bottleneck. A test manager's tasks include building test strategy/plans, monitoring "
            "progress, preparing reports, and managing tools/resources; a tester's tasks include "
            "requirement analysis, test design/execution, environment setup, and reporting results. In "
            "Agile, the tester is usually embedded within the development team."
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
            "Test stratejisi, kurum/ürün genelinde geçerli genel bir yaklaşımdır; yaygın türleri "
            "analitik (ör. risk bazlı), model bazlı, metodik, süreç uyumlu, yönlendirmeli, regresyon "
            "hassasiyetli ve tepkiseldir (genellikle bir kaç tanesi birleştirilerek kullanılır). Test "
            "planı ise belirli bir proje/sürüm için kapsam, hedefler, riskler ve yaklaşımı somutlaştıran "
            "bir belgedir ve proje ilerledikçe sürekli güncellenir. Giriş kriterleri (çevik'te 'Hazır "
            "Tanımı'), bir test faaliyetinin başlaması için gereken ön koşulları (test edilebilir "
            "gereksinimler, hazır ortam, gerekli araçlar); çıkış kriterleri ('Tamamlandı Tanımı') ise "
            "bir test aktivitesinin bittiğini gösteren koşulları (planlanan testlerin koşulması, hedef "
            "kapsam seviyesi, kabul edilebilir açık hata sayısı) tanımlar."
        ),
        "content_en": (
            "Test strategy is a general approach applied across an organization/product; common types "
            "are analytical (e.g. risk-based), model-based, methodical, process-compliant, directed, "
            "regression-averse, and reactive (usually several are combined). A test plan is a concrete "
            "document for a specific project/release, covering scope, objectives, risks, and approach, "
            "and is continuously updated as the project progresses. Entry criteria (the 'Definition of "
            "Ready' in Agile) define the preconditions for a test activity to start (testable "
            "requirements, ready environment, required tools); exit criteria (the 'Definition of "
            "Done') define when a test activity is considered complete (planned tests executed, target "
            "coverage reached, acceptable count of open defects)."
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
            "ekibin becerisi ve önceki test sonuçları (bulunan hata sayısı) bulunur. İki temel tahmin "
            "tekniği: metrik bazlı (önceki benzer projelerin verilerine dayanır, ör. burndown "
            "tabloları, hata düzeltme modelleri) ve uzman bazlı (testi yapacak kişilerin tecrübesine "
            "dayanır, ör. planning poker/Wideband Delphi). Test koşum çizelgesi oluşturulurken test "
            "senaryoları genellikle önceliğe göre sıralanır, ancak bağımlılıklar varsa önce düşük "
            "öncelikli ama bağımlı olunan senaryo koşulmalıdır; hızlı geri bildirim sağladıkları için "
            "onaylama ve regresyon testlerine de öncelik verilir."
        ),
        "content_en": (
            "Factors affecting test effort include product risk/complexity, process maturity, team "
            "skill, and prior test results (defect counts). Two core estimation techniques: "
            "metric-based (relies on data from similar past projects, e.g. burndown charts, "
            "defect-fix models) and expert-based (relies on the experience of the people who'll do the "
            "work, e.g. planning poker/Wideband Delphi). When building a test execution schedule, test "
            "cases are usually ordered by priority, but if dependencies exist, the lower-priority "
            "dependency must run first; confirmation and regression tests are also prioritized since "
            "they provide fast feedback."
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
            "Yaygın metrikler: koşulan/geçen/başarısız test senaryosu yüzdesi, hata yoğunluğu, "
            "gereksinim/risk/kod kapsamı ve test maliyeti. Test ilerleme raporu, bir faaliyet sırasında "
            "düzenli olarak hazırlanır (durum, engeller, sıradaki planlar); test özet raporu ise çıkış "
            "kriterleri karşılandığında hazırlanan, yapılan testlerin genel özetidir. Rapor içeriği "
            "hedef kitleye göre uyarlanır: teknik ekip için ayrıntılı hata verisi, yönetim için üst "
            "seviye durum özeti."
        ),
        "content_en": (
            "Test monitoring is gathering information about test activities and assessing progress "
            "against exit criteria; test control is the corrective action taken based on that "
            "information (e.g. re-prioritizing tests, changing the schedule). Common metrics: % of "
            "test cases executed/passed/failed, defect density, requirement/risk/code coverage, and "
            "cost of testing. A test progress report is prepared regularly during an activity (status, "
            "blockers, upcoming plans); a test summary report is produced once exit criteria are met, "
            "summarizing the overall testing done. Report content is tailored to the audience: detailed "
            "defect data for a technical team, a high-level status summary for management."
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
            "iyileştirme fikirleri sunmaktır. Tipik bir hata raporu şunları içerir: seri numarası, "
            "başlık/özet, tarih ve yazan kişi, test öğesi/ortamı, hatanın bulunduğu aşama, adım adım "
            "tanımlama (log, ekran görüntüsü dâhil), beklenen/gerçekleşen sonuç, önem derecesi "
            "(severity), öncelik (priority), durum (açık/ertelendi/kapandı) ve değişiklik geçmişi. "
            "Yanlış pozitifler (aslında bir hatadan kaynaklanmayan test başarısızlıkları, ör. ağ "
            "kopması) ayrıca araştırılmalı ve sayıları en aza indirilmelidir."
        ),
        "content_en": (
            "The purpose of defect reports is to communicate the effects and reproduction steps of a "
            "problem to developers, give test managers visibility into product quality, and offer "
            "process-improvement insights. A typical defect report includes: an ID, title/summary, "
            "date and author, item/environment tested, the phase the defect was found in, a "
            "step-by-step description (with logs/screenshots), expected vs. actual results, severity, "
            "priority, status (open/deferred/closed), and a change history. False positives (test "
            "failures not caused by an actual defect, e.g. a dropped network connection) should be "
            "investigated separately and minimized."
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
            "Test araçları, destekledikleri faaliyete göre sınıflandırılır: yönetim araçları (test "
            "yönetimi/ALM, hata yönetimi, yapılandırma yönetimi, CI araçları), statik test araçları "
            "(gözden geçirme destek, statik analiz), test tasarım araçları (model bazlı, ATDD/BDD/TDD "
            "araçları), test koşumu ve kayıt araçları (test koşum araçları, kapsam araçları, unit test "
            "çerçeveleri), performans/dinamik analiz araçları ve özel ihtiyaçlara yönelik araçlar "
            "(güvenlik, erişilebilirlik, yerelleştirme testleri). Test otomasyonunun faydaları arasında "
            "zaman tasarrufu, tutarlılık ve daha objektif değerlendirme bulunurken; riskleri arasında "
            "gerçekçi olmayan beklentiler, bakım maliyetinin hafife alınması ve araca aşırı bağımlılık "
            "yer alır. Araç seçiminde kurumun ihtiyaçlarını, mevcut teknolojiyle uyumu ve bir kavram "
            "kanıtlama (proof of concept/pilot proje) sürecini dikkate almak önemlidir."
        ),
        "content_en": (
            "Test tools are classified by the activity they support: management tools (test "
            "management/ALM, defect management, configuration management, CI tools), static testing "
            "tools (review support, static analysis), test design tools (model-based, ATDD/BDD/TDD "
            "tools), test execution and logging tools (test runners, coverage tools, unit test "
            "frameworks), performance/dynamic analysis tools, and tools for specialized needs (security, "
            "accessibility, localization testing). Benefits of test automation include time savings, "
            "consistency, and more objective assessment; risks include unrealistic expectations, "
            "underestimating maintenance cost, and over-reliance on the tool. When selecting a tool, "
            "it's important to consider organizational needs, compatibility with existing technology, "
            "and running a proof-of-concept/pilot project."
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
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        existing_slugs = {t.slug for t in db.execute(select(Topic)).scalars().all()}
        for data in TOPICS:
            if data["slug"] not in existing_slugs:
                db.add(Topic(**data))

        existing_questions = {
            q.question_en for q in db.execute(select(InterviewQuestion)).scalars().all()
        }
        for data in INTERVIEW_QUESTIONS:
            if data["question_en"] not in existing_questions:
                db.add(InterviewQuestion(**data))

        db.commit()
        print(f"Seed complete: {len(TOPICS)} topics, {len(INTERVIEW_QUESTIONS)} interview questions checked.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
