# مكتبة crate للغة APL

مكتبة crate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `crate`.

## التثبيت

```
عمار مكتبة تحميل crate
```

أو من داخل مشروعك:

```apl
استورد crate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `crate`، فلازم تكون متسطبة:

```
pip install crate
```

## الكلمات اللي بتضيفها

**53 عنصراً عربياً** (الدوال: 51، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كرات_كلينت_بلوب_بلوب_كونتينير` | `crate.client.blob.BlobContainer` | دالة |
| `كرات_كلينت_بلوب_بلوب_كونتينير_احذف` | `crate.client.blob.BlobContainer.delete` | دالة |
| `كرات_كلينت_بلوب_بلوب_كونتينير_بوت` | `crate.client.blob.BlobContainer.put` | دالة |
| `كرات_كلينت_بلوب_بلوب_كونتينير_جلب` | `crate.client.blob.BlobContainer.get` | دالة |
| `كرات_كلينت_بلوب_بلوب_كونتينير_يكسيستس` | `crate.client.blob.BlobContainer.exists` | دالة |
| `كرات_كلينت_كورسور_كورسور` | `crate.client.cursor.Cursor` | دالة |
| `كرات_كلينت_كورسور_كورسور_أغلق` | `crate.client.cursor.Cursor.close` | دالة |
| `كرات_كلينت_كورسور_كورسور_التالي` | `crate.client.cursor.Cursor.next` | دالة |
| `كرات_كلينت_كورسور_كورسور_سيتاوتبوتسيز` | `crate.client.cursor.Cursor.setoutputsize` | دالة |
| `كرات_كلينت_كورسور_كورسور_سيتينبوتسيزيس` | `crate.client.cursor.Cursor.setinputsizes` | دالة |
| `كرات_كلينت_كورسور_كورسور_فيتشال` | `crate.client.cursor.Cursor.fetchall` | دالة |
| `كرات_كلينت_كورسور_كورسور_فيتشماني` | `crate.client.cursor.Cursor.fetchmany` | دالة |
| `كرات_كلينت_كورسور_كورسور_فيتشون` | `crate.client.cursor.Cursor.fetchone` | دالة |
| `كرات_كلينت_كورسور_كورسور_يكسيكوت` | `crate.client.cursor.Cursor.execute` | دالة |
| `كرات_كلينت_كورسور_كورسور_يكسيكوتيماني` | `crate.client.cursor.Cursor.executemany` | دالة |
| `كرات_كلينت_كونفيرتير_افتراضي_نوع_كونفيرتير` | `crate.client.converter.DefaultTypeConverter` | دالة |
| `كرات_كلينت_كونفيرتير_بيانات_نوع` | `crate.client.converter.DataType` | دالة |
| `كرات_كلينت_كونفيرتير_كونفيرتير` | `crate.client.converter.Converter` | دالة |
| `كرات_كلينت_كونفيرتير_كونفيرتير_جلب` | `crate.client.converter.Converter.get` | دالة |
| `كرات_كلينت_كونفيرتير_كونفيرتير_ضبط` | `crate.client.converter.Converter.set` | دالة |
| `كرات_كلينت_كونيكتيون_كونيكتيون` | `crate.client.connection.Connection` | دالة |
| `كرات_كلينت_كونيكتيون_كونيكتيون_أغلق` | `crate.client.connection.Connection.close` | دالة |
| `كرات_كلينت_كونيكتيون_كونيكتيون_جلب_بلوب_كونتينير` | `crate.client.connection.Connection.get_blob_container` | دالة |
| `كرات_كلينت_كونيكتيون_كونيكتيون_كورسور` | `crate.client.connection.Connection.cursor` | دالة |
| `كرات_كلينت_كونيكتيون_كونيكتيون_كوميت` | `crate.client.connection.Connection.commit` | دالة |
| `كرات_كلينت_هتب_سيرفير` | `crate.client.http.Server` | دالة |
| `كرات_كلينت_هتب_سيرفير_أغلق` | `crate.client.http.Server.close` | دالة |
| `كرات_كلينت_هتب_سيرفير_ريكويست` | `crate.client.http.Server.request` | دالة |
| `كرات_كلينت_هتب_كلينت` | `crate.client.http.Client` | دالة |
| `كرات_كلينت_هتب_كلينت_أغلق` | `crate.client.http.Client.close` | دالة |
| `كرات_كلينت_هتب_كلينت_بلوب_بوت` | `crate.client.http.Client.blob_put` | دالة |
| `كرات_كلينت_هتب_كلينت_بلوب_جلب` | `crate.client.http.Client.blob_get` | دالة |
| `كرات_كلينت_هتب_كلينت_بلوب_ديل` | `crate.client.http.Client.blob_del` | دالة |
| `كرات_كلينت_هتب_كلينت_بلوب_يكسيستس` | `crate.client.http.Client.blob_exists` | دالة |
| `كرات_كلينت_هتب_كلينت_سقل` | `crate.client.http.Client.sql` | دالة |
| `كرات_كلينت_هتب_كلينت_سيرفير_ينفوس` | `crate.client.http.Client.server_infos` | دالة |
| `كرات_كلينت_يكسيبتيونس_بروجرامينج_خطأ` | `crate.client.exceptions.ProgrammingError` | دالة |
| `كرات_كلينت_يكسيبتيونس_بلوب_استثناء` | `crate.client.exceptions.BlobException` | دالة |
| `كرات_كلينت_يكسيبتيونس_بلوب_لوكاتيون_نوت_فاوند_استثناء` | `crate.client.exceptions.BlobLocationNotFoundException` | دالة |
| `كرات_كلينت_يكسيبتيونس_بيانات_خطأ` | `crate.client.exceptions.DataError` | دالة |
| `كرات_كلينت_يكسيبتيونس_تيميزون_وناوار_استثناء` | `crate.client.exceptions.TimezoneUnawareException` | دالة |
| `كرات_كلينت_يكسيبتيونس_خطأ` | `crate.client.exceptions.Error` | دالة |
| `كرات_كلينت_يكسيبتيونس_داتاباس_خطأ` | `crate.client.exceptions.DatabaseError` | دالة |
| `كرات_كلينت_يكسيبتيونس_ديجيست_نوت_فاوند_استثناء` | `crate.client.exceptions.DigestNotFoundException` | دالة |
| `كرات_كلينت_يكسيبتيونس_كونيكتيون_خطأ` | `crate.client.exceptions.ConnectionError` | دالة |
| `كرات_كلينت_يكسيبتيونس_نوت_سوبورتيد_خطأ` | `crate.client.exceptions.NotSupportedError` | دالة |
| `كرات_كلينت_يكسيبتيونس_وارنينج` | `crate.client.exceptions.Warning` | دالة |
| `كرات_كلينت_يكسيبتيونس_وبيراتيونال_خطأ` | `crate.client.exceptions.OperationalError` | دالة |
| `كرات_كلينت_يكسيبتيونس_ينتيجريتي_خطأ` | `crate.client.exceptions.IntegrityError` | دالة |
| `كرات_كلينت_يكسيبتيونس_ينتيرفاك_خطأ` | `crate.client.exceptions.InterfaceError` | دالة |
| `كرات_كلينت_يكسيبتيونس_ينتيرنال_خطأ` | `crate.client.exceptions.InternalError` | دالة |
| `كرات_كلينت_هتب_SQL_PATH` | `crate.client.http.SQL_PATH` | ثابت |
| `كرات_كلينت_هتب_كلينت_SQL_PATH` | `crate.client.http.Client.SQL_PATH` | ثابت |
