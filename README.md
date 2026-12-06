# مكتبة pgdb للغة APL

مكتبة pgdb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pgdb`.

## التثبيت

```
عمار مكتبة تحميل pgdb
```

أو من داخل مشروعك:

```apl
استورد pgdb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pgdb`، فلازم تكون متسطبة:

```
pip install pgdb
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 13، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بجدب_بجدب_بجدب_خطأ` | `pgdb.pgdb.PgdbError` | دالة |
| `بجدب_بجدب_رو` | `pgdb.pgdb.Row` | دالة |
| `بجدب_بجدب_كونيكتيون` | `pgdb.pgdb.Connection` | دالة |
| `بجدب_بجدب_كونيكتيون_أغلق` | `pgdb.pgdb.Connection.close` | دالة |
| `بجدب_بجدب_كونيكتيون_جلب` | `pgdb.pgdb.Connection.get` | دالة |
| `بجدب_بجدب_كونيكتيون_رولباك` | `pgdb.pgdb.Connection.rollback` | دالة |
| `بجدب_بجدب_كونيكتيون_كان_إعادة_محاولة` | `pgdb.pgdb.Connection.can_retry` | دالة |
| `بجدب_بجدب_كونيكتيون_كورسور` | `pgdb.pgdb.Connection.cursor` | دالة |
| `بجدب_بجدب_كونيكتيون_كوميت` | `pgdb.pgdb.Connection.commit` | دالة |
| `بجدب_بجدب_كونيكتيون_كويري` | `pgdb.pgdb.Connection.query` | دالة |
| `بجدب_بجدب_كونيكتيون_يكسيكوت` | `pgdb.pgdb.Connection.execute` | دالة |
| `بجدب_بجدب_كونيكتيون_يكسيكوتيماني` | `pgdb.pgdb.Connection.executemany` | دالة |
| `بجدب_بجدب_كونيكتيون_ينسور_كونيكتيد` | `pgdb.pgdb.Connection.ensure_connected` | دالة |
