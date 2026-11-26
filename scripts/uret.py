#!/usr/bin/env python3
"""Build index.html, gizlilik.html and kosullar.html from hizmetler.json.

The service list lives in one data file so the home page, the privacy policy and the
Google verification forms always name the same services. Add a service there and rerun:
    python3 scripts/uret.py
"""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
VERI = json.loads((KOK / "hizmetler.json").read_text())
ISSUES = "https://github.com/acik-ogretim/suru-asistani/issues"
PORTAL = "https://acik-ogretim.github.io/"
YT_TOS = "https://www.youtube.com/t/terms"
G_PRIV = "https://policies.google.com/privacy"
G_TOS = "https://policies.google.com/terms"
G_UDP = "https://developers.google.com/terms/api-services-user-data-policy"
PERM = "https://security.google.com/settings/security/permissions"
STUDIO = "https://studio.zeki.website"
GEMINI_TOS = "https://ai.google.dev/gemini-api/terms"
CF_PRIV = "https://www.cloudflare.com/privacypolicy/"
GH_PRIV = "https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement"


def liste(dil: str) -> str:
    """Grouped service list: <h3> per group, one <li> per service, with the Google permission when given."""
    parca = []
    for g in VERI["gruplar"]:
        parca.append(f"<h3>{g[dil]}</h3>")
        if g.get("not"):
            parca.append(f"<p>{g['not'][dil]}</p>")
        satir = "\n".join(
            f"<li><strong>{h['ad'] if dil == 'tr' else h['en_ad']}:</strong> {h[dil]}"
            + (f" <span class=\"izin\">{'İzin' if dil == 'tr' else 'Permission'}: <code>{h['izin']}</code></span>" if h.get("izin") else "")
            + "</li>"
            for h in g["hizmetler"]
        )
        parca.append(f"<ul>\n{satir}\n</ul>")
    return "\n".join(parca)


def sayfa(baslik: str, aciklama: str, govde: str) -> str:
    nav = (
        '<nav><a href="./">Ana sayfa</a><a href="gizlilik.html">Gizlilik</a>'
        f'<a href="kosullar.html">Koşullar</a></nav>'
    )
    return f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{baslik if baslik == "Suru" else baslik + " · Suru"}</title><meta name="description" content="{aciklama}">
<link rel="icon" href="logo.svg" type="image/svg+xml"><link rel="stylesheet" href="stil.css"></head>
<body><main><header><div class="marka"><img src="logo.svg" alt="Suru logosu" width="48" height="48"><h1>{baslik}</h1></div>{nav}</header>
{govde}
<footer>Suru · WildGenie · Son güncelleme: {VERI['guncelleme']['tr']}</footer></main></body></html>
"""


ANA = sayfa(
    "Suru",
    "Eğitimciler ve içerik üreticileri için Google ve YouTube ile çalışan yapay zekâ asistanı ve Suru Studio.",
    f"""<p><strong>Suru</strong> (önceki adıyla Sürü Asistanı), eğitimcilerin ve içerik üreticilerinin kendi Google hesaplarıyla çalışan bir
yapay zekâ asistanı ve ajan platformudur. Web uygulaması <a href="{STUDIO}">Suru Studio</a>; üniversitelerde, özel eğitim kurumlarında ve kendi kurslarını
yürüten eğitmenlerin, YouTube'da eğitim içeriği üretenlerin işine yarar. Öğretmen kendi Google hesabını bağlar, bir kaynak verir
(belge, sunum, PDF, Office dosyası, bağlantı ya da ekran ve kamera kaydı). Studio ders metnini, seslendirmeyi, slaytları ve videoyu
hazırlar. Öğretmen sonucu inceler, düzenler ve onaylar. Yayın, oynatma listesi, altyazı, takvim, sınıf duyurusu ve e-posta ancak bu
onaydan sonra gönderilir. Studio eğitim videolarının yanında başka video ve sosyal medya içeriklerinin hazırlanmasına da yardım eder. İşler isterseniz kendi bilgisayarınızda ya da sunucunuzda çalışan Suru düğümünde, isterseniz Suru bulutunda yapılır; yedekleme,
yükleme ve başka yetenekler eklentilerle eklenir.</p>
<p>Suru'yu WildGenie geliştirir ve işletir. Suru'nun ajanları ekiplerin kendi hesaplarında da iş yürütür; örneğin
<a href="{PORTAL}">Açık Öğretim Portal</a> ekibi ders içeriklerini bu yolla hazırlar.</p>
<h2>Kullandığı Google hizmetleri</h2>
{liste('tr')}
<p>Her hizmet için yalnız o işin gerektirdiği izin istenir. Google onay ekranı izinleri tek tek gösterir; Drive dosya izni ilk kez
dosya açtığınızda ayrıca istenir. Studio'nun Hesap sayfası her iznin ne için kullanıldığını ve verilip verilmediğini gösterir.</p>
<h2>Belgeler</h2>
<ul><li><a href="gizlilik.html">Gizlilik politikası</a></li><li><a href="kosullar.html">Kullanım koşulları</a></li>
<li><a href="{ISSUES}">İletişim ve geri bildirim</a></li></ul>
<section class="en" lang="en"><h2>English summary</h2>
<p><strong>Suru</strong> (formerly Sürü Assistant) is an AI assistant and agent platform for educators and content creators that works
with their own Google accounts. Its web app, <a href="{STUDIO}">Suru Studio</a>, serves universities, special-education institutions, instructors who run their
own courses and people who make educational content on YouTube. A teacher connects their Google account and gives a source
(a document, deck, PDF, Office file, link, or a screen and camera recording). Studio prepares the script, narration, slides and video.
The teacher reviews, edits and approves the result; publishing, playlists, captions, calendar entries, class announcements and emails
are sent only after that approval. Besides lesson videos, Studio also helps prepare other video and social media content. Jobs run either on a Suru node on your own computer or server, or in the Suru cloud; backup, upload and other capabilities are added
as plugins. Suru is built
and operated by WildGenie. Suru's agents also run work in teams' own accounts; the <a href="{PORTAL}">Açık Öğretim Portal</a> team, for
example, prepares its course content this way.</p>
{liste('en')}
<p>Each service asks only for the permissions its task needs. See the <a href="gizlilik.html">privacy policy</a> and the
<a href="kosullar.html">terms of use</a>.</p></section>""",
)

GIZLILIK = sayfa(
    "Gizlilik politikası",
    "Suru ve Suru Studio'nun Google ve YouTube verilerine nasıl eriştiği, neyi sakladığı, kimlerle çalıştığı ve erişimin nasıl kaldırılacağı.",
    f"""<p>Bu politika <a href="./">Suru</a> ve web uygulaması <a href="{STUDIO}">Suru Studio</a> için geçerlidir. Suru'yu WildGenie
