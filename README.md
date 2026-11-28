# RAYAN_EL_X 🚀

أداة متطورة لجمع المعلومات (OSINT) مكتوبة بلغة Python ومصممة خصيصاً للعمل على Termux. تتميز بواجهة مستخدم ملونة وتفاعلية.

## المميزات (Features) ✨
- **IP Tracker**: تتبع عنوان الـ IP والحصول على الدولة، المدينة، مزود الخدمة، والإحداثيات.
- **Phone Tracker**: تحليل أرقام الهواتف (يتطلب مفاتيح API لدقة أعلى).
- **Username Checker**: فحص اسم المستخدم عبر منصات متعددة (GitHub, Twitter, Instagram, Reddit, TikTok, Telegram).
- **نظام تحديث ذاتي**: إمكانية تحديث الحزم من داخل الأداة.

## طريقة التثبيت (Installation) 🛠️
افتح تطبيق Termux ونفذ الأوامر التالية:

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/mezo150722-commits/RAYAN_EL_X.git
cd RAYAN_EL_X
pip install requests
