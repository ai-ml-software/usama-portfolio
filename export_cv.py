from playwright.sync_api import sync_playwright
from build import source, projects, names, domains, escape, mail, soc, SOCIALS, OFFLINE

def ico(name):
    return soc(name).replace('<svg ','<svg width="10" height="10" style="vertical-align:-1px;color:#064d37" ',1)

def link(url, label):
    return f'<a href="{escape(url)}">{escape(label)}</a>'

employment = ''.join(f'<h3>{entry.h3.get_text(" ",strip=True)}</h3><b>{entry.h4.text}</b>{entry.ul}' for entry in source.select('.timeline-item'))
skills = ''.join(f'<p><strong>{escape(item.h4.text)}</strong> · {escape(item.p.text)}</p>' for item in source.select('.skill-card'))
portfolio = ''
for slug,name,kind,role,dates,domain,summary,*rest in projects:
    extra = ' / '+link('https://play.google.com/store/apps/details?id=com.salvoapp','Google Play') if slug=='salvo-1968' else ''
    portfolio += f'<h3>{link("https://"+domain,name)}{extra} · {escape(role)} · {dates}</h3>{summary}'
directory = ''.join(f'<li>{escape(name)} (no longer online)</li>' if domain in OFFLINE else f'<li>{link("https://"+domain,name)}</li>' for domain,name in zip(domains,names))
courses = ''
for group in source.select('.accordion > div'):
    courses += f'<div><h3>{escape(group.button.contents[0].strip())}</h3>'
    for item in group.select('li'):
        label = item.get_text(' ',strip=True).split(' – ')[0]
        courses += f'<p>{link(item.a["href"],label)}</p>' if item.a else f'<p>{escape(label)}</p>'
    courses += '</div>'

document = '''<!doctype html><meta charset="utf-8"><title>Usama Khan | Full Stack Developer &amp; MLOps Engineer</title>
<style>
@page{size:A4;margin:15mm 16mm}body{margin:0;font:10pt/1.32 Arial;color:#263e38}
section+section{break-before:page}h1,h2,h3,strong{color:#064d37}h1{font-size:27pt;margin:0}h2{font-size:17pt;border-bottom:2px solid #e6ae27;padding-bottom:5pt;margin:12pt 0 7pt}h3{font-size:11pt;margin:9pt 0 2pt}p{margin:5pt 0}ul{padding-left:14pt;margin:3pt 0}li{margin-bottom:2pt}a{color:#00654b;text-underline-offset:2px}
header{color:#00654b;letter-spacing:1pt;font-weight:bold;font-size:9pt}b{font-size:9pt}.columns{columns:2;column-gap:22pt}.columns div{break-inside:avoid}.columns p{margin:0;padding:3pt 0;font-size:9.6pt}.columns h3{margin-top:0;padding-top:10pt}.history{font-size:9.6pt}
.history,section:nth-of-type(2){line-height:1.21}section h3{margin-top:6pt}section p{margin:4pt 0}.history li{margin-bottom:1pt}
</style>''' + f'''
<section class="history"><h1>Usama Khan</h1><strong>Full Stack Developer · MLOps &amp; AI/ML Engineer</strong>
<p>Riyadh &amp; Karachi · {link('mailto:'+mail,mail)} · {link('tel:+966510451995','+966 510 451995')}</p>
<p>10+ years of professional experience spanning web and mobile engineering, SaaS and banking. I develop React and Next.js interfaces, build APIs with Node.js, Go and ASP.NET Core, and automate deployments on AWS and Azure.</p>
<h2>Professional experience</h2>{employment}</section>
<section><header>USAMA KHAN &nbsp; / &nbsp; 02</header><h2>Technical skills</h2>{skills}
<h2>Education &amp; languages</h2><p><strong>Bachelor of Software Engineering</strong> · NED University of Engineering &amp; Technology, Karachi · 2014</p>
<p>Intermediate Science (Pre-Engineering) · 2012–2014 &nbsp; / &nbsp; Matriculation (Computer Science) · 2010–2011</p>
<p>English and Urdu · Native / bilingual &nbsp; / &nbsp; Arabic · Professional working</p>
<h2>Selected projects</h2>{portfolio}</section>
<section><header>USAMA KHAN &nbsp; / &nbsp; 03</header><h2>Courses &amp; certifications</h2><p>Select a title to open its credential or course page.</p><div class="columns">{courses}</div></section>
<section><header>USAMA KHAN &nbsp; / &nbsp; 04</header><h2>Website portfolio</h2><p>Select a project name to visit the website.</p><ul>{directory}</ul>
<h2>Fandaqah · Hotel management</h2><p>Full Stack Developer · August 2023 – Present · Riyadh, Saudi Arabia</p><p>{' &nbsp; / &nbsp; '.join(link('https://'+domain,domain) for domain in domains[17:])}</p>
<h2>Contact</h2><p>{ico('mail')} Email: {link('mailto:'+mail,mail)} · {ico('phone')} Phone: {link('tel:+966510451995','+966 510 451995')} · {ico('pin')} Khobar, Saudi Arabia</p><p>{' · '.join(ico(k)+' '+n+': '+link(u,u.replace('https://','').replace('www.','').rstrip('/')) for k,n,u in SOCIALS)}</p></section>'''
with sync_playwright() as driver:
    browser = driver.chromium.launch(channel='chrome')
    page = browser.new_page()
    page.set_content(document)
    page.pdf(path='Usama-Khan-CV.pdf',prefer_css_page_size=True,tagged=True)
    browser.close()
