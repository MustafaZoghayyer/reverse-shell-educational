# Initial Version (v1) — نسخة أولية

هذا المجلد يحتوي على **النسخة الأولية** من المشروع قبل التحسينات، للرجوع إليها.
This folder contains the **initial version** of the project before improvements,
kept for reference and comparison.

## الملفات / Files
- `kali_listener_v1.py` — نسخة الـ Listener على Kali
- `victim_backdoor_v1.py` — نسخة الـ Backdoor على الضحية

## ⚠️ تحذير / Warning
هذه النسخة بها عدة مشاكل:
- لا يوجد إطار بروتوكول بطول ثابت (قد تفشل مع JSON كبير)
- لا يتم التحقق من حجم البيانات
- إدارة الأخطاء ضعيفة
- لا يوجد logging
- الإعدادات hardcoded

This version has several issues:
- No length-prefixed framing (fails with large JSON)
- No payload size validation
- Weak error handling
- No logging
- Hardcoded configuration

**استخدم النسخة المُحسّنة في `listener/` و `victim/`.**
**Use the improved version in `listener/` and `victim/`.**
