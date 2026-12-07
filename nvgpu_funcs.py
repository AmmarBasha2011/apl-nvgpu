"""مولّد تلقائياً — مكتبة nvgpu لـ APL.

مكتبة nvgpu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nvgpu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NVGPU_FUNCS = {
    "نفجبو_اجينت_ماتشين_ستاتوس": "nvgpu.agent.machine_status",
    "نفجبو_افيلابل_جبوس": "nvgpu.available_gpus",
    "نفجبو_جبو_معلومات": "nvgpu.gpu_info",
    "نفجبو_قائمة_جبوس_بارس_كمد_راوغلي": "nvgpu.list_gpus.parse_cmd_roughly",
    "نفجبو_قائمة_جبوس_بريتي_قائمة_جبوس": "nvgpu.list_gpus.pretty_list_gpus",
    "نفجبو_قائمة_جبوس_ديفيك_تابل": "nvgpu.list_gpus.device_table",
    "نفجبو_قائمة_جبوس_ديفيك_ستاتوس": "nvgpu.list_gpus.device_status",
    "نفجبو_قائمة_جبوس_ديفيك_ستاتوسيس": "nvgpu.list_gpus.device_statuses",
    "نفجبو_قائمة_جبوس_فورمات_تابل": "nvgpu.list_gpus.format_table",
    "نفجبو_ماستير_جاثير_ريبورتس": "nvgpu.master.gather_reports",
    "نفجبو_ماستير_دونلود_ريبورت": "nvgpu.master.download_report",
    "نفجبو_ماستير_فورمات_ريبورتس_إلى_انسي": "nvgpu.master.format_reports_to_ansi",
    "نفجبو_نفمل_نفمل_كونتيكست": "nvgpu.nvml.nvml_context",
    "نفجبو_ويباب_انسي_نص_إلى_هتمل": "nvgpu.webapp.ansi_text_to_html",
    "نفجبو_ويباب_جبو_ستاتوس": "nvgpu.webapp.GpuStatus",
    "نفجبو_ويباب_جبو_ستاتوس_جلب": "nvgpu.webapp.GpuStatus.get",
    "نفجبو_ويباب_جبو_ستاتوس_ميدياتيبيس": "nvgpu.webapp.GpuStatus.mediatypes",
    "نفجبو_ويباب_جبو_كلوستير_ستاتوس": "nvgpu.webapp.GpuClusterStatus",
    "نفجبو_ويباب_جبو_كلوستير_ستاتوس_HTML": "nvgpu.webapp.GpuClusterStatusHTML",
    "نفجبو_ويباب_جبو_كلوستير_ستاتوس_HTML_جلب": "nvgpu.webapp.GpuClusterStatusHTML.get",
    "نفجبو_ويباب_جبو_كلوستير_ستاتوس_HTML_ميدياتيبيس": "nvgpu.webapp.GpuClusterStatusHTML.mediatypes",
    "نفجبو_ويباب_جبو_كلوستير_ستاتوس_جلب": "nvgpu.webapp.GpuClusterStatus.get",
    "نفجبو_ويباب_جبو_كلوستير_ستاتوس_ميدياتيبيس": "nvgpu.webapp.GpuClusterStatus.mediatypes",
}

NVGPU_CONSTS = {
}

IMPORT_MODULES = ['nvgpu', 'nvgpu.agent', 'nvgpu.list_gpus', 'nvgpu.master', 'nvgpu.nvml', 'nvgpu.webapp']
IMPORT_CHECK = r"(?<![\w.])(?:nvgpu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NVGPU_HELP = [
    "# nvgpu - مكتبة nvgpu للغة APL",
]

_NVGPU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nvgpu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NVGPU_CONSTS:
        return NVGPU_CONSTS[word]
    if word in NVGPU_FUNCS:
        return NVGPU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NVGPU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NVGPU_TOKEN.sub(_nvgpu_replace, text)
