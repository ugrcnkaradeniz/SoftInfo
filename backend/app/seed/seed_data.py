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
