from pathlib import Path
import os
from html import escape
import json
import re

projects = [
    ('groupskope', 'GroupSkope', 'SaaS', 'Founder', '2026–Present', 'groupskope.com', 'Customer support for WhatsApp groups', 'Support teams can follow conversations across WhatsApp groups in one dashboard and send an update to several groups at once.', 'I founded GroupSkope in 2026. The SaaS product focuses on customer support in WhatsApp groups.'),
    ('kilburn-strode', 'Kilburn & Strode', 'Web', 'Frontend Developer', '2025–2026', 'kilburnstrode.com', 'Patent and trade mark services', 'Kilburn & Strode’s website helps visitors find patent and trade mark attorneys, explore areas of expertise and read industry commentary.', 'I worked on the frontend of Kilburn & Strode’s public website from 2025 to 2026.'),
    ('buzzacott', 'Buzzacott', 'Web', 'Frontend Developer', '2025–2026', 'buzzacott.co.uk', 'An accountancy and advisory website', 'Buzzacott organizes its accountancy and advisory services by sector and topic. Businesses, individuals and not-for-profits can browse tax guidance and upcoming events.', 'I contributed to the public website as a frontend developer during the 2025–2026 engagement.'),
    ('rollpay', 'Rollpay', 'SaaS', 'Lead Full-Stack Developer', '2024–Present', 'rollpayments.com', 'Software for martial arts academies', 'Martial arts academies use Rollpay to manage memberships, recurring payments and billing. The service also includes websites for schools.', 'I’ve led full-stack development for Rollpay since 2024, working across the application’s frontend and backend.'),
    ('digital-dj-tips', 'Digital DJ Tips', 'SaaS', 'Frontend & Payments Developer', '2022–2023', 'digitaldjtips.com', 'Online DJ courses and paid access', 'DJs can browse training by skill level or equipment and choose between individual courses and an all-access membership.', 'I worked on the Digital DJ Tips frontend and payment functionality from 2022 to 2023.'),
    ('real-sociedad', 'Real Sociedad', 'Web', 'Full-Stack Developer', '2019–2022', 'realsociedad.eus', 'The football club’s official website', 'The club’s website brings together team news, fixtures and match information. Supporters can also find tickets and club services.', 'From 2019 to 2022, I worked on both the frontend and backend of Real Sociedad’s website.'),
    ('salvo-1968', 'Salvo 1968', 'Mobile', 'Freelance Mobile App Developer', '2024–2025', 'apps.apple.com/gb/app/salvo-1968-official-app/id1664106530', 'Mobile ordering for wholesale food buyers', 'Wholesale buyers can search Salvo’s Italian food catalog, check allergen information and use saved lists or past orders to reorder supplies.', 'I worked as a freelance mobile app developer on Salvo 1968’s ordering app from 2024 to 2025.'),
    ('cuddlynest', 'CuddlyNest', 'Web', 'Frontend Developer', '2022–2023', 'cuddlynest.com', 'Accommodation search for travelers', 'Travelers can search for stays by destination, dates and number of guests, then compare properties and offers.', 'I worked on the web frontend of CuddlyNest’s travel platform from 2022 to 2023.'),
    ('jungle-island', 'Jungle Island Paintball', 'Full-Stack', 'Freelance', '2025 · Five months', 'jungle-island-frontend.vercel.app', 'Booking a paintball day online', 'The reservation site guides groups through date and package selection, booking options, customer details and payment.', 'I spent five months in 2025 working on the frontend and backend of Jungle Island Paintball’s booking site as a freelancer.'),
]

services = [
('code-xml','Full-stack web development','Connect your website to the data it needs with custom interfaces, APIs and databases.',8),
('layers','SaaS & product development','Take an idea to its first release, from user workflows to multi-tenant architecture.',0),
('panels-top-left','Frontend & user experience','Make complex pages easier to navigate with responsive, accessible components.',1),
('smartphone','Mobile app development','Bring repeat tasks like ordering to mobile with React Native or Flutter.',6),
('shopping-cart','E-commerce & payments','Connect storefronts, checkout and payment gateways so customers can complete purchases.',4),
('gauge','Performance & technical SEO','Find slow pages and indexing issues, then prioritize fixes and ongoing maintenance.',None)]

domains = ['sudsonstone.com', 'ammechanicalinc.com', 'homemattersinteriors.com', 'dnlcontracting.com', 'www.shelbyelectric.net', 'stanthonysgvl.org', 'pfservicellc.com', 'pickensveterans.org', 'firepitranch.com', 'scupstatefoundation.org', 'k9doodiepatrol.com', 'rubyridgeretrievers.com', 'epoclabs.com', '864legendsgym.com', 'palmettofrontline.org', 'coxbrosllc.com', 'houstonsolarandsecurityfilm.com', 'app.fandaqah.com/home/login', 'fandaqah.com', 'vt.fandaqah.com', 'dyafa.com']
names = 'Suds on Stone|AM Mechanical|Home Matters Interiors|DNL Contracting|Shelby Electric|St. Anthony’s Greenville|Paralegal Freelance Services|Pickens Veterans|Fire Pit Ranch|Upstate Education & Opportunity Foundation|K9 Doodie Patrol|Ruby Ridge Retrievers|Epoc Labs|864 Legends Gym|Palmetto Front Line Foundation|Cox Bros Roofing|Houston Solar & Security Film'.split('|')
from bs4 import BeautifulSoup







SOC_PATHS={
 'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'mail':'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 'pin':'<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 'globe':'<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 'linkedin':'<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
 'github':'<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.9a3.4 3.4 0 0 0-.9-2.6c3.1-.3 6.4-1.5 6.4-7A5.4 5.4 0 0 0 20 4.8 5 5 0 0 0 19.9 1S18.7.7 16 2.5a13.4 13.4 0 0 0-7 0C6.3.7 5.1 1 5.1 1A5 5 0 0 0 5 4.8a5.4 5.4 0 0 0-1.5 3.7c0 5.4 3.3 6.6 6.4 7a3.4 3.4 0 0 0-.9 2.6V22"/>',
 'facebook':'<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
 'instagram':'<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
}
def soc(name):
    return f'<svg class="ci" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{SOC_PATHS[name]}</svg>'
SOCIALS=[('linkedin','LinkedIn','https://www.linkedin.com/in/usama-khan-ai-mlops'),('github','GitHub','https://github.com/ai-ml-software'),('facebook','Facebook','https://www.facebook.com/685usamakhan'),('instagram','Instagram','https://www.instagram.com/685usamakhan/')]

def icon(name):
    return f'<img class="icon" src="media/{name}.svg" alt="" width="22" height="22">'

arrow = icon('arrow-up-right')
logo = '<a class="logo" href="index.html#home"><b>&lt;/&gt;</b> Usama<span>.</span></a>'
cv = '<a class="btn outline" download href="Usama-Khan-CV.pdf">Download CV (PDF) '+icon('download')+'</a>' 
nav = ''.join(f'<a href="#{label.lower()}">{label}</a>' for label in ['Home','Services','Projects','About','Experience','FAQs','Contact'])
mail = 'kosama685@gmail.com'
SITE = ''  # Set only after the final public domain is confirmed.

def page(title,description,body,schema,path=''):
    share_url = f'{SITE}/{path}' if SITE else ''
    share_meta = (f'<meta property="og:image" content="{SITE}/media/illustration.webp"><meta property="og:url" content="{share_url}">'
                  f'<meta name="twitter:image" content="{SITE}/media/illustration.webp"><link rel="canonical" href="{share_url}">') if SITE else ''
    og_type = 'article' if schema.get('@type') == 'Article' else 'website'
    twitter_card = 'summary_large_image' if SITE else 'summary'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}">
<meta property="og:type" content="{og_type}">{share_meta}
<meta name="twitter:card" content="{twitter_card}"><meta name="twitter:title" content="{escape(title)}"><meta name="twitter:description" content="{escape(description)}">
<link rel="preload" as="font" href="media/manrope.woff2" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css"><script defer src="site.js"></script>
<script type="application/ld+json">{json.dumps({'@context':'https://schema.org',**schema},ensure_ascii=False)}</script></head>
<body id="home"><a class="skip" href="#main">Skip to content</a>{body}<a class="wa-float" href="https://wa.me/966510451995?text=Hi%20Usama%2C%20I%20found%20your%20portfolio" target="_blank" rel="noopener" aria-label="Chat with Usama on WhatsApp"><svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true" fill="currentColor"><path d="M16.04 3C9.06 3 3.4 8.66 3.4 15.64c0 2.23.58 4.4 1.69 6.32L3.3 28.5l6.7-1.76a12.6 12.6 0 0 0 6.04 1.54h.01c6.97 0 12.64-5.67 12.64-12.64 0-3.38-1.32-6.55-3.7-8.94A12.56 12.56 0 0 0 16.04 3zm0 23.15h-.01a10.5 10.5 0 0 1-5.35-1.47l-.38-.23-3.98 1.04 1.06-3.88-.25-.4a10.47 10.47 0 0 1-1.6-5.57c0-5.8 4.72-10.51 10.52-10.51 2.8 0 5.44 1.1 7.42 3.08a10.43 10.43 0 0 1 3.08 7.43c0 5.8-4.72 10.51-10.51 10.51zm5.77-7.87c-.32-.16-1.87-.92-2.16-1.03-.29-.1-.5-.16-.71.16-.21.32-.82 1.03-1 1.24-.18.21-.37.24-.68.08-.32-.16-1.33-.49-2.54-1.57-.94-.84-1.57-1.87-1.76-2.19-.18-.32-.02-.49.14-.65.14-.14.32-.37.47-.55.16-.18.21-.32.32-.53.1-.21.05-.4-.03-.55-.08-.16-.71-1.71-.97-2.34-.26-.62-.52-.53-.71-.54h-.6c-.21 0-.55.08-.84.4-.29.32-1.1 1.08-1.1 2.63s1.13 3.05 1.29 3.26c.16.21 2.22 3.39 5.38 4.75.75.32 1.34.52 1.8.66.75.24 1.44.2 1.98.12.6-.09 1.87-.76 2.13-1.5.26-.74.26-1.37.18-1.5-.08-.13-.29-.21-.6-.37z"/></svg></a></body></html>'''

cards = ''
for index,(slug,name,kind,role,dates,domain,summary,context,work) in enumerate(projects):
    name,role = escape(name),escape(role)
    preview = f'<img loading="lazy" decoding="async" src="media/work{index}-700.webp" srcset="media/work{index}-700.webp 700w, media/work{index}.webp 1366w" sizes="(max-width: 700px) 92vw, 560px" width="1366" height="840" alt="{name} — {summary}">'
    cards += f'<a class="project" data-kind="{kind}" href="{slug}.html"><div>{preview}</div><small>{kind} · {dates}</small><h3>{name} {arrow}</h3><p>{role}</p></a>\n'
    related = projects[[3,2,1,4,3,8,4,1,5][index]]
    links = f'<a class="btn" href="https://{domain}">{"App Store" if index==6 else "Visit live site"} {arrow}</a>'
    if index==6:
        links += f'<a class="btn" href="https://play.google.com/store/apps/details?id=com.salvoapp">Google Play {arrow}</a>'
    case = f'''<header><div class="wrap bar">{logo}<button class="theme-toggle" type="button" aria-label="Toggle color theme">Dark mode</button><a href="index.html#projects">← All projects</a></div></header>
    <main id="main" class="case wrap"><small>{kind} / {dates}</small><h1>{name}</h1><strong>{role}</strong>
    <h2>My contribution</h2><p>{escape(work)}</p>
    <h2>Current product</h2><p>{escape(context)}</p><div class="actions">{links}</div>
    <figure>{preview}<figcaption>{name} · {'Official App Store screenshots' if index==6 else 'Website screenshot'}</figcaption></figure>
    <div class="actions"><a href="{related[0]}.html">Related: {escape(related[1])} ↗</a><a href="index.html#services">Services</a><a href="index.html#contact">Discuss a project →</a></div></main>'''
    Path(slug+'.html').write_text(page(projects[index][1]+' | Usama Khan',summary+'. '+projects[index][3]+' · '+dates+'. '+context,case,{'@type':'Article','headline':projects[index][1]+' — '+summary,'author':{'@type':'Person','name':'Usama Khan'}}, path=slug+'.html'),encoding='utf8')

service_cards = ''
for symbol,label,copy,target in services:
    link = projects[target][0]+'.html' if target is not None else '#experience'
    service_cards += f'<a class="service" href="{link}"><i>{icon(symbol)}</i><div><h3>{escape(label)}</h3><p>{copy}</p><strong>{escape(projects[target][1]) if target is not None else "See experience"} ↗</strong></div></a>\n'
# Sites whose live HTTPS certificate is invalid: credited by name, not linked
OFFLINE = {'dnlcontracting.com', 'pickensveterans.org'}
directory_items = ''
for label,domain in zip(names,domains):
    key = domain.replace('.','-').replace('/','-')
    thumb_path = f'media/shots/{key}-thumb.webp'
    if os.path.exists(thumb_path):
        thumb = f'<img loading="lazy" src="{thumb_path}" alt="{escape(label)} website screenshot" width="320" height="200">'
    else:
        thumb = f'<span class="thumb-placeholder">{escape(label[:1])}</span>'
    if domain in OFFLINE:
        directory_items += f'<div class="site-card offline"><div class="thumb">{thumb}</div><div class="site-meta"><span>{escape(label)}</span><small>No longer online</small></div></div>'
    else:
        directory_items += f'<a class="site-card" href="https://{domain}"><div class="thumb">{thumb}</div><div class="site-meta"><span>{escape(label)}</span>{arrow}</div></a>'
directory = directory_items

# Additional products supplied for the global portfolio catalogue.
EXTERNAL_LISTING = 'https://www.abdulkarimtaji.com/software-and-web-development#work'
# Public destinations establish a product/profile exists, not personal contribution.
portfolio_products = [
('UAE Entry Visa','Travel/Tourism','Dubai travel agency website for UAE entry visas, holiday packages and travel services.','https://uaeentryvisa.com/','Public product page'),
('Aile Properties','Real Estate','Dubai property website for buying, selling and renting homes, including luxury and investment listings.','https://uae.dubizzle.com/property-agencies/aile-properties-301363/','Directory profile; official site not verified'),
('Design Iconic','Design/Tools','Browser-based logo maker for designing and downloading custom brand marks.',None,'No public product destination verified'),
('Go4 World Business','B2B/Marketplace','Global B2B marketplace for product discovery, supplier research and import/export leads.','https://www.go4worldbusiness.com/','Public product page'),
('Easy Campus','Education/LMS','Learning and school management platform for institutional administration and e-learning.','https://easycampus.io/','Public product page'),
('Trade Mate Sports','Sports/Analytics','Sports trading analytics platform with tools, strategies and market analysis.','https://www.tradematesports.com/','Public product page'),
('Solo.to','Social/Tools','Link-in-bio tool for personal microsites and digital business cards.','https://solo.to/','Public product page'),
("Stella?s Kitchen Co",'Food/Health','Meal delivery website presenting fresh, gluten-free and whole-food meal plans.',None,'No public product destination verified'),
('BlaBlaCar UK','Transportation','Ride-sharing and coach booking platform for affordable UK and European trips.','https://www.blablacar.co.uk/','Public product page'),
('ClearEarth ERP','ERP/SaaS','Multi-tenant recycling ERP covering CRM, quotes, inspections, work orders, VAT invoicing, accounting and HR.',None,'External listing only; Usama?s role unverified'),
('Jyotish Astrology','Astrology/AI','Vedic birth-chart app with Swiss Ephemeris calculations, dashas, transits, AI readings and numerology.',None,'External listing only; Usama?s role unverified'),
('Business Idea Generator','AI/Reports','AI-assisted business idea reports with streamed sections, follow-up chat, comparisons and document exports.',None,'External listing only; Usama?s role unverified'),
('Building Management','Property/SaaS','Property operations platform for buildings, residents, maintenance, finance, vendors and security workflows.',None,'External listing only; Usama?s role unverified'),
('CGA Games','E-commerce','GCC gaming store with supplier fulfilment, retries, loyalty, bilingual storefront and admin tools.',None,'External listing only; Usama?s role unverified'),
('Video Generator','AI/Media','Automated video pipeline from concept to story, shot plan, images and image-to-video clips.',None,'External listing only; Usama?s role unverified'),
('Jobber','Automation/AI','Job application workflow automation with AI-assisted answers and an application tracking dashboard.',None,'External listing only; Usama?s role unverified'),
]
def product_artwork(name, category, index):
    slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
    path = Path('media/products') / f'{slug}.svg'
    colors = ['#0d5d43','#c37722','#255d78','#6b4b8e','#377447','#b35338']
    accent = colors[index % len(colors)]
    safe_name = escape(name)
    safe_category = escape(category)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" role="img" aria-labelledby="title desc"><title id="title">{safe_name} portfolio artwork</title><desc id="desc">Abstract product illustration for {safe_category}</desc><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="{accent}"/><stop offset="1" stop-color="#073d2b"/></linearGradient><radialGradient id="glow"><stop stop-color="#ffc332" stop-opacity=".75"/><stop offset="1" stop-color="#ffc332" stop-opacity="0"/></radialGradient></defs><rect width="800" height="500" fill="url(#bg)"/><circle cx="655" cy="105" r="210" fill="url(#glow)"/><path d="M0 380 Q180 270 360 390T800 340V500H0Z" fill="#061a13" opacity=".42"/><circle cx="642" cy="280" r="98" fill="#fff" opacity=".08"/><circle cx="642" cy="280" r="65" fill="none" stroke="#ffc332" stroke-width="2" opacity=".8"/><path d="M600 280h84M642 238v84" stroke="#fff" stroke-width="2" opacity=".65"/><rect x="50" y="52" width="64" height="64" rx="20" fill="#ffc332"/><text x="82" y="96" text-anchor="middle" font-family="Arial,sans-serif" font-size="29" font-weight="700" fill="#073d2b">{index+1:02}</text><text x="52" y="315" font-family="Arial,sans-serif" font-size="17" font-weight="700" letter-spacing="3" fill="#ffc332">{safe_category.upper()}</text><text x="50" y="370" font-family="Arial,sans-serif" font-size="42" font-weight="700" fill="#fff">{safe_name}</text><path d="M52 402h245" stroke="#fff" stroke-opacity=".45" stroke-width="2"/></svg>'''
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding='utf8')
    return path.as_posix()

for i, (name, category, description, url, evidence) in enumerate(portfolio_products):
    image = product_artwork(name, category, i)
    portfolio_products[i] = (name, category, description, image, url, evidence)
portfolio_cards = ''
for name, category, description, image, url, evidence in portfolio_products:
    image_alt = escape(f'Abstract portfolio artwork for {name}, in the {category} category.')
    destination = f'<a class="product-link" href="{escape(url)}" target="_blank" rel="noopener">Visit public page ?</a>' if url else ''
    evidence_text = f'<a href="{EXTERNAL_LISTING}" target="_blank" rel="noopener">{escape(evidence)}</a>' if evidence.startswith('External listing only') else escape(evidence)
    portfolio_cards += f'<article class="catalog-card" data-category="{escape(category)}" data-search="{escape((name+" "+category+" "+description).lower())}"><div class="catalog-art"><img loading="lazy" decoding="async" src="{escape(image)}" alt="{image_alt}" width="800" height="500"></div><div class="catalog-copy"><small>{escape(category)}</small><h3>{escape(name)}</h3><p>{escape(description)}</p><p class="product-evidence">{evidence_text}</p>{destination}</div></article>'

ai_products = [
('Pulse AI','AI/Analytics','“Ask your database”: guarded read-only queries for Postgres, MySQL or MongoDB, with live KPI dashboards, charts and maps.'),
('Lunchbox AI','AI/Mobile','Meal planning from a lunchbox photo, with ingredient awareness, allergy-safe suggestions, child profiles, Stripe credit packs and push notifications.'),
('BBrain','AI/Mobile','A mobile “second brain” concept for question answering, writing support, learning and creative work, backed by app infrastructure.'),
('Socialposter','Marketing/AI','Scheduled AI-generated images and captions for business social channels, with per-business schedules, logo tools and product posts.'),
('Upwork Automation','Automation/AI','Freelance job discovery and proposal support with relevance scoring, milestone and pricing suggestions, alerts and evidence tracking.'),
]
ai_cards = ''.join(f'<article class="ai-card"><span class="ai-mark" aria-hidden="true">{i:02}</span><small>{escape(category)}</small><h3>{escape(name)}</h3><p>{escape(description)}</p><p class="product-evidence"><a href="{EXTERNAL_LISTING}" target="_blank" rel="noopener">External listing only; Usama?s role unverified</a></p></article>' for i,(name,category,description) in enumerate(ai_products,1))
source = BeautifulSoup(Path('usama-cv-index.html').read_text(encoding='utf8'), 'html.parser')
timeline = ''
for entry in source.select('.timeline-item'):
    title, company = entry.h3.get_text(' ',strip=True).split(' – ')
    timeline += f'<article><small class="exp-date">{entry.h4.text}</small><h3>{title}</h3><strong>{company}</strong>{entry.ul}</article>'
skills = ''.join(f'<div><h3>{escape(item.h4.text)}</h3><p>{escape(item.p.text)}</p></div>' for item in source.select('.skill-card'))
certificates = ''
for group in source.select('.accordion > div'):
    heading = escape(group.button.contents[0].strip())
    links = ''
    for item in group.select('li'):
        label = escape(item.get_text(' ',strip=True).split(' – ')[0])
        links += f'<li><a href="{escape(item.a["href"])}">{label} ↗</a></li>' if item.a else f'<li>{label}</li>'
    certificates += f'<details><summary>{heading} ({len(group.select("li"))})</summary><ul>{links}</ul></details>' 
questions = [
('Which engineering roles fit your background?', 'My strongest fit is full-stack software engineering for SaaS, fintech and web products. I also work across frontend, backend, mobile and cloud delivery. See my <a href="#experience">employment history</a> or <a href="Usama-Khan-CV.pdf" download>download my PDF CV</a>.'),
('What have you built with React and Node.js?', 'At Salsoft I developed Next.js applications and Node.js APIs. At Tekunity I led React and Vue work and optimized database queries. TypeScript is part of my <a href="#skills">frontend toolkit</a>.'),
('Do you have experience with AI and MLOps?', 'My skills include Python, LLM applications and MLOps workflows. I’ve worked with AWS, Azure, Docker, Kubernetes and automated delivery. See my <a href="#certificates">AI and data science courses</a> and <a href="#experience">cloud experience</a>.'),
('Have you worked on financial software?', 'Yes. My experience includes tenant isolation and access controls at Fandaqah, plus two years as a Customer Service Officer at HBL and Allied Bank working daily in core banking systems such as T24 (Temenos), IRIS and Unison. For payments work, see <a href="rollpay.html">Rollpay</a> and <a href="digital-dj-tips.html">Digital DJ Tips</a>.'),
('Where are you based and which languages do you speak?', 'My professional bases are Riyadh and Karachi. I speak English and Urdu at native or bilingual level and Arabic at professional working level. <a href="#contact">Send your team’s time zone</a> to discuss overlap.'),
('What kinds of projects do you take on?','I build business websites, SaaS products, mobile apps and online stores. I also join existing teams for frontend or backend work. See my <a href="#projects">featured projects</a>.'),
('Do you work with international clients?','Yes. We can agree on shared hours for calls and use written updates for decisions that don’t need a meeting.'),
('Can you improve my existing website?','Yes. Send the URL and tell me where visitors struggle. I can review mobile layouts, accessibility, slow pages and technical SEO before proposing changes.'),
('How do we start a project?','<a href="#contact">Email me</a> your goals, audience, timeline and any existing designs. We’ll define the first deliverable and agree on scope and cost before development starts.'),
('Which technology should I use?','It depends on what you already run and who will maintain it. Shopify can suit a standard store; a custom Laravel or Node.js API may suit specialized workflows. Compare my <a href="#services">development services</a>.'),
('Can you provide ongoing maintenance?','Yes. We can agree on a schedule for updates, bug fixes and performance reviews, or plan a separate phase for new features.')]
faq = ''.join(f'<details><summary>{question}</summary><p>{answer}</p></details>\n' for question,answer in questions)
body = f'''<header><div class="wrap bar">{logo.replace('index.html','')}<button hidden id="toggle" aria-controls="menu" aria-expanded="false">Menu</button><nav id="menu" aria-label="Main">{nav}</nav><button class="theme-toggle" type="button" aria-label="Toggle color theme">Dark mode</button><a class="btn gold" href="#contact">Start a project {arrow}</a></div></header>
<main id="main"><section class="hero"><div class="wrap intro"><div class="copy">
<small class="availability">Available for worldwide projects</small>
<h1>Hi, I’m <em>Usama Khan.</em><br>Full-Stack<br><span>Developer.</span></h1>
<ul aria-label="What I do" class="role-slider"><li>Full-Stack Engineer: Web &amp; Mobile Products</li><li>AI-Powered SaaS, Built to Scale</li><li>Business Automation That Cuts Manual Work</li><li>End-to-End Digital Transformation</li><li>Management Systems &amp; Multi-Tenant SaaS</li><li>Cloud Architecture &amp; AWS Operations</li><li>MLOps Architect: From Model to Production</li></ul>
<p>I build websites, SaaS products and mobile apps with React, Node.js and ASP.NET Core. I also work with Python, AI and MLOps.</p>
<div class="actions"><a class="btn" href="#projects">Explore projects {icon('arrow-right')}</a><a class="btn outline" href="#contact">Let’s talk {arrow}</a></div><div class="quick">{cv}<a href="#skills">Skills &amp; credentials ↓</a></div></div>
<div class="art"><img class="earth" src="media/globe-640.webp" srcset="media/globe-640.webp 640w, media/globe.webp 1200w" sizes="(max-width: 980px) 300px, 570px" decoding="async" alt=""><svg aria-hidden="true" viewBox="0 0 600 540"><g fill="none" stroke="#ffcf52" stroke-width="1.6"><path d="M60 327Q81 20 510 221T60 327 M104 120Q380 14 533 355T104 120"/><ellipse cx="301" cy="286" rx="317" ry="93" transform="rotate(-32 301 286)"/></g><g fill="#ffd043" stroke="white" stroke-width="3"><circle cx="104" cy="120" r="7"/><circle cx="510" cy="221" r="6"/><circle cx="60" cy="327" r="7"/><circle cx="533" cy="355" r="8"/></g></svg>
<img class="portrait" src="media/illustration-520.webp" srcset="media/illustration-520.webp 520w, media/illustration.webp 880w" sizes="(max-width: 980px) 250px, 480px" alt="Illustrated portrait of Usama Khan, full-stack developer" fetchpriority="high">
<div class="badge years">{icon('code-xml')}<div>10+ years<small>Experience</small></div></div><div class="badge remote">{icon('globe')}<div>Worldwide<small>Remote work</small></div></div><a class="badge stack" href="#skills">{icon("layers")}<div>AI &amp; cloud<small>Python · AWS</small></div></a></div></div>
<svg class="wave" preserveAspectRatio="none" viewBox="0 0 1440 120" aria-hidden="true"><path fill="#ffbe20" d="M250 121Q1050 112 1440 0V120Z"/><path fill="white" d="M0 120Q1090 123 1440 42V120Z"/></svg></section>
<section class="wrap block" id="services"><h2>My services</h2><div class="grid">{service_cards}</div></section>
<section class="tint" id="projects"><div class="wrap block"><h2>Featured projects</h2><div class="filters" hidden>{''.join(f'<button aria-pressed="{str(kind=="All").lower()}">{kind}</button>' for kind in ['All','SaaS','Web','Mobile','Full-Stack'])}</div><div class="grid">{cards}</div></div></section>
<section class="catalog-section tint" id="global-portfolio"><div class="wrap block"><div class="catalog-heading"><small>Selected digital products</small><h2>Global product portfolio</h2><p>Explore 16 product and platform projects across travel, property, education, commerce, analytics and more. Public links identify product pages or profiles, not personal contribution. These project descriptions also appear on an <a href="{EXTERNAL_LISTING}" target="_blank" rel="noopener">external developer portfolio</a>; Usama?s role has not been independently verified.</p></div><div class="catalog-filters" role="group" aria-label="Filter product categories"><button type="button" aria-pressed="true" aria-controls="product-catalog" data-filter="all">All 16</button>{''.join(f'<button type="button" aria-pressed="false" aria-controls="product-catalog" data-filter="{escape(category)}">{escape(category)}</button>' for category in dict.fromkeys(x[1] for x in portfolio_products))}</div><p class="sr-only" id="catalog-status" role="status"></p><div class="catalog-grid" id="product-catalog">{portfolio_cards}</div><button hidden class="btn catalog-more" id="catalog-more" type="button" aria-controls="product-catalog">Load more products</button></div></section>
<section class="ai-suite" id="ai-products"><div class="wrap block"><div class="ai-heading"><small>Applied AI &amp; automation</small><h2>Five focused AI products</h2><p>Separate product concepts spanning analytics, mobile experiences, social content and workflow automation.</p></div><div class="ai-grid">{ai_cards}</div></div></section>
<section class="wrap block"><h2>Website portfolio</h2><p>Client and company websites across service businesses, hospitality, retail and community organizations.</p><div id="directory">{directory}</div><button hidden class="btn" id="more" aria-controls="directory">Load more websites</button></section>
<section class="dark"><div class="wrap split block"><div><small>Hotel management system</small><h2>Fandaqah</h2><p>As a Full Stack Developer at Fandaqah Information Technology, I work on web and mobile software for hospitality. The hotel management system supports hotels and serviced apartments.</p></div><div class="domains">{''.join(f'<a href="https://{domain}">{domain} ↗</a>' for domain in domains[17:])}</div></div></section>
<div class="wrap split block"><section id="about"><small>Riyadh &amp; Karachi · Remote worldwide</small><h2>I’m Usama Khan.</h2><p>I’m a full-stack developer and AI/ML engineer with 10+ years of professional experience across software delivery and banking. I work with product teams from the first interface to deployment and monitoring.</p><p>As a Customer Service Officer at HBL and Allied Bank I worked daily in core banking systems such as T24 (Temenos), IRIS and Unison, and saw how much clarity matters when a customer has a question about a transaction. Today I bring that banking-systems experience to <a href="rollpay.html">payment software</a> and multi-tenant applications where access and data boundaries matter.</p>{cv}<p><a href="usama-cv-index.html">Read my full CV and cover letter →</a></p>
<h3>Education</h3><p>Bachelor of Software Engineering · 2014<br>NED University of Engineering &amp; Technology, Karachi</p><p>2012–2014 · Intermediate Science (Pre-Engineering)<br>2010–2011 · Matriculation (Computer Science)</p><h3>Languages</h3><p>English and Urdu · Native / bilingual<br>Arabic · Professional working proficiency</p><a href="#certificates">Explore my courses and certifications ↓</a></section>


</div>
<section class="wrap block" id="certificates"><h2>Courses &amp; certifications</h2><p>Explore my training by topic. Each title links to the supplied credential or course page.</p><div class="credentials">{certificates}</div></section>
<section class="tint" id="experience"><div class="wrap block"><h2>Experience</h2><div class="timeline">{timeline}</div></div></section>
<section class="wrap block" id="skills"><h2>Engineering &amp; skills</h2><div class="skills">{skills}</div></section>
<section class="tint world"><div class="wrap block"><h2>Working together worldwide</h2><p>I’m open to remote projects across time zones. We’ll agree on a first milestone, share progress in writing and schedule demos when our hours overlap. At handover, we’ll review the code, deployment and any support you need.</p><strong>Languages: English, Arabic and Urdu</strong></div></section>
<div class="wrap block split"><section id="faqs"><h2>Frequently asked questions</h2>{faq}</section><section class="dark" id="contact"><small>Start a project</small><h2>What would you like to build?</h2><p>Hiring for a role? Send the job description, team location and expected start date. For a project, share your goals and timeline.</p><ul class="contact-list"><li><a href="tel:+966510451995">{soc("phone")}+966 510 451995</a></li><li><a href="mailto:{mail}">{soc("mail")}{mail}</a></li><li><span>{soc("pin")}Khobar, Saudi Arabia</span></li><li><span>{soc("globe")}Available for remote work worldwide</span></li></ul><a class="btn gold" href="mailto:{mail}">Email me {arrow}</a><div class="social">{"".join(f'<a href="{u}" aria-label="{n}" rel="me noopener" target="_blank">{soc(k)}</a>' for k,n,u in SOCIALS)}</div></section></div></main>
<nav class="bottom-nav" aria-label="App navigation">
<a href="#home" data-tab="home"><img src="media/globe.svg" alt="" width="20" height="20"><span>Home</span></a>
<a href="#services" data-tab="services"><img src="media/panels-top-left.svg" alt="" width="20" height="20"><span>Services</span></a>
<a href="#projects" data-tab="projects"><img src="media/layers.svg" alt="" width="20" height="20"><span>Projects</span></a>
<a href="#experience" data-tab="experience"><img src="media/gauge.svg" alt="" width="20" height="20"><span>Work</span></a>
<a href="#contact" data-tab="contact"><span class="tab-icon"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg></span><span>Contact</span></a>
</nav>
<footer class="dark"><div class="wrap">{logo.replace('index.html','')}<nav aria-label="Footer">{nav}</nav><div class="actions"><a href="groupskope.html">SaaS development</a><a href="salvo-1968.html">Mobile development</a><a href="digital-dj-tips.html">Payments</a>{cv}</div><div class="social">{"".join(f'<a href="{u}" aria-label="{n}" rel="me noopener" target="_blank">{soc(k)}</a>' for k,n,u in SOCIALS)}</div><p>© 2026 Usama Khan</p></div></footer>'''
profile = {'@type':'Person','name':'Usama Khan','jobTitle':'Full Stack Developer','email':mail,
           'telephone':'+966510451995','knowsLanguage':['English','Urdu','Arabic'],
           'knowsAbout':['React','TypeScript','Node.js','ASP.NET Core','Python','MLOps','Kubernetes','SaaS'],
           'address':{'@type':'PostalAddress','addressLocality':'Khobar','addressCountry':'SA'},
           'sameAs':[u for _,_,u in SOCIALS],
           'alumniOf':{'@type':'CollegeOrUniversity','name':'NED University of Engineering & Technology'},
           'worksFor':{'@type':'Organization','name':'Fandaqah Information Technology'}}
answers = [{'@type':'Question','name':question,'acceptedAnswer':{'@type':'Answer','text':BeautifulSoup(answer,'html.parser').get_text()}} for question,answer in questions]
Path('index.html').write_text(page('Usama Khan | Full Stack Developer & MLOps Engineer | Global Product Portfolio',
    'Explore Usama Khan’s global portfolio of 16 digital products across travel, real estate, education, SaaS, e-commerce and AI, plus five AI automation tools and nine featured case studies.',
    body,{'@graph':[profile,{'@type':'FAQPage','mainEntity':answers},{'@type':'ItemList','name':'Global product portfolio','numberOfItems':len(portfolio_products),'itemListElement':[{'@type':'ListItem','position':i,'name':name,'description':description,**({'url':url} if url else {})} for i,(name,category,description,image,url,evidence) in enumerate(portfolio_products,1)]},{'@type':'ItemList','name':'AI products and automation tools','numberOfItems':len(ai_products),'itemListElement':[{'@type':'ListItem','position':i,'name':name,'description':description} for i,(name,category,description) in enumerate(ai_products,1)]}]} , path=''), encoding='utf8')