geliştirir ve işletir. Studio
YouTube API hizmetlerini kullanır; Studio'yu kullanan herkes <a href="{YT_TOS}">YouTube Hizmet Şartları</a>'nı kabul etmiş olur.
Google'ın verileri nasıl işlediği <a href="{G_PRIV}">Google Gizlilik Politikası</a>'nda anlatılır.</p>
<h2>Eriştiği bilgiler ve kullanım amacı</h2>
{liste('tr')}
<h2>Yapay zekâ ile işleme</h2>
<p>Studio içerik hazırlamak için Google'ın <a href="{GEMINI_TOS}">Gemini API</a> hizmetini kullanır. Gemini'ye yalnız sizin başlattığınız
işin gerektirdiği içerik gönderilir: ders kaynağınızın metni (belge, sunum, PDF, Office dosyası, bağlantı), kaydettiğiniz ekran ya da
kamera videosunun sesi ve görüntüsü (döküm ve bölüm başlıkları için), seslendirilecek ders metni, yanıt önerisi istediğiniz yorum ya da
canlı sohbet iletisi ve asistana yazdıklarınızla asistanın o soru için okuduğu Studio bilgileri. Bu içerik başka bir yapay zekâ
hizmetine gönderilmez. Studio verilerinizi yapay zekâ modeli eğitmek için kullanmaz ve kullandırmaz.</p>
<h2>Onay</h2>
<p>Studio'nun giriş sayfası bu politikanın ve kullanım koşullarının bağlantısını gösterir; Google ile giriş yaptığınızda bunları kabul
etmiş olursunuz. Google onay ekranı her izni ayrı ayrı listeler. Google ya da YouTube'da değişiklik yapan her iş siz onayladıktan sonra
çalışır.</p>
<h2>İşler nerede çalışır?</h2>
<p>Bir işi nerede çalıştıracağınızı siz seçersiniz. Seçenekler Studio'da eklenti olarak görünür:</p>
<ul>
<li><strong>Kendi bilgisayarınız ya da kendi sunucunuz (Suru düğümü):</strong> Suru düğümünü kendi cihazınıza ya da sunucunuza kurup
Hesap sayfasından Studio'ya bağlarsınız. Video birleştirme, seslendirme, slayt ve altyazı üretimi sizin işlemcinizde, ekran kartınızda
ve diskinizde yapılır. Düğüm Google'a aynı Suru uygulamasıyla bağlanır ve bitmiş dosyayı kendi cihazınızdan doğrudan YouTube'a ya da
Drive'a yükler; dosya bunun için Suru sunucularına uğramaz.</li>
<li><strong>Suru bulutu:</strong> aboneliğiniz varsa işi Suru'nun kiraladığı sunucularda çalıştırabilirsiniz; bu durumda işin kaynak
dosyaları o iş için Suru sunucularına gelir ve iş bitince siler, bulut yedeğini açmadıysanız saklanmaz.</li>
</ul>
<p><strong>Suru düğümünün Studio'ya gönderdikleri:</strong> düğümün adı, çevrim içi durumu ve sürümü; işlemci, ekran kartı ve boş disk
kullanımı; işin aşaması, ilerlemesi, hata iletileri ve kayıtları; dosyanın adı, boyutu ve süresi (içeriği değil); sonuçlar (YouTube
bağlantısı, Drive dosya kimliği); onay ekranında incelemeniz için ders metni, seslendirme, slaytlar ve video önizlemesi. Ham kayıtlarınız
ve kaynak dosyalarınız, aşağıdaki aktarım ya da yedek eklentilerinden birini açmadıkça cihazınızda kalır.</p>
<h2>Eklentiler</h2>
<p>Suru'nun yetenekleri eklentilerle genişler. Her eklenti siz açtığınızda çalışır, Hesap sayfasında listelenir ve her an kapatılabilir.
Bir eklenti verilerinizi Suru dışında bir yere gönderiyorsa nereye ve neyi gönderdiği burada yazılıdır; yeni bir eklenti bu listeye
girmeden hiçbir veri almaz. Şu anki eklentiler:</p>
<ul>
<li><strong>Suru düğümü:</strong> işleri kendi bilgisayarınızda ya da sunucunuzda çalıştırır (yukarıda).</li>
<li><strong>Suru bulutu:</strong> işleri Suru sunucularında çalıştırır (abonelikle).</li>
<li><strong>Aktarım ve bulut yedeği:</strong> isterseniz bir işin kaynak dosyalarını ya da seçtiğiniz klasörleri Suru depolamasına
aktarır ya da sürekli yedekler. Varsayılan olarak kapalıdır; yedeğin kullandığı alan ve saklama süresi Hesap sayfasında görünür.</li>
<li><strong>Kendi depolama ve yayın hedefleriniz:</strong> isterseniz dosyalarınızı kendi hesaplarınıza yedekler ya da yükler: GitHub,
Hugging Face, Google Drive, S3 uyumlu depolama ve benzerleri. Her hedef sizin hesabınız ya da anahtarınızla bağlanır; veriler o hizmetin
kendi koşullarına göre saklanır. YouTube API'den alınan veriler bu hedeflere gönderilmez.</li>
</ul>
<p><strong>Üçüncü taraf eklentiler:</strong> başkalarının geliştirdiği bir eklentiyi kendiniz kurabilirsiniz. Kurulumda eklentinin
geliştiricisi, ne yaptığı, hangi Suru verilerine ve hangi dış adreslere erişmek istediği gösterilir; siz onaylamadıkça kurulmaz.
Eklenti Google parolanızı ve Google belirtecinizi hiçbir zaman görmez. Google hesabınızdaki verilere yalnız o eklenti için ayrıca
verdiğiniz onayla ve yalnız onayladığınız işler için erişir; Google verisi alan eklentinin geliştiricisi
<a href="{G_UDP}">Google API Hizmetleri Kullanıcı Verisi Politikası</a>'na ve Sınırlı Kullanım koşullarına uymayı kabul etmiş olmalıdır.
Üçüncü taraf eklentinin sizin verinizle ne yaptığı o eklentinin geliştiricisinin sorumluluğundadır ve kendi gizlilik politikasına
tabidir; Studio eklentinin her çağrısını Etkinlik günlüğüne yazar ve eklentiyi Hesap sayfasından her an kaldırabilirsiniz.</p>
<h2>Neyi saklar?</h2>
<ul>
<li><strong>Oturum açma belirteci:</strong> Google'ın verdiği yenileme belirteci AES-256-GCM ile şifrelenmiş olarak, erişimi kısıtlı
sunucu dosyalarında tutulur.</li>
<li><strong>Yapımlarınız:</strong> ders metni, seslendirme, slaytlar, video ve yükleme bağlantıları siz silene kadar saklanır. Belgeler,
sunumlar, tablolar, formlar ve videolar sizin Google hesabınızda oluşturulur ve sizindir.</li>
<li><strong>Ayarlarınız:</strong> kendi Drive'ınızın gizli uygulama klasöründe tutulur.</li>
<li><strong>Etkinlik günlüğü:</strong> Studio'nun hesabınızda yaptığı son 300 işlem, bunları siz görebilesiniz diye saklanır.</li>
<li><strong>Bağlı düğümler:</strong> düğümün adı, sürümü, son görülme zamanı ve bağlantı anahtarının parmak izi, düğümü kaldırana kadar;
iş kayıtları ve önizlemeler ait oldukları yapımla birlikte siz silene kadar saklanır.</li>
<li><strong>Bulut yedeği:</strong> yalnız açtıysanız; yedeği kapattığınızda ya da sildiğinizde en geç 7 gün içinde silinir.</li>
<li><strong>YouTube verileri:</strong> kanal istatistikleri, yorumlar ve canlı sohbet ekranda gösterildiği anda Google'dan alınır ve
saklanmaz; yalnız Studio'nun yüklediği videoların kimliği ve bağlantısı tutulur. YouTube API hizmetlerinden alınan hiçbir veri 30
günden uzun tutulmaz. Studio yenileme belirtecinin geçerliliğini denetler; yenilenemeyen bir hesabın API verilerini siler.</li>
</ul>
<h2>Kimlerle paylaşır? Üçüncü taraflar</h2>
<p>Google ve YouTube verileri satılmaz; reklam ya da profil çıkarma için kullanılmaz. Veriler yalnız aşağıdaki hizmetlere ve yalnız
anlatılan amaçla gider:</p>
<ul>
<li><strong>Google LLC:</strong> izin verdiğiniz Google API'leri (YouTube, YouTube Analytics, Drive, Docs, Slides, Sheets, Forms,
Calendar, Gmail, Classroom), Google ile oturum açma, yapay zekâ işleme için Gemini API, dosya seçici (Google Picker) ve sayfadaki
yazı tipleri (Google Fonts). Google kendi <a href="{G_PRIV}">gizlilik politikasına</a> göre çalışır.</li>
<li><strong>Cloudflare, Inc.:</strong> Studio'nun adresleri (studio.zeki.website, suru.zeki.website) Cloudflare ağı ve tüneli üzerinden
şifreli bağlantıyla sunulur; istekler sunucumuza Cloudflare'den geçerek ulaşır. Cloudflare içeriği yalnız iletmek için işler
(<a href="{CF_PRIV}">Cloudflare gizlilik politikası</a>).</li>
<li><strong>Barındırma ve altyapı:</strong> Studio ve Suru bulutu, WildGenie'nin kendi sunucularında ya da kiraladığı bulut altyapı
sağlayıcılarında çalışır. Altyapı sağlayıcıları verileri yalnız hizmeti barındırmak için işler, başka amaçla kullanamaz. Şu anki
sağlayıcı: Oracle Cloud (sunucu). Sağlayıcı değişirse bu satır, ona veri gitmeden önce güncellenir.</li>
<li><strong>GitHub, Inc.:</strong> bu bilgi sayfaları GitHub Pages'te de yayımlanır; bu sayfalar kullanıcı verisi toplamaz
(<a href="{GH_PRIV}">GitHub gizlilik bildirimi</a>).</li>
<li><strong>Sizin bağladığınız siteler, uygulamalar ve hedefler:</strong> kaynak olarak bir bağlantı verdiğinizde Studio o sayfayı bir
kez açar. Bir uygulamayı Studio'ya bağladığınızda (aşağıda) o uygulama yalnız sizin verdiğiniz izinle verilerinize erişir. Açtığınız
depolama ve yayın eklentileri yalnız sizin seçtiğiniz hesaplara gönderir.</li>
<li><strong>Yasal zorunluluk:</strong> yürürlükteki hukukun gerektirdiği durumlar dışında başka hiç kimseyle paylaşılmaz.</li>
</ul>
<p>Yeni bir altyapı sağlayıcısı, yapay zekâ hizmeti ya da sizin bağlayabileceğiniz yeni bir platform (örneğin bir sosyal medya hesabı)
eklenirse bu liste, ona veri gitmeden önce güncellenir; Google verilerinizi yeni bir yere götüren bir değişiklik sizden yeniden onay
alınmadan uygulanmaz. Studio analiz, reklam, hata izleme ya da pazarlama hizmeti kullanmaz. Google API'lerinden alınan bilgilerin kullanımı ve başka
uygulamalara aktarımı, Sınırlı Kullanım koşulları dahil <a href="{G_UDP}">Google API Hizmetleri Kullanıcı Verisi Politikası</a>'na uyar.</p>
<h2>Başka uygulamalardan bağlanma</h2>
<ul>
<li><strong>OAuth ile bağlı uygulamalar:</strong> bir uygulama ya da yapay zekâ asistanı (MCP istemcisi) Studio'ya bağlanmak istediğinde
Studio'nun kendi onay sayfasında hangi uygulamanın neyi istediğini görürsünüz; salt okuma ya da değişiklik iznini siz seçersiniz.
Uygulama Google parolanızı ya da Google belirtecinizi hiçbir zaman görmez; yalnız Studio'nun verdiği, bir saat geçerli bir erişim
belirteci alır.</li>
<li><strong>Kişisel API anahtarları:</strong> kendi betikleriniz ve SDK için Hesap sayfasında anahtar oluşturabilirsiniz. Anahtar bir kez
gösterilir, yalnız parmak izi saklanır.</li>
<li>Bağlı uygulama ve anahtarlar yalnız sizin hesabınızda çalışır; anahtar oluşturamaz, oturum kapatamaz, hesap silemez. Her çağrıları
Etkinlik günlüğüne uygulamanın ya da anahtarın adıyla yazılır. Hesap sayfasından her an bağlantılarını kesebilirsiniz; hesabınızı
silince hepsi silinir.</li>
</ul>
<h2>Çerezler</h2>
<p>Studio yalnız oturumunuzu açık tutan tek bir zorunlu çerez kullanır (<code>sid</code>, HttpOnly). İzleme, analiz ya da reklam çerezi
kullanmaz ve üçüncü tarafların kullanmasına izin vermez. Bu bilgi sayfaları çerez kullanmaz.</p>
<h2>Güvenlik</h2>
<p>Bağlantılar HTTPS ile şifrelenir. Google belirteçleri şifreli saklanır; API anahtarlarının ve erişim belirteçlerinin yalnız SHA-256
parmak izi tutulur. Suru düğümü Studio'ya şifreli bağlantıyla ve yalnız size ait bir bağlantı anahtarıyla bağlanır; düğüm yalnız
sahibinin işlerini alır. Sunucu dosyalarına yalnız Suru'yu işletenler erişir.</p>
<h2>Erişimi kaldırma ve silme</h2>
<ul>
<li><strong>Studio'nun içinden:</strong> Hesap sayfasındaki "Disconnect Google" ya da "Delete my data and disconnect" düğmesi Google
belirtecini hemen iptal eder ve Studio'nun sizin için sakladığı her şeyi (yapımlar, etkinlik günlüğü, anahtarlar, bağlı uygulamalar)
hemen siler. Google hesabınızdaki dosyalar ve YouTube'daki videolar sizindir ve yerinde kalır.</li>
<li><strong>Düğüm ve eklentiler:</strong> Hesap sayfasında bir düğümü kaldırdığınızda ya da bir eklentiyi kapattığınızda Studio onunla
bağlantıyı hemen keser ve ona ait bilgileri siler; düğümü cihazınızdan kaldırmak da yerel dosyalarınızı silmez.</li>
<li><strong>Suru ajanlarında:</strong> "bağlantıyı kes" komutu belirteci Google'da hemen iptal eder ve o hesaba ait verileri en geç 7
gün içinde siler.</li>
<li><strong>Google ayarlarından:</strong> erişim her an <a href="{PERM}">Google hesabı güvenlik ayarları</a> sayfasından kaldırılabilir;
bu durumda o hesaba ait API verileri en geç 30 gün içinde silinir.</li>
<li><strong>Silme isteği:</strong> saklanan verilerin silinmesini <a href="{ISSUES}">bize yazarak</a> isteyebilirsiniz; istek en geç 7 gün
içinde yerine getirilir. YouTube'daki içerik YouTube'un kendisinden ya da yetkili bir uygulamadan silinir.</li>
</ul>
<h2>Kimler kullanır?</h2>
<p>Studio eğitim, video ve sosyal medya içeriği hazırlayan yetişkinler içindir: öğretmenler, eğitmenler, kurumlar, içerik üreticileri ve
ekipleri. Öğrenciler Studio'ya giriş yapmaz; Studio 13 yaşından küçüklerden bilerek veri
toplamaz.</p>
<h2>Değişiklikler</h2>
<p>Studio geliştikçe özellikleri, kullandığı Google hizmetleri ve sağlayıcıları değişebilir. Her değişiklik bu sayfaya yazılır ve
güncelleme tarihi yenilenir. Google verilerinizin kullanımını değiştiren bir özellik, bu sayfa güncellenmeden ve gerekiyorsa
onayınız yeniden alınmadan açılmaz.</p>
<h2>İletişim</h2>
<p>Gizlilikle ilgili soru ve şikâyetler için <a href="{ISSUES}">geri bildirim sayfasından</a> bize ulaşabilirsiniz. Güncel sürüm her zaman
bu sayfadadır ve Studio'nun giriş sayfası bu sürüme bağlanır.</p>
<section class="en" lang="en"><h2>English version</h2>
<p>This policy covers <a href="./">Suru</a> and its web app <a href="{STUDIO}">Suru Studio</a>, built and operated by WildGenie. Studio uses the YouTube API
Services; by using it you agree to the <a href="{YT_TOS}">YouTube Terms of Service</a>. Google's handling of data is described in the
<a href="{G_PRIV}">Google Privacy Policy</a>.</p>
<h2>Data accessed and why</h2>
{liste('en')}
<h2>Processing with AI</h2>
<p>Studio uses Google's <a href="{GEMINI_TOS}">Gemini API</a> to prepare content. Only what the task you started needs is sent to Gemini:
the text of your lesson source (document, deck, PDF, Office file, link), the sound and picture of a screen or camera recording you make
(for the transcript and chapter titles), the lesson script to be narrated, a comment or live chat message you ask a reply suggestion for,
and what you write to the assistant together with the Studio information it reads for that question. This content is not sent to any
other AI service. Studio does not use your data, or let it be used, to train AI models.</p>
<h2>Consent</h2>
<p>Studio's sign-in page links this policy and the terms of use; by signing in with Google you accept them. Google's consent screen lists
each permission separately. Every action that changes something on Google or YouTube runs only after you approve it.</p>
<h2>Where jobs run</h2>
<p>You choose where a job runs. The options appear in Studio as plugins:</p>
<ul>
<li><strong>Your own computer or your own server (Suru node):</strong> you install the Suru node on your own device or server and connect
it to Studio on the Account page. Rendering, narration, slides and captions run on your processor, graphics card and disk. The node
connects to Google as the same Suru app and uploads the finished file from your device straight to YouTube or Drive; the file does not
pass through Suru's servers.</li>
<li><strong>Suru cloud:</strong> with a subscription you can run a job on servers Suru rents; the job's source files then come to Suru's
servers for that job and are deleted when it finishes, unless you turned on cloud backup.</li>
</ul>
<p><strong>What the Suru node sends to Studio:</strong> the node's name, online status and version; processor, graphics card and free disk
use; the job's stage, progress, error messages and logs; file name, size and duration (not the content); results (YouTube link, Drive file
ID); and, for your review on the approval screen, the script, narration, slides and a video preview. Your raw recordings and source files
stay on your device unless you turn on one of the transfer or backup plugins below.</p>
<h2>Plugins</h2>
<p>Suru's capabilities grow through plugins. Each plugin runs only when you turn it on, is listed on the Account page and can be turned off
at any time. If a plugin sends your data somewhere outside Suru, where and what it sends is written here; a new plugin receives no data
before it is added to this list. Current plugins:</p>
<ul>
<li><strong>Suru node:</strong> runs jobs on your own computer or server (above).</li>
<li><strong>Suru cloud:</strong> runs jobs on Suru's servers (with a subscription).</li>
<li><strong>Transfer and cloud backup:</strong> if you choose, transfers a job's source files or continuously backs up folders you pick
to Suru storage. Off by default; the space used and the retention period are shown on the Account page.</li>
<li><strong>Your own storage and publishing destinations:</strong> if you choose, backs up or uploads your files to your own accounts:
GitHub, Hugging Face, Google Drive, S3-compatible storage and similar. Each destination is connected with your own account or key, and the
data is kept under that service's own terms. Data received from the YouTube API is not sent to these destinations.</li>
</ul>
<p><strong>Third-party plugins:</strong> you can install a plugin built by someone else. At installation Studio shows the plugin's
developer, what it does, which Suru data and which outside addresses it wants to reach; it is not installed unless you approve. A plugin
never sees your Google password or Google token. It reaches data in your Google account only with a separate consent you give for that
plugin and only for the tasks you approve; the developer of a plugin that receives Google data must have agreed to follow the
<a href="{G_UDP}">Google API Services User Data Policy</a>, including the Limited Use requirements. What a third-party plugin does with
your data is its developer's responsibility and falls under that developer's own privacy policy; Studio writes every call the plugin makes
to the Activity log, and you can remove the plugin on the Account page at any time.</p>
<h2>What is stored</h2>
<ul>
<li><strong>Sign-in token:</strong> the refresh token Google issues is encrypted with AES-256-GCM and kept in access-restricted server
files.</li>
<li><strong>Your productions:</strong> the script, narration, slides, video and upload links are kept until you delete them. Documents,
decks, spreadsheets, forms and videos are created in your own Google account and are yours.</li>
<li><strong>Your settings:</strong> kept in the hidden app folder of your own Drive.</li>
<li><strong>Activity log:</strong> the last 300 actions Studio took in your account, kept so you can see them.</li>
<li><strong>Connected nodes:</strong> the node's name, version, last-seen time and the fingerprint of its connection key, until you remove
the node; job logs and previews are kept with their production until you delete it.</li>
<li><strong>Cloud backup:</strong> only if you turned it on; deleted within 7 days after you turn it off or delete it.</li>
<li><strong>YouTube data:</strong> channel statistics, comments and live chat are fetched from Google when shown and are not stored; only
the IDs and links of videos Studio uploaded are kept. No data from the YouTube API Services is kept longer than 30 days. Studio checks
that refresh tokens are still valid and deletes the API data of an account whose token can no longer be refreshed.</li>
</ul>
<h2>Sharing and third parties</h2>
<p>Google and YouTube data is not sold and is not used for advertising or profiling. Data goes only to the following services, and only
for the stated purpose:</p>
<ul>
<li><strong>Google LLC:</strong> the Google APIs you grant (YouTube, YouTube Analytics, Drive, Docs, Slides, Sheets, Forms, Calendar,
Gmail, Classroom), Sign in with Google, the Gemini API for AI processing, the file picker (Google Picker) and the page fonts (Google
Fonts). Google acts under its own <a href="{G_PRIV}">privacy policy</a>.</li>
<li><strong>Cloudflare, Inc.:</strong> Studio's addresses (studio.zeki.website, suru.zeki.website) are served through Cloudflare's network
and tunnel over encrypted connections; requests reach our server through Cloudflare, which processes them only to deliver them
(<a href="{CF_PRIV}">Cloudflare privacy policy</a>).</li>
<li><strong>Hosting and infrastructure:</strong> Studio and the Suru cloud run on WildGenie's own servers or on cloud infrastructure
providers it rents. Infrastructure providers process data only to host the service and may not use it for anything else. Current
provider: Oracle Cloud (servers). If the provider changes, this line is updated before any data goes to the new one.</li>
<li><strong>GitHub, Inc.:</strong> these information pages are also published on GitHub Pages; they collect no user data
(<a href="{GH_PRIV}">GitHub privacy statement</a>).</li>
<li><strong>Sites, apps and destinations you connect:</strong> when you give a link as a source, Studio opens that page once. When you
connect an app to Studio (below), it reaches your data only with the permission you give. Storage and publishing plugins you turn on send
only to the accounts you choose.</li>
<li><strong>Legal requirements:</strong> data is shared with no one else unless applicable law requires it.</li>
</ul>
<p>If a new infrastructure provider, AI service or a new platform you can connect (for example a social media account) is added, this list
is updated before any data goes to it; a change that would take your Google data somewhere new is not applied without asking for your
consent again. Studio uses no analytics, advertising, error tracking or marketing services. Studio's use and transfer of information received from
Google APIs to any other app adheres to the <a href="{G_UDP}">Google API Services User Data Policy</a>, including the Limited Use
requirements.</p>
<h2>Connecting other apps</h2>
<ul>
<li><strong>Apps connected with OAuth:</strong> when an app or AI assistant (an MCP client) asks to connect, Studio's own consent page shows
which app asks for what, and you choose read-only or permission to make changes. The app never sees your Google password or Google
token; it receives only a Studio access token valid for one hour.</li>
<li><strong>Personal API keys:</strong> for your own scripts and the SDK you can create keys on the Account page. A key is shown once and
only its fingerprint is stored.</li>
<li>Connected apps and keys work only on your own account; they cannot create keys, sign out or delete the account. Every call they make is
written to the Activity log under the app's or key's name. You can disconnect them on the Account page at any time, and they are deleted
when you delete your account.</li>
</ul>
<h2>Cookies</h2>
<p>Studio uses a single essential cookie that keeps you signed in (<code>sid</code>, HttpOnly). It uses no tracking, analytics or advertising
cookies and does not allow third parties to set any. These information pages use no cookies.</p>
<h2>Security</h2>
<p>Connections are encrypted with HTTPS. Google tokens are stored encrypted; only SHA-256 fingerprints of API keys and access tokens are
kept. The Suru node connects to Studio over an encrypted connection with a connection key that belongs only to you, and takes only its
owner's jobs. Only Suru's operators can reach the server files.</p>
<h2>Revoking access and deletion</h2>
<ul>
<li><strong>In Studio:</strong> "Disconnect Google" or "Delete my data and disconnect" on the Account page revokes the Google token right
away and immediately deletes everything Studio stored for you (productions, activity log, keys, connected apps). Files in your Google
account and videos on YouTube are yours and stay where they are.</li>
<li><strong>Nodes and plugins:</strong> when you remove a node or turn off a plugin on the Account page, Studio disconnects it right away
and deletes what it stored about it; removing the node from your device does not delete your local files.</li>
<li><strong>In Suru's agents:</strong> the "disconnect" command revokes the token with Google right away and deletes that account's
data within 7 days.</li>
<li><strong>In Google settings:</strong> access can be revoked at any time on the <a href="{PERM}">Google security settings page</a>; that
account's API data is then deleted within 30 days.</li>
<li><strong>Deletion requests:</strong> you can ask us to delete stored data by <a href="{ISSUES}">writing to us</a>; requests are fulfilled
within 7 days. YouTube content is deleted on YouTube itself or through an authorized client.</li>
</ul>
<h2>Who uses Studio</h2>
<p>Studio is for adults who prepare educational, video and social media content: teachers, instructors, institutions, content creators and
their teams. Students do not sign in to Studio; it does not knowingly collect data from children
under 13.</p>
<h2>Changes</h2>
<p>As Studio develops, its features, the Google services it uses and its providers may change. Every change is written on this page and the
update date is renewed. A feature that changes how your Google data is used is not switched on before this page is updated and, where
needed, your consent is asked for again.</p>
<h2>Contact</h2>
<p>For privacy questions or complaints, contact us through <a href="{ISSUES}">our feedback page</a>. The current version is always on this
page, and Studio's sign-in page links it. Last updated: {VERI['guncelleme']['en']}.</p></section>""",
)

