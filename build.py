from pathlib import Path
from html import escape

out = Path("dist")
uber = "https://www.ubereats.com/lk/store/chantilly-desserts-dehiwala/3pdT8ieaTeSPtUZQQLAUqQ"
ig = "https://www.instagram.com/chantilly_desserts"
pages = [("Home", "/"), ("Desserts", "/desserts/"), ("Dessert Carts", "/dessert-carts/"), ("Weddings", "/weddings/"), ("Contact", "/contact/")]
posts = [
    ("p/DcGd6vujTyU", "Wedding dessert experiences"),
    ("reel/DVsgWfljGqQ", "Inside the live knafeh cart"),
    ("reel/DUhzpgXiBo7", "Chantilly serving guests"),
    ("p/DfpchBEDkWu", "A celebration cake topped with strawberries"),
    ("reel/DfCn0nqTi5p", "Dessert cups topped with pistachios"),
    ("reel/DdgFCH8Omxk", "A chocolate-filled dessert"),
    ("reel/DddhMqqusOP", "Cream, chocolate and cake layers"),
    ("reel/Dciyq1EtMbE", "A dessert tray at a celebration"),
    ("reel/DcXbwEjIfxW", "Dessert cups at the counter"),
    ("reel/Db-3VsfNmOo", "A plated dessert"),
    ("reel/Db-NaFtuFqk", "Guests at a Chantilly dessert cart"),
    ("p/Db8KsNbDdZw", "Chantilly’s dessert weekend"),
]

def image(n, eager=False):
    if n is None:
        return ""
    loading = ' fetchpriority="high"' if eager else ' loading="lazy"'
    if isinstance(n, tuple):
        filename, alt = n
        return f'<img src="/assets/{escape(filename)}.webp" alt="{escape(alt)}"{loading}>'
    return f'<img src="/assets/chantilly-{n}.webp" alt="{posts[n-1][1]}"{loading}>'

def button(label, url, style=""):
    return f'<a class="button {style}" href="{escape(url)}">{escape(label)}</a>'

def lead(topic):
    return f"/contact/?interest={topic}#enquiry"

def hero(label, title, accent, desc, n, actions, style=""):
    classes = " ".join(filter(None, ("hero sub", "text-hero" if n is None else "", style)))
    return f'''<section class="{classes}">{image(n, True)}
    <div class="hero-copy"><p class="eyebrow">{label}</p><h1>{title}<br><em>{accent}</em></h1><p>{desc}</p>
    <div class="actions">{actions}</div></div></section>'''

def section_head(kicker, title, desc=""):
    return f'<header class="section-head"><p class="eyebrow">{kicker}</p><h2>{title}</h2>{f"<p>{desc}</p>" if desc else ""}</header>'

def feature(n, kicker, title, copy, label, url, style=""):
    return f'''<section class="feature {style}{" text-feature" if n is None else ""}">{image(n)}<div class="feature-copy">
    <p class="eyebrow">{kicker}</p><h2>{title}</h2><p>{copy}</p>{button(label, url)}</div></section>'''

def cards(items):
    return '<div class="cards">' + ''.join(
        f'<article class="card">{image(n)}<div><h3>{title}</h3><p>{copy}</p>{button(label, link, "outline")}</div></article>'
        for n, title, copy, label, link in items
    ) + '</div>'

def gallery(numbers):
    return '<div class="gallery">' + ''.join(
        f'<figure>{image(n)}</figure>' if posts[n-1][0].startswith("reel/") else
        f'<a href="{ig}/{posts[n-1][0]}/" target="_blank" rel="noopener">{image(n)}<span>View post</span></a>'
        for n in numbers
    ) + '</div>'

def instagram_photos(items):
    return '<div class="photo-grid">' + ''.join(
        f'<figure><img src="/assets/instagram-{key}.webp" alt="{caption}" loading="lazy"></figure>'
        for key, caption in items
    ) + '</div>'

def reels(numbers):
    return '<div class="reel-grid">' + ''.join(
        f'<figure><figcaption id="reel-title-{n}">{posts[n-1][1]}</figcaption>'
        f'<video data-src="/assets/reel-{n}.mp4" poster="/assets/reel-{n}.webp" aria-labelledby="reel-title-{n}" '
        f'muted loop playsinline preload="none" disablepictureinpicture></video></figure>'
        for n in numbers
    ) + '</div>'

