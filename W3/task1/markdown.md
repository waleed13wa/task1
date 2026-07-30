# 🎮 Steam Wishlist Monitor & WhatsApp Notifier

نظام مؤتمت مصمم لفحص قائمة الأمنيات الخاصة بمنصة ستيم (Steam) واستخراج الألعاب المشمولة بالتخفيضات، ثم إرسال تقرير يومي منسق مباشرة إلى حساب الواتساب الشخصي.

---

## 📌 الميزات الأساسية (Core Features)
* **تجاوز نظام الحظر:** محاكاة بصمة المتصفح لتفادي خطأ HTTP 403 أثناء جلب بيانات صفحة ستيم.
* **استخراج البيانات بدقة:** فحص محتوى الـ HTML واستخراج معرفات الألعاب (Game IDs) والأسعار باستخدام التعابير النمطية (Regex).
* **التقرير الموحد:** تجميع كافة التخفيضات وإرسالها في رسالة واحدة لتجنب إغراق الحساب بالرسائل المنفصلة.

---

## 🛠️ التقنيات والمكتبات المستخدمة (Tech Stack)

| المكتبة / الأداة | الوظيفة الأساسية في النظام |
| :--- | :--- |
| **Python 3.x** | بيئة التشغيل ولغة البرمجة الأساسية |
| `curl_cffi` | معالجة طلبات HTTP ومحاكاة متصفح Chrome مع تفعيل أمان الـ SSL الكامل |
| `re` (Regex) | استخراج المعرفات والأنماط المحددة من نصوص الـ HTML الخام |
| `pywhatkit` | أتمتة واجهة واتساب ويب لإرسال التقرير النصي النهائي للمستخدم |

---

## 💻 جزء من الكود البرمجي (Code Reference)
يتضمن هذا الجزء دالة الاتصال الأساسية وجلب البيانات من المنصة:

```python
from curl_cffi import requests

STEAM_ID = "76561198352990305"
WISHLIST_URL = f"[https://store.steampowered.com/wishlist/profiles/](https://store.steampowered.com/wishlist/profiles/){STEAM_ID}/"

def fetch_steam_wishlist(url):
    # محاكاة متصفح كروم لتجنب سياسات حظر جلب البيانات
    response = requests.get(url, impersonate="chrome", verify=True)
    if response.status_code != 200:
        raise ConnectionError(f"Failed to fetch data: HTTP {response.status_code}")
    return response.text