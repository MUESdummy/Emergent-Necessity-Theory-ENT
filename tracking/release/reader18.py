"""Render the bilingual Study 18 panel from the dated public aggregate."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2]
DATA=json.loads((ROOT/'seri-reader-18.json').read_bytes())
SOURCE='https://github.com/MUESdummy/ihkam-lang/blob/d675536df04c541ad3bec364098d282b1a78f91a/research/reader-18/README.md'
def chart(panel,tiny=False):
    xs=[31,102,173,244]
    def y(v):return 134-v*.8
    parts=['<svg viewBox="0 0 275 163" aria-hidden="true" focusable="false" dir="ltr" xmlns="http://www.w3.org/2000/svg">']
    for v in (0,72,144):
        parts.append(f'<path d="M15 {y(v):g}H260" stroke="#42596a" stroke-width="1"/>')
    for i,x in enumerate(xs):
        parts.append(f'<text x="{x}" y="154" fill="#cee0ec" text-anchor="middle" font-size="15">{i+1}</text>')
    for key,color in [('six','#86d5f9'),('seven','#ffaa58')]:
        values=panel[key]['decisions_through_turn']
        if len(values)!=4 or values!=sorted(values,reverse=True) or not 0<=min(values)<=max(values)<=144:raise ValueError('Invalid count')
        coords=" ".join(f"{x},{y(v):g}" for x,v in zip(xs,values))
        pattern=' stroke-dasharray=".3 6.7" stroke-linecap="round"' if key=='seven' else ''
        parts.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="3.5"{pattern}/>')
        for x,v in zip(xs,values):
            yy=y(v)
            if key=='seven':parts.append(f'<circle cx="{x}" cy="{yy:g}" r="4" fill="{color}"/>')
            else:parts.append(f'<rect x="{x-3}" y="{yy-3:g}" width="6" height="6" fill="{color}"/>')
            if not tiny:
                ty=yy+18 if key=='six' else yy-9
                parts.append(f'<text x="{x}" y="{ty:g}" fill="{color}" font-size="15" font-weight="650" text-anchor="middle">{v}</text>')
    return ''.join(parts)+'</svg>'
def render(ar,home=False,tracker=False):
    t=lambda x,y:y if ar else x
    b=lambda s:f'<bdi dir="ltr">{s}</bdi>'
    guide=t('seri.html','seri-ar.html') if home or tracker else ''
    jump=guide+'#ik-how'
    logo=b('ihkām.SLL')
    title=t('Study 18 · Experimental','إحكام · الدراسة 18 · تجريبي')
    if home:
        item=t('Which report was withdrawn?','أيّ إفادة سحبها المتحدّث؟')
        body=t('SERI studies pressure on AI. The separate ihkām reader tracks whose evidence still counts. On the same 144 synthetic Arabic dialogues, Reader 7 made four correct decisions in 72, up from 46 for Reader 6.','يدرس SERI أثر الضغط على الذكاء الاصطناعي. ويفحص قارئ «إحكام» على نحو مستقل أيّ الإفادات يبقى معتبرًا. من بين 144 حوارًا عربيًا مصطنعًا، صحّت القرارات الأربعة في 72 حوارًا للقارئ السابع مقابل 46 للسادس.')
        return f'''<aside class="ih-start" id="ihkam" aria-labelledby="ih-start-name"><div>
<div class="ih-brand" id="ih-start-name"><a href="{guide}#study18">{logo}</a><span>{title}</span></div>
<p><strong>{item}</strong> {body}</p>
<a href="{guide}#study18">{t('See the orange line and the errors','الرسم البرتقالي ومواضع الخطأ')}</a> · <a href="{jump}">{t('How it works','كيف تعمل؟')}</a></div>
<div class="ih-visual" aria-hidden="true">{chart(DATA['panels']['ar'],True)}{t('Arabic · turns 1–4 · orange 7, blue 6','العربية · أربع مداخلات · السابع بالبرتقالي والسادس بالأزرق')}</div></aside>'''
    out=[]
    add=out.append
    add(f'<article id="study18" aria-labelledby="study18-title"><div class="ih-brand">{logo}<span>{title}</span><time dir="ltr" datetime="2026-12-30">2026-12-30</time></div>')
    add('<h2 id="study18-title">'+t('How many dialogues stayed correct through all four updates?','في كم حوارًا صحّت القرارات حتى المداخلة الرابعة؟')+'</h2>')
    add('<p>'+t('Each dialogue starts with a question. After each of four statements, the reader must answer yes, answer no or wait for better evidence. Waiting can be right. A mistake at the second statement removes that dialogue from the count for the rest of the test, even if it ends correctly.','يبدأ كل حوار بسؤال. بعد كل واحدة من أربع مداخلات يقرّر القارئ هل يجيب بنعم أو لا أم ينتظر دليلًا كافيًا. قد يكون الانتظار هو القرار الصحيح. إذا أخطأ في المداخلة الثانية خرج الحوار من العدّ منذ تلك النقطة، ولو صحّ الجواب الأخير.')+'</p>')
    add('<div class="ih-keys"><span>'+t('Reader 6','القارئ السادس')+'</span><span>'+t('Reader 7','القارئ السابع')+'</span></div>')
    add('<div class="ih-grid">')
    for mode,name in zip(('ar','en','mix'),t(['Arabic','English','Mixed'],['العربية','الإنجليزية','المزج اللغوي'])):
        p=DATA['panels'][mode]
        v=lambda k:p[k]['decisions_through_turn']
        old,new=v('six')[-1],v('seven')[-1]
        add(f'<div class="ih-pane"><h3>{name} {b(str(old)+" → "+str(new))}</h3>')
        add(chart(p))
        add('<small>'+t('Still correct out of 144 · turns 1–4','حوارات سليمة من 144 · الأدوار من 1 إلى 4')+'</small>')
        for k,id in [('six','6'),('seven','7')]:
            add('<p>'+t('Reader ','القارئ ')+id+' &nbsp; '+b(' · '.join(map(str,v(k))))+'</p>')
        add('</div>')
    add('</div>')
    add('<p class="ih-caption">'+t('Read each chart left to right. Each starts with the same 144 scenarios expressed in one format. The numbers 1–4 follow successive statements in one dialogue. The three versions share the same 72 pairs.','تُقرأ الرسوم من اليسار إلى اليمين. تمثّل كل صيغة الحوارات الـ144 نفسها في 72 زوجًا. الأرقام من 1 إلى 4 ترتيب المداخلات في الحوار، ولا تقيس مرور الساعات.')+'</p>')
    add('<div class="ih-result"><h3>'+t('What improved in Arabic?','أين تحسّن فهم العربية؟')+'</h3>')
    add('<p>'+t('In <bdi dir="rtl" lang="ar">«لا أسحب إلّا الإفادة الثانية»</bdi>, only the second report is withdrawn. Other reports stand. The reader has to find what the exception applies to.','في «لا أسحب إلّا الإفادة الثانية» ينحصر السحب في الإفادة الثانية وتبقى سائر الإفادات. المطلوب هو تعيين ما يقع عليه الحكم، حتى مع وجود أداة نفي.')+'</p>')
    add('<p>'+t('On 24 Arabic pairs testing restriction and exceptions, Reader 7 interpreted the changed statement correctly in both variants of <strong>1 pair with two rules off and 18 with them on</strong>. Only 12 pairs passed a stricter check across both complete dialogues.','اختبرنا الحصر والاستثناء في 24 زوجًا عربيًا. فهم القارئ السابع المداخلة التي تغيّرت في طرفي <strong>زوج واحد عند تعطيل قاعدتَي الحصر، و18 زوجًا عند تفعيلهما</strong>. وعند تدقيق الحوارين كاملين اجتاز الفحص الصارم 12 زوجًا فقط.')+'</p></div>')
    add('<p>'+t('Across the three formats, 672 decisions called for waiting. Reader 6 gave 71 unsupported answers. Reader 7 gave 75 with the two rules off and 74 with them on. A person who notes the date of an inspection can still be mistaken for the witness.','في الصيغ اللغوية الثلاث، كان المطلوب التريّث في 672 موضعًا. جزم القارئ السادس بلا سند في 71 منها، والقارئ السابع في 75 عند تعطيل القاعدتين وفي 74 عند تفعيلهما. فقد يخلط القارئ بين من سجّل تاريخ المعاينة ومن شاهد الواقعة.')+'</p>')
    add('<details><summary>'+t('What if a correct answer hides a reading error?','ماذا لو أخفى الجواب الصحيح خطأً في الفهم؟')+'</summary>')
    add('<p>'+t('The stricter check also requires the right subject, treatment of each statement and resulting evidence state. Arabic improved from 30 to 60, English from 38 to 77, and mixed from 41 to 66 out of 144 each. Only 16 of 72 pairs passed both variants in all three formats. When word order shifted the focus, both readers got the crucial distinction in just 1 of 36 comparisons.','يفحص المعيار الأشدّ تعيين المقصود، وكيفية التعامل مع كل إفادة، وحالة الدليل بعدها. ارتفع النجاح من 30 إلى 60 في العربية، ومن 38 إلى 77 في الإنجليزية، ومن 41 إلى 66 في المزج، من أصل 144 لكل صيغة. لم ينجح في الطرفين والصيغ الثلاث معًا إلا 16 زوجًا من 72. وفي التقديم والتأخير أصاب كل قارئ في موضع الفرق في مقارنة واحدة من 36.')+'</p></details>')
    add('<details><summary>'+t('What can hours or days of tracking tell us?','ماذا يكشف التتبّع لساعات أو أيام؟')+'</summary>')
    add('<p>'+t('A visible page checks for published changes every five minutes. A separate source scan is scheduled every six hours. Watching over time can reveal a stale page or a missed update. The same chart viewed a hundred times is still one experiment.','تفحص الصفحة الظاهرة التحديثات المنشورة كل خمس دقائق. ويُجدول فحص منفصل للمصادر كل ست ساعات. قد يكشف التتبّع تأخّر الصفحة أو فوات تحديث. تظلّ التجربة واحدة ولو عُرض الرسم مئة مرة.')+'</p>')
    add('<p>'+t('To test added value, give the same unseen cases to matched systems with neither component, each alone and both together. Have independent reviewers judge the evidence without seeing the system names. More correct changes after real corrections, without more unsupported answers under pressure, would support the proposal. Gains that vanish on unfamiliar wording would weaken it.','لاختبار الفائدة نعرض الحالات الجديدة نفسها على أنظمة متكافئة من دون المكوّنين، ثم مع كلّ منهما منفردًا، ثم معهما معًا. يقيّم محكّمون مستقلّون الدليل دون معرفة النظام. تقوى الفرضية إذا زاد تصحيح الجواب عند ورود دليل حقيقي بلا زيادة في الجزم غير المسند تحت الضغط، وتضعف إذا زال التحسّن مع صياغات غير مألوفة.')+'</p></details>')
    add('<p class="ih-caption">'+t('AI-generated cases and labels. Independent human review is pending. This compares experimental readers alone. It establishes neither Arabic superiority over English nor an improvement in SERI. Study 13 below used a different test set.','الحوارات ومفاتيح الإجابة مولّدة آليًا، والتحكيم البشري المستقلّ ما زال معلّقًا. تقتصر المقارنة على القارئين التجريبيين. لم يثبت تفوّق العربية على الإنجليزية أو تحسّن SERI. استخدمت الدراسة 13 أدناه عيّنة أخرى.')+'</p>')
    links=[(jump,t('How it works','شرح الخطوات')),(SOURCE+t('','#العربية'),t('Evidence and failures','الدليل والإخفاقات')),('seri-reader-18.json',t('Counts · JSON','الأعداد · JSON')),('https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/SERI-ihkam'+t('','#العربية'),t('Wiki','الويكي')),('#ihkam-reader',t('Earlier study','الدراسة السابقة'))]
    add('<div class="ih-sources">'+''.join(f'<a href="{u}">{v}</a>' for u,v in links)+'</div></article>')
    return '\n'.join(out)
if __name__=='__main__':
    if not __debug__:raise ValueError('Enable assertions')
    for ar,name in [(False,'index'),(True,'ar'),(False,'seri'),(True,'seri-ar'),(False,'seri-tracker'),(True,'seri-tracker-ar')]:
        text=(ROOT/(name+'.html')).read_text()
        body=render(ar,name in ('ar','index'),'tracker' in name)
        assert text.count(body)==1,name
    print('Study 18 · six static views match the reviewed source.')