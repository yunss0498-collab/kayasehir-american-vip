# -*- coding: utf-8 -*-
"""Kayaşehir American VIP: her eğitim için ayrı sayfa üretir (src/pages/<slug>.html).
Çalıştırma: python -I gen_program_pages.py <proje_klasörü>"""
import sys, os, html, json

ROOT = sys.argv[1]
PX = 'https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?auto=compress&amp;cs=tinysrgb&amp;w={1}'
E = html.escape

DEFAULT_STEPS = [
    ('Ücretsiz seviye tespiti', 'Online sınavla ya da şubemizde yapılan kısa bir görüşmeyle mevcut seviyeniz belirlenir.'),
    ('Size uygun grup', 'Seviyenize, yaşınıza ve uygun olduğunuz gün ve saatlere göre grubunuz belirlenir.'),
    ('Derslere başlangıç', 'Konuşmayı merkeze alan derslerle ilk günden İngilizceyi kullanmaya başlarsınız.'),
    ('Düzenli takip', 'Eğitmeniniz gelişiminizi düzenli olarak takip eder, eksik kalan konular için sizi yönlendirir.'),
]

P = [
  dict(slug='grup-egitimi', name='Grup Eğitimi', course='Grup Eğitimi', img=5427998, no='01',
       card='Avrupa Dil Portfolyosu\'na uygun, dört beceriyi birlikte geliştiren dersler; 8 kişilik VIP sınıflarda.',
       lead='8 kişilik VIP sınıflarda, dört beceriyi birlikte geliştiren ve konuşmayı merkeze alan İngilizce dersleri.',
       about=['Grup eğitimlerimiz Avrupa Dil Portfolyosu\'na (CEFR) uygun olarak planlanır. Okuma, yazma, dinleme ve konuşma becerileri her derste birlikte çalışılır; dilbilgisi ezberlenecek bir liste olarak değil, konuşurken kullanılan bir araç olarak öğretilir.',
              'Kayaşehir şubemizde dersler 8 kişilik VIP sınıflarda yapılır. Sınıf küçük olduğu için her öğrenci derste konuşur, eğitmen de her öğrencinin eksiğini yakından görür.'],
       levels=True,
       after='Hangi seviyeden başlayacağınız ücretsiz seviye tespit sınavıyla belirlenir; her seviyeyi tamamladığınızda bir sonrakine geçersiniz.',
       checks=['8 kişilik VIP sınıflar', 'VR gözlük destekli dersler', 'Grup derslerine ek sınırsız özel ders talep hakkı'],
       who_intro='7\'den 70\'e her yaştan öğrenci için seviyeye ve yaşa göre ayrı gruplar açılır.',
       who=['İngilizceye sıfırdan başlamak ya da yarım kalan İngilizcesini tamamlamak isteyenler',
            'Bir grup içinde, düzenli bir programla ilerlemeyi sevenler',
            'Günlük hayatta, işte ya da seyahatte rahat konuşmak isteyenler',
            'Konuşma pratiğini tek başına yapmakta zorlananlar']),
  dict(slug='ozel-dersler', name='Özel Dersler', course='Özel Ders (Birebir)', img=6502822, no='02',
       card='İngilizce, Almanca, Rusça, İspanyolca, Fransızca ve Türkçe\'de size özel planlanan birebir dersler.',
       lead='İngilizce, Almanca, Rusça, İspanyolca, Fransızca ve Türkçe\'de; konusu, temposu ve saati size göre planlanan birebir dersler.',
       about=['Özel derslerde program tamamen sizin hedefinize göre hazırlanır. Bir sınava, bir iş görüşmesine, yurt dışı planına ya da yalnızca daha akıcı konuşmaya hazırlanıyor olabilirsiniz; ders içeriği buna göre seçilir.',
              'Eğitmeniniz yalnızca sizinle çalıştığı için tempo sizin öğrenme hızınıza ayarlanır. Zorlandığınız konuda daha uzun durulur, bildiğiniz konular hızlı geçilir.'],
       chips=['İngilizce', 'Almanca', 'Rusça', 'İspanyolca', 'Fransızca', 'Türkçe (yabancılar için)'],
       chips_title='Özel ders verdiğimiz diller',
       checks=['6 dilde birebir ders', 'Seviyenize ve hedefinize özel içerik', 'Size uygun gün ve saat'],
       steps=[DEFAULT_STEPS[0],
              ('Size özel ders planı', 'Hedefinize, seviyenize ve uygun saatlerinize göre ders içeriği ve programı birlikte belirlenir.'),
              ('Birebir dersler', 'Eğitmeninizle yalnızca sizin ihtiyacınız olan konular üzerinde çalışırsınız.'),
              DEFAULT_STEPS[3]],
       who_intro='Grup programına uymayan bir hedefi ya da zaman planı olan herkes için uygundur.',
       who=['Belirli bir tarihe kadar hedefine ulaşması gereken öğrenciler',
            'Yoğun iş temposu nedeniyle sabit grup saatlerine katılamayanlar',
            'Konuşma, yazma, sınav ya da iş İngilizcesi gibi tek bir konuya yoğunlaşmak isteyenler',
            'Almanca, Rusça, İspanyolca, Fransızca ya da Türkçe öğrenmek isteyenler']),
  dict(slug='online-egitimler', name='Online Eğitimler', course='Online Eğitim', img=6671683, no='03',
       card='Şubeye gelemediğiniz dönemlerde de online grup ve online birebir eğitimlerle derslerinize devam edin.',
       lead='Şubeye gelemediğiniz dönemlerde de dersinizi kaçırmayın: online grup ve online birebir İngilizce eğitimleri.',
       about=['Online eğitimlerimizde dersler canlı yapılır. Eğitmeninizle ve grubunuzla aynı anda derstesiniz; soru sorar, konuşur, pratik yaparsınız.',
              'Online grup derslerinde seviyenize uygun bir grupla, online birebir derslerde ise yalnızca eğitmeninizle çalışırsınız. Derslere evinizden, işinizden ya da seyahatteyken katılabilirsiniz.'],
       levels=True,
       checks=['Online grup eğitimleri', 'Online birebir eğitimler', 'Esnek ders saatleri'],
       steps=[DEFAULT_STEPS[0], DEFAULT_STEPS[1],
              ('Canlı online dersler', 'Derslerinize bilgisayarınızdan ya da telefonunuzdan, bulunduğunuz yerden katılırsınız.'),
              DEFAULT_STEPS[3]],
       who_intro='Zamanı ya da ulaşımı kısıtlı olan herkes için uygundur.',
       who=['Yoğun tempoda çalışanlar',
            'Kayaşehir dışında yaşayan ya da sık seyahat edenler',
            'Yüz yüze derslerine bir süre ara vermek zorunda kalanlar',
            'Evden çıkmadan düzenli ders almak isteyenler']),
  dict(slug='ilkokul-ingilizce', name='İlkokul İçin İngilizce', course='İlkokul İçin İngilizce', img=8363087, no='04',
       card='Oyunlarla, görsellerle ve VR destekli etkinliklerle çocuğunuza İngilizceyi sevdiren dersler.',
       lead='Çocuğunuz İngilizceyi oyunlarla, görsellerle ve VR destekli etkinliklerle severek öğrensin.',
       about=['İlkokul çağındaki çocuklar dili kurallardan çok tekrar, oyun ve deneyimle öğrenir. Derslerimizi bu yüzden kelime, dinleme ve konuşma ağırlıklı; oyun ve görsellerle desteklenen etkinlikler üzerine kuruyoruz.',
              'VR gözlükle yapılan etkinliklerde çocuklar öğrendikleri kelimeleri ve kalıpları sanal bir ortamda deneyimleyerek kullanır. Amacımız İngilizcenin çocuk için ezberlenecek bir ders değil, konuşulan bir dil olması.'],
       checks=['Yaşa uygun küçük gruplar', 'Kelime ve konuşma ağırlıklı dersler', 'VR gözlükle deneyimleyerek öğrenme', 'Seviye tespitiyle doğru gruba yerleşim'],
       who_intro='İlkokul öğrencileri yaşlarına ve seviyelerine göre ayrı gruplarda ders alır.',
       who=['İngilizceyle ilk kez tanışacak çocuklar',
            'Okuldaki İngilizce dersinde desteğe ihtiyaç duyan öğrenciler',
            'Bildiklerini konuşmaya dökmekte çekingen davranan çocuklar',
            'Çocuğunun yabancı dile erken yaşta başlamasını isteyen veliler']),
  dict(slug='ortaokul-ingilizce', name='Ortaokul İçin İngilizce', course='Ortaokul İçin İngilizce', img=8423410, no='05',
       card='Okul derslerine destek olurken İngilizceyi gerçekten kullanılan bir dile dönüştüren program.',
       lead='Okul derslerine destek olurken İngilizceyi gerçekten kullanılan bir dile dönüştüren program.',
       about=['Ortaokul yıllarında İngilizce çoğu zaman sınavdan sınava çalışılan bir derse dönüşür. Programımızda okulda işlenen konuları destekliyor, asıl hedefi ise öğrencinin İngilizceyi kullanabilmesi olarak koyuyoruz.',
              'Gramer, kelime ve konuşma pratiği öğrencinin seviyesine göre birlikte ilerler. Küçük gruplarda her öğrenci derste konuşur, eğitmen de gelişimi düzenli olarak takip eder.'],
       checks=['Okul İngilizcesine destek', 'Konuşma pratiği ağırlıklı dersler', 'Düzenli seviye takibi'],
       who_intro='Ortaokul öğrencileri seviyelerine göre gruplara yerleştirilir.',
       who=['Okuldaki İngilizce derslerinde zorlanan öğrenciler',
            'Bildiğini konuşmaya dökemeyen öğrenciler',
            'Liseye geçmeden İngilizcesini sağlamlaştırmak isteyenler',
            'İleride yurt dışında eğitim ya da akademik sınav hedefleyenler']),
  dict(slug='lise-yetiskin-ingilizce', name='Lise & Yetişkin İçin İngilizce', course='Lise & Yetişkin İçin İngilizce', img=37627850, no='06',
       card='Başlangıçtan ileri seviyeye; günlük hayat, iş ve akademik hedeflerinize göre ilerleyen İngilizce.',
       lead='Günlük hayat, iş ve akademik hedeflerinize göre ilerleyen; A1\'den C1\'e İngilizce.',
       about=['Lise öğrencileri ve yetişkinler için başlangıçtan ileri seviyeye uzanan programımızda İngilizceyi ezberleyerek değil, konuşarak öğrenirsiniz. Dersler günlük hayat, iş ve akademik İngilizce ihtiyaçlarına göre şekillenir.',
              'Gruplar seviyeye göre ayrılır; hafta içi ve hafta sonu seçenekleriyle programınızı kendi temponuza göre seçebilirsiniz. Grup derslerine ek olarak ihtiyaç duyduğunuz konularda özel ders talep edebilirsiniz.'],
       levels=True,
       checks=['A1\'den C1\'e seviyeye göre gruplar', 'Günlük hayat, iş ve akademik İngilizce', 'Sınırsız özel ders desteği', 'Hafta içi ve hafta sonu seçenekleri'],
       who_intro='İngilizceyi gerçekten kullanmak isteyen her lise öğrencisi ve yetişkin için uygundur.',
       who=['Okulda yıllarca İngilizce görüp konuşamayanlar',
            'İş hayatında İngilizceye ihtiyaç duyanlar',
            'Yurt dışında eğitim, iş ya da seyahat planı olanlar',
            'Akademik sınavlardan önce temelini güçlendirmek isteyenler']),
  dict(slug='kurumsal-ingilizce', name='Kurumsal İngilizce', course='Kurumsal İngilizce', img=8761323, no='07',
       card='İş hayatında kullanılan kelimeler ve kurumsal konuşma odaklı, şirketinize özel İngilizce eğitimi.',
       lead='Toplantı, sunum ve yazışma İngilizcesini şirketinizin ihtiyacına göre planlayan kurumsal eğitim.',
       about=['Kurumsal İngilizce programında önce çalışanlarınızın seviyesini belirliyor, ardından şirketinizin sektörüne ve ekibin günlük işine göre bir program hazırlıyoruz.',
              'Derslerde toplantıya katılma, sunum yapma, e-posta yazma ve müşteriyle görüşme gibi iş hayatında gerçekten karşılaşılan durumlar çalışılır. Ders günleri ve saatleri şirketinizle birlikte planlanır.'],
       checks=['Toplantı, sunum ve yazışma İngilizcesi', 'Çalışanlara seviye tespiti', 'Şirketinize özel program'],
       steps=[('İhtiyaç görüşmesi', 'Şirketinizin hedeflerini, ekibin yapısını ve uygun ders zamanlarını birlikte konuşuruz.'),
              ('Çalışanlara seviye tespiti', 'Katılacak çalışanların seviyesi belirlenir, gerekirse farklı seviyelerde gruplar oluşturulur.'),
              ('Şirketinize özel program', 'Sektörünüze ve ekibin günlük işine göre hazırlanan derslerle eğitim başlar.'),
              DEFAULT_STEPS[3]],
       who_intro='Ekibinin İngilizcesini geliştirmek isteyen şirketler için uygundur.',
       who=['Yurt dışındaki müşteri ya da tedarikçilerle çalışan ekipler',
            'Uluslararası toplantılara katılan yöneticiler',
            'İngilizce yazışma ve sunum yapan çalışanlar',
            'Çalışanlarına gelişim olanağı sunmak isteyen işletmeler']),
  dict(slug='konusma-kulubu', name='Konuşma Kulübü', course='Konuşma Kulübü', img=39910762, no='08',
       card='Derste öğrendiklerinizi rahat bir ortamda konuşarak pekiştirdiğiniz buluşmalar.',
       lead='Derste öğrendiklerinizi rahat bir ortamda konuşarak pekiştirin; akıcılığınızı ve özgüveninizi artırın.',
       about=['Konuşma kulübü, sınıfta öğrendiklerinizi gerçek bir sohbette kullandığınız buluşmalardır. Güncel ve günlük konular üzerine konuşur, fikirlerinizi İngilizce ifade etmeye alışırsınız.',
              'Ders havasından uzak, rahat bir ortamda yapılan bu buluşmalarda amaç hatasız konuşmak değil, konuşmaktan çekinmemektir. Düzenli katıldıkça konuşurken daha az duraksar, kendinizi daha rahat ifade edersiniz.'],
       checks=['Günlük ve güncel konular', 'Akıcılık ve özgüven', 'Öğrendiklerini kullanma fırsatı'],
       steps=[DEFAULT_STEPS[0],
              ('Seviyene uygun masa', 'Buluşmalarda benzer seviyedeki katılımcılarla aynı sohbete katılırsınız.'),
              ('Konuşarak pratik', 'Belirlenen konu üzerinde konuşur, eğitmeninizden anında geri bildirim alırsınız.'),
              ('Akıcılık ve özgüven', 'Düzenli katılımla İngilizce konuşmak sizin için gündelik bir alışkanlığa dönüşür.')],
       who_intro='Temel seviyeyi geçmiş ve pratik yapmak isteyen herkes için uygundur.',
       who=['Dilbilgisini bilip konuşurken duraksayanlar',
            'Öğrendiklerini kullanacak bir ortam bulamayanlar',
            'Yabancı biriyle konuşurken çekinenler',
            'Mevcut seviyesini kaybetmek istemeyenler']),
]
SINAV = dict(slug='sinavlar', name='Sınavlara Hazırlık', img=6958563, no='09', href='sinavlar.html',
             card='IELTS, TOEFL ve YDS–YÖKDİL başta olmak üzere akademik sınavlara hedef puan odaklı hazırlık.')

COURSE_OPTIONS = open(os.path.join(ROOT, 'src/partials/course-options.html'), encoding='utf-8').read()

ICONS_ASIDE = [
    ('i-users', '8 Kişilik VIP Sınıflar', 'Küçük gruplarda her öğrenci derste konuşur, eğitmen herkesi yakından takip eder.'),
    ('i-vr', 'VR Destekli Dersler', 'VR gözlükle yapılan etkinliklerle öğrendiklerinizi deneyimleyerek kullanırsınız.'),
    ('i-crown', 'Sınırsız Özel Ders Talebi', 'Grup derslerinize ek olarak ihtiyaç duyduğunuz konularda özel ders talep edebilirsiniz.'),
]

def options_for(course):
    out = COURSE_OPTIONS.replace('<option>%s</option>' % E(course, quote=False), '<option selected>%s</option>' % E(course, quote=False), 1)
    assert 'selected' in out, course
    return out

def ul_checks(items, cls='pcheck'):
    return '\n'.join('              <li><svg class="ico" aria-hidden="true"><use href="#i-check"/></svg>%s</li>' % E(x, quote=False) for x in items)

def page(p, i):
    steps = p.get('steps', DEFAULT_STEPS)
    others = [P[(i + k) % len(P)] for k in (1, 2, 3)]
    if p['slug'] in ('lise-yetiskin-ingilizce', 'kurumsal-ingilizce', 'konusma-kulubu'):
        others = others[:2] + [SINAV]
    about = '\n'.join('            <p>%s</p>' % E(t, quote=False) for t in p['about'])
    extra = ''
    if p.get('levels'):
        extra = '''
            <div class="plevels" aria-label="Seviyeler">
              <div class="plevels__groups"><span>Başlangıç</span><span>Orta</span><span>İleri</span></div>
              <ol class="plevels__list"><li>A1</li><li>A2</li><li>B1</li><li>B2</li><li>C1</li></ol>
            </div>'''
        if p.get('after'):
            extra += '\n            <p>%s</p>' % E(p['after'], quote=False)
    if p.get('chips'):
        extra = '''
            <p class="pchips__title">%s</p>
            <ul class="pchips">%s</ul>''' % (E(p['chips_title']), ''.join('<li>%s</li>' % E(c, quote=False) for c in p['chips']))
    steps_html = '\n'.join('''              <li class="psteps__item"><span class="psteps__no">%02d</span><div><h3>%s</h3><p>%s</p></div></li>''' % (n + 1, E(t, quote=False), E(d, quote=False)) for n, (t, d) in enumerate(steps))
    aside_feats = '\n'.join('''            <li><span class="pfeat__ico"><svg class="ico" aria-hidden="true"><use href="#%s"/></svg></span><div><strong>%s</strong><span>%s</span></div></li>''' % (ic, E(t, quote=False), E(d, quote=False)) for ic, t, d in ICONS_ASIDE)
    rel = '\n'.join('''        <a class="prel" href="%s">
          <span class="prel__img" style="background-image:url('%s')" aria-hidden="true"></span>
          <span class="prel__body"><span class="prel__no">%s</span><span class="prel__title">%s</span><span class="prel__text">%s</span><span class="prel__more">Keşfet <svg class="ico" aria-hidden="true"><use href="#i-arrow-right"/></svg></span></span>
        </a>''' % (o.get('href', o['slug'] + '.html'), PX.format(o['img'], 640), o['no'], E(o['name'], quote=False), E(o['card'], quote=False)) for o in others)
    ld = {
        '@context': 'https://schema.org', '@type': 'Course', 'name': p['name'], 'description': p['lead'], 'inLanguage': 'tr',
        'provider': {'@type': 'LanguageSchool', 'name': 'Kayaşehir American VIP', 'telephone': '+905498368102'},
    }
    name = E(p['name'], quote=False)
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<!-- @include head-common -->
  <title>{name} | Kayaşehir American VIP</title>
  <meta name="description" content="{E(p['lead'])} Kayaşehir American VIP, Başakşehir.">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body id="top">