def video_hero(label, title, accent, copy, actions, numbers):
    return f'''<section class="video-hero">
    <div class="video-hero-copy">
    <p class="eyebrow">{label}</p>
    <h1>{title}<br><em>{accent}</em></h1>
    <p>{copy}</p>
    <div class="actions">{actions}</div>
    </div>
    {reels(numbers)}
    </section>'''

def save(title, route, desc, body):
    nav = ''.join(f'<a href="{url}"{ " aria-current=page" if url == route else ""}>{name}</a>' for name, url in pages)
    footer_nav = ''.join(f'<a href="{url}">{name}</a>' for name, url in pages[1:])
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Chantilly Desserts</title><meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#2a1912"><link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css"><script src="/assets/site.js" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="nav-inner"><a href="/" class="brand">Chantilly<span>DESSERTS</span></a>
<nav aria-label="Main">{nav}</nav>{button("Order now", "/contact/#enquiry")}</div></header>
<main id="main">{body}</main>
<footer><div class="footer-grid"><div><a href="/" class="brand">Chantilly<span>DESSERTS</span></a><p>Cheesecakes, dessert carts and wedding favors.<br>Halal desserts in Colombo, Sri Lanka.</p></div>
<div><h2>Explore</h2>{footer_nav}</div><div><h2>Order &amp; follow</h2><a href="https://wa.me/94742053520">WhatsApp</a><a href="{uber}">Uber Eats</a><a href="{ig}/">Instagram</a></div></div>
<div class="footer-end">© 2026 Chantilly Desserts <span>Colombo, Sri Lanka</span></div></footer>
</body></html>'''
    dest = out / route.strip("/") / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html)

save("Halal desserts in Colombo", "/", "Cheesecakes, knafeh, interactive dessert carts and wedding favors in Colombo.", f'''
<div class="notice">Planning a wedding or celebration? <a href="/weddings/">Explore our wedding desserts</a></div>
{video_hero("COLOMBO, SRI LANKA · HALAL DESSERTS", "Not your average", "dessert.", "Cheesecakes, golden knafeh and live dessert carts for celebrations across Colombo.", button("Explore desserts", "/desserts/") + button("Order on Uber Eats", uber, "light"), [5, 7, 10])}
<ul class="highlights"><li>Halal desserts</li><li>Interactive dessert carts</li><li>Wedding favors</li><li>Order on WhatsApp</li></ul>
<section class="wrap collection">{section_head("THE CHANTILLY MENU", "What are you craving?", "From cheesecake jars to knafeh for the table.")}
{cards([(5,"Cheesecakes & desserts","Explore jars, cakes and treats to share.","See desserts","/desserts/"),(("live-knafeh-closeup","Knafeh squares finished with pistachios and rose petals"),"Live Knafeh Cart","Bring a live dessert cart to your celebration.","Explore carts","/dessert-carts/"),(8,"Wedding favors","Give your guests something sweet to take home.","Explore weddings","/weddings/")])}</section>
{feature(("chantilly-11","Close-up of a knafeh slice topped with pistachios and rose petals"),"DESSERT CARTS","A dessert worth gathering around.","Give guests a front-row seat as dessert is served. Tell us about your venue, date and guest count to plan a cart for your celebration.","Plan a dessert cart",lead("Dessert+Carts"),"dark")}
<section class="wrap moments">{section_head("FROM OUR INSTAGRAM","A closer look at Chantilly","See the cakes, carts and celebrations behind the menu.")}{gallery([4,7,9,6,10,12])}<div class="actions">{button("Follow @chantilly_desserts",ig+"/","outline")}</div></section>
<section class="closing"><h2>Something sweet for your plans?</h2><div class="actions">{button("Enquire on WhatsApp","/contact/#enquiry")}{button("Order on Uber Eats",uber,"outline")}</div></section>''')

save("Desserts", "/desserts/", "Explore Chantilly’s knafeh, cheesecake jars, brownies and more.", f'''
{video_hero("THE DESSERT MENU","Something sweet","for every craving.","Cheesecakes, knafeh, milk cakes and more from Chantilly Desserts in Dehiwala.",button("See today’s Uber Eats menu",uber),[6,9])}
<section class="wrap">{section_head("THE MENU","Chantilly favorites","See Uber Eats for current prices and availability.")}
{cards([
    (("menu-knafeh","Golden knafeh topped with pistachios"),"Knafeh","Golden pastry with a soft, melting cheese filling.","Enquire",lead("Knafeh")),
    (("menu-cheesecake","Passionfruit cheesecake jars topped with passionfruit pulp"),"Passionfruit Cheesecake Jar","Creamy cheesecake with a bright passionfruit finish.","Enquire",lead("Cheesecake")),
    (("menu-brownie","Brownie Mess topped with chocolate sauce and almonds"),"Brownie Mess","Fudgy brownies with Biscoff, chocolate sauce and toasted almonds.","Enquire",lead("Dessert+Order")),
    (("menu-tres-leches","Levantine Tres Leches topped with cream and pistachios"),"Levantine Tres Leches","Soft sponge in chilled milk with cardamom and blossom notes.","Enquire",lead("Dessert+Order")),
    (("instagram-4-1","Chocolate celebration cake topped with strawberries"),"Celebration Cakes","Ask about cakes for your next celebration.","Enquire",lead("Celebration+Cake")),
    (("menu-sorbet","Chantilly’s tamarind sorbet"),"Tamarind Sorbet","A sweet-tart sorbet made with tamarind pulp.","See Uber Eats",uber)
])}
</section>''')

save("Dessert Carts", "/dessert-carts/", "Book an interactive Chantilly dessert cart for an event in Colombo.", f'''
{hero("LIVE DESSERT SERVICE","Live knafeh","at your celebration.","An interactive dessert cart for weddings, parties and events in Colombo.",("live-knafeh-cart","Chantilly’s white dessert cart set up to serve knafeh"),button("Enquire about a cart",lead("Dessert+Carts")),"cart-hero")}
{feature(None,"FOR YOUR EVENT","Dessert, served in front of your guests.","Share the date, venue and guest count. We’ll discuss what to serve and how the cart can fit your event.","Check your date",lead("Dessert+Carts"))}
<section class="wrap media-section">{section_head("FROM INSTAGRAM","See the carts in action")}
{instagram_photos([("1-1","Chantilly’s build-your-own cheesecake cart"),("1-3","Chantilly’s coffee and cookie cart")])}
{reels([2,3])}</section>
''')

save("Weddings", "/weddings/", "Plan your Chantilly wedding desserts, favors and live dessert cart.", f'''
{hero("WEDDINGS & FAVORS","A sweet finish","to your wedding.","Live dessert carts and wedding favors for your guests.",None,button("Enquire about your wedding",lead("Wedding+Favors")))}
{feature(1,"FOR THE RECEPTION","Dessert at the table or to take home.","Ask us about live cart service, dessert cups and favors. Share your date, venue and guest count so we can discuss options for your reception.","Plan wedding desserts",lead("Wedding+Favors"))}
<section class="wrap media-section">{section_head("FROM INSTAGRAM","Wedding dessert details")}
{instagram_photos([("1-4","Chantilly’s dessert tables for weddings"),("1-5","Individual desserts arranged for guests"),("1-6","Chantilly’s wedding dessert carousel closing slide")])}
{reels([8,11])}</section>
''')

save("Contact & Orders", "/contact/", "Order desserts or enquire about a Chantilly dessert cart or wedding favors on WhatsApp.", f'''
<section class="wrap contact" id="enquiry"><div><p class="eyebrow">ORDERS &amp; EVENTS</p><h1>Let’s talk <em>dessert.</em></h1>
<p>Tell us what you’re planning and we’ll open a prefilled WhatsApp message for you to review and send.</p>
{button("Order on Uber Eats",uber,"outline")}<p><a href="https://wa.me/94742053520">+94 74 205 3520</a><br>Colombo, Sri Lanka</p></div>
<form id="lead-form" action="https://wa.me/94742053520">
<h2>Send an enquiry</h2>
<label>Your name<input name="name" autocomplete="name" required maxlength="100"></label>
<label>What are you interested in?<select name="interest" required><option value="">Choose an option</option>
<option>Dessert Order</option><option>Cheesecake</option><option>Knafeh</option><option>Celebration Cake</option><option>Dessert Carts</option><option>Wedding Favors</option></select></label>
<div class="fields"><label>Date, if known<input name="date" type="date"></label><label>Quantity or guest count<input name="quantity" type="number" min="1" max="100000"></label></div>
<label>Delivery area or venue<input name="location" maxlength="200"></label>
<label>Anything else?<textarea name="details" rows="3" maxlength="1500"></textarea></label>
<button class="button" type="submit">Continue to WhatsApp</button>
<noscript><p>Enable JavaScript to prefill your enquiry, or <a href="https://wa.me/94742053520">open WhatsApp directly</a>.</p></noscript>
</form></section>''')
