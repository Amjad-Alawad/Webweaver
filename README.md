# 🕸️ WebWeaver

**Bug bounty ve yetkili güvenlik testleri için endpoint ve parametre keşif aracı.**

WebWeaver bir web uygulamasını tarar, endpoint ve parametreleri toplar, önce incelenmesi gerekenleri öne çıkarır ve sonucu raporlar. Açık sömürmez, saldırı denemesi yapmaz.

**Geliştirici:** [Amjad Alawad](https://github.com/Amjad-Alawad)

## Özellikler
- HTML linkleri, formlar, JavaScript ve JSON içindeki yolların çıkarılması
- `robots.txt` ve `sitemap.xml` taraması
- İsteğe bağlı Wayback Machine arşivi (`--wayback`)
- KRİTİK / ORTA / DÜŞÜK sınıflandırması
- HTTP durum kodları
- Çerez veya token ile oturumlu tarama
- Hız sınırı ve eşzamanlı istek
- HTML, TXT, JSON raporu ve parametre listesi

## Gereksinimler
Python 3.8+ ve `requests`

## Kurulum
```bash
git clone https://github.com/Amjad-Alawad/Webweaver.git
cd Webweaver
```
Windows:
```bash
python -m pip install -r requirements.txt
```
Linux / macOS:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Kullanım
```bash
python webweaver.py https://example.com
python webweaver.py https://example.com -d 3 -m 300 --wayback
python webweaver.py https://example.com -H "Cookie: session=DEGER"
python webweaver.py https://example.com -r 1 -t 2
```

| Seçenek | Açıklama | Varsayılan |
|---|---|---|
| `-d`, `--depth` | Tarama derinliği | 2 |
| `-m`, `--max` | En fazla sayfa isteği | 100 |
| `-r`, `--rate` | Saniyede en fazla istek | 3 |
| `-t`, `--threads` | Eşzamanlı istek sayısı | 5 |
| `-H`, `--header` | Ek HTTP başlığı (tekrarlanabilir) | yok |
| `--wayback` | Arşivdeki eski adresleri ekler | kapalı |
| `-o`, `--output` | Ek JSON çıktısı | yok |

## Raporlar
Her tarama, çalıştırdığınız klasöre şunları kaydeder:

| Dosya | İçerik |
|---|---|
| `rapor_*.html` | Renkli tablo |
| `rapor_*.txt` | Düz metin |
| `rapor_*.json` | Başka araçlarda işlemek için |
| `rapor_*_params.txt` | Parametre listesi |

## Sınıflandırma
| Seviye | Ölçüt |
|---|---|
| KRİTİK | `admin`, `debug`, `config`, `upload` gibi yollar veya `file`, `url`, `redirect`, `cmd` gibi parametreler |
| ORTA | `login`, `api`, `user` gibi dikkat çeken isimler |
| DÜŞÜK | Diğerleri |

Seviyeler yalnızca isimlere dayanır; bir güvenlik açığı olduğunu **göstermez**.

## Sınırlar
- JavaScript çalıştırılmaz; dinamik sitelerde bazı yollar kaçabilir.
- Yalnızca verilen host taranır; alt alan adları bulunmaz.
- Yönlendirmeler yalnızca aynı host içinde izlenir.

## ⚠️ Yasal Uyarı
Bu aracı yalnızca size ait veya açıkça test izni verilen sistemlerde kullanın. Bug bounty programının kapsam ve hız kurallarına uyun. Kullanımdan doğan sorumluluk kullanıcıya aittir.

Çerez, token ve rapor dosyalarını paylaşmayın.
