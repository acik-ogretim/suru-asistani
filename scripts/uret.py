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


def liste(dil: str) -> str:
    """Grouped service list: <h3> per group, one <li> per service."""
    parca = []
    for g in VERI["gruplar"]:
        parca.append(f"<h3>{g[dil]}</h3>")
        if g.get("not"):
            parca.append(f"<p>{g['not'][dil]}</p>")
        satir = "\n".join(
            f"<li><strong>{h['ad'] if dil == 'tr' else h['en_ad']}:</strong> {h[dil]}</li>" for h in g["hizmetler"]
        )
        parca.append(f"<ul>\n{satir}\n</ul>")
    return "\n".join(parca)


def sayfa(baslik: str, aciklama: str, govde: str) -> str:
    nav = (
        '<nav><a href="./">Ana sayfa</a><a href="gizlilik.html">Gizlilik</a>'
        f'<a href="kosullar.html">Koşullar</a><a href="{PORTAL}">Açık Öğretim Portal</a></nav>'
    )
    return f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{baslik if baslik == "Sürü Asistanı" else baslik + " · Sürü Asistanı"}</title><meta name="description" content="{aciklama}">
<link rel="icon" href="logo.svg" type="image/svg+xml"><link rel="stylesheet" href="stil.css"></head>
<body><main><header><div class="marka"><img src="logo.svg" alt="Sürü Asistanı logosu" width="48" height="48"><h1>{baslik}</h1></div>{nav}</header>
{govde}
<footer>Sürü Asistanı · Açık Öğretim Portal · Son güncelleme: {VERI['guncelleme']['tr']}</footer></main></body></html>
"""


ANA = sayfa(
    "Sürü Asistanı",
    "Açık Öğretim ekibinin Google ve YouTube hizmetlerini kullanan yapay zekâ asistanı.",
    f"""<p><strong>Sürü Asistanı</strong>, <a href="{PORTAL}">Açık Öğretim Portal</a> ekibinin kendi içinde kullandığı bir yapay zekâ
asistanıdır. Gemini modelleri ve yazılım ajanlarıyla çalışır; açık öğretim öğrencileri için hazırladığımız ücretsiz ders özeti, konu anlatımı
ve soru çözüm içeriklerini üretir, yayınlar ve günceller. Ekip asistana iş verir, asistan işi gerekli Google hizmetleriyle yürütür ve
sonucu ekibin onayına sunar. Asistan yalnız ekibin kendi Google hesaplarıyla çalışır ve site ziyaretçilerinden hiçbir
Google erişimi istemez.</p>
<h2>Kullandığı Google hizmetleri</h2>
{liste('tr')}
<p>Her hizmet için yalnız o işin gerektirdiği izin istenir; bir hizmetin izni o hizmet kullanılmaya başlanmadan önce ayrıca onaylanır.</p>
<h2>Belgeler</h2>
<ul><li><a href="gizlilik.html">Gizlilik politikası</a></li><li><a href="kosullar.html">Kullanım koşulları</a></li>
<li><a href="{ISSUES}">İletişim ve geri bildirim</a></li></ul>
<section class="en" lang="en"><h2>English summary</h2>
<p><strong>Sürü Assistant</strong> is an internal AI assistant of the <a href="{PORTAL}">Açık Öğretim Portal</a> team. It
runs on Gemini models and software agents, and produces, publishes and maintains the free lecture summaries, topic lectures and exam solution content we prepare for
open-education students. It works only with the team's own Google accounts and never requests Google access from site visitors.</p>
{liste('en')}
<p>Each service asks only for the permissions its task needs. See the <a href="gizlilik.html">privacy policy</a> and the
<a href="kosullar.html">terms of use</a>.</p></section>""",
)

GIZLILIK = sayfa(
    "Gizlilik politikası",
    "Sürü Asistanı'nın Google ve YouTube verilerine nasıl eriştiği, neyi sakladığı ve erişimin nasıl kaldırılacağı.",
    f"""<p>Bu politika <a href="./">Sürü Asistanı</a> için geçerlidir. Asistan YouTube API hizmetlerini kullanır; asistanı
