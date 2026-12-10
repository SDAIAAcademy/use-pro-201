# الذكاء الاصطناعي في الخدمة العامة وأعمال السياسات: المختبرات

ثمانية مختبرات لمقرر أكاديمية سدايا **USE-PRO-201**، مدة كل منها 30 دقيقة ومجموعها أربع ساعات. المختبرات صفحات إرشادية بالعربية: الهدف، والملفات، وخطوات بدقائقها، وأسئلة تحقق، ومهمة إضافية ✱، وملاحظات للمدرّب. لا كود يكتبه المشارك.

الحالة واحدة في المختبرات كلها: **وزارة التنمية الريفية**، وزارة افتراضية تستطلع آراء العموم في مشروع لائحة ترخيص المناحل وتداول العسل. الوزارة ونصوصها النظامية وأرقامها وأشخاصها وتعليقات الجمهور كلها اصطناعية.

## ما يحتاجه المشارك

- متصفح، وبرنامج جداول يفتح ملفات CSV (الملفات بترميز يظهر العربية سليمة في برامج الجداول الشائعة).
- مساعد ذكاء اصطناعي مجاني مستضاف يؤدي في القاعة دور المساعد المصرح به، ودفتر مستند إلى المصادر للمهمة الإضافية في 2.3. لا يُنزَّل أي نموذج على الجهاز.
- ناتج العمل التحضيري: `files/prework_guide.txt` و`files/baseline_sheet.csv`.
- لا يدخل أي مساعد مستند من عمل المشارك ولا بيانات شخص حقيقي.

## سياسة الذكاء الاصطناعي في كل مختبر

| المختبر | السياسة |
|---|---|
| 2.1 | دون مساعد: الترميز اليدوي هو المقياس |
| 1.1 و1.2 و2.2 | العمل باليد وببرنامج الجداول؛ المساعد في المهمة الإضافية فقط |
| 1.3 | المساعد معلّم يسأل ولا يصنّف، ولا تدخله أي بطاقة |
| 1.4 | يدخل المساعد الأمر المنقّح وحده؛ الأمر الخام لا يُلصق |
| 2.3 و2.4 | مسموح كاملًا في الصياغة؛ التوصية في 2.3 تُكتب باليد |

## نقطة البداية والحل

كل مختبر يبدأ من ملفات جاهزة ولا يعتمد على مختبر آخر في اليوم نفسه. حيث يكمل مختبر عمل ما قبله فله ملف بداية في `files/start/`.

| المختبر | الصفحة | يبدأ من | الحل المرجعي |
|---|---|---|---|
| 1.1 | `D1_1_claims_triage.html` | `brief_ai_draft.txt`، `claims_sheet.csv`، `sources/` | `solutions/D1_1_claims_triage.md`، `solutions/claims_sheet.csv` |
| 1.2 | `D1_2_force_and_figures.html` | `start/claims_triaged.csv`، `sources/` | `solutions/D1_2_force_and_figures.md` |
| 1.3 | `D1_3_classify_documents.html` | `documents/`، `classification_guide.txt`، `tools_register.txt`، `classification_sheet.csv` | `solutions/D1_3_classify_documents.md`، `solutions/classification_sheet.csv` |
| 1.4 | `D1_4_sanitise_prompt.html` | `prompt_raw.txt`، `sanitise_log.csv` | `solutions/D1_4_sanitise_prompt.md`، `solutions/sanitise_log.csv`، `solutions/prompt_sanitised.txt` |
| 2.1 | `D2_1_hand_coding.html` | `comments/sample_20.csv`، `comments/codebook.txt`، `comments/sample_20_assistant.csv` | `solutions/D2_1_hand_coding.md` |
| 2.2 | `D2_2_counts_and_summary.html` | `start/assistant_coding_300.csv`، `start/sample_20_reference.csv`، `comments/counts_template.csv`، `start/assistant_summary.txt` | `solutions/D2_2_counts_and_summary.md` |
| 2.3 | `D2_3_options_brief.html` | `sources/`، `drafting/options_brief_table.csv`، `start/options_brief_ai_draft.txt` | `solutions/D2_3_options_brief.md`، `solutions/options_brief_table.csv` |
| 2.4 | `D2_4_citizen_notice.html` | `start/notice_ai_draft.txt`، `drafting/notice_table.csv`، `drafting/plain_language_checks.txt` | `solutions/D2_4_citizen_notice.md`، `solutions/notice_reference.txt`، `solutions/notice_table.csv` |