KOSULLAR = sayfa(
    "Kullanım koşulları",
    "Suru ve Suru Studio'nun kullanım koşulları: kapsam, YouTube ve Google şartları, içerik sorumluluğu, bağlı uygulamalar.",
    f"""<h2>1. Kapsam</h2>
<p><a href="./">Suru</a> ve web uygulaması <a href="{STUDIO}">Suru Studio</a>, eğitimcilerin ve içerik üreticilerinin kendi Google
hesaplarıyla ders videoları, belgeler, sunumlar, sınavlar, canlı dersler ve başka video ve sosyal medya içerikleri hazırlamasına
yardım eden bir yapay zekâ aracıdır. Suru'yu WildGenie geliştirir ve işletir. Suru şu anda ücretsizdir. Suru bulutunda işleme ve bulut
yedeği gibi bazı eklentiler ileride abonelikle sunulabilir; ücretli seçenekler ayrıca duyurulur.</p>
<h2>2. YouTube ve Google şartları</h2>
<p>Studio YouTube API hizmetlerini ve Google API'lerini kullanır. Studio'yu kullanan <a href="{YT_TOS}">YouTube Hizmet Şartları</a>'na,
<a href="{G_TOS}">Google Hizmet Şartları</a>'na ve <a href="{G_PRIV}">Google Gizlilik Politikası</a>'na uyar. Verilerin nasıl işlendiği
<a href="gizlilik.html">gizlilik politikasında</a> anlatılır.</p>
<h2>3. Hesabınız ve onayınız</h2>
<p>Studio yalnız sizin bağladığınız Google hesabında ve sizin başlattığınız işler için çalışır. Yükleme, yayın, duyuru, e-posta ve yanıt
gibi dışarıya giden her iş siz inceleyip onayladıktan sonra gönderilir. Erişimi her an Hesap sayfasından ya da Google ayarlarından
kaldırabilirsiniz.</p>
<h2>4. İçerik ve sorumluluk</h2>
<p>Studio'nun yapay zekâyla hazırladığı içerik bir taslaktır ve hata içerebilir; yayımlamadan önce doğruluğunu siz denetlersiniz.
Yayımladığınız içerikten ve kaynak olarak verdiğiniz materyalin kullanım haklarından siz sorumlusunuz. Telif hakkını, kişilik
haklarını ya da YouTube topluluk kurallarını ihlal eden içerik için Studio'yu kullanmayın.</p>
<h2>5. Bağlı uygulamalar ve API anahtarları</h2>
<p>Studio'ya bağladığınız uygulamalar ve oluşturduğunuz API anahtarları sizin adınıza çalışır. Anahtarlarınızı gizli tutun; kime erişim
verdiğinize siz karar verirsiniz ve bağlantıyı her an Hesap sayfasından kesebilirsiniz. Kötüye kullanılan bir anahtar ya da uygulama
bağlantısı uyarı yapılmadan durdurulabilir.</p>
<h2>6. Suru düğümü ve eklentiler</h2>
<p>Suru düğümünü kendi bilgisayarınıza ya da sunucunuza kurduğunuzda o cihazın güvenliği, bağlantısı ve üzerindeki dosyalar sizin
sorumluluğunuzdadır; düğüm yalnız sizin hesabınızın işlerini alır. Açtığınız eklentiler (Suru bulutu, aktarım ve yedek, kendi depolama ve
yayın hedefleriniz) siz kapatana kadar çalışır. GitHub, Hugging Face, Google Drive ya da S3 gibi kendi hesaplarınıza gönderilen dosyalar o
hizmetlerin kendi koşullarına tabidir; o hizmetlerin erişilebilirliğinden Suru sorumlu değildir. Kendi kurduğunuz üçüncü taraf
eklentiler kendi geliştiricilerinin koşullarına tabidir; Suru bunları denetlemez ve onlardan sorumlu değildir. Kötü amaçlı ya da bu
koşulları ihlal eden bir eklenti uyarı yapılmadan durdurulabilir.</p>
<h2>7. Abonelik, iptal ve iade</h2>
<p>Şu anda ücretli bir plan yoktur. Abonelikle sunulacak bir eklenti geldiğinde fiyatı, süresi, yenileme, iptal ve iade koşulları
satın almadan önce bu sayfada ve ödeme ekranında gösterilir ve yürürlükteki tüketici mevzuatına uyar. Aboneliği her an iptal
edebilirsiniz; iptal, ödenmiş dönemin sonunda geçerli olur.</p>
<h2>8. Sorumluluk ve değişiklikler</h2>
<p>Studio olduğu gibi sunulur; kesintisiz çalışacağı garanti edilmez. Özellikler geliştikçe değişebilir, eklenebilir ya da
kaldırılabilir. Koşullar değişirse güncel sürüm bu sayfada yayımlanır.</p>
<section class="en" lang="en"><h2>English version</h2>
<p><strong>Scope.</strong> Suru and its web app <a href="{STUDIO}">Suru Studio</a> are a free AI tool that helps educators and
content creators prepare lesson videos, documents, decks, quizzes, live lessons and other video and social media content with their own
Google accounts. Suru is built and operated by WildGenie and is currently free. Some plugins, such as running jobs in the Suru cloud and cloud backup,
may later be offered with a subscription; paid options are announced separately.</p>
<p><strong>YouTube and Google terms.</strong> Studio uses the YouTube API Services and Google APIs; users agree to the
<a href="{YT_TOS}">YouTube Terms of Service</a>, the <a href="{G_TOS}">Google Terms of Service</a> and the <a href="{G_PRIV}">Google
Privacy Policy</a>. How data is handled is described in the <a href="gizlilik.html">privacy policy</a>.</p>
<p><strong>Your account and approval.</strong> Studio works only in the Google account you connect and only for tasks you start. Every
outgoing action, such as an upload, broadcast, announcement, email or reply, is sent only after you review and approve it. You can remove
access at any time on the Account page or in Google settings.</p>
<p><strong>Content and responsibility.</strong> Content Studio prepares with AI is a draft and may contain errors; you check it before
publishing. You are responsible for what you publish and for the rights to the material you give as a source. Do not use Studio for content
that infringes copyright or personal rights or breaks YouTube's Community Guidelines.</p>
<p><strong>Connected apps and API keys.</strong> Apps you connect and keys you create act on your behalf. Keep keys secret; you decide who
gets access and can disconnect them at any time on the Account page. A key or app connection that is misused may be stopped without
notice.</p>
<p><strong>Suru node and plugins.</strong> When you install the Suru node on your own computer or server, the security and connection of
that device and the files on it are your responsibility; the node takes only your account's jobs. Plugins you turn on (Suru cloud, transfer
and backup, your own storage and publishing destinations) run until you turn them off. Files sent to your own accounts such as GitHub,
Hugging Face, Google Drive or S3 are subject to those services' own terms; Suru is not responsible for their availability.
Third-party plugins you install are subject to their own developers' terms; Suru does not review them and is not responsible for them. A
malicious plugin or one that breaks these terms may be stopped without notice.</p>
<p><strong>Subscription, cancellation and refunds.</strong> There is no paid plan today. When a plugin is offered with a subscription, its
price, term, renewal, cancellation and refund terms are shown on this page and on the payment screen before purchase and follow applicable
consumer law. You can cancel at any time; cancellation takes effect at the end of the paid period.</p>
<p><strong>Liability and changes.</strong> Studio is provided as is, without a guarantee of uninterrupted service. Features may change, be
added or be removed as Studio develops. Updates to these terms are published on this page.</p></section>""",
)


if __name__ == "__main__":
    for ad, icerik in (("index.html", ANA), ("gizlilik.html", GIZLILIK), ("kosullar.html", KOSULLAR)):
        (KOK / ad).write_text(icerik)
    print("3 sayfa yazıldı,", sum(len(g["hizmetler"]) for g in VERI["gruplar"]), "hizmet")
