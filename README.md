# Restleşme: Terminal Bilgi Yarışması

Bu proje, Restleşme TV yarışma programından esinlenerek Python ile kodlanmış bir terminal oyunudur. Oyuncular (insan veya bilgisayar) bahis turlarına katılır, restleşir ve genel kültür sorularını yanıtlayarak puanlarını artırmaya çalışırlar.

## 🚀 Özellikler

* **Detaylı Bahis Sistemi:** Konu ve soru aşamalarında iki aşamalı bahis (Görmek, Artırmak, Pas, Rest).
* **Yapay Zeka Rakipler:** İnsan oyuncuya karşı veya tamamen simülasyon olarak oynayabilen bilgisayar rakipler.
* **Zengin Soru Havuzu:** `questions.py` dosyasından yüklenen yüzlerce soru.
* **Süre Sınırı:** `inputimeout` kütüphanesi ile insan oyuncular için 10 saniyelik cevap süresi.
* **Turnuva Simülasyonu:** 16 gruptan başlayıp finale kadar giden tam bir turnuva modu.

## 🛠️ Kurulum

Bu projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin:

1.  Bu depoyu klonlayın:
    ```bash
    git clone [https://github.com/veliozcan0/restlesme-quiz.git](https://github.com/SENIN-KULLANICI-ADIN/PROJE-ADI.git)
    cd restlesme-quiz
    ```

2.  Gerekli Python kütüphanelerini yükleyin:
    ```bash
    pip install -r requirements.txt
    ```

## 🎮 Nasıl Oynanır?

Tüm kurulumlar tamamlandıktan sonra, oyunu başlatmak için terminalde aşağıdaki komutu çalıştırın:

```bash
python restlesme.py