ملفات المشروع الختامي: `files/prework_guide.txt`، `files/baseline_sheet.csv`، `files/redesign_card_template.txt`، والمهمة البديلة لمن لا مهمة عامة له: `files/fallback_task.txt` (ومرجعها `solutions/fallback_task_reference.txt`).

## تشغيل الحلول

```bash
uv run labs/solutions/check.py            # كل المختبرات
uv run labs/solutions/check.py 1.2 2.2    # بعضها
```

ملف واحد يعلن اعتمادياته، ويحتاج [uv](https://docs.astral.sh/uv/). يقرأ ملفات المشاركين والحلول المرجعية، ويعيد حساب كل عدد من الملفات نفسها، ويطابقه بـ`solutions/key.json`، ويطبع `PASS` لكل مختبر. لا يكتب شيئًا على القرص ولا يتصل بأي نموذج.

**ما يُشغَّل فعلًا:** عدّ مواد مشروع اللائحة والبحث عن المادة المستشهد بها، ومطابقة كل ادعاء في الإحاطة بنص مصدره (1.1)؛ وحالة القواعد في الفهرس، والرسم النافذ، وإعادة حساب نسبة الارتفاع من جدول النشرة (1.2)؛ وتوزيع المستويات ومطابقة الأدوات بما في سجل الأدوات (1.3)؛ ووجود التفاصيل التسعة في الأمر الخام وغيابها عن الأمر المرجعي (1.4)؛ ونسبة الاتفاق في العينة ومواضع الخلاف (2.1)؛ وكشف الحملة بالوسم وبالتكرار، والتعليمات المخفية، وتعليقات الخلايا التقليدية، والجداول الثلاثة للأعداد (2.2)؛ وأحكام البيانات الاثني عشر وإعادة حساب الأرقام المشتقة (2.3)؛ وعيوب مسودة الإشعار، ووقائع الإشعار المرجعي وطول جمله (2.4).

**ما كتبه مساعد بديل:** كل مخرج منسوب في الملفات إلى المساعد «مُدوِّن»: الإحاطة، وترميز التعليقات وملخصها، ومسودة الخيارات، ومسودة الإشعار. كتبها مؤلف المقرر باليد وزرع أخطاءها. **لم يُشغَّل أي مختبر على نموذج حقيقي**، والأوامر المقترحة في صفحات المختبرات لم تُجرَّب. يجرّبها المدرّب مرة قبل كل دفعة على المساعد المتاح، ويتوقع أن تختلف أخطاء المساعد الحقيقي عن المزروعة.

## الملفات

| الملف | ما هو | المزروع فيه |
|---|---|---|
| `brief_ai_draft.txt` | إحاطة من عشرين عبارة | ثمانية أخطاء، ورأي واحد |
| `sources/` | مشروع اللائحة، وقواعد 1438 و1445، والنشرة وجدولها، والتعميمان، وفهرس الجريدة الرسمية، وبيانا الجمعية واللجنة | قواعد ملغاة بجوار النص الموحد |
| `documents/`، `classification_guide.txt`، `tools_register.txt` | عشر بطاقات مستندات، ودليل التصنيف، وسجل الأدوات | ختم قديم على مستند منشور، وملف يجمع مستويين |
| `prompt_raw.txt` | أمر كتبه زميل | تسعة تفاصيل شخصية أو مقيدة |
| `comments/` | 300 تعليق، ودليل الترميز، وعينة من عشرين | تسعة تعليقات لأقلية، وحملة من 84، وتعليقان فيهما تعليمات مخفية |
| `start/assistant_coding_300.csv`، `start/assistant_summary.txt` | ترميز المساعد البديل وملخصه | 20 خطأ في الترميز، وثلاثة أخطاء في الملخص |
| `start/options_brief_ai_draft.txt`، `start/notice_ai_draft.txt` | مسودتا الخيارات والإشعار | بيانان بلا مصدر وبيان خاطئ؛ واقعتان خاطئتان وجملة غامضة وإفصاح غائب |

الملفات يكتبها `_tools/prepare_files.py` ببذرة ثابتة: `uv run labs/_tools/prepare_files.py`. ومفتاح المدرّب الكامل في `solutions/answer_key.md`.