<!-- @include header -->

<main id="icerik">
  <!-- Program başlığı: fotoğraf + koyu geçiş, solda yol, başlık ve kısa açıklama -->
  <section class="phero" style="background-image:url('{PX.format(p['img'], 1920)}')" aria-labelledby="page-title">
    <div class="container">
      <nav class="phero__crumbs" aria-label="Sayfa yolu">
        <ol><li><a href="index.html">Anasayfa</a></li><li><a href="egitimlerimiz.html">Eğitimlerimiz</a></li><li aria-current="page">{name}</li></ol>
      </nav>
      <h1 id="page-title">{name}</h1>
      <p class="phero__lead">{E(p['lead'], quote=False)}</p>
    </div>
  </section>

  <section class="pgrid-wrap">
    <div class="container pgrid">
      <div class="pmain">
        <nav class="ptabs" aria-label="Sayfa bölümleri">
          <a href="#hakkinda">Eğitim Hakkında</a><a href="#nasil-ilerler">Nasıl İlerler</a><a href="#kimler-icin">Kimler İçin</a>
        </nav>

        <section class="psec" id="hakkinda" aria-labelledby="hakkinda-title">
          <h2 id="hakkinda-title">Eğitim Hakkında</h2>
{about}{extra}
          <ul class="pcheck">
{ul_checks(p['checks'])}
          </ul>
        </section>

        <section class="psec" id="nasil-ilerler" aria-labelledby="nasil-title">
          <h2 id="nasil-title">Nasıl İlerler?</h2>
          <ol class="psteps">
{steps_html}
          </ol>
        </section>

        <section class="psec" id="kimler-icin" aria-labelledby="kimler-title">
          <h2 id="kimler-title">Kimler İçin?</h2>
          <p>{E(p['who_intro'], quote=False)}</p>
          <ul class="pcheck">
{ul_checks(p['who'])}
          </ul>
        </section>
      </div>

      <aside class="paside" aria-label="Bilgi alın">
        <div class="paside__in">
          <form class="pform" action="iletisim.html" method="POST" data-ajax novalidate>
            <p class="pform__eyebrow">Hemen bilgi alın</p>
            <h2 class="pform__title">Bu eğitim için sizi arayalım</h2>
            <input type="hidden" name="_subject" value="Web sitesi: {name} için bilgi talebi">
            <input type="hidden" name="_template" value="table">
            <input type="hidden" name="Kaynak" value="Eğitim sayfası formu">
            <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
            <div class="field">
              <label for="p-name">Ad Soyad</label>
              <input id="p-name" name="Ad Soyad" type="text" autocomplete="name" placeholder="Adınız ve soyadınız" required minlength="3">
              <p class="field__error" id="p-name-err"></p>
            </div>
            <div class="field">
              <label for="p-phone">Telefon</label>
              <input id="p-phone" name="Telefon" type="tel" autocomplete="tel" inputmode="tel" placeholder="05xx xxx xx xx" required>
              <p class="field__error" id="p-phone-err"></p>
            </div>
            <div class="field">
              <label for="p-email">E-posta <span>(isteğe bağlı)</span></label>
              <input id="p-email" name="E-posta" type="email" autocomplete="email" placeholder="ornek@eposta.com">
              <p class="field__error" id="p-email-err"></p>
            </div>
            <div class="field">
              <label for="p-course">İlgilendiğiniz eğitim</label>
              <select id="p-course" name="Eğitim" required>
{options_for(p['course'])}
              </select>
              <p class="field__error" id="p-course-err"></p>
            </div>
            <div class="field field--check">
              <label class="check">
                <input id="p-kvkk" name="KVKK onayı" type="checkbox" value="Onaylandı" required>
                <span><a href="kvkk.html" target="_blank">KVKK aydınlatma metnini</a> okudum, benimle iletişime geçilmesini kabul ediyorum.</span>
              </label>
              <p class="field__error" id="p-kvkk-err"></p>
            </div>
            <button type="submit" class="grb-btn st-2 pform__submit"><span data-label>Beni Arayın</span><i><svg class="ico"><use href="#i-arrow"/></svg></i></button>
            <div class="form__status" role="status" aria-live="polite"></div>
          </form>

          <ul class="pfeat">
{aside_feats}
          </ul>

          <a class="ptest" href="seviye-tespit-sinavi.html">
            <span><small>Ücretsiz · Online</small><strong>Seviye Tespit Sınavı</strong></span>
            <svg class="ico" aria-hidden="true"><use href="#i-arrow-right"/></svg>
          </a>
        </div>
      </aside>
    </div>
  </section>

  <!-- Diğer eğitimler -->
  <section class="prels" aria-labelledby="prels-title">
    <div class="container">
      <div class="shead" data-wow>
        <span class="eyebrow">Diğer eğitimler</span>
        <h2 id="prels-title"><span>İlginizi çekebilecek</span> <strong>diğer programlar</strong></h2>
      </div>
      <div class="prels__grid" data-wow>
{rel}
      </div>
    </div>
  </section>

<!-- @include hire -->

</main>

<!-- @include footer -->
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''

for i, p in enumerate(P):
    out = os.path.join(ROOT, 'src/pages', p['slug'] + '.html')
    open(out, 'w', encoding='utf-8', newline='\n').write(page(p, i))
    print('yazıldı', out)
