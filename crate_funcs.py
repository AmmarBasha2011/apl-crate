"""مولّد تلقائياً — مكتبة crate لـ APL.

مكتبة crate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRATE_FUNCS = {
    "كرات_كلينت_بلوب_بلوب_كونتينير": "crate.client.blob.BlobContainer",
    "كرات_كلينت_بلوب_بلوب_كونتينير_احذف": "crate.client.blob.BlobContainer.delete",
    "كرات_كلينت_بلوب_بلوب_كونتينير_بوت": "crate.client.blob.BlobContainer.put",
    "كرات_كلينت_بلوب_بلوب_كونتينير_جلب": "crate.client.blob.BlobContainer.get",
    "كرات_كلينت_بلوب_بلوب_كونتينير_يكسيستس": "crate.client.blob.BlobContainer.exists",
    "كرات_كلينت_كورسور_كورسور": "crate.client.cursor.Cursor",
    "كرات_كلينت_كورسور_كورسور_أغلق": "crate.client.cursor.Cursor.close",
    "كرات_كلينت_كورسور_كورسور_التالي": "crate.client.cursor.Cursor.next",
    "كرات_كلينت_كورسور_كورسور_سيتاوتبوتسيز": "crate.client.cursor.Cursor.setoutputsize",
    "كرات_كلينت_كورسور_كورسور_سيتينبوتسيزيس": "crate.client.cursor.Cursor.setinputsizes",
    "كرات_كلينت_كورسور_كورسور_فيتشال": "crate.client.cursor.Cursor.fetchall",
    "كرات_كلينت_كورسور_كورسور_فيتشماني": "crate.client.cursor.Cursor.fetchmany",
    "كرات_كلينت_كورسور_كورسور_فيتشون": "crate.client.cursor.Cursor.fetchone",
    "كرات_كلينت_كورسور_كورسور_يكسيكوت": "crate.client.cursor.Cursor.execute",
    "كرات_كلينت_كورسور_كورسور_يكسيكوتيماني": "crate.client.cursor.Cursor.executemany",
    "كرات_كلينت_كونفيرتير_افتراضي_نوع_كونفيرتير": "crate.client.converter.DefaultTypeConverter",
    "كرات_كلينت_كونفيرتير_بيانات_نوع": "crate.client.converter.DataType",
    "كرات_كلينت_كونفيرتير_كونفيرتير": "crate.client.converter.Converter",
    "كرات_كلينت_كونفيرتير_كونفيرتير_جلب": "crate.client.converter.Converter.get",
    "كرات_كلينت_كونفيرتير_كونفيرتير_ضبط": "crate.client.converter.Converter.set",
    "كرات_كلينت_كونيكتيون_كونيكتيون": "crate.client.connection.Connection",
    "كرات_كلينت_كونيكتيون_كونيكتيون_أغلق": "crate.client.connection.Connection.close",
    "كرات_كلينت_كونيكتيون_كونيكتيون_جلب_بلوب_كونتينير": "crate.client.connection.Connection.get_blob_container",
    "كرات_كلينت_كونيكتيون_كونيكتيون_كورسور": "crate.client.connection.Connection.cursor",
    "كرات_كلينت_كونيكتيون_كونيكتيون_كوميت": "crate.client.connection.Connection.commit",
    "كرات_كلينت_هتب_سيرفير": "crate.client.http.Server",
    "كرات_كلينت_هتب_سيرفير_أغلق": "crate.client.http.Server.close",
    "كرات_كلينت_هتب_سيرفير_ريكويست": "crate.client.http.Server.request",
    "كرات_كلينت_هتب_كلينت": "crate.client.http.Client",
    "كرات_كلينت_هتب_كلينت_أغلق": "crate.client.http.Client.close",
    "كرات_كلينت_هتب_كلينت_بلوب_بوت": "crate.client.http.Client.blob_put",
    "كرات_كلينت_هتب_كلينت_بلوب_جلب": "crate.client.http.Client.blob_get",
    "كرات_كلينت_هتب_كلينت_بلوب_ديل": "crate.client.http.Client.blob_del",
    "كرات_كلينت_هتب_كلينت_بلوب_يكسيستس": "crate.client.http.Client.blob_exists",
    "كرات_كلينت_هتب_كلينت_سقل": "crate.client.http.Client.sql",
    "كرات_كلينت_هتب_كلينت_سيرفير_ينفوس": "crate.client.http.Client.server_infos",
    "كرات_كلينت_يكسيبتيونس_بروجرامينج_خطأ": "crate.client.exceptions.ProgrammingError",
    "كرات_كلينت_يكسيبتيونس_بلوب_استثناء": "crate.client.exceptions.BlobException",
    "كرات_كلينت_يكسيبتيونس_بلوب_لوكاتيون_نوت_فاوند_استثناء": "crate.client.exceptions.BlobLocationNotFoundException",
    "كرات_كلينت_يكسيبتيونس_بيانات_خطأ": "crate.client.exceptions.DataError",
    "كرات_كلينت_يكسيبتيونس_تيميزون_وناوار_استثناء": "crate.client.exceptions.TimezoneUnawareException",
    "كرات_كلينت_يكسيبتيونس_خطأ": "crate.client.exceptions.Error",
    "كرات_كلينت_يكسيبتيونس_داتاباس_خطأ": "crate.client.exceptions.DatabaseError",
    "كرات_كلينت_يكسيبتيونس_ديجيست_نوت_فاوند_استثناء": "crate.client.exceptions.DigestNotFoundException",
    "كرات_كلينت_يكسيبتيونس_كونيكتيون_خطأ": "crate.client.exceptions.ConnectionError",
    "كرات_كلينت_يكسيبتيونس_نوت_سوبورتيد_خطأ": "crate.client.exceptions.NotSupportedError",
    "كرات_كلينت_يكسيبتيونس_وارنينج": "crate.client.exceptions.Warning",
    "كرات_كلينت_يكسيبتيونس_وبيراتيونال_خطأ": "crate.client.exceptions.OperationalError",
    "كرات_كلينت_يكسيبتيونس_ينتيجريتي_خطأ": "crate.client.exceptions.IntegrityError",
    "كرات_كلينت_يكسيبتيونس_ينتيرفاك_خطأ": "crate.client.exceptions.InterfaceError",
    "كرات_كلينت_يكسيبتيونس_ينتيرنال_خطأ": "crate.client.exceptions.InternalError",
}

CRATE_CONSTS = {
    "كرات_كلينت_هتب_SQL_PATH": "crate.client.http.SQL_PATH",
    "كرات_كلينت_هتب_كلينت_SQL_PATH": "crate.client.http.Client.SQL_PATH",
}

IMPORT_MODULES = ['crate', 'crate.client.blob', 'crate.client.connection', 'crate.client.converter', 'crate.client.cursor', 'crate.client.exceptions', 'crate.client.http']
IMPORT_CHECK = r"(?<![\w.])(?:crate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRATE_HELP = [
    "# crate - مكتبة crate للغة APL",
]

_CRATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRATE_CONSTS:
        return CRATE_CONSTS[word]
    if word in CRATE_FUNCS:
        return CRATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRATE_TOKEN.sub(_crate_replace, text)
