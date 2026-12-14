# Kayaşehir American VIP — Web Sitesi

American VIP Language Schools Kayaşehir şubesinin tanıtım sitesi. Saf HTML, CSS ve JavaScript. İskelet Esenler şubesi sitesiyle aynıdır; renkler logodaki altın ve siyahtan gelir.

## Düzenleme

- İçerik `src/pages/` (sayfalar) ve `src/partials/` (ortak parçalar) içinde düzenlenir.
- Ardından `node build.mjs` çalıştırılır; kökteki `.html` dosyalarını üretir. Kökteki `.html` dosyaları elle düzenlenmez.
- Stiller `assets/css/style.css` (renkler en üstteki değişkenlerde, altın tema en alttaki "VIP TEMA" bölümünde), davranışlar `assets/js/` içindedir.
- Logo ve simgeler `assets/img/` içindedir.

## Formlar

`assets/js/main.js` içindeki `CONFIG.formEndpoint` boşken formlar bilgileri hazır bir WhatsApp mesajı olarak şube hattına (0549 836 81 02) açar. Şubenin e-posta adresi gelince `https://formsubmit.co/ajax/<adres>` yazılarak e-postaya gönderime geçilir.

## Yayın

GitHub Pages, `main` dalının kök klasöründen yayınlar. Değişiklikten sonra build alıp commit/push yeterlidir.


## Eğitim sayfaları
Her programın ayrı sayfası `tools/gen_program_pages.py` ile `src/pages/` altına üretilir. Metni betikte düzenleyin, sonra:

```
python tools/gen_program_pages.py .
node build.mjs
```
