# WebWeaver

Bir web sitesini tarayıp endpoint ve parametreleri bulur; önemli olanları ★ ve * ile işaretler.

## Kurulum
    pip install -r requirements.txt

## Kullanım
    python webweaver.py https://example.com -d 3 -m 300 -r 3 --wayback
    python webweaver.py https://example.com -H "Cookie: session=..."

## Sınırlar
- Yalnızca verilen host taranır.
- JavaScript çalıştırılmaz; JS dosyalarındaki yollar metinden çıkarılır.
- İşaretler isimlere dayanır, açık olduğu anlamına gelmez.

## Uyarı
Yalnızca size ait olan veya test izniniz bulunan sitelerde kullanın.
