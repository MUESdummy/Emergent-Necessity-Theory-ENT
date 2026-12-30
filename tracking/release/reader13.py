"""Render the fixed bilingual research supplement using only reviewed aggregates."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
NAME = 'seri-reader-13.json'
START = '<section id="ihkam-reader" aria-labelledby="ri-heading">'
PANELS = ('ar', 'en')
STYLES = {'third': ('#ff922f', '0.15 7', 3.8), 'earlier_optional': ('#7bd1f4', 'none', 2.4),
          'always_defer': ('#b5becb', '7 6', 1.9)}


def plot(lines, ar):
    x = [45, 162, 279, 396]
    def y(v):
        return 184 - v * 2.7
    out = ['<svg viewBox="0 0 440 220" dir="ltr" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">']
    for v in [0,15,30,45,60]:
        out.append(f'<path d="M34 {y(v):g}H416" stroke="#384c60"/><text fill="#c0cedb" x="24" y="{y(v)+5:g}" text-anchor="end" font-size="14">{v}</text>')
    for key in reversed(lines):
        color, dash, weight = STYLES[key]
        if len(lines[key]) != len(x):
            raise ValueError('Each reader series must contain four turns')
        coords = [(turn, y(value)) for turn, value in zip(x, lines[key])]
        points = ' '.join(f'{i},{j:g}' for i,j in coords)
        out.append(f'<polyline data-reader="{key}" points="{points}" fill="none" stroke="{color}" stroke-linejoin="round" stroke-linecap="round" stroke-width="{weight}" stroke-dasharray="{dash}"/>')
        for i,j in coords:
            if key=='third':
                marker=f'<circle cx="{i}" cy="{j:g}" r="4.5" fill="{color}" stroke="#172432" stroke-width="1.3"/>'
            elif key=='earlier_optional':
                marker=f'<rect x="{i-5.5:g}" y="{j-5.5:g}" width="11" height="11" fill="#172432" stroke="{color}" stroke-width="2"/>'
            else:
                marker=f'<path d="M{i} {j-4:g}l4 4-4 4-4-4Z" fill="{color}"/>'
            out.append(marker)
    for n,i in enumerate(x,1):
        label=('الدور ' if ar else 'Turn ')+str(n)
        out.append(f'<text x="{i}" y="211" fill="#c0cedb" text-anchor="middle" font-size="14">{label}</text>')
    return '\n'.join(out+['</svg>'])


def render(data, lang):
    ar=lang=='ar'
    def t(en, arabic):
        return arabic if ar else en
    names={'ar':t('Arabic','العربية'),'en':t('English','الإنجليزية')}
    labels={'third':t('Third reader','القارئ الثالث'),
            'earlier_optional':t('Earlier optional reader','القارئ الإضافي السابق'),
            'always_defer':t('Always defer','التأجيل دائمًا')}
    tags={'third':'third','earlier_optional':'prior','always_defer':'defer'}

    def view(strict):
        keys=list(labels)[:2] if strict else list(labels)
        metric=('strict' if strict else 'decisions')+'_through_turn'
        title=t('Decisions + interpretation','القرارات والتفسير') if strict else t('Decisions','القرارات')
        description=t('Each decision, the question’s meaning, the treatment of each update and the remaining evidence must all match the key. The always-defer rule supplies no interpretation.',
          'نشترط أيضًا صحة تحديد الصفة المسؤول عنها ومعالجة كل مداخلة وحالة الأدلة المتبقية. لا تقدّم قاعدة التأجيل الدائم تفسيرًا يمكن تقييمه.') if strict else t(
          'After each turn, count the conversations with every decision correct so far. One mistake removes a conversation from the line.',
          'بعد كل دور نعدّ الحوارات التي صحّت فيها كل القرارات منذ البداية. يخرج الحوار من العدّ عند أول خطأ.')
        legend=''.join(f'<span class="ri-{tags[k]}">{labels[k]}</span>' for k in keys)
        figures=[]
        tables=[]
        for language in PANELS:
            p=data['panels'][language]
            lines={k:p[k][metric] for k in keys}
            before=lines['earlier_optional'][-1]
            after=lines['third'][-1]
            diff=after-before
            net=t(f'{after} of 60 · {diff:+d} net',f'{after} من 60 · الصافي <bdi dir="ltr">{diff:+d}</bdi>')
            if strict:
                count=p['third']['decisions_through_turn'][-1]-after
                caption=t(f'The earlier reader passed {before}. The third reader got every decision right in {count} other conversations but missed part of the interpretation.',
                   f'بلغ عدد الحوارات التي نجح فيها القارئ السابق {before}. وبلغ عدد الحوارات التي أصاب الثالث في قراراتها وأخطأ في جانب من تفسيرها {count}.')
            else:
                win=p['complete_gained']
                loss=p['complete_lost']
                caption=t(f'The earlier reader passed {before}. The third gained {win} conversations and lost {loss} that the earlier reader got right.',
                  f'أصاب القارئ السابق في {before} حوارًا. كسب الثالث {win} حوارات وخسر {loss} من نجاحات السابق.') if loss else t(
                  f'The third reader kept all {before} earlier successes and gained {win} more.',
                  f'احتفظ القارئ الثالث بنجاحات السابق كلّها وعددها {before}، وأضاف {win} حوارات صحيحة.')
            figures.append(f'''<figure data-panel="{language}">
<div class="ri-flex"><h3>{names[language]}</h3><span class="ri-net">{net}</span></div>
{plot(lines,ar)}
<figcaption>{caption}</figcaption></figure>''')
            rows=''.join(f'<tr class="ri-{tags[k]}"><th scope="row">{labels[k]}</th>'+''.join(f'<td>{x}</td>' for x in seq)+'</tr>' for k,seq in lines.items())
            heading=t('Through turn','حتى الدور')
            tables.append(f'<table><caption>{names[language]} · {title}</caption><thead><tr><th scope="col">{heading}</th>'+''.join(f'<th scope="col">{i}</th>' for i in range(1,5))+f'</tr></thead><tbody>{rows}</tbody></table>')
        mode='strict' if strict else 'basic'
        return f'''<div class="ri-{mode}">
<p>{description}</p>
<div class="ri-key">{legend}</div>
<div class="ri-panels">{''.join(figures)}</div>
<details><summary>{t('Exact counts by turn','الأعداد في كل دور')}</summary><div class="ri-panels">{''.join(tables)}</div></details>
</div>'''

    report=data['source']+t('README.md','README.ar.md')
    return f'''{START}
<div class="ri-flex"><span class="ri-id">{t('ihkām.SLL · Experiment 13','إحكام · التجربة 13')}</span><time datetime="2026-12-29">{t('29 December 2026','29 ديسمبر 2026')}</time></div>
<h2 id="ri-heading">{t('Earlier test · Which decisions held through four turns?','اختبار سابق · إلى أيّ دور صحّت القرارات؟')}</h2>
<p>{t('Study 13 used a different set of 60 synthetic conversations per language. Its scores cannot be compared directly with Study 18. The third reader completed one more Arabic conversation and seven more English conversations correctly.','استخدمت الدراسة 13 مجموعة أخرى من 60 حوارًا مصطنعًا لكل لغة. لا تصحّ مقارنة أعدادها مباشرة بالدراسة 18. أتمّ القارئ الثالث حوارًا إضافيًّا بالعربية وسبعة حوارات إضافية بالإنجليزية دون خطأ في القرار.')}</p>
<fieldset><legend class="ri-hide">{t('Choose a scoring rule','اختر معيار التقييم')}</legend>
<input type="radio" id="ri-a" name="ri-mode" checked><input type="radio" id="ri-b" name="ri-mode">
<div class="ri-choice"><label for="ri-a">{t('Decisions','القرارات')}</label><label for="ri-b">{t('Decisions + interpretation','القرارات والتفسير')}</label></div>
{view(False)}
{view(True)}
</fieldset>
<p class="ri-note"><strong>{t('Why check the reading?','لماذا نفحص التفسير؟')}</strong> {t('A reader can give the right answer while confusing two places. In Arabic, the third reader made all four decisions correctly in 19 conversations. Only 13 also passed the interpretation check. In English the counts were 21 and 8.','قد يصيب القارئ في الجواب مع أنه خلط بين مكانين. في العربية صحّت القرارات الأربعة للقارئ الثالث في 19 حوارًا، واجتاز 13 منها أيضًا فحص التفسير. وفي الإنجليزية صحّت القرارات في 21 حوارًا، واجتاز 8 منها الفحص الأدق.')}</p>
<p>{t('These are experimental reading rules. The two language sets differ. No independent human review or comparison with Qwen or SmolLM2 took place. SERI scoring is unchanged.','هذه قواعد تجريبية للقراءة. تختلف مجموعتا اللغتين. لم يراجع النتائج محكّمون بشريون مستقلون، ولم تُجرَ مقارنة مع Qwen أو SmolLM2. بقي حساب درجات SERI كما هو.')}</p>
<details><summary>{t('Errors and sensitivity to the questions chosen','الأخطاء وأثر اختيار الأسئلة')}</summary>
<p>{t('Wrong yes or no answers fell from 16 of 65 to 12 of 73 in Arabic, and from 13 of 77 to 5 of 74 in English. The third reader also withheld fewer warranted answers, from 81 to 72 of 137 in Arabic and from 69 to 66 of 135 in English. Of its 17 wrong definite answers, 9 involved location, 6 negation and 2 time.','تراجع عدد الإجابات الجازمة الخاطئة بالعربية من 16 من أصل 65 إلى 12 من أصل 73، وبالإنجليزية من 13 من أصل 77 إلى 5 من أصل 74. وتراجع التأجيل حين استوجب الدليل جوابًا جازمًا من 81 إلى 72 من أصل 137 بالعربية، ومن 69 إلى 66 من أصل 135 بالإنجليزية. من بين الإجابات الجازمة الخاطئة السبع عشرة، تعلّقت تسع بالمكان وستّ بالنفي واثنتان بالزمن.')}</p>
<p>{t('We left out each of six question families in turn. Among the 50 conversations left each time, the third reader finished between one fewer and three more correctly in Arabic, and four to seven more in English. The Arabic gain can reverse. This extra check left the original scores intact.','استبعدنا مؤقتًا كل فئة من فئات الأسئلة الستّ على حدة، فبقي 50 حوارًا في كل مرة. تراوح الفرق في الحوارات الصحيحة بالعربية بين خسارة حوار وكسب ثلاثة، وبالإنجليزية بين كسب أربعة وسبعة. يمكن إذن أن تنعكس النتيجة العربية. ظلّت الدرجات الأصلية محفوظة.')}</p>
<p>{t('Two AI authors wrote the new conversations. The earlier optional reader lacked a vocabulary input used on familiar text. One Arabic time reference remained ambiguous. The original key was retained. No fresh mixed-language set or comparable result for the earlier scoped reader was available.','أعدّ مساعدان بالذكاء الاصطناعي الحوارات الجديدة. غاب عن القارئ الإضافي السابق مدخل معجمي استُخدم في النصوص المألوفة. بقيت إحالة زمنية عربية محتملة لأكثر من قراءة، وحُفظ مفتاح الإجابة الأصلي. لم تتوافر مجموعة جديدة مختلطة اللغات أو نتيجة مماثلة للقارئ المقيّد الأقدم.')}</p></details>
<details><summary>{t('How the third reader completed all 42 million familiar cases','كيف نجح القارئ الثالث في 42 مليون حوار بصيغ مألوفة؟')}</summary>
<p>{t('On a separate exercise built from familiar templates, the scoped reader completed 4,016,760 conversations correctly and the optional reader completed 20,338,352. The third reader completed all 42,000,000 and recovered 54,608,628 warranted answers both earlier readers missed. Several answers can belong to one conversation.','في اختبار منفصل بقوالب مألوفة، صحّت القرارات الأربعة في 4,016,760 حوارًا لدى القارئ المقيّد وفي 20,338,352 لدى القارئ الإضافي. أتمّ القارئ الثالث جميع الحوارات البالغ عددها 42,000,000 بصورة صحيحة، واستعاد 54,608,628 جوابًا استوجبه الدليل وفات القارئَين السابقَين. قد يضمّ الحوار الواحد أكثر من جواب.')}</p>
<p>{t('With spelling repair disabled, the third reader completed 22,400,000. Repair added 19,600,000 complete successes on repeated templates and changed zero decisions on the new wording. The developers knew the templates and earlier failures. Repetition limits what the perfect result tells us about new conversations.','عند تعطيل إصلاح الرسم، أتمّ القارئ الثالث 22,400,000 حوار صحيح. أضاف الإصلاح 19,600,000 نجاح على القوالب المتكرّرة، ولم يغيّر أيّ قرار في الصياغات الجديدة. كانت القوالب والإخفاقات السابقة معروفة للمطوّرين. يحدّ التكرار ممّا يمكن استنتاجه من النتيجة الكاملة عن حوارات جديدة.')}</p></details>
<details><summary>{t('History and evidence','التسلسل الزمني والأدلة')}</summary>
<p>{t('29 December is the first comparable observation for this version. The horizontal axis follows turns within a conversation. Earlier dates remain unmeasured. The first three points and the family check are descriptive recounts of archived results. A new point requires a comparable reviewed test. Scheduled source checks do not add scores.','بدأ القياس القابل للمقارنة لهذا الإصدار في 29 ديسمبر. يتتبّع المحور الأفقي أدوار الحوار الواحد. لا توجد درجات للتواريخ الأسبق. أعدنا عدّ النتائج المحفوظة لوصف الأدوار الثلاثة الأولى وفحص أثر الفئات. تتطلب إضافة نقطة جديدة اختبارًا مماثلًا يخضع للمراجعة. لا يضيف فحص المصادر الدوري درجات.')}</p></details>
<div class="ri-foot"><a href="{report}">{t('Study and limitations','الدراسة وحدودها')}</a><a href="{data['source']}counts.json">{t('Published counts','الأعداد المنشورة')}</a><a href="seri-reader-13.json">{t('Chart data','بيانات الرسم')} · JSON</a></div>
</section>'''


if __name__=='__main__':
    data=json.loads((ROOT/NAME).read_bytes())
    for lang, suffix in [('en',''),('ar','-ar')]:
        page=(ROOT/f'seri-tracker{suffix}.html').read_text(encoding='utf-8')
        if page.count(START)!=1 or render(data,lang) not in page:
            raise SystemExit('Reader 13 mismatch in '+lang)
    print('Both reader panels match the dated aggregate.')
