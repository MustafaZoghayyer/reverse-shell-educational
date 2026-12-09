# Reverse Shell - Educational Project

> ⚠️ **WARNING / تحذير**: This project is for **EDUCATIONAL PURPOSES ONLY**.
> Use it only in **authorized environments** (your own lab, CTF, or with explicit permission).
> Unauthorized use is **illegal** and punishable by law.

> ⚠️ **تحذير**: هذا المشروع **للأغراض التعليمية فقط**.
> استخدمه فقط في **البيئات المصرح بها** (مختبرك الخاص، CTF، أو بإذن صريح).
> الاستخدام غير المصرح به **غير قانوني** ويعاقب عليه القانون.

---

## 🇬🇧 English

### Overview
A simple, educational reverse shell implementation in Python with:
- JSON-based message framing
- Base64 file transfer (upload/download)
- Command execution, directory navigation
- Robust send/receive with proper buffering
- Configurable via environment variables
- Logging for debugging

### Structure
- `listener/listener.py` — Server (attacker side, e.g. Kali Linux)
- `victim/backdoor.py` — Client (target side)
- `config.py` — Shared configuration
- `docs/initial_version/` — Original version (kept for reference)
Usage
Edit config.py (or use env vars RS_HOST, RS_PORT).

On the attacker machine (Kali):
python listener/listener.py


On the target (only in authorized env!):
python victim/backdoor.py

Commands (from listener)
Command	                                 Description
cd <path>	                        Change directory on target
download <file>	                  Download file from target
upload <src> <dst>	               Upload file to target
exit	                                 Close connection
<any shell cmd>                   	Execute system command




Improvements over v1
✅ Proper length-prefixed framing (no more partial JSON)

✅ Thread-safe logging

✅ Better error handling

✅ Type hints and docstrings

✅ Config separation

✅ Clean shutdown handling

✅ Cross-platform (Windows/Linux)

Ethical Use
By using this project you agree to use it only on systems you own
or have written permission to test. The authors are not responsible
for any misuse.

🇸🇦 العربية
نظرة عامة
تطبيق تعليمي بسيط لـ Reverse Shell بلغة Python مع:

إطار رسائل JSON

نقل ملفات بـ Base64 (رفع/تنزيل)

تنفيذ أوامر وتنقل بين المجلدات

إرسال واستقبال موثوق مع buffering صحيح

إعدادات عبر متغيرات البيئة

Logging للتشخيص

الهيكل
listener/listener.py — السيرفر (المُهاجم، مثل Kali Linux)

victim/backdoor.py — العميل (الهدف)

config.py — إعدادات مشتركة

docs/initial_version/ — النسخة الأولية (للرجوع)

التثبيت
pip install -r requirements.txt
الاستخدام
عدّل config.py أو استخدم متغيرات البيئة RS_HOST, RS_PORT.

على جهاز المهاجم (Kali):
python listener/listener.py
على الهدف (فقط في بيئة مصرح بها!):
python victim/backdoor.py
الأوامر (من الـ listener)
الأمر	                                                                                                                                                 الوصف
cd <path>	                                         تغيير المجلد على الهدف
download <file>                                   	تنزيل ملف من الهدف
upload <src> <dst>	                                رفع ملف إلى الهدف
exit	                                                إغلاق الاتصال
<any shell cmd>	                                      تنفيذ أمر نظام



التحسينات عن النسخة الأولى
✅ إطار بروتوكول بطول ثابت (لا مشاكل JSON ناقص)

✅ Logging آمن من ناحية الـ threads

✅ معالجة أخطاء أفضل

✅ Type hints و docstrings

✅ فصل الإعدادات

✅ إغلاق نظيف للاتصال

✅ يعمل على Windows/Linux

الاستخدام الأخلاقي
باستخدامك هذا المشروع فأنت توافق على استخدامه فقط على أنظمة تملكها
أو لديك إذن كتابي لاختبارها. المؤلفون غير مسؤولين عن أي إساءة استخدام.

License
MIT — See LICENSE





---

## 2. `DISCLAIMER.md`

```markdown
# ⚠️ DISCLAIMER / إخلاء المسؤولية

## English
This software is provided **strictly for educational purposes**.
It is intended to be used in **authorized environments only**, such as:
- Your own personal lab / virtual machines
- Authorized penetration tests with **written permission**
- CTF competitions
- Security research with explicit consent

**Prohibited uses include (but are not limited to):**
- Accessing systems you do not own
- Any activity that violates local, national, or international law
- Malicious attacks, data theft, or unauthorized access

The authors and contributors **are not responsible** for any illegal or
unethical use. You are solely responsible for your actions. By using this
software you agree to comply with all applicable laws and take full
responsibility.

## العربية
هذا البرنامج يُقدَّم **للأغراض التعليمية فقط**.
وهو مخصص للاستخدام في **البيئات المصرح بها فقط**، مثل:
- المختبر الشخصي / الأجهزة الوهمية الخاصة بك
- اختبارات الاختراق المصرح بها **بإذن كتابي**
- مسابقات CTF
- البحث الأمني بموافقة صريحة

**الاستخدامات المحظورة تشمل (على سبيل المثال لا الحصر):**
- الوصول إلى أنظمة لا تملكها
- أي نشاط يخالف القوانين المحلية أو الوطنية أو الدولية
- الهجمات الخبيثة أو سرقة البيانات أو الوصول غير المصرح به

المؤلفون والمساهمون **غير مسؤولين** عن أي استخدام غير قانوني أو غير أخلاقي.
أنت وحدك المسؤول عن أفعالك. باستخدامك لهذا البرنامج فإنك توافق على
الالتزام بجميع القوانين المعمول بها وتتحمل المسؤولية الكاملة.




---

## 2. `DISCLAIMER.md`

```markdown
# ⚠️ DISCLAIMER / إخلاء المسؤولية

## English
This software is provided **strictly for educational purposes**.
It is intended to be used in **authorized environments only**, such as:
- Your own personal lab / virtual machines
- Authorized penetration tests with **written permission**
- CTF competitions
- Security research with explicit consent

**Prohibited uses include (but are not limited to):**
- Accessing systems you do not own
- Any activity that violates local, national, or international law
- Malicious attacks, data theft, or unauthorized access

The authors and contributors **are not responsible** for any illegal or
unethical use. You are solely responsible for your actions. By using this
software you agree to comply with all applicable laws and take full
responsibility.

## العربية
هذا البرنامج يُقدَّم **للأغراض التعليمية فقط**.
وهو مخصص للاستخدام في **البيئات المصرح بها فقط**، مثل:
- المختبر الشخصي / الأجهزة الوهمية الخاصة بك
- اختبارات الاختراق المصرح بها **بإذن كتابي**
- مسابقات CTF
- البحث الأمني بموافقة صريحة

**الاستخدامات المحظورة تشمل (على سبيل المثال لا الحصر):**
- الوصول إلى أنظمة لا تملكها
- أي نشاط يخالف القوانين المحلية أو الوطنية أو الدولية
- الهجمات الخبيثة أو سرقة البيانات أو الوصول غير المصرح به

المؤلفون والمساهمون **غير مسؤولين** عن أي استخدام غير قانوني أو غير أخلاقي.
أنت وحدك المسؤول عن أفعالك. باستخدامك لهذا البرنامج فإنك توافق على
الالتزام بجميع القوانين المعمول بها وتتحمل المسؤولية الكاملة.


### Setup
```bash
pip install -r requirements.txt
