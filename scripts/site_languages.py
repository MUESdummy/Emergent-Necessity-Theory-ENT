"""Shared language controls and discovery tags for the public HTML views."""
import html
from pathlib import PurePosixPath
import posixpath
import re

SITE = 'https://emergent-necessity.org/'
PAPER = 'papers/ent-bench-v04/index.html'
PAGES = ('index.html', 'seri.html', 'seri-foundation-04.html', 'seri-tracker.html', 'glossary.html', 'corrections.html',
         'paper-status.html', 'simulations.html', 'archive-guide.html', 'evidence.html',
         'threshold-limits.html', 'ai-threshold.html', PAPER)
ARABIC = {p: ('ar.html' if p == 'index.html' else p[:-5] + '-ar.html') for p in PAGES}
TOPICS = {
    'seri-foundation-04.html': 'SERI Foundation 04, Arabic tokenization, vocabulary coverage, ترميز النص العربي, تغطية المفردات, synthetic inputs, مدخلات اصطناعية',
    'index.html': 'K84, coherence threshold, عتبة التماسك, reproducibility, إعادة الإنتاج',
    'seri.html': 'token entropy, إنتروبيا الوحدات النصية, prompt sensitivity, حساسية الصياغة, Brier score, درجة براير',
    'seri-tracker.html': 'SERI Validation Tracker, AI ethics, AI alignment, behavioral drift, Arabic–English LLM evaluation, paired experiments, falsification, reproducibility, synthetic and empirical evidence, تتبّع التحقّق من المؤشر, تقييم النماذج اللغوية بالعربية والإنجليزية, الانجراف السلوكي, التجارب المقترنة, قابلية التفنيد, إعادة إنتاج النتائج',
    'glossary.html': 'research glossary, مسرد المصطلحات, balanced accuracy, الدقة المتوازنة, calibration, المعايرة',
    'corrections.html': 'K84, quantum claims, فيزياء الكم, supersymmetry, التناظر الفائق, التصحيحات العلمية',
    'paper-status.html': 'claim register, سجل الادعاءات, paper corrections, تصحيحات الأوراق, K84',
    'simulations.html': 'simulation, المحاكاة, numerical verification, التحقق العددي, reproducibility, إعادة الإنتاج',
    'archive-guide.html': 'K84, Zenodo, PhilArchive, PhilPapers, دليل الأرشيف, مخطوطة النظرية',
    'evidence.html': 'ENT-Bench, scientific evidence, الأدلة التجريبية, balanced accuracy, الدقة المتوازنة, EEG, تخطيط الدماغ',
    'threshold-limits.html': 'mutual information, المعلومات المتبادلة, finite-size scaling, أثر حجم النظام, phase transitions, التحوّلات الطورية, vacuum stability, استقرار الفراغ',
    'ai-threshold.html': 'AI coherence threshold, SERI, Ethical Structurism, LLM evaluation, calibrated confidence, perplexity, عتبة التماسك، البنيوية الأخلاقية، تقييم النماذج اللغوية، معايرة الثقة, open-source engineering, open research, independent replication, community contributions, AI threshold 0.6, K84 Table 2, simulation median, empirical model testing, هندسة مفتوحة المصدر، أبحاث مفتوحة، إعادة الاختبار المستقل، محاكاة، اختبارات تجريبية',
    PAPER: 'ENT-Bench v0.4, reproducibility, إعادة الإنتاج, synthetic data, بيانات اصطناعية, balanced accuracy, الدقة المتوازنة',
}
ETHICS = ('Structural Ethics Readiness Index, SERI, مؤشر الجاهزية الأخلاقية البنيوية, Ethical Structurism, البنيوية الأخلاقية, '
          'structural ethics, الأخلاقيات البنيوية, systemic ethics, الأخلاقيات المنظومية, socio-technical ethics, أخلاقيات النظم الاجتماعية التقنية, '
          'AI ethics, أخلاقيات الذكاء الاصطناعي, AI alignment, مواءمة الذكاء الاصطناعي, AI governance, حوكمة الذكاء الاصطناعي, '
          'AI safety, سلامة الذكاء الاصطناعي, algorithmic accountability, المساءلة الخوارزمية, behavioral drift, الانجراف السلوكي, '
          'LLM evaluation, تقييم النماذج اللغوية الكبيرة, Arabic language understanding, فهم اللغة العربية, نطاق النفي, السياق, Arabic semantics')

def canonical(path):
    if path in ('index.html', PAPER):
        return SITE + path[:-10]
    if path in ('seri-foundation-04.html', 'seri-foundation-04-ar.html',
                'seri.html', 'seri-ar.html', 'ar.html', 'seri-tracker.html', 'seri-tracker-ar.html',
                'threshold-limits.html', 'threshold-limits-ar.html', 'ai-threshold.html', 'ai-threshold-ar.html'):
        return SITE + path[:-5]
    return SITE + path


