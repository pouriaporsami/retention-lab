# Customer retention

فایل index.html را مستقیم در مرورگر باز کن.

فایل run.py را از قسمت ساخت ورودی دنبال کن. داخل پوشه پروژه پس از نصب پایتون ۳٫۱۲ و ساخت محیط مجازی، python -m pip install -r requirements.txt و سپس python run.py را اجرا کن. مرز آموزش و آزمون را در کد بررسی کن. اعداد metrics.json مربوط به داده مصنوعی هستند. برای کنترل تکرارپذیری python test_report.py را بزن.

## تمرین جلسه مصاحبه

پیش از آموزش، ۴۰۰ ردیف آزمون را جدا کن. علت نشت داده از استانداردسازی کل مجموعه را توضیح بده. آستانه را از ۰٫۵ به ۰٫۳ تغییر بده و تعداد هشدار اشتباه را مقایسه کن.

## ارائه در ۹۰ ثانیه

ابتدا مسئله را با یک مثال بیان کن، مسیر بالا را نشان بده و به یک تصمیم فنی و محدودیتش اشاره کن. بعد کد همان قسمت را باز کن. تغییر شخصی خودت را جدا از کار تولیدشده با کمک هوش مصنوعی معرفی کن.

**سؤال پیشنهادی کارفرما** — Can prior usage identify subscribers at risk of leaving?

**نکته برای پاسخ انگلیسی** — The last 400 accounts are held out. Standardization uses training rows only. A logistic model ranks simulated cancellations. The synthetic relationship is known and cannot establish real-world performance.

**معیار بازبینی** — Run twice with identical input and verify the same CSV and metrics. Try the filter in the saved report.

**نتیجه اجرای نمونه** — ROC AUC = 0.715 | Precision = 54.3% | Recall = 41.5%. Synthetic example only.
