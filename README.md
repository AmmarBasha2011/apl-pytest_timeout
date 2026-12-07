# مكتبة pytest_timeout للغة APL

مكتبة pytest_timeout للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_timeout`.

## التثبيت

```
عمار مكتبة تحميل pytest_timeout
```

أو من داخل مشروعك:

```apl
استورد pytest_timeout
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_timeout`، فلازم تكون متسطبة:

```
pip install pytest-timeout
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 19، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_مهلة_بيتيست_ادهوكس` | `pytest_timeout.pytest_addhooks` | دالة |
| `بيتيست_مهلة_بيتيست_ادوبتيون` | `pytest_timeout.pytest_addoption` | دالة |
| `بيتيست_مهلة_بيتيست_استثناء_ينتيراكت` | `pytest_timeout.pytest_exception_interact` | دالة |
| `بيتيست_مهلة_بيتيست_رونتيست_استدعاء` | `pytest_timeout.pytest_runtest_call` | دالة |
| `بيتيست_مهلة_بيتيست_رونتيست_بروتوكول` | `pytest_timeout.pytest_runtest_protocol` | دالة |
| `بيتيست_مهلة_بيتيست_ريبورت_هيدير` | `pytest_timeout.pytest_report_header` | دالة |
| `بيتيست_مهلة_بيتيست_كونفيجور` | `pytest_timeout.pytest_configure` | دالة |
| `بيتيست_مهلة_بيتيست_مهلة_ضبط_تيمير` | `pytest_timeout.pytest_timeout_set_timer` | دالة |
| `بيتيست_مهلة_بيتيست_مهلة_كانسيل_تيمير` | `pytest_timeout.pytest_timeout_cancel_timer` | دالة |
| `بيتيست_مهلة_بيتيست_ينتير_بدب` | `pytest_timeout.pytest_enter_pdb` | دالة |
| `بيتيست_مهلة_جلب_ينف_سيتينجس` | `pytest_timeout.get_env_settings` | دالة |
| `بيتيست_مهلة_سيتينجس` | `pytest_timeout.Settings` | دالة |
| `بيتيست_مهلة_فرّغ_ستاكس` | `pytest_timeout.dump_stacks` | دالة |
| `بيتيست_مهلة_مهلة_تيمير` | `pytest_timeout.timeout_timer` | دالة |
| `بيتيست_مهلة_مهلة_سيجالرم` | `pytest_timeout.timeout_sigalrm` | دالة |
| `بيتيست_مهلة_مهلة_هوكس` | `pytest_timeout.TimeoutHooks` | دالة |
| `بيتيست_مهلة_مهلة_هوكس_بيتيست_مهلة_ضبط_تيمير` | `pytest_timeout.TimeoutHooks.pytest_timeout_set_timer` | دالة |
| `بيتيست_مهلة_مهلة_هوكس_بيتيست_مهلة_كانسيل_تيمير` | `pytest_timeout.TimeoutHooks.pytest_timeout_cancel_timer` | دالة |
| `بيتيست_مهلة_هل_ديبوجينج` | `pytest_timeout.is_debugging` | دالة |
| `بيتيست_مهلة_FUNC_ONLY_DESC` | `pytest_timeout.FUNC_ONLY_DESC` | ثابت |
| `بيتيست_مهلة_HAVE_سيجالرم` | `pytest_timeout.HAVE_SIGALRM` | ثابت |
| `بيتيست_مهلة_افتراضي_ميثود` | `pytest_timeout.DEFAULT_METHOD` | ثابت |
| `بيتيست_مهلة_بيتيست_فيلور_ميساج` | `pytest_timeout.PYTEST_FAILURE_MESSAGE` | ثابت |
| `بيتيست_مهلة_ديسابل_ديبوجير_ديتيكتيون_DESC` | `pytest_timeout.DISABLE_DEBUGGER_DETECTION_DESC` | ثابت |
| `بيتيست_مهلة_سوبريس_مهلة` | `pytest_timeout.SUPPRESS_TIMEOUT` | ثابت |
| `بيتيست_مهلة_سيسيون_مهلة_DESC` | `pytest_timeout.SESSION_TIMEOUT_DESC` | ثابت |
| `بيتيست_مهلة_مهلة_DESC` | `pytest_timeout.TIMEOUT_DESC` | ثابت |
| `بيتيست_مهلة_ميثود_DESC` | `pytest_timeout.METHOD_DESC` | ثابت |
