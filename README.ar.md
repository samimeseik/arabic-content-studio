<div dir="rtl" lang="ar">

# استوديو المحتوى العربي

[English](./README.md) · [أمثلة](./examples/README.md) · [سجل التغييرات](./CHANGELOG.md)

ثماني [مهارات لـ Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
مفتوحة المصدر، تساعد في إعداد المحتوى العربي: النصوص، والافتتاحيات، وصوت العلامة التجارية، والتكييف
باللهجات، والظهور في محركات البحث، والبودكاست، وإعادة توظيف المحتوى، وأفكار الشعارات.

**لمن؟** للكتّاب والمحررين وصنّاع البودكاست وفرق المحتوى الصغيرة.

**الحالة: مرحلة مبكرة.** تضم المهارات إرشادات تحريرية، لا نتائج أبحاث. المعلومات الواردة فيها إما
مرفقة بمصدر، وإما موصوفة بأنها معرفة عامة أو رأي تحريري. وما زالت مواد اللهجات تحتاج إلى مراجعة من
أهل كل لهجة. راجعوا الناتج دائمًا قبل نشره.

## المهارات

| المهارة | فيمَ تفيد |
|---------|-----------|
| [`arabic-content-producer`](./skills/arabic-content-producer/SKILL.md) | كتابة النصوص والمقالات والمنشورات وتحريرها |
| [`arabic-hooks-library`](./skills/arabic-hooks-library/SKILL.md) | كتابة الافتتاحيات والعناوين وتحسينها |
| [`arabic-brand-voice`](./skills/arabic-brand-voice/SKILL.md) | تحديد صوت العلامة بالعربية أو مراجعته |
| [`arabic-culture-guide`](./skills/arabic-culture-guide/SKILL.md) | تكييف المحتوى بحسب البلد واللهجة والمناسبات |
| [`arabic-seo-distributor`](./skills/arabic-seo-distributor/SKILL.md) | البحث عن الكلمات المفتاحية، وكتابة العناوين، وخطة النشر |
| [`podcast-production`](./skills/podcast-production/SKILL.md) | التخطيط للحلقة وتسجيلها ونشرها |
| [`content-repurposing`](./skills/content-repurposing/SKILL.md) | تحويل مادة منجزة إلى صيغ أخرى |
| [`logo-designer`](./skills/logo-designer/SKILL.md) | استكشاف أفكار الشعار وإعداد موجز للمصمم |

## التثبيت

نزّلوا الملفات من صفحة المستودع عبر **Code → Download ZIP**، أو انسخوا المستودع:

<div dir="ltr">

```bash
git clone https://github.com/samimeseik/arabic-content-studio.git
cd arabic-content-studio
```

</div>

### تطبيقات Claude

تُرفع كل مهارة على حدة.

1. فعّلوا تنفيذ الأكواد وإنشاء الملفات من **Settings → Capabilities**. في خطتَي Team وEnterprise
   يتحكم مالك المؤسسة في هذا الإعداد، وقد يقيّد رفع المهارات.
2. اضغطوا **مجلد مهارة واحدة** في ملف ZIP، مثل `skills/arabic-hooks-library`، لا المستودع كله.
3. افتحوا **Plugins → Add → Upload plugin** واختاروا الملف. إذا ظهرت لكم **Customize** في الشريط
   الجانبي، فاستخدموا **Customize → Skills → + → Create skill → Upload a skill**.
4. تأكدوا من أن المهارة مفعّلة، ثم اطلبوا شيئًا يدخل في نطاقها.

قد تتغير القوائم، فارجعوا إلى
[صفحة المساعدة](https://support.claude.com/en/articles/12512180-use-skills-in-claude) إذا اختلفت لديكم.

### Claude Code

انسخوا المهارة إلى مجلدكم الشخصي لتعمل في كل المشاريع:

<div dir="ltr">

```bash
mkdir -p ~/.claude/skills
cp -R skills/arabic-hooks-library ~/.claude/skills/
```

</div>

ولمشروع واحد فقط، ضعوها في `.claude/skills/` داخل المشروع. يستخدم Claude المهارة عندما تناسب الطلب،
ويمكنكم استدعاؤها بكتابة `/arabic-hooks-library`. وإذا لم تظهر، فنفّذوا `/reload-skills`.
التفاصيل في [وثائق Claude Code](https://code.claude.com/docs/en/skills).

كُتبت المهارات والأمثلة بمساعدة Claude.

## المساهمة

تهمنا خصوصًا تصحيحات أهل اللهجات. اقرؤوا [دليل المساهمة](./CONTRIBUTING.md#المساهمة-بالعربية)، أو
شاركونا تجربتكم، جيدة كانت أم سيئة، عبر نموذج البلاغات.

## الترخيص

[MIT](./LICENSE). هذا مشروع مستقل، لا يتبع شركة Anthropic ولا يحظى باعتماد منها.

</div>