kullanan herkes <a href="{YT_TOS}">YouTube Hizmet Şartları</a>'nı kabul etmiş olur. Google'ın verileri nasıl işlediği
<a href="{G_PRIV}">Google Gizlilik Politikası</a>'nda anlatılır.</p>
<h2>Eriştiği bilgiler ve kullanım amacı</h2>
{liste('tr')}
<h2>Onay</h2>
<p>Asistan bir Google hesabına ilk kez bağlanırken bu politikanın bağlantısını gösterir ve devam etmeden önce kabul edilmesini ister. Politika kabul edilmeden hiçbir Google hizmetine erişilmez.</p>
<h2>Nasıl kullanır, saklar ve paylaşır?</h2>
<ul>
<li>Erişim belirteçleri yalnız ekibin kendi bilgisayarlarında ve sunucusunda, erişimi kısıtlı dosyalarda ve yalnız verilen onayın amacı için tutulur.</li>
<li>Google ve YouTube verileri satılmaz; ekip içinde ya da dışında hiç kimseyle paylaşılmaz; reklam, profil çıkarma ya da yapay zekâ modeli eğitimi için kullanılmaz. Yalnız yukarıda sayılan işler için kullanılır.</li>
<li>YouTube API hizmetlerinden alınan veriler yalnız işin gerektirdiği süre kadar ve en çok 30 gün tutulur; bu sürenin sonunda silinir ya da yenilenir. Kanal istatistikleri saklanırsa erişim izninin sürdüğü her 30 günde bir denetlenir.</li>
<li>Asistan belirteçlerin geçerliliğini düzenli olarak denetler; yenilenemeyen bir belirtecin hesabına ait API verilerini siler.</li>
<li>Google API'lerinden alınan bilgilerin kullanımı, Sınırlı Kullanım koşulları dahil <a href="{G_UDP}">Google API Hizmetleri Kullanıcı Verisi Politikası</a>'na uyar.</li>
</ul>
<h2>Çerezler, reklam ve üçüncü taraflar</h2>
<p>Asistan ve bu sayfalar çerez ya da benzeri izleme teknolojisi kullanmaz, üçüncü tarafların kullanmasına izin vermez. Asistanda reklam ya da üçüncü taraf içeriği gösterilmez.</p>
<h2>Erişimi kaldırma ve silme</h2>
<ul>
<li><strong>Asistanın içinden:</strong> asistanın "bağlantıyı kes" komutu belirteci Google'da hemen iptal eder ve o hesaba ait verileri en geç 7 gün içinde siler.</li>
<li><strong>Google ayarlarından:</strong> erişim her an <a href="{PERM}">Google hesabı güvenlik ayarları</a> sayfasından kaldırılabilir; bu durumda o hesaba ait API verileri en geç 30 gün içinde silinir.</li>
<li><strong>Silme isteği:</strong> saklanan verilerin silinmesini <a href="{ISSUES}">bize yazarak</a> isteyebilirsiniz; istek en geç 7 gün içinde yerine getirilir. Asistandan veri silmek YouTube'daki verileri etkilemez; YouTube'daki içerik YouTube'un kendisinden ya da yetkili bir uygulamadan silinir.</li>
</ul>
<h2>İletişim</h2>
<p>Gizlilikle ilgili soru ve şikâyetler için <a href="{ISSUES}">geri bildirim sayfasından</a> bize ulaşabilirsiniz. Bu politika değişirse güncel sürüm bu sayfada yayımlanır.</p>
<section class="en" lang="en"><h2>English version</h2>
<p>This policy covers <a href="./">Sürü Assistant</a>, which uses the YouTube API Services. By using it you agree to the
<a href="{YT_TOS}">YouTube Terms of Service</a>. Google's handling of data is described in the <a href="{G_PRIV}">Google Privacy
Policy</a>.</p>
<h2>Data accessed and why</h2>
{liste('en')}
<h2>Consent</h2>
<p>When the assistant connects to a Google account for the first time, it shows the link to this policy and asks for acceptance before continuing. No Google service is accessed before the policy is accepted.</p>
<h2>Use, storage and sharing</h2>
<ul>
<li>Access tokens are stored only on the team's own computers and server, in access-restricted files, and only for the purpose the user consented to.</li>
<li>Google and YouTube data is not sold, not shared with anyone inside or outside the team, and not used for advertising, profiling or training AI models. It is used only for the tasks listed above.</li>
<li>Data obtained from the YouTube API Services is kept only as long as the task needs and no longer than 30 days, after which it is deleted or refreshed. If channel statistics are stored, authorization is re-checked every 30 days.</li>
<li>The assistant periodically checks that its tokens are valid and deletes the API data of any account whose token can no longer be refreshed.</li>
<li>Use of information received from Google APIs adheres to the <a href="{G_UDP}">Google API Services User Data Policy</a>, including the Limited Use requirements.</li>
</ul>
<h2>Cookies, advertising and third parties</h2>
<p>The assistant and these pages do not use cookies or similar tracking technologies and do not allow third parties to do so. No ads or third-party content are served.</p>
<h2>Revoking access and deletion</h2>
<ul>
<li><strong>In the assistant:</strong> the assistant's "disconnect" command revokes the token with Google right away and deletes that account's data within 7 days.</li>
<li><strong>In Google settings:</strong> access can be revoked at any time on the <a href="{PERM}">Google security settings page</a>; that account's API data is then deleted within 30 days.</li>
<li><strong>Deletion requests:</strong> you can ask us to delete stored data by <a href="{ISSUES}">writing to us</a>; requests are fulfilled within 7 days. Deleting data from the assistant does not affect data stored on YouTube; YouTube content is deleted on YouTube itself or through an authorized client.</li>
</ul>
<h2>Contact</h2>
<p>For privacy questions or complaints, contact us through <a href="{ISSUES}">our feedback page</a>. Updates to this policy are published on this page. Last updated: {VERI['guncelleme']['en']}.</p></section>""",
)

KOSULLAR = sayfa(
    "Kullanım koşulları",
    "Sürü Asistanı'nın kullanım koşulları: iç kullanım, YouTube ve Google şartları, içerik sorumluluğu.",
    f"""<h2>1. Kapsam</h2>
<p><a href="./">Sürü Asistanı</a>, Açık Öğretim Portal ekibinin kendi YouTube kanalını ve kendi Google hesaplarındaki dosya,
belge, takvim ve posta işlerini yürütmek için kullandığı ücretsiz bir yapay zekâ asistanıdır. Satılmaz ve ekip dışındaki kişilerin
hesaplarında çalıştırılmaz.</p>
<h2>2. YouTube ve Google şartları</h2>
<p>Asistan YouTube API hizmetlerini ve Google API'lerini kullanır. Asistanı kullanan <a href="{YT_TOS}">YouTube Hizmet
Şartları</a>'na, <a href="{G_TOS}">Google Hizmet Şartları</a>'na ve <a href="{G_PRIV}">Google Gizlilik Politikası</a>'na uyar.
Verilerin nasıl işlendiği <a href="gizlilik.html">gizlilik politikasında</a> anlatılır.</p>
<h2>3. İçerik</h2>
<p>Asistanla yayımlanan videolar ve belgeler ekibin kendi hazırladığı eğitim içerikleridir ve herhangi bir üniversitenin resmî
yayını değildir. Sınav ve kayıt bilgileri için üniversitenin resmî kanallarını esas alın.</p>
<h2>4. Sorumluluk ve değişiklikler</h2>
<p>Asistan olduğu gibi sunulur. Koşullar değişirse güncel sürüm bu sayfada yayımlanır.</p>
<section class="en" lang="en"><h2>English version</h2>
<p>Sürü Assistant is a free internal AI assistant the Açık Öğretim Portal team uses to run its own YouTube channel and the files,
documents, calendars and mail in its own Google accounts. It is not sold and is not run on accounts outside the team. It uses
the YouTube API Services and Google APIs; users agree to the <a href="{YT_TOS}">YouTube Terms of Service</a>, the
<a href="{G_TOS}">Google Terms of Service</a> and the <a href="{G_PRIV}">Google Privacy Policy</a>. Published videos and documents
are the team's own educational content and are not official publications of any university. The assistant is provided as is;
updates to these terms are published on this page.</p></section>""",
)

if __name__ == "__main__":
    for ad, icerik in (("index.html", ANA), ("gizlilik.html", GIZLILIK), ("kosullar.html", KOSULLAR)):
        (KOK / ad).write_text(icerik)
    print("3 sayfa yazıldı,", sum(len(g["hizmetler"]) for g in VERI["gruplar"]), "hizmet")
