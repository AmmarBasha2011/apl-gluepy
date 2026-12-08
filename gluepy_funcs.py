"""مولّد تلقائياً — مكتبة gluepy لـ APL.

مكتبة gluepy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gluepy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GLUEPY_FUNCS = {
    "جلويبي_فيليس_بيانات_أساس_أساس_بيانات_ماناجير": "gluepy.files.data.base.BaseDataManager",
    "جلويبي_فيليس_بيانات_أساس_أساس_بيانات_ماناجير_اقرأ": "gluepy.files.data.base.BaseDataManager.read",
    "جلويبي_فيليس_بيانات_أساس_أساس_بيانات_ماناجير_اقرأ_سقل": "gluepy.files.data.base.BaseDataManager.read_sql",
    "جلويبي_فيليس_بيانات_أساس_أساس_بيانات_ماناجير_اكتب": "gluepy.files.data.base.BaseDataManager.write",
    "جلويبي_فيليس_بيانات_بانداس_بانداس_بيانات_ماناجير": "gluepy.files.data.pandas.PandasDataManager",
    "جلويبي_فيليس_بيانات_بانداس_بانداس_بيانات_ماناجير_اقرأ": "gluepy.files.data.pandas.PandasDataManager.read",
    "جلويبي_فيليس_بيانات_بانداس_بانداس_بيانات_ماناجير_اقرأ_سقل": "gluepy.files.data.pandas.PandasDataManager.read_sql",
    "جلويبي_فيليس_بيانات_بانداس_بانداس_بيانات_ماناجير_اكتب": "gluepy.files.data.pandas.PandasDataManager.write",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج": "gluepy.files.storages.base.BaseStorage",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_ابسباث": "gluepy.files.storages.base.BaseStorage.abspath",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_افتح": "gluepy.files.storages.base.BaseStorage.open",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_تاوتش": "gluepy.files.storages.base.BaseStorage.touch",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_رم": "gluepy.files.storages.base.BaseStorage.rm",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_رونباث": "gluepy.files.storages.base.BaseStorage.runpath",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_ريلباث": "gluepy.files.storages.base.BaseStorage.relpath",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_كب": "gluepy.files.storages.base.BaseStorage.cp",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_لس": "gluepy.files.storages.base.BaseStorage.ls",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_مكدير": "gluepy.files.storages.base.BaseStorage.mkdir",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_يسدير": "gluepy.files.storages.base.BaseStorage.isdir",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_يسفيل": "gluepy.files.storages.base.BaseStorage.isfile",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_يكسيستس": "gluepy.files.storages.base.BaseStorage.exists",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج": "gluepy.files.storages.google.GoogleStorage",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_افتح": "gluepy.files.storages.google.GoogleStorage.open",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_تاوتش": "gluepy.files.storages.google.GoogleStorage.touch",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_رم": "gluepy.files.storages.google.GoogleStorage.rm",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_كب": "gluepy.files.storages.google.GoogleStorage.cp",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_لس": "gluepy.files.storages.google.GoogleStorage.ls",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_مكدير": "gluepy.files.storages.google.GoogleStorage.mkdir",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_يسدير": "gluepy.files.storages.google.GoogleStorage.isdir",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_يسفيل": "gluepy.files.storages.google.GoogleStorage.isfile",
    "جلويبي_فيليس_ستوراجيس_جوجل_جوجل_ستوراج_يكسيستس": "gluepy.files.storages.google.GoogleStorage.exists",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج": "gluepy.files.storages.s3.S3Storage",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_افتح": "gluepy.files.storages.s3.S3Storage.open",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_تاوتش": "gluepy.files.storages.s3.S3Storage.touch",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_رم": "gluepy.files.storages.s3.S3Storage.rm",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_كب": "gluepy.files.storages.s3.S3Storage.cp",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_لس": "gluepy.files.storages.s3.S3Storage.ls",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_مكدير": "gluepy.files.storages.s3.S3Storage.mkdir",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_يسدير": "gluepy.files.storages.s3.S3Storage.isdir",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_يسفيل": "gluepy.files.storages.s3.S3Storage.isfile",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_يكسيستس": "gluepy.files.storages.s3.S3Storage.exists",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج": "gluepy.files.storages.local.LocalStorage",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_افتح": "gluepy.files.storages.local.LocalStorage.open",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_تاوتش": "gluepy.files.storages.local.LocalStorage.touch",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_كب": "gluepy.files.storages.local.LocalStorage.cp",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_لس": "gluepy.files.storages.local.LocalStorage.ls",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_مكدير": "gluepy.files.storages.local.LocalStorage.mkdir",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_يسدير": "gluepy.files.storages.local.LocalStorage.isdir",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_يسفيل": "gluepy.files.storages.local.LocalStorage.isfile",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_يكسيستس": "gluepy.files.storages.local.LocalStorage.exists",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج": "gluepy.files.storages.memory.MemoryStorage",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_افتح": "gluepy.files.storages.memory.MemoryStorage.open",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_تاوتش": "gluepy.files.storages.memory.MemoryStorage.touch",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_رم": "gluepy.files.storages.memory.MemoryStorage.rm",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_كب": "gluepy.files.storages.memory.MemoryStorage.cp",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_لس": "gluepy.files.storages.memory.MemoryStorage.ls",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_مكدير": "gluepy.files.storages.memory.MemoryStorage.mkdir",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_يسدير": "gluepy.files.storages.memory.MemoryStorage.isdir",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_يسفيل": "gluepy.files.storages.memory.MemoryStorage.isfile",
    "جلويبي_فيليس_ستوراجيس_ميموري_ميموري_ستوراج_يكسيستس": "gluepy.files.storages.memory.MemoryStorage.exists",
    "جلويبي_فيليس_ستوراجيس_وتيلس_بلوت": "gluepy.files.storages.utils.plot",
    "جلويبي_كوماندس_أساس_استدعاء_كوماند": "gluepy.commands.base.call_command",
    "جلويبي_كوماندس_أساس_افتراضي_كوماند": "gluepy.commands.base.DefaultCommand",
    "جلويبي_كوماندس_أساس_افتراضي_كوماند_أضف_ارجومينتس": "gluepy.commands.base.DefaultCommand.add_arguments",
    "جلويبي_كوماندس_أساس_افتراضي_كوماند_هاندل": "gluepy.commands.base.DefaultCommand.handle",
    "جلويبي_كوماندس_أساس_كوماند": "gluepy.commands.base.Command",
    "جلويبي_كوماندس_أساس_كوماند_أضف_ارجومينتس": "gluepy.commands.base.Command.add_arguments",
    "جلويبي_كوماندس_أساس_كوماند_ستداوت": "gluepy.commands.base.Command.stdout",
    "جلويبي_كوماندس_أساس_كوماند_ستدير": "gluepy.commands.base.Command.stderr",
    "جلويبي_كوماندس_أساس_كوماند_شغّل": "gluepy.commands.base.Command.run",
    "جلويبي_كوماندس_أساس_كوماند_هاندل": "gluepy.commands.base.Command.handle",
    "جلويبي_كونف_سيتينجس_سيتينجس": "gluepy.conf.settings.Settings",
    "جلويبي_كونف_كونتيكست_افتراضي_كونتيكست_ماناجير": "gluepy.conf.context.DefaultContextManager",
    "جلويبي_كونف_كونتيكست_افتراضي_كونتيكست_ماناجير_إنشاء_كونتيكست": "gluepy.conf.context.DefaultContextManager.create_context",
    "جلويبي_كونف_كونتيكست_افتراضي_كونتيكست_ماناجير_جلب_شغّل_ميتا": "gluepy.conf.context.DefaultContextManager.get_run_meta",
    "جلويبي_كونف_كونتيكست_افتراضي_كونتيكست_ماناجير_حمّل_كونتيكست": "gluepy.conf.context.DefaultContextManager.load_context",
    "جلويبي_كونف_كونتيكست_كونتيكست": "gluepy.conf.context.Context",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند": "gluepy.ops.backend.BaseOpsBackend",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_إنشاء_شغّل": "gluepy.ops.backend.BaseOpsBackend.create_run",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_احذف_شغّل": "gluepy.ops.backend.BaseOpsBackend.delete_run",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_جلب_شغّل": "gluepy.ops.backend.BaseOpsBackend.get_run",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_جلب_ميتريكس": "gluepy.ops.backend.BaseOpsBackend.get_metrics",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_سجل_ارتيفاكت": "gluepy.ops.backend.BaseOpsBackend.log_artifact",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_سجل_بارام": "gluepy.ops.backend.BaseOpsBackend.log_param",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_سجل_متري": "gluepy.ops.backend.BaseOpsBackend.log_metric",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_سجل_ينبوت": "gluepy.ops.backend.BaseOpsBackend.log_input",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_ضبط_تيرميناتيد": "gluepy.ops.backend.BaseOpsBackend.set_terminated",
    "جلويبي_وبس_باكيند_أساس_وبس_باكيند_قائمة_رونس": "gluepy.ops.backend.BaseOpsBackend.list_runs",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند": "gluepy.ops.backend.LoggingOpsBackend",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_إنشاء_شغّل": "gluepy.ops.backend.LoggingOpsBackend.create_run",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_احذف_شغّل": "gluepy.ops.backend.LoggingOpsBackend.delete_run",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_جلب_شغّل": "gluepy.ops.backend.LoggingOpsBackend.get_run",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_جلب_ميتريكس": "gluepy.ops.backend.LoggingOpsBackend.get_metrics",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_سجل_ارتيفاكت": "gluepy.ops.backend.LoggingOpsBackend.log_artifact",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_سجل_بارام": "gluepy.ops.backend.LoggingOpsBackend.log_param",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_سجل_متري": "gluepy.ops.backend.LoggingOpsBackend.log_metric",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_سجل_ينبوت": "gluepy.ops.backend.LoggingOpsBackend.log_input",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_ضبط_تيرميناتيد": "gluepy.ops.backend.LoggingOpsBackend.set_terminated",
    "جلويبي_وبس_باكيند_تسجيل_وبس_باكيند_قائمة_رونس": "gluepy.ops.backend.LoggingOpsBackend.list_runs",
    "جلويبي_وتيلس_قاموس_ميرج": "gluepy.utils.dict.merge",
    "جلويبي_وتيلس_لودينج_جديد_ميثود_بروكسي": "gluepy.utils.loading.new_method_proxy",
    "جلويبي_وتيلس_لودينج_سينجليتون_ميكسين": "gluepy.utils.loading.SingletonMixin",
    "جلويبي_وتيلس_لودينج_كسول_بروكسي": "gluepy.utils.loading.LazyProxy",
    "جلويبي_وتيلس_لودينج_يمبورت_نص": "gluepy.utils.loading.import_string",
    "جلويبي_يكسيبتيونس_بوتستراب_خطأ": "gluepy.exceptions.BootstrapError",
    "جلويبي_يكسيبتيونس_كوماند_خطأ": "gluepy.exceptions.CommandError",
    "جلويبي_يكسيك_بوت_بوتستراب": "gluepy.exec.boot.bootstrap",
    "جلويبي_يكسيك_تاسكس_بوتستراب_تاسك": "gluepy.exec.tasks.BootstrapTask",
    "جلويبي_يكسيك_تاسكس_بوتستراب_تاسك_شغّل": "gluepy.exec.tasks.BootstrapTask.run",
    "جلويبي_يكسيك_تاسكس_تاسك": "gluepy.exec.tasks.Task",
    "جلويبي_يكسيك_تاسكس_تاسك_شغّل": "gluepy.exec.tasks.Task.run",
    "جلويبي_يكسيك_تاسكس_يفالواتيون_تاسك": "gluepy.exec.tasks.EvaluationTask",
    "جلويبي_يكسيك_داجس_DAG": "gluepy.exec.dags.DAG",
    "جلويبي_يكسيك_داجس_DAG_ينجيكت_تاسكس": "gluepy.exec.dags.DAG.inject_tasks",
    "جلويبي_يكسيك_سيليري_إنشاء_سيليري_اب": "gluepy.exec.celery.create_celery_app",
    "جلويبي_يكسيك_سيليري_سوبميت_داج": "gluepy.exec.celery.submit_dag",
}

GLUEPY_CONSTS = {
    "جلويبي_فيرسيون": "gluepy.VERSION",
    "جلويبي_فيليس_ستوراجيس_أساس_أساس_ستوراج_MAX_CHUNK_SIZE": "gluepy.files.storages.base.BaseStorage.MAX_CHUNK_SIZE",
    "جلويبي_فيليس_ستوراجيس_س_3_S_3_ستوراج_MAX_CHUNK_SIZE": "gluepy.files.storages.s3.S3Storage.MAX_CHUNK_SIZE",
    "جلويبي_فيليس_ستوراجيس_لوكال_لوكال_ستوراج_MAX_CHUNK_SIZE": "gluepy.files.storages.local.LocalStorage.MAX_CHUNK_SIZE",
    "جلويبي_كوماندس_أساس_فيرسيون": "gluepy.commands.base.VERSION",
}

IMPORT_MODULES = ['gluepy', 'gluepy.commands.airflow', 'gluepy.commands.base', 'gluepy.commands.dag', 'gluepy.conf.context', 'gluepy.conf.settings', 'gluepy.exceptions', 'gluepy.exec.boot', 'gluepy.exec.celery', 'gluepy.exec.dags', 'gluepy.exec.tasks', 'gluepy.files.data.base', 'gluepy.files.data.pandas', 'gluepy.files.storages.base', 'gluepy.files.storages.google', 'gluepy.files.storages.local', 'gluepy.files.storages.memory', 'gluepy.files.storages.s3', 'gluepy.files.storages.utils', 'gluepy.ops.backend', 'gluepy.utils.dict', 'gluepy.utils.loading']
IMPORT_CHECK = r"(?<![\w.])(?:gluepy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GLUEPY_HELP = [
    "# gluepy - مكتبة gluepy للغة APL",
]

_GLUEPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gluepy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GLUEPY_CONSTS:
        return GLUEPY_CONSTS[word]
    if word in GLUEPY_FUNCS:
        return GLUEPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GLUEPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GLUEPY_TOKEN.sub(_gluepy_replace, text)
