import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# .env dosyasındaki çevresel değişkenleri yükle
load_dotenv()

# Çevresel değişkenlerden API anahtarını ve endpoint'i al
api_key = os.getenv("AZURE_OPENAI_KEY")
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")

# Eğer çevresel değişkenler yüklenmezse hata mesajı göster
if not api_key or not endpoint:
    raise ValueError("AZURE_OPENAI_KEY ve AZURE_OPENAI_ENDPOINT çevresel değişkenleri ayarlanmalı.")

# Azure OpenAI istemcisini oluştur
client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=api_key,
    api_version="2024-02-15-preview",
    timeout=30
)

def classify_complaint(complaint_text):
    # Sistem mesajı ve kullanıcı mesajını hazırlayın
    message_text = [
        {"role": "system", "content": """Müşteri şikayetleri sınıflandıran bir yapay zeka modelisin yönergeyi yerine getir. 
                Ana Konu/Konu=Dijital Bankacılık/ MobilDeniz
                Ana Konu/Konu=Kartlar/ Bireysel Kredi Kartları
                Ana Konu/Konu=Kartlar/ Debit Kartlar
                Ana Konu/Konu=Dijital Bankacılık/ ATM
                Ana Konu/Konu=Dijital Bankacılık/ Internet Bankacılığı
                Ana Konu/Konu=Yatırım Ürünleri/ Yatırım İşlemleri
                Ana Konu/Konu=Mevduat/ Para Transferi
                Ana Konu/Konu=Mevduat/ Vadeli Mevduat
                Ana Konu/Konu=Fraud Yönetimi/ Hesap-Kart Bloke Kaldırma
                Ana Konu/Konu=Fraud Yönetimi/ EFT-Havale-Teyit
                Ana Konu/Konu=Fraud Yönetimi/Dolandırıcılık-Bilgisi Dışı Şüpheli Hesap-Kart İşlemi
                Ana Konu/Konu=Fraud Yönetimi/ Bilgi-Belge Sahteciliği-Kayıp
                Ana Konu/Konu=Sigorta/ Konut Sigortası 
                Ana Konu/Konu=Sigorta/ Bireysel Kredi-Hayat Sigortası
                Ana Konu/Konu=Sigorta/ Ferdi Kaza Sigortası
                Ana Konu/Konu=Hizmet Kalitesi/ Iletişim Kalitesi
         
                *******Yönerge********
                Girilen inputları verilen ana konu ve konulara göre sınıflandırabiliyorsan Topic ve Subtopic kısımlarınI uygun şekilde sınıflandır. Örneğin yalnızca "Dijital Bankacılık" ve "Mobil Deniz" yaz gereken değerlere. Eğer girilen input bu 
                ana konulara ve konulara göre sınıfladırılamayan alakasız textler ise gerekli yerleri "ALAKASIZ" şeklinde sınıflandır 
         
                ******Uygun format******
                Dijital Bankacılık
                Internet Bankacılığı

                veya 
         
                ALAKASIZ
                ALAKASIZ
         
                *****Istenmeye Format******
                topic="Topic: Dijital Bankacılık"
                subtopic="Subtopic: Internet Bankacılığı"
         
                """},
                
        {"role": "user", "content": complaint_text}
    ]

    # Azure OpenAI API çağrısı
    completion = client.chat.completions.create(
        model="gpt-4o",
        messages=message_text,
        max_tokens=4096,
        temperature=0.7,
        top_p=0.95,
        stop=None
    )

    # Sınıflandırma sonucunu ayrıştırın
    classification = completion.choices[0].message.content.strip()
    topic, subtopic = classification.split("\n")
    #topic = topic.replace("ANA KONU: ", "").strip()
    #subtopic = subtopic.replace("KONU: ", "").strip()

    label_status = not (topic == "ALAKASIZ" or subtopic == "ALAKASIZ")

    return topic, subtopic, label_status