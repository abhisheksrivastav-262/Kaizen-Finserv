from pathlib import Path
from html import escape
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parents[1]
GROUPS = [
    ("Insurance", "Insurance", [
        ("Life Insurance", "life-insurance", "Explore life cover for your family’s financial needs."),
        ("Motor Insurance", "motor-insurance", "Enquire about cover for cars, bikes and commercial vehicles."),
        ("Health Insurance", "health-insurance", "Explore health cover options for individuals and families."),
        ("General Insurance", "general-insurance", "Discuss general Insurance options for your assets and needs."),
        ("Travel Insurance", "travel-insurance", "Ask about travel cover for your upcoming trips."),
        ("Term Plans", "term-plans", "Help protect your family’s financial future with life cover for a chosen term. Explore cover amounts, premiums and policy options to suit your needs."),
        ("Pension Plans", "pension-plans", "Plan ahead for retirement with options designed to provide an income in later years. Enquire about contribution periods, payout choices and annuity terms."),
        ("Guaranteed Return Plans", "guaranteed-return-plans", "Explore savings-oriented insurance plans with benefits specified in the policy. Understand the guaranteed amounts, premium schedule and conditions before choosing."),
        ("Unit Linked Plans", "unit-linked-plans", "Explore life cover combined with market-linked investment options. Fund values can rise or fall with market performance. Review charges, lock-in periods and risks." )]),
    ("Loans", "loans", [
        ("Personal Loan", "personal-loan", "Enquire about personal borrowing options."),
        ("Home Loan", "home-loan", "Explore financing options for your home."),
        ("Business Loan", "business-loan", "Discuss funding options for business needs."),
        ("Property Loan", "property-loan", "Explore property-backed financing enquiries.")]),
    ("Wealth", "Wealth", [
        ("Mutual Funds", "mutual-funds", "Mutual fund enquiries in partnership with NJ Wealth. Investments are subject to market risks.")]),
    ("GST Suvidha Kendra", "gst-suvidha-kendra", [
        ("GST Online Services", "gst-online-services", "Enquire about GST registration, returns and filing, ITR filing, PAN, DSC, banking, utility bill payments and micro ATM services."),
        ("Retail Franchise", "retail-franchise", "Enquire about appointment as a GST Suvidha Kendra retailer in Khurda District.")]),
    ("Safety Solutions", "safety-solutions", [
        ("Kaizen AI Eco Safety Solutions", "ai-eco-safety", "Explore car parking and accident alerts, bike safety, smart doorbells, child and senior safety, mobile SOS and location alerts. Distributor and Retail Franchise enquiries are welcome across Odisha."),
        ("Nek Insan Safety", "nek-insan-safety", "Enquire about Safety Solutions for vehicles, families, belongings and homes.")])
]
ALL = [(name, slug, desc) for _, _, entries in GROUPS for name, slug, desc in entries]
PHONE = '9078443488'
SECOND = '9078925586'
EMAIL = 'kaizenfinservm@gmail.com'

def e(s):
    return escape(s, quote=True)

def header():
    links = ''.join(f'<a href="/{slug}/">{e(name)}</a>' for name, slug, _ in ALL)
    return f'''<div class="topline"><span>Odisha · Khurda District</span><a href="tel:+91{PHONE}">Call +91 {PHONE} ↗</a></div>
    <header class="header"><a class="brand" href="/"><span class="brand-mark">K</span><span><b>Kaizen Finserv</b><small>FINANCIAL &amp; Safety Solutions</small></span></a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="main-nav" aria-label="Open navigation">☰</button>
    <nav id="main-nav" class="nav"><a href="/">Home</a><a href="/about-us/">About</a><details class="nav-dropdown"><summary>Services ⌄</summary><div>{links}</div></details><a href="/contact/">Contact</a><a class="nav-apply" href="/apply-now/">Enquire ↗</a></nav></header>'''

def footer():
    return f'''<footer class="footer"><div class="footer-grid wrap"><div><a class="brand brand-light" href="/"><span class="brand-mark">K</span><span><b>Kaizen Finserv</b><small>FINANCIAL &amp; Safety Solutions</small></span></a><p>Financial Services and Safety Solutions in Odisha.</p></div>
    <div><b class="footer-label">SERVICES</b>{''.join(f'<a href="/{s}/">{e(n)}</a>' for n,s,_ in GROUPS)}</div>
    <div><b class="footer-label">CONTACT</b><a href="tel:+91{PHONE}">+91 {PHONE}</a><a href="https://wa.me/91{SECOND}">WhatsApp +91 {SECOND}</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>Odisha, India</span><span>Khurda District · Bhubaneswar · Angul</span></div>
    <div><b class="footer-label">INFORMATION</b><a href="/about-us/">About us</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy policy</a><a href="/terms-and-conditions/">Terms</a><a href="/disclaimer/">Disclaimer</a></div></div>
    <div class="footer-bottom wrap">© 2026 Kaizen Finserv · Financial products are subject to applicable terms and eligibility.</div></footer>
    <div class="floating-contact" aria-label="Quick contact">
      <a class="float-instagram" href="https://www.instagram.com/akshaya.satapathy.351?avpt=YWh1bm55OXk3aW44" target="_blank" rel="noopener noreferrer" aria-label="Visit Instagram">
        <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="12" cy="12" r="4.3" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="17.7" cy="6.4" r="1.35" fill="currentColor"/></svg><span>Instagram</span>
      </a>
      <a class="float-facebook" href="https://www.facebook.com/share/1F8j1np77S/" target="_blank" rel="noopener noreferrer" aria-label="Visit Facebook">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07c0 6.03 4.39 11.03 10.13 11.93v-8.44H7.08v-3.49h3.05V9.41c0-3.03 1.8-4.7 4.54-4.7 1.31 0 2.69.24 2.69.24v2.97h-1.51c-1.49 0-1.95.93-1.95 1.88v2.27h3.32l-.53 3.49H13.9V24C19.63 23.1 24 18.1 24 12.07z"/></svg><span>Facebook</span>
      </a>
      <a class="float-whatsapp" href="https://wa.me/91{SECOND}" target="_blank" rel="noopener noreferrer" aria-label="Contact on WhatsApp">
        <svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.04 3C9.4 3 4 8.37 4 14.98c0 2.1.55 4.15 1.6 5.96L3.9 27.1l6.32-1.65a12.1 12.1 0 0 0 5.82 1.48h.01C22.68 26.93 28.1 21.56 28.1 14.96 28.1 8.36 22.68 3 16.04 3zm0 21.92a10 10 0 0 1-5.1-1.39l-.37-.22-3.75.98 1-3.64-.24-.38A9.9 9.9 0 0 1 6.05 15c0-5.5 4.48-9.97 10-9.97s10 4.46 10 9.95c0 5.49-4.49 9.94-10.01 9.94zm5.49-7.45c-.3-.15-1.78-.87-2.05-.97-.28-.1-.48-.15-.69.15-.2.3-.78.97-.96 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.47-.89-.79-1.49-1.76-1.66-2.05-.17-.3-.02-.46.13-.61.14-.13.3-.35.44-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.69-1.64-.94-2.24-.25-.59-.5-.5-.69-.51h-.58c-.2 0-.52.07-.8.37-.27.3-1.05 1.02-1.05 2.49 0 1.46 1.08 2.88 1.23 3.08.15.2 2.12 3.22 5.14 4.52.72.31 1.28.5 1.72.64.72.23 1.38.2 1.9.12.58-.09 1.78-.73 2.04-1.43.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg><span>WhatsApp</span>
      </a>
      <a class="float-call" href="tel:+91{PHONE}" aria-label="Call Kaizen Finserv">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.62 10.79a15.1 15.1 0 0 0 6.59 6.59l2.2-2.2a1 1 0 0 1 1.02-.24c1.12.37 2.33.57 3.57.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.61 21 3 13.39 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.24 1.02z"/></svg><span>Call</span>
      </a>
    </div>'''

def shell(title, desc, body):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#073b30"><meta name="description" content="{e(desc)}"><title>{e(title)} | Kaizen Finserv</title><link rel="stylesheet" href="/styles.css"></head><body>{header()}<main>{body}</main>{footer()}<dialog class="enquiry-dialog" aria-labelledby="dialog-title"><div class="dialog-inner"><button class="dialog-close" type="button" aria-label="Close enquiry form">×</button><div class="eyebrow"><i></i> KAIZEN FINSERV</div><h2 id="dialog-title">Service enquiry</h2>{form()}</div></dialog><script src="/site.js"></script></body></html>'''

def service_image(slug):
    if (ROOT / 'assets' / f'{slug}.webp').is_file():
        return f'/assets/{slug}.webp'
    return '/assets/kaizen-clean-5.webp'

def enquiry_button(name):
    return f'<a class="button enquiry-trigger" href="/apply-now/?service={quote(name)}" data-service="{e(name)}">Enquiry ↗</a>'

def cards(entries):
    items = []
    for group, name, slug, desc in entries:
        items.append(f'''<article class="service-card">
          <a class="service-card-image" href="/{slug}/" aria-label="View {e(name)}"><img src="{service_image(slug)}" alt="{e(name)}" loading="lazy" width="800" height="480"></a>
          <div class="service-card-content"><small>{e(group)}</small><h3><a href="/{slug}/">{e(name)}</a></h3><p>{e(desc)}</p>
          {enquiry_button(name)}</div></article>''')
    return '<div class="service-tiles">' + ''.join(items) + '</div>'

def cta():
    return f'''<section class="home-cta"><div class="wrap home-cta-inner"><div><div class="eyebrow light"><i></i> CONTACT KAIZEN FINSERV</div><h2>Let’s discuss your enquiry.</h2><p>Call our team or share your requirements on WhatsApp.</p></div><div><a class="button button-gold" href="/apply-now/">Enquire now ↗</a><a class="cta-phone" href="tel:+91{PHONE}">+91 {PHONE}</a></div></div></section>'''

def home():
    body = f'''<section class="home-hero wrap"><div class="home-copy"><div class="eyebrow"><i></i> KAIZEN FINSERV · ODISHA</div>
    <h1>Financial Services.<br><em>Safety Solutions.</em></h1><p>Explore Insurance, Loans, Mutual Funds and GST Online Services with Kaizen Finserv. Enquire about Distributor and Retail Franchise opportunities across Odisha.</p>
    <div class="hero-actions"><a class="button" href="/apply-now/">Make an enquiry ↗</a><a class="button button-outline" href="tel:+91{PHONE}">Call {PHONE}</a></div>
    <div class="mini-proof"><b>Khurda District</b><span>GST Suvidha Kendra Retailer Appointments</span></div></div>
    <div class="home-visual"><img src="/assets/kaizen-clean-1.webp" alt="Kaizen Finserv services and contact poster" fetchpriority="high"></div></section>
    <section class="intro-band"><div class="wrap intro-inner"><span class="block-kicker">OUR SERVICES</span><p>Insurance, Lending, Wealth, GST Services and Safety Solutions.</p><a href="#services">Explore Services ↗</a></div></section>
    <section class="home-services wrap" id="services"><div class="section-head"><div><div class="eyebrow"><i></i> EXPLORE</div><h2>Our <em>services.</em></h2></div></div>'''
    for group, slug, entries in GROUPS:
        body += f'<div class="group-heading" id="{slug}"><h3>{e(group)}</h3></div>' + cards([(group,*item) for item in entries])
    body += '''</section>
    <section class="feature-section"><div class="wrap feature-grid">
      <div class="feature-image"><img src="/assets/kaizen-clean-3.webp" alt="Kaizen Finserv GST Suvidha Kendra retailer poster" loading="lazy"></div>
      <div><div class="eyebrow"><i></i> KHURDA DISTRICT</div><h2>GST Suvidha Kendra &amp; Retail Franchise</h2>
      <p>Explore online services for individuals and businesses, or enquire about becoming a Retail Franchise partner in Khurda District.</p>
      <ul class="feature-list"><li>GST registration, returns and filing</li><li>ITR filing, PAN and DSC services</li><li>Banking, utility bill payments and micro ATM enquiries</li></ul>
      <a class="button" href="/gst-suvidha-kendra/">Explore GST Services ↗</a> <a class="button button-outline" href="/retail-franchise/">Retail Franchise ↗</a></div>
    </div></section>
    <section class="feature-section safety-feature"><div class="wrap feature-grid">
      <div><div class="eyebrow"><i></i> ACROSS ODISHA</div><h2>Safety Solutions for homes, families and vehicles</h2>
      <p>Explore Kaizen AI Eco Safety Solutions and Nek Insan Safety offerings. Distributor and Retail Franchise enquiries are welcome across Odisha.</p>
      <ul class="feature-list"><li>Car parking and accident alerts</li><li>Bike safety and smart doorbells</li><li>Child and senior safety, mobile SOS and location alerts</li></ul>
      <a class="button" href="/safety-solutions/">Explore Safety Solutions ↗</a></div>
      <div class="feature-image"><img src="/assets/kaizen-clean-5.webp" alt="Kaizen AI Eco Safety Solutions poster" loading="lazy"></div>
    </div></section>
    <section class="home-services wrap"><div class="eyebrow"><i></i> GETTING STARTED</div><h2>How to enquire</h2>
    <div class="steps-grid"><article><b>01</b><h3>Choose a service</h3><p>Browse Insurance, loans, Mutual Funds, GST Services or Safety Solutions.</p></article>
    <article><b>02</b><h3>Share your details</h3><p>Tell us your name, location and what you would like to discuss through WhatsApp.</p></article>
    <article><b>03</b><h3>Discuss next steps</h3><p>Contact our team to understand requirements, availability and applicable terms.</p></article></div>
    <a class="button" href="/apply-now/">Start an enquiry ↗</a></section>
    '''
    body += '''<section class="coverage"><div class="wrap coverage-inner"><span class="coverage-pin">⌖</span><div><div class="block-kicker">SERVICE AREA</div><h2>Across <em>Odisha.</em></h2><p>Safety Solutions Distributor and Retail Franchise enquiries throughout Odisha. GST Suvidha Kendra Retailer Appointments in Khurda District.</p></div><a class="button button-gold" href="/retail-franchise/">Retailer enquiries ↗</a></div></section>
    <section class="home-posters wrap"><div class="section-head"><div><div class="eyebrow"><i></i> KAIZEN FINSERV</div><h2>Service <em>posters.</em></h2></div></div><div class="poster-grid">'''
    for i, label in enumerate(["Financial Services", "Loan Services", "GST Suvidha Kendra", "Financial Services", "AI Eco Safety Solutions", "Vehicle Safety", "Nek Insan Safety"],1):
        body += f'<a class="poster-item" href="/assets/kaizen-clean-{i}.webp" target="_blank" rel="noopener"><img src="/assets/kaizen-clean-{i}.webp" alt="{e(label)}" loading="lazy"><span>{e(label)} ↗</span></a>'
    body += '</div><p class="fineprint">Promotional posters are provided for information. Product terms and eligibility vary. Earnings are not guaranteed.</p></section>' + cta()
    return shell("Financial Services & Safety Solutions in Odisha", "Kaizen Finserv Insurance, loans, Mutual Funds, GST Suvidha Kendra and Safety Solutions in Odisha.", body)

def form(selected=""):
    options = ''.join(f'<option{" selected" if n == selected else ""}>{e(n)}</option>' for n,_,_ in ALL) + '<option>Distributor / Retail Franchise</option>'
    return f'''<form class="enquiry-form"><div class="form-grid"><label>Service<select name="service" required><option value="">Select a service</option>{options}</select></label>
    <label>Full name<input name="name" required autocomplete="name"></label><label>Mobile number<input name="phone" type="tel" pattern="[6-9][0-9]{{9}}" required autocomplete="tel" placeholder="10-digit mobile"></label>
    <label>District / location<input name="location" required></label><label class="wide">Your enquiry<textarea name="message" rows="3"></textarea></label></div>
    <button class="button" type="submit">Continue to WhatsApp ↗</button><p class="form-note">Review your message in WhatsApp before sending to +91 {SECOND}.</p></form>'''

def page(title, lead, body=''):
    return shell(title, lead, f'''<section class="simple-hero wrap"><div class="crumb"><a href="/">Home</a> / {e(title)}</div><div class="eyebrow"><i></i> KAIZEN FINSERV</div><h1>{e(title)}</h1><p>{e(lead)}</p></section><div class="wrap page-content">{body}</div>''')

# Capitalize visible words while preserving email addresses, entities and abbreviations.
def capitalize_service_names(document):
    token = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|&(?:[A-Za-z]+|#\d+|#x[\da-fA-F]+);|(?<![\w’'])[A-Za-z][A-Za-z0-9]*")
    def capitalize_word(match):
        word = match.group()
        if '@' in word or word.startswith('&'):
            return word
        return word[0].upper() + word[1:]
    parts = re.split(r'(<[^>]*>)', document)
    return ''.join(part if part.startswith('<') else token.sub(capitalize_word, part) for part in parts)

PLAN_DETAILS = {
    "term-plans": [
        ("Family Protection", "Choose a cover amount and policy term based on your family’s financial responsibilities."),
        ("Flexible Choices", "Explore available premium payment options and optional riders. Benefits depend on the insurer and policy terms.")],
    "pension-plans": [
        ("Retirement Planning", "Build a plan around your desired retirement age and future income needs."),
        ("Payout Options", "Discuss available annuity and payout choices, including their conditions and costs.")],
    "guaranteed-return-plans": [
        ("Planned Benefits", "Review the guaranteed benefits stated in the policy and the conditions for receiving them."),
        ("Long-Term Savings", "Compare premium commitments, maturity benefits and surrender terms before deciding.")],
    "unit-linked-plans": [
        ("Cover And Investment", "Explore policies that combine life cover with investment in selected funds."),
        ("Market-Linked Growth", "Fund values fluctuate with market performance. Review fund choices, charges and the lock-in period. Returns are not guaranteed.")]
}

def main():
    (ROOT/'index.html').write_text(capitalize_service_names(home()))
    for name, slug, desc in ALL:
        body = f'<section class="service-detail"><img src="{service_image(slug)}" alt="{e(name)}"><div><h2>Enquire about {e(name)}</h2><p>{e(desc)}</p>{enquiry_button(name)}</div></section>'
        if slug in PLAN_DETAILS:
            details = ''.join(f'<article><h3>{e(title)}</h3><p>{e(text)}</p></article>' for title, text in PLAN_DETAILS[slug])
            body = f'<section class="service-detail"><img src="{service_image(slug)}" alt="{e(name)}"><div><h2>{e(name)}</h2><p>{e(desc)}</p>{enquiry_button(name)}</div></section><section class="plan-details"><h2>Plan Highlights</h2><div class="steps-grid">{details}</div><p>Benefits, Eligibility And Costs Depend On The Insurer’s Policy Terms. Review The Policy Documents Before Applying.</p></section>'
        write(slug, page(name, desc, body))
    for group, slug, entries in GROUPS:
        write(slug, page(group, f'Explore {group} services from Kaizen Finserv.', cards([(group,*item) for item in entries]) + cta()))
    for slug, title, lead in [
        ('about-us','About Kaizen Finserv','Kaizen Finserv offers Financial Services, GST Online Services and Safety Solutions in Odisha.'),
        ('contact','Contact us',f'Call +91 {PHONE}, WhatsApp +91 {SECOND}, or email {EMAIL} for service and franchise enquiries.'),
        ('apply-now','Make an enquiry','Choose a service and share your requirements with our team.'),
        ('faq','Frequently asked questions','Find answers about Kaizen Finserv services.'),
        ('privacy-policy','Privacy policy','Enquiry details are shared with our team when you choose to send your WhatsApp message. Please avoid sharing sensitive documents or passwords.'),
        ('terms-and-conditions','Terms and conditions','Services are subject to applicable eligibility, provider terms and availability.'),
        ('disclaimer','Disclaimer','Loan approval and Insurance cover depend on provider assessment and terms. Mutual fund investments are subject to market risks. Read all relevant documents before investing.')]:
        extra = f'<section class="apply-page-form">{form()}</section>' if slug in ('contact','apply-now') else ''
        if slug == 'contact':
            extra = f'<p><a href="mailto:{EMAIL}">Email {EMAIL}</a></p>' + extra
        if slug == 'faq':
            extra = '<div class="faq-list"><details><summary>Where can I enquire about a franchise?</summary><p>Distributor and Retail Franchise enquiries are welcome across Odisha. GST Retailer Appointments focus on Khurda District.</p></details><details><summary>Is loan approval guaranteed?</summary><p>Approval depends on the lender’s assessment and terms.</p></details></div>'
        if slug == 'about-us':
            extra = cards([(g,n,s,d) for g,_,entries in GROUPS for n,s,d in entries])
        write(slug, page(title, lead, extra))
    # Retire pages for products no longer offered and direct old URLs to the current homepage.
    for slug in ['car-loan','cheque-based-loan','loan-against-property','mudra-loan','private-funding']:
        write(slug, '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"></head><body><a href="/">Visit Kaizen Finserv</a></body></html>')

def write(slug, content):
    directory = ROOT / slug
    directory.mkdir(exist_ok=True)
    (directory/'index.html').write_text(capitalize_service_names(content))

if __name__ == '__main__':
    main()
