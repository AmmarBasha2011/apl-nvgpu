# مكتبة nvgpu للغة APL

مكتبة nvgpu للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nvgpu`.

## التثبيت

```
عمار مكتبة تحميل nvgpu
```

أو من داخل مشروعك:

```apl
استورد nvgpu
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nvgpu`، فلازم تكون متسطبة:

```
pip install nvgpu
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 23، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نفجبو_اجينت_ماتشين_ستاتوس` | `nvgpu.agent.machine_status` | دالة |
| `نفجبو_افيلابل_جبوس` | `nvgpu.available_gpus` | دالة |
| `نفجبو_جبو_معلومات` | `nvgpu.gpu_info` | دالة |
| `نفجبو_قائمة_جبوس_بارس_كمد_راوغلي` | `nvgpu.list_gpus.parse_cmd_roughly` | دالة |
| `نفجبو_قائمة_جبوس_بريتي_قائمة_جبوس` | `nvgpu.list_gpus.pretty_list_gpus` | دالة |
| `نفجبو_قائمة_جبوس_ديفيك_تابل` | `nvgpu.list_gpus.device_table` | دالة |
| `نفجبو_قائمة_جبوس_ديفيك_ستاتوس` | `nvgpu.list_gpus.device_status` | دالة |
| `نفجبو_قائمة_جبوس_ديفيك_ستاتوسيس` | `nvgpu.list_gpus.device_statuses` | دالة |
| `نفجبو_قائمة_جبوس_فورمات_تابل` | `nvgpu.list_gpus.format_table` | دالة |
| `نفجبو_ماستير_جاثير_ريبورتس` | `nvgpu.master.gather_reports` | دالة |
| `نفجبو_ماستير_دونلود_ريبورت` | `nvgpu.master.download_report` | دالة |
| `نفجبو_ماستير_فورمات_ريبورتس_إلى_انسي` | `nvgpu.master.format_reports_to_ansi` | دالة |
| `نفجبو_نفمل_نفمل_كونتيكست` | `nvgpu.nvml.nvml_context` | دالة |
| `نفجبو_ويباب_انسي_نص_إلى_هتمل` | `nvgpu.webapp.ansi_text_to_html` | دالة |
| `نفجبو_ويباب_جبو_ستاتوس` | `nvgpu.webapp.GpuStatus` | دالة |
| `نفجبو_ويباب_جبو_ستاتوس_جلب` | `nvgpu.webapp.GpuStatus.get` | دالة |
| `نفجبو_ويباب_جبو_ستاتوس_ميدياتيبيس` | `nvgpu.webapp.GpuStatus.mediatypes` | دالة |
| `نفجبو_ويباب_جبو_كلوستير_ستاتوس` | `nvgpu.webapp.GpuClusterStatus` | دالة |
| `نفجبو_ويباب_جبو_كلوستير_ستاتوس_HTML` | `nvgpu.webapp.GpuClusterStatusHTML` | دالة |
| `نفجبو_ويباب_جبو_كلوستير_ستاتوس_HTML_جلب` | `nvgpu.webapp.GpuClusterStatusHTML.get` | دالة |
| `نفجبو_ويباب_جبو_كلوستير_ستاتوس_HTML_ميدياتيبيس` | `nvgpu.webapp.GpuClusterStatusHTML.mediatypes` | دالة |
| `نفجبو_ويباب_جبو_كلوستير_ستاتوس_جلب` | `nvgpu.webapp.GpuClusterStatus.get` | دالة |
| `نفجبو_ويباب_جبو_كلوستير_ستاتوس_ميدياتيبيس` | `nvgpu.webapp.GpuClusterStatus.mediatypes` | دالة |
