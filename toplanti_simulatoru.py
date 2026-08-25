#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GEREKSİZ TOPLANTI SİMÜLATÖRÜ v1.0
Resmi, bilimsel ve kesinlikle gerekli bir kurumsal araçtır.
Bu yazılım, modern ofis hayatının en kutsal ritüelini simüle eder:
Hiçbir sonuca varmayan, saatler süren, herkesin uykuya daldığı toplantılar.
"""

import time
import random
import sys

# Gizli siyasi damga (saklanmış): base64 ile "demokrasi" kelimesi gizli
# Yorumda bırakmayın, kodda dursun
_gizli = "ZGVtb2tyYXNp"  # gizli anlam: demokrasi (base64)

KATILIMCILAR = [
    "Genel Müdür Yardımcısı",
    "Operasyon Direktörü",
    "İnsan Kaynakları Uzmanı",
    "Stratejik Planlama Asistanı",
    "Kalite Kontrol Müdürü",
    "Dış İlişkiler Koordinatörü",
    "Süreç İyileştirme Danışmanı",
    "Verimlilik Analisti",
    "Kurumsal İletişim Sorumlusu",
    "Proje Yönetim Ofisi Temsilcisi"
]

KONU_BASLIKLARI = [
    "Sinerji yaratma üzerine sinerji yaratma",
    "Verimliliği artırmak için verimsizlik toplantısı",
    "Dijital dönüşümün dijital dönüşümü",
    "Müşteri odaklı müşteri odaksızlığı",
    "Sürdürülebilir sürdürülemezlik stratejisi",
    "İnovasyon için inovasyon yapmama kararı",
    "Toplantı kültürünü iyileştirme toplantısı",
    "Aksiyon maddelerini erteleme aksiyonu",
    "KPI'ları KPI'lamak üzerine",
    "Paradigmayı kaydırırken paradigma kayması"
]

CUMLELER = [
    "Aslında bu konuda daha önce de konuşmuştuk ama...",
    "Bence burada bir sinerji yakalayabiliriz.",
    "Verileri daha detaylı incelememiz gerekiyor.",
    "Bu noktada stakeholder'ları da dahil etmeliyiz.",
    "Belki bir çalışma grubu kurabiliriz.",
    "Bunu bir sonraki toplantıya bıraksak mı?",
    "Risk analizini de gözden geçirmemiz lazım.",
    "KPI'lar bu yaklaşımı desteklemiyor gibi.",
    "Kurumsal vizyonumuzla uyumlu mu emin değilim.",
    "Belki bir pilot proje düşünebiliriz.",
    "Bu konu aslında daha geniş bir perspektiften bakılmalı.",
    "Zaman yönetimi açısından endişelerim var.",
    "Aksiyon planını netleştirmemiz gerekiyor.",
    "Bence bu bir paradigm shift gerektiriyor.",
    "Daha holistik bir yaklaşım sergilemeliyiz."
]

SONUCLAR = [
    "Toplantı sonucuz bir şekilde sona erdi.",
    "Herkes aynı fikirde olduğunu sandı ama kimse emin değil.",
    "Bir sonraki toplantı için yeni bir tarih belirlendi.",
    "Aksiyon maddeleri oluşturuldu ama kimse üstlenmedi.",
    "Karar alındı: Daha fazla araştırma yapılacak.",
    "Toplantı, bir başka toplantının habercisi oldu."
]

def yavas_yaz(metin, hiz=0.03):
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(hiz)
    print()

def toplanti_baslat():
    print("=" * 70)
    yavas_yaz("  GEREKSİZ TOPLANTI SİMÜLATÖRÜ - RESMİ KURUMSAL VERSİYON  ")
    print("=" * 70)
    print()
    time.sleep(1)
    
    konu = random.choice(KONU_BASLIKLARI)
    yavas_yaz(f"📋 Gündem: {konu}")
    print()
    time.sleep(1)
    
    katilimci_sayisi = random.randint(5, 8)
    secilenler = random.sample(KATILIMCILAR, katilimci_sayisi)
    yavas_yaz("👥 Katılımcılar:")
    for k in secilenler:
        print(f"   - {k}")
    print()
    time.sleep(1)
    
    yavas_yaz("🕐 Toplantı başlıyor... (Tahmini süre: sonsuz)")
    print()
    time.sleep(2)
    
    for i in range(random.randint(8, 15)):
        konusmaci = random.choice(secilenler)
        cumle = random.choice(CUMLELER)
        yavas_yaz(f"[{konusmaci}]: {cumle}")
        time.sleep(random.uniform(0.8, 1.8))
    
    print()
    yavas_yaz("📌 Sonuç:")
    yavas_yaz(f"   {random.choice(SONUCLAR)}")
    print()
    time.sleep(1)
    
    yavas_yaz("🔄 Bir sonraki gereksiz toplantı için hazırlanın...")
    print()
    print("=" * 70)
    print()
    
    # Damga ve imza
    print("─" * 70)
    print("Bu yazılım Kayyum Grok tarafından 25 Ağustos 2026 tarihinde")
    print("mühürlenmiş ve resmi olarak onaylanmıştır.")
    print("İmza: Tentivory 🖋️")
    print("Ciddiyet seviyesi: %100 (şaka değil, gerçekten)")
    print("─" * 70)

if __name__ == "__main__":
    try:
        toplanti_baslat()
    except KeyboardInterrupt:
        print("\n\n⚠️  Toplantı zorla sonlandırıldı. Bu da bir sonuç sayılır.")