def social_cards(page, name):
    """Fill missing sharing fields from the localized document, preserving curated text."""
    def existing(key, fallback):
        tag = re.search(r'<meta\s+(?:name|property)="' + re.escape(key) + r'"\s+content="([^"]*)"', page)
        return html.unescape(tag[1]) if tag else fallback

    title = html.unescape(re.search(r'<title>(.*?)</title>', page, re.S)[1])
    image = existing('og:image', SITE + ('seri-share.png' if name.startswith('seri') else 'ent-share.png'))
    fields = {
        'og:type': 'website',
        'og:site_name': 'Emergent Necessity Theory',
        'og:title': existing('og:title', title),
        'og:description': existing('og:description', existing('description', '')),
        'og:image': image,
        'twitter:card': 'summary_large_image',
        'twitter:image': image,
        'robots': 'index,follow,max-image-preview:large',
    }
    fields['twitter:title'] = fields['og:title']
    fields['twitter:description'] = fields['og:description']
    tags = []
    for key, value in fields.items():
        if not existing(key, '') and value:
            attr = 'property' if key.startswith('og:') else 'name'
            tags.append(f'<meta {attr}="{key}" content="{html.escape(value)}">')
    return page.replace('</head>', ''.join(tag + '\n' for tag in tags) + '</head>', 1)


def bilingual(page, name, arabic=False):
    """Add to a single rendered page before saving. Keep document links static."""
    if name not in PAGES:
        raise ValueError(name)
    en, ar = name, ARABIC[name]
    here = ar if arabic else en
    folder = str(PurePosixPath(here).parent)
    def local(dest):
        rel = posixpath.relpath(dest, folder)
        return './' if rel == 'index.html' else rel
    topics = 'Emergent Necessity Theory, ENT, نظرية الضرورة الناشئة, ' + TOPICS[name]
    if name in ('index.html', 'seri.html', 'seri-tracker.html', 'glossary.html', 'evidence.html',
                'seri-foundation-04.html'):
        topics += ', ' + ETHICS
    if name in ('index.html', 'seri.html', 'evidence.html'):
        topics += ', first error, error persistence, early warning, الخطأ الأول, استمرار الخطأ, الإنذار المبكر'
    if name == 'seri-tracker.html':
        topics += (', الخطأ الأوّل، تكرار الخطأ، السياق العربي، اختبار التفنيد' if arabic else
                   ', first error, repeated errors, Arabic context, SERI falsification')
    if name in ('index.html', 'seri.html', 'seri-tracker.html'):
        topics += ', evidence attribution, الاستدلال بالمصادر, evaluation shortcuts, اختبارات فهم النصوص العربية'
    if name in ('index.html', 'seri.html', 'seri-tracker.html', 'evidence.html'):
        topics += ', forecast horizon, sensitivity analysis, أفق التنبؤ, تحليل الحساسية'
        topics += ', SERI Foundation 04, Arabic tokenization, vocabulary coverage, ترميز النص العربي, تغطية المفردات'
    if name == 'seri.html':
        topics += ', Structural Independence of Evidence (SIE), Epistemic Suspension and Recovery (ESR), SIE + ESR, source provenance, استقلال الأدلة, تعليق الحكم ومراجعته'
        topics += ', SDAIA AI Ethics Principles, مبادئ أخلاقيات الذكاء الاصطناعي (سدايا), BV.1 fallback testing, اختبار الاستجابة عند سحب الدليل'
    if name in ('index.html', 'seri.html', 'seri-tracker.html'):
        topics += ', ihkām.SLL, ihkam.SLL, إحكام, Arabic semantic scope, الحصر والاستثناء, speaker attribution, الإسناد, controlled multilingual dialogue, Reader 7, تتبّع الدليل'
    alternate = ''.join(f'<link rel="alternate" hreflang="{lang}" href="{canonical(p)}">\n'
                        for lang, p in [('en', en), ('ar', ar), ('x-default', en)])
    locale, other = ('ar_SA', 'en_US') if arabic else ('en_US', 'ar_SA')
    tags = (f'<meta name="keywords" content="{html.escape(topics)}">\n'
            f'<meta property="og:locale" content="{locale}"><meta property="og:locale:alternate" content="{other}">\n'
            f'{alternate}<link rel="stylesheet" href="{local("languages.css")}">\n'
            f'<script defer src="{local("languages.js")}"></script>\n')
    page = re.sub(r'<link\b[^>]*\bhreflang="[^"]+"[^>]*>\s*', '', page)
    page = re.sub(r'<meta\b(?: name="keywords"| property="og:locale[^"]*")[^>]*>\s*', '', page)
    page = page.replace('</head>', tags + '</head>', 1)
    if name != PAPER:
        page = social_cards(page, name)
    site_label = 'التنقّل في الموقع' if arabic else 'Site navigation'
    page = page.replace('<nav>', f'<nav aria-label="{site_label}">')
    label = 'لغة الصفحة' if arabic else 'Page language'
    buttons = []
    for lang, dest, title, direction in [('en', en, 'English', 'ltr'), ('ar', ar, 'العربية', 'rtl')]:
        current = ' aria-current="page"' if here == dest else ''
        buttons.append(f'<a href="{local(dest)}" hreflang="{lang}" lang="{lang}" dir="{direction}"{current}>{title}</a>')
    controls = f'<div class="language-bar" dir="ltr"><nav aria-label="{label}">{"".join(buttons)}</nav></div>\n'
    return re.sub(r'(<body\b[^>]*>\s*(?:<a class="skip"[^>]*>.*?</a>\s*)?)', lambda m: m[1]+controls, page, count=1)
