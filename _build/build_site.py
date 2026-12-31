"""Generates every page of southby.app from one template so headers and footers stay identical."""
import os
import sys

sys.dont_write_bytecode = True  # no __pycache__ folder in the repo
import feature_icons

# The repository root (this script lives in _build/). Run: python3 _build/build_site.py
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = 22  # bump whenever style.css or icons change, so browsers fetch the new files
TAGLINE = "Made in Swindon, fuelled by tea · © 2026 Michael Southby"
ICON_CREDIT = 'Feature icons based on <a href="https://lucide.dev">Lucide</a> (ISC licence). '

APPLE_TM = ("Apple, Apple Watch, iPad, iPhone and Siri are trademarks of Apple Inc., registered in the U.S. and other "
            "countries and regions. App Store is a service mark of Apple Inc.")


def page(path, title, description, body, extra_footer="", app=None):
    # Small tab icon: plain "s" for the studio, or the app's own icon on its page.
    # Large Home Screen / bookmark icon: "s." for the studio, or the app's icon.
    if app:
        icons = (f'<link rel="icon" href="/assets/icons/{app}.svg?v={VERSION}" type="image/svg+xml">\n'
                 f'  <link rel="apple-touch-icon" href="/assets/icons/{app}-touch.png?v={VERSION}">')
    else:
        icons = (f'<link rel="icon" href="/assets/favicon.svg?v={VERSION}" type="image/svg+xml">\n'
                 f'  <link rel="icon" href="/assets/favicon-32.png?v={VERSION}" type="image/png" sizes="32x32">\n'
                 f'  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v={VERSION}">')
    html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="color-scheme" content="light dark">
  <link rel="stylesheet" href="/assets/style.css?v={VERSION}">
  {icons}
  <meta name="apple-mobile-web-app-title" content="southby.app">
</head>
<body>
  <header class="nav">
    <div class="wrap">
      <a class="brand" href="/">southby<span>.app</span></a>
{apps_menu()}
    </div>
  </header>

{body}

  <footer>
    <div class="wrap">
      <span class="tagline"><span>Made in Swindon, fuelled by tea</span><span class="sep"> · </span><span>© 2026 Michael Southby</span></span>
      <nav>
        <a href="/about/">About</a>
        <a href="/support/">Support</a>
        <a href="/privacy/">Privacy</a>
      </nav>
      <p class="legal">{extra_footer}{ICON_CREDIT}{APPLE_TM}</p>
    </div>
  </footer>
  <script>
    // Close the Apps menu when you tap elsewhere or press Escape.
    (function () {{
      var menu = document.querySelector(".apps-menu");
      if (!menu) return;
      document.addEventListener("click", function (e) {{ if (!menu.contains(e.target)) menu.open = false; }});
      document.addEventListener("keydown", function (e) {{ if (e.key === "Escape") menu.open = false; }});
    }})();
  </script>
</body>
</html>
"""
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(html)


# Where each app is: fill these in as builds go out. Empty means "Coming soon".
#   store:          version live on the App Store, e.g. "1.0.12" (and store_url, its App Store link)
#   testflight:     version in TestFlight, e.g. "2.0.1" (and testflight_url, the public link if there is
#                   one; without it, "Request access" emails support)
RELEASES = {
    "afon":      {"store": None, "store_url": None, "testflight": "1.8.5", "testflight_url": None},
    "concourse": {"store": None, "store_url": None, "testflight": "1.1.2", "testflight_url": None},
    "settee":    {"store": "1.14.5", "store_url": "https://apps.apple.com/app/id6835414713", "testflight": None, "testflight_url": None},
    "lineside":  {"store": None, "store_url": None, "testflight": "1.1.1", "testflight_url": None},
    "kerbside":  {"store": None, "store_url": None, "testflight": None, "testflight_url": None},
    "interchange": {"store": None, "store_url": None, "testflight": "1.0.2", "testflight_url": None},
    "glovebox":  {"store": None, "store_url": None, "testflight": None, "testflight_url": None},
    "flurry":    {"store": None, "store_url": None, "testflight": "1.8.0", "testflight_url": None},
}

APP_NAMES = {"afon": "Afon", "concourse": "Concourse", "settee": "Settee", "lineside": "Lineside", "kerbside": "Kerbside", "interchange": "Interchange", "glovebox": "Glovebox", "flurry": "Flurry"}

# The order apps appear in the menu and on the home page: furthest along first.
APP_ORDER = ["afon", "concourse", "settee", "lineside", "interchange", "kerbside", "glovebox", "flurry"]

# The large card at the top of the home page is a carousel of every app that's in TestFlight or on
# the App Store, in APP_ORDER, moving on every 10 seconds; each visit starts on the next one. FEATURED is the one shown first (and to anyone
# without JavaScript). Apps join the rotation automatically once RELEASES gives them a version.
FEATURED = "afon"

# One line about each app, for the home page.
APP_BLURBS = {
    "afon": "River levels and flood warnings for the places you care about, explained in plain English.",
    "concourse": "Live UK train times, beautifully simple. Departures, arrivals and your regular journeys at a glance.",
    "settee": "A beautiful remote for Kodi. Browse your library, pick up where you left off and control playback, all from the sofa.",
    "lineside": "Railtours, light engines and railway specials, live. Know what's running today and when it's coming past.",
    "interchange": "London's Tube, trains and buses, live, with step-free first. Concourse's companion for London.",
    "kerbside": "Bus times with where your bus really is. Starting in Swindon, Wiltshire and Gloucestershire, then the rest of England.",
    "glovebox": "MOT, tax and recalls for your vehicles, with reminders before anything runs out.",
    "flurry": "Where it's snowing in the UK right now, and the Met Office's chance of snow where you are.",
}


def qa(q, a):
    return f"""      <details>
        <summary>{q}</summary>
        <p>{a}</p>
      </details>"""


def faq_lines(app):
    return "\n".join(qa(q, a) for q, a in FAQS[app])


# Questions and answers for each app: shown on its own page and on the Support page.
FAQS = {
    'afon': [
        ("Where does Afon's data come from?",
         "River levels and flood warnings come from the Environment Agency's public real-time flood-monitoring service and, in Wales, from Natural Resources Wales. Afon contains public sector information licensed under the Open Government Licence v3.0, including Natural Resources Wales information © Natural Resources Wales and Database Right. Rain forecasts come from Apple Weather. With Afon+, storm overflow data comes from Anglian Water, Northumbrian Water, Severn Trent Water, South West Water, Southern Water, Thames Water, United Utilities, Wessex Water and Yorkshire Water, each licensed under <a href='https://creativecommons.org/licenses/by/4.0/'>CC BY 4.0</a>; Afon simplifies the statuses and tidies river names. Bathing water quality and tide gauge readings come from the Environment Agency."),
        ('Is Afon free?',
         "Yes. Flood warnings, river levels, the map, charts, rain forecasts and two saved rivers are free, and always will be. Afon+ is £1.99 a month or £14.99 a year, with a free week to try it, for people who want more: alerts at a level you choose, unlimited saved rivers, storm overflows and bathing water, the tide nearby, 21 days of history and widgets. It's shared with your family, and you can cancel at any time."),
        ('Is Afon an official flood warning service?',
         "No. Afon presents official data, but it can be delayed or unavailable. Always follow official advice. Check GOV.UK Check for flooding or Natural Resources Wales's flood warnings, sign up to their free flood warning services, or call Floodline on 0345 988 1188. If life is at risk, call 999."),
        ('How do flood warning notifications work?',
         'When you turn them on, Afon works out on your iPhone or iPad which Environment Agency and Natural Resources Wales flood warning areas are near your places, and sends my server only those area codes and an Apple push code for your iPhone. When the Environment Agency or Natural Resources Wales issues, changes or lifts a warning in one of those areas, you get a notification. Your location is never sent. Turn them off at any time in Afon or in iOS Settings.'),
        ('Which areas does Afon cover?',
         'England and Wales, using data from the Environment Agency and Natural Resources Wales.'),
        ('Why is a reading missing or out of date?',
         "Monitoring stations sometimes go offline for maintenance or report late. Afon shows the time of each station's last reading, marks it as delayed after 6 hours and offline after 7 days, and greys it out on the map. These are problems at the station, not with Afon, and the agency that runs it is usually already fixing them."),
        ('Why does Afon ask for my location?',
         'So it can show the stations and warnings nearest to you. Your location is only used on your device and is never sent to me: Afon only ever asks my server about specific gauges. You can say no and choose a home place in Settings instead.'),
    ],
    'concourse': [
        ("Where does Concourse's information come from?",
         "Live train times come from National Rail's real-time data services, the same source used by station departure boards."),
        ('Why is a train showing differently from the station board?',
         "Information can change quickly during disruption. Concourse refreshes regularly, but if in doubt, follow the station's own boards and announcements."),
        ('Why does Concourse ask for my location?',
         'To show your nearest stations, and to open the Live Map round you. Your location is only used on your device and is never sent to me. You can say no and search for stations instead.'),
        ("Is the Live Map showing where trains really are?",
         "It shows where the railway's signalling and stations last reported each train. Between reports, the train's place is estimated from its timetable, and it's never shown past a station it hasn't been reported at. When you tap a train, the last report in words is always a real one."),
        ('Can I buy tickets in Concourse?',
         'No. Concourse is for live times and journeys, not tickets.'),
        ('Can I see trains that have already left?',
         "Yes. Open Earlier trains at the top of a station's board or journey to see the last hour, including when each train actually left."),
        ('Where do station facilities come from?',
         "From National Rail's station information. Tap ⓘ on any station's board to see facilities, step-free access and help points. If something looks wrong, check with the station before you travel."),
    ],
    'settee': [
        ('How do I connect Settee to Kodi?',
         "In Kodi, go to Settings → Services → Control and turn on 'Allow remote control via HTTP'. Make sure your iPhone or iPad and Kodi are on the same Wi-Fi, then open Settee and it should find Kodi automatically."),
        ('Why does Settee ask for local network access?',
         "iOS asks before any app talks to devices on your home network. Settee needs this to find and control Kodi. It doesn't talk to anything else."),
        ("Settee can't find my Kodi. What can I try?",
         'Check that remote control via HTTP is enabled in Kodi, that both devices are on the same network, and that local network access is allowed for Settee in Settings → Privacy &amp; Security → Local Network. You can also add Kodi manually by its address.'),
        ('Can I try Settee without Kodi?',
         "Yes. On the Find Kodi screen, tap Try Without Kodi for a pretend Kodi with a library of short open films by Blender Studio. Nothing plays on a TV, nothing is sent anywhere, and you can leave the demo in Settings."),
        ('What does Settee+ add?',
         "The remote and your library are free, always. Settee+ adds Up Next, the sleep timer (by tap or by voice), what's playing on the Lock Screen and in the Dynamic Island, and the iPad layout with your library beside the remote. It's £1.99 once, not a subscription, and you can try it free for 7 days."),
        ('Is Settee made by the Kodi team?',
         "No. Settee is an independent app and isn't affiliated with or endorsed by the Kodi project or the XBMC Foundation. Kodi® is a registered trademark of the XBMC Foundation."),
    ],
    'lineside': [
        ("Where does Lineside's information come from?",
         "From Network Rail's open data, through the Rail Data Marketplace: the published timetable, plans added at short notice, and live train movements. It's the same information the railway runs on, but specials can still change or be cancelled at short notice."),
        ("Why can't I see which locomotive is on a train?",
         "It isn't published in Network Rail's open data. The timetable says a train is loco-hauled, but not which locomotive, or whether it's steam or diesel. Lineside won't guess."),
        ("Why isn't a train I know about showing?",
         "Check the train types you've chosen: test trains and freight specials are off to start with. Some specials are only planned a day or two ahead, and a few are never published in open data."),
        ("Is the live map showing where trains really are?",
         "It shows where Network Rail last reported each train, from its signalling and train movements. Between reports the train moves on at its timetable's pace: it's drawn softer and marked as estimated, and it's never shown past the next place it hasn't been reported at. The times and places in words are always real reports. On quiet lines, reports can be a long way apart."),
        ('How does Lineside know which station is nearest me?',
         "Your iPhone or iPad works it out from each train's route. Your location is never sent to me. You can say no to location and still see every train."),
        ('Where can I watch from?',
         'Stations, public footpaths and bridges. Never go onto the railway or trespass on railway land, and follow any instructions from railway staff.'),
    ],
    'glovebox': [
        ("Where does Glovebox's information come from?",
         "MOT history and safety recalls come from the DVSA (Driver and Vehicle Standards Agency), and tax from the DVLA (Driver and Vehicle Licensing Agency). Glovebox contains public sector information licensed under the Open Government Licence v3.0. It isn't affiliated with either agency."),
        ('Which vehicles does Glovebox cover?',
         "Vehicles registered in Great Britain (England, Scotland and Wales). Vehicles registered in Northern Ireland have their MOT records kept separately, so Glovebox can't show them."),
        ('Is Glovebox free?',
         'Yes, for two vehicles, with their MOT, tax, recalls, history and reminders. Glovebox+, a monthly or yearly subscription, adds as many vehicles as you like, Buying Check for any vehicle you look up, how that model does at its MOTs, Watch Out For, and your choice of when reminders arrive.'),
        ('Why is a date or detail missing?',
         "Glovebox shows exactly what the DVSA and DVLA hold. New vehicles have no MOT until they're three years old, and some older records are incomplete. If something looks wrong, check it on GOV.UK."),
        ('Where do the fuel prices come from?',
         "From the UK Government's Fuel Finder scheme: by law, forecourts must report a price change within 30 minutes. Each price in Glovebox shows when the forecourt last changed it, and prices that haven't changed for over a week are marked. A few prices that can't be right (sent in pounds rather than pence, say) are left out rather than guessed at. Prices can still differ at the pump, so check before you fill up."),
        ('Is Glovebox a substitute for checking on GOV.UK?',
         "No. It shows the official records, but they can be delayed. If it matters, for example before you drive or buy, check GOV.UK's own MOT and vehicle tax services."),
    ],
    'flurry': [
        ("Where does Flurry's information come from?",
         "Snow seen at weather stations comes from the Met Office's land observations and at airports from their own weather reports (through the US National Weather Service's Aviation Weather Center). The chance of snow is the Met Office's own forecast, and warnings are Met Office Weather Warnings, shown exactly as issued. People's reports come from Flurry and from public #uksnow posts on Bluesky and Mastodon. Each is labelled with where it came from. Contains Met Office data © Crown copyright, licensed under <a href='https://creativecommons.org/licenses/by-sa/4.0/'>CC BY-SA 4.0</a>."),
        ('Does Flurry guess where it\'s snowing?',
         "No. Everything on the map is somebody's report: a weather station, an airport, or a person. The chance of snow is the Met Office's forecast, not Flurry's, and it's always labelled as a forecast."),
        ('Why do reports disappear after a few hours?',
         "A report is a snapshot: snow at 8am may have stopped by lunchtime. People's reports stay on the map for three hours, fading as they get older, then move to Earlier Today until the day is out. Anyone can say it's stopped with Not Snowing."),
        ('What does Flurry send when I report snow?',
         "Only the first part of your postcode (such as SN25), how heavy the snow is and whether it's settling. If you use your location to find it, Flurry works out the postcode area on your iPhone; your location is never sent."),
        ('How do snow alerts work?',
         "Turn them on from any of your places or in Settings, choose which places, and choose which alerts you want: Met Office warnings, the chance of snow reaching 20%, 40% or 60%, and snow reported within 10 miles. Flurry sends my server each chosen place's postcode area, those choices and an Apple push code, never your location or a place's name. Turn them off at any time in Flurry or in iOS Settings."),
        ('Is Flurry free?',
         "Yes. Reporting snow, the map, Met Office warnings, the forecast and alerts for two places are free for everyone. Flurry+, a one-off £1.99, adds Home Screen and Lock Screen widgets, up to ten places, and alerts for heavy snow, snow settling nearby and snow likely within the hour."),
        ('Is Flurry an official warning service?',
         "No. Its warnings are the Met Office's, checked every two minutes, but there can be a delay. Always check the Met Office for the latest warnings, and follow official advice before you travel."),
    ],
}


def apps_menu():
    """The header menu: an Apps flyout listing every app with its icon and status, then About and Support."""
    items = "\n".join(
        f'''            <li><a href="/{a}/"><img src="/assets/icons/{a}.svg?v={VERSION}" alt="" width="40" height="40">'''
        f'''<span><b>{APP_NAMES[a]}</b><small>{release_badge(a)}</small></span></a></li>'''
        for a in APP_ORDER)
    return f'''      <nav class="menu" aria-label="Main">
        <details class="apps-menu">
          <summary>Apps</summary>
          <div class="flyout">
            <ul>
{items}
            </ul>
          </div>
        </details>
        <a href="/about/">About</a>
        <a href="/support/">Support</a>
      </nav>'''


def release_badge(app):
    """The pill on the home page's app cards."""
    r = RELEASES.get(app, {})
    if r.get("store"):
        return "On the App Store"
    if r.get("testflight"):
        return "In TestFlight"
    return "Coming soon"


def release_html(app):
    """Under the app's name on its page: the button. Where the app is (status, version, price) is in the
    info strip below it (see info_strip)."""
    r = RELEASES.get(app, {})
    store, beta = r.get("store"), r.get("testflight")
    name = APP_NAMES.get(app, app)
    if not store and not beta:
        return f'<a class="btn" href="mailto:support@southby.app?subject={name}%20-%20let%20me%20know">Get notified</a>'
    beta_link = r.get("testflight_url") or f"mailto:support@southby.app?subject={name}%20TestFlight%20access"
    beta_action = "Join the beta" if r.get("testflight_url") else "Request access"
    if store:
        return f'<a class="btn" href="{r.get("store_url") or "#"}">Download on the App Store</a>'
    return f'<a class="btn" href="{beta_link}">{beta_action}</a>'


# The price cell in each app's info strip: (headline, small line). None leaves the cell out.
PRICES = {
    "afon": ("Free", "Afon+ from £1.99"),
    "concourse": ("Free", "Concourse+ from £1.99"),
    "settee": ("Free", "Settee+ £1.99"),
    "lineside": ("Free", ""),
    "kerbside": None,
    "interchange": None,
    "glovebox": ("Free", "For two vehicles"),
    "flurry": ("Free", "Flurry+ £1.99"),
}


def info_strip(app):
    """The App Store-style strip under the button: status, version, price and devices."""
    r = RELEASES.get(app, {})
    store, beta = r.get("store"), r.get("testflight")
    name = APP_NAMES.get(app, app)
    cells = []
    if store:
        cells.append(("Status", "Available", "App Store"))
        beta_link = r.get("testflight_url") or f"mailto:support@southby.app?subject={name}%20TestFlight%20access"
        sub = f'Beta {beta} · <a href="{beta_link}">Join</a>' if beta else "Latest version"
        cells.append(("Version", store, sub))
    elif beta:
        cells.append(("Status", "Beta", "TestFlight"))
        cells.append(("Version", beta, "Latest build"))
    else:
        cells.append(("Status", "Testing", "Coming soon"))
    if PRICES.get(app):
        cells.append(("Price", *PRICES[app]))
    cells.append(("Works on", "iPhone", "and iPad"))
    items = "".join(f'<div><small>{label}</small><b>{value}</b><span>{sub}</span></div>' for label, value, sub in cells)
    return f'<div class="info" data-cols="{len(cells)}" style="--cols:{len(cells)}">{items}</div>'


def icon(app, size=""):
    cls = "icon lg" if size == "lg" else "icon"
    px = 120 if size == "lg" else 72
    return (f'<span class="{cls}" aria-hidden="true">'
            f'<img src="/assets/icons/{app}.svg?v={VERSION}" alt="" width="{px}" height="{px}"></span>')


_icon_ids = [0]


def feature(icon_name, heading, text, app="studio"):
    """A feature with its icon (see feature_icons.py)."""
    _icon_ids[0] += 1
    art = feature_icons.svg(icon_name, app, f"fi{_icon_ids[0]}")
    return f"""          <div class="feature">
            <div class="glyph {feature_icons.STYLE.lower()}">{art}</div>
            <h3>{heading}</h3>
            <p>{text}</p>
          </div>"""


def app_card(app, name, blurb):
    return f"""          <a class="card app" href="/{app}/">
            <div class="card-head">
              {icon(app)}
              <span class="badge">{release_badge(app)}</span>
            </div>
            <div>
              <h3>{name}</h3>
              <p>{blurb}</p>
            </div>
          </a>"""


def steps_html(steps):
    items = "\n".join(
        f"""          <li class="step"><span class="num">{i}</span><div><h3>{h}</h3><p>{t}</p></div></li>"""
        for i, (h, t) in enumerate(steps, 1))
    return f"""    <section>
      <div class="wrap">
        <h2>How it works.</h2>
        <ol class="steps">
{items}
        </ol>
      </div>
    </section>
"""


def audience_html(heading, people):
    chips = "".join(f'<li>{p}</li>' for p in people)
    return f"""    <section class="alt">
      <div class="wrap">
        <h2>{heading}</h2>
        <ul class="chips">{chips}</ul>
      </div>
    </section>
"""


def roadmap_html(now, nxt, later, now_title="Now · release 1",
                 lead="Release 1 does a few things well. Here's where it goes after that."):
    """Items can be plain text, or (text, tag) where tag is e.g. "Afon+" to mark a paid feature."""
    def item(i):
        if isinstance(i, tuple):
            text, tag = i
            return f'<li>{text} <span class="plus">{tag}</span></li>'
        return f"<li>{i}</li>"
    def col(title, label, items, show=6):
        lis = "".join(item(i) for i in items[:show])
        rest = items[show:]
        more = (f'<details class="more-items"><summary>{len(rest)} more</summary><ul>{"".join(item(i) for i in rest)}</ul></details>'
                if rest else "")
        return f"""          <div class="card road"><span class="road-label {label}">{title}</span><ul>{lis}</ul>{more}</div>"""
    return f"""    <section>
      <div class="wrap">
        <h2>What's next.</h2>
        <p class="lead">{lead}</p>
        <div class="grid three">
{col(now_title, "now", now)}
{col("Next", "next", nxt)}
{col("Later", "later", later)}
        </div>
        <p class="small">Plans can change. Features arrive when they're ready, not before.</p>
      </div>
    </section>
"""


def pricing_html():
    return """    <section>
      <div class="wrap">
        <h2>Free, with Afon+ if you want more.</h2>
        <p class="lead">Everything to do with safety is free and always will be: flood warnings, river levels, the map and the charts.</p>
        <div class="grid two">
          <div class="card">
            <h3>Afon</h3>
            <p class="small">Free</p>
            <ul>
              <li>Every river gauge in England and Wales</li>
              <li>Flood warnings, with notifications</li>
              <li>24-hour and 7-day charts</li>
              <li>Rain forecast</li>
              <li>Two saved rivers</li>
              <li>In English or Welsh</li>
            </ul>
          </div>
          <div class="card">
            <h3>Afon+</h3>
            <p class="small">£1.99 a month or £14.99 a year, with a free week to try it. Shared with your family.</p>
            <ul>
              <li>Alerts at a level you choose, and when a river rises fast</li>
              <li>Save as many rivers as you like</li>
              <li>Compare up to three rivers on one chart</li>
              <li>Storm overflows and bathing water quality</li>
              <li>21 days of history on every gauge</li>
              <li>Hour-by-hour rain charts for each river</li>
              <li>Home Screen and Lock Screen widgets</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
"""


def shots_html(app, labels, ipad=(), ipad_note=""):
    """Real screenshots in device-shaped frames. iPhone ones go in assets/shots/<app>/ as 1.jpg, 2.jpg and
    so on (or .png), iPad ones as ipad-1.jpg and so on, in the order of the labels given on the app's page.
    Rows are kept even: three across for 3 or 6 shots, otherwise two or four. Until there are any, the
    section is left out."""
    def frames(prefix, items, kind):
        out = []
        for n, label in enumerate(items, 1):
            for ext in ("png", "jpg"):
                rel = f"assets/shots/{app}/{prefix}{n}.{ext}"
                if os.path.exists(os.path.join(ROOT, rel)):
                    out.append(f'          <figure class="shot{kind}"><div class="frame"><img src="/{rel}?v={VERSION}" '
                               f'alt="{APP_NAMES.get(app, app)}: {label}" loading="lazy"></div><figcaption>{label}</figcaption></figure>')
                    break
        return out
    phone, tablet = frames("", labels, ""), frames("ipad-", ipad, " ipad")
    if not phone and not tablet:
        return ""
    cols = 3 if len(phone) % 3 == 0 else 4 if len(phone) % 4 == 0 else 2
    parts = []
    if phone:
        joined = "\n".join(phone)
        parts.append(f"""        <div class="shots" style="--cols: {cols}">
{joined}
        </div>""")
    if tablet:
        joined = "\n".join(tablet)
        note = f'\n        <p class="shots-note">{ipad_note}</p>' if ipad_note else ""
        parts.append(f"""        <h3 class="shots-heading">On iPad.</h3>{note}
        <div class="shots ipad">
{joined}
        </div>""")
    body = "\n".join(parts)
    return f"""    <section>
      <div class="wrap">
        <h2>A closer look.</h2>
{body}
      </div>
    </section>
"""


def faq_html(app):
    """The app's questions from the Support page, repeated on its own page."""
    items = FAQS.get(app)
    if not items:
        return ""
    qs = "\n".join(qa(q, a) for q, a in items)
    return f"""    <section>
      <div class="wrap faq">
        <h2>Questions.</h2>
{qs}
        <p class="more">More help on the <a href="/support/">Support page</a>.</p>
      </div>
    </section>
"""


def app_page(app, name, tagline, lead_heading, lead, features, private_text, callout, extra="", shots=(), ipad_shots=(), ipad_note=""):
    # The first three features are the headline ones, shown large; the rest go in a compact grid.
    top = "\n".join(feature(*f, app=app) for f in features[:3])
    rest = "\n".join(feature(*f, app=app) for f in features[3:])
    more = f"""
        <h3 class="sub">Also in {name}</h3>
        <div class="features compact">
{rest}
        </div>""" if rest else ""
    return f"""  <main>
    <div class="wrap hero">
      {icon(app, "lg")}
      <h1>{name}</h1>
      <p>{tagline}</p>
      {release_html(app)}
      {info_strip(app)}
    </div>

    <section class="alt">
      <div class="wrap">
        <h2>{lead_heading}</h2>
        <p class="lead">{lead}</p>
        <div class="features highlights">
{top}
        </div>{more}
      </div>
    </section>

{shots_html(app, shots, ipad_shots, ipad_note)}
{extra}
{faq_html(app)}
    <section class="alt">
      <div class="wrap">
        <h2>Private by design.</h2>
        <p class="lead">{private_text} <a href="/privacy/">Read the privacy policy</a>.</p>
        <div class="callout">
          <p>{callout}</p>
        </div>
      </div>
    </section>
  </main>"""


# ---------------------------------------------------------------- Home
def featured_card(app, shown):
    """One app's large card, in its own colours."""
    a, b = feature_icons.APPS[app]
    hidden = "" if shown else " hidden"
    return f"""        <a class="featured" href="/{app}/" data-app="{app}" style="--fa:{a};--fb:{b}"{hidden}>
          <div class="featured-text">
            <span class="eyebrow">{release_badge(app)}</span>
            <h2>{APP_NAMES[app]}</h2>
            <p>{APP_BLURBS[app]}</p>
            <span class="btn light">Find out more</span>
          </div>
          {icon(app, "lg")}
        </a>"""


def featured_html(first):
    """The carousel at the top of the home page: every app you can get, one card at a time."""
    apps = [a for a in APP_ORDER if RELEASES.get(a, {}).get("store") or RELEASES.get(a, {}).get("testflight")]
    if first not in apps:
        apps.insert(0, first)
    cards = "\n".join(featured_card(a, a == first) for a in apps)
    dots = "\n".join(f'          <button type="button" role="tab" aria-label="{APP_NAMES[a]}" '
                     f'aria-selected="{"true" if a == first else "false"}"></button>' for a in apps) if len(apps) > 1 else ""
    return f"""    <section class="featured-wrap">
      <div class="wrap">
{cards}
        <div class="featured-dots" role="tablist" aria-label="Featured apps">
{dots}
        </div>
      </div>
      <script>
        // A carousel: moves on every 10 seconds, pauses while you hover, and each visit starts on the
        // next app. Dots jump straight to an app. No automatic movement if the device asks to reduce motion.
        (function () {{
          var cards = Array.prototype.slice.call(document.querySelectorAll(".featured"));
          var dots = Array.prototype.slice.call(document.querySelectorAll(".featured-dots button"));
          if (cards.length < 2) return;
          var i = 0, timer = null, paused = false;
          try {{
            var last = parseInt(localStorage.getItem("featured") || "-1", 10);
            i = isNaN(last) ? 0 : (last + 1) % cards.length;
            localStorage.setItem("featured", String(i));
          }} catch (e) {{}}
          function show(n) {{
            i = (n + cards.length) % cards.length;
            cards.forEach(function (c, k) {{ c.hidden = k !== i; }});
            dots.forEach(function (d, k) {{ d.setAttribute("aria-selected", k === i ? "true" : "false"); }});
          }}
          var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
          function start() {{
            if (still) return;
            clearInterval(timer);
            timer = setInterval(function () {{ if (!paused && !document.hidden) show(i + 1); }}, 10000);
          }}
          dots.forEach(function (d, k) {{ d.addEventListener("click", function () {{ show(k); start(); }}); }});
          var wrap = document.querySelector(".featured-wrap");
          wrap.addEventListener("mouseenter", function () {{ paused = true; }});
          wrap.addEventListener("mouseleave", function () {{ paused = false; }});
          show(i);
          start();
        }})();
      </script>
    </section>"""


def app_row(app):
    """One app in the home page list, laid out like the App Store."""
    return f"""          <a class="app-row" href="/{app}/">
            {icon(app)}
            <div class="app-row-text">
              <h3>{APP_NAMES[app]}</h3>
              <p>{APP_BLURBS[app]}</p>
              <span class="status">{release_badge(app)}</span>
            </div>
            <span class="view">View</span>
          </a>"""


# ---------------------------------------------------------------- Home
_rows = "\n".join(app_row(a) for a in APP_ORDER)
home_body = f"""  <main>
    <div class="wrap hero">
      <h1>Apps that feel at home<br class="wide"> on your iPhone and iPad.</h1>
      <p>Simple, private, Apple-native apps for iPhone and iPad, made by one person in Swindon.</p>
    </div>

{featured_html(FEATURED)}

    <section class="alt" id="apps">
      <div class="wrap">
        <h2>All apps.</h2>
        <p class="lead">Small apps, made carefully.</p>
        <div class="app-list">
{_rows}
        </div>
      </div>
    </section>

    <section>
      <div class="wrap">
        <div class="features">
{feature("phone", "Apple-native", "Designed to look and behave like it belongs on your iPhone and iPad, built with Apple's own controls. Matches your device's Light or Dark setting, or choose either in Settings.")}
{feature("lock", "Private by design", "No accounts, no ads, no tracking. Your data stays on your devices, synced only through your own iCloud.")}
{feature("mail", "A real person", "southby.app is a small, independent studio. Email support and you'll hear back from me, the person who built the app.")}
        </div>
        <p class="more"><a href="/about/">More about southby.app →</a></p>
      </div>
    </section>
  </main>"""
page("index.html", "southby.app — Apple-native apps, made in Swindon",
     "Simple, private, Apple-native apps for iPhone and iPad, made by one person in Swindon.", home_body)

# ---------------------------------------------------------------- Afon (agreed release 1)
afon_body = app_page(
    "afon", "Afon",
    "River levels and flood warnings for the places you care about, explained in plain English.",
    "Know what your river is doing.",
    "Live data from the Environment Agency and Natural Resources Wales, presented the way it should be.",
    [
        ("warning", "Flood warnings", "Current flood alerts and warnings near you and at your saved places, ordered by severity."),
        ("bell", "Flood warning notifications", "A notification when the Environment Agency or Natural Resources Wales issues, changes or lifts a warning near your places. Free, always."),
        ("levels", "River levels", "Readings from monitoring stations across England and Wales, with a simple chart of the last few days."),
        ("plain", "Plain English", "No jargon. Afon tells you whether a river is low, normal, high or rising, and what that means."),
        ("map", "Map", "A full-screen map of gauges and warning areas, with each warning's outline, centred on where you are."),
        ("full", "How full", "See at a glance how high a river is compared with its usual range, not just a number in metres."),
        ("saved", "Saved places", "Keep the rivers you care about one tap away: home, the allotment, the fishing spot."),
        ("rain", "Rain forecast", "How much rain is on the way near you over the next 24 hours, hour by hour, from Apple Weather."),
        ("along", "Along the river", "See the other gauges on the same river, so you know what's coming downstream."),
        ("gaps", "Honest about gaps", "If a gauge stops reporting, Afon says so, with the time of its last reading."),
        ("welsh", "Cymraeg", "Afon in Welsh as well as English, following your device's own language setting for the app."),
        ("voice", "Siri and Shortcuts", "\u201cHow\u2019s my river on Afon?\u201d Siri tells you the level, whether it\u2019s normal, and whether it\u2019s rising or falling, in English or Welsh."),
        ("tablet", "Made for iPad", "Your rivers, the map and a river's page side by side."),
        ("bell", "Level alerts with Afon+", "A notification when a river reaches a level you choose, or starts rising fast."),
        ("water", "Water quality with Afon+", "Storm overflows near each gauge and bathing water quality, on the gauge page and the map."),
        ("compare", "Compare with Afon+", "Up to three rivers on one chart, and 21 days of history on every gauge."),
        ("tide", "Tides with Afon+", "The sea level now at the nearest tide gauge, rising or falling, with the last high and low water, on tidal and coastal gauges."),
        ("widget", "Widgets with Afon+", "Your saved rivers at a glance on the Home Screen and Lock Screen, without opening the app."),
    ],
    "Afon has no account, no ads and no tracking. Your location stays on your device, and your saved rivers sync only through your own iCloud. Flood warning notifications only need the codes of the warning areas near your places, never where you are.",
    "<strong>Afon is not an official warning service.</strong> Always follow official advice. Check "
    '<a href="https://check-for-flooding.service.gov.uk/">GOV.UK Check for flooding</a>, '
    '<a href="https://flood-warning.naturalresources.wales/">Natural Resources Wales flood warnings</a> or call Floodline on '
    "0345 988 1188. If life is at risk, call 999.",
    extra=steps_html([
        ("Save the places you care about", "Home, the allotment, the fishing spot, the bridge you cycle over. Or just let Afon find what's near you."),
        ("Afon checks the official data", "River levels and flood warnings come straight from the Environment Agency and Natural Resources Wales, which update most stations every 15 minutes."),
        ("You get the answer, not the numbers", "Is it low, normal, high or rising? Afon says so in plain English, with the readings there if you want them."),
    ]) + audience_html("Made for people who live and play by water.", [
        "Homeowners near rivers", "Anglers", "Kayakers and paddleboarders", "Walkers and dog walkers",
        "Allotment holders", "Farmers", "Wild swimmers", "Anyone who's ever wondered 'is it up?'"]) + roadmap_html(
        ["Flood warnings near you, with notifications", "England and Wales, in English or Welsh",
         "River levels with 24-hour and 7-day charts", "Plain-English summaries", "How today compares with other years",
         "5-day flood risk outlook", "Full-screen map with warning outlines", "How full each river is", "Rain forecast",
         "Other gauges on the same river", "Two saved rivers", "Siri and Shortcuts", "iPad",
         ("Alerts at a level you choose, and when a river rises fast", "Afon+"), ("Save as many rivers as you like", "Afon+"),
         ("Compare rivers on one chart", "Afon+"), ("Storm overflows and bathing water quality", "Afon+"),
         ("21 days of history", "Afon+"), ("Hour-by-hour rain charts for each river", "Afon+"),
         ("Home Screen and Lock Screen widgets", "Afon+"), ("Live sea level at the nearest tide gauge", "Afon+")],
        ["Live Activities while a river is rising"],
        ["Apple Watch", "Tide times and predictions", "Rain gauges", "Rivers beyond the UK, starting with the USA"],
        now_title="1.0 · at launch",
        lead="Everything to do with safety is free; Afon+ adds more. Here's what's in 1.0, and where it goes next.") + pricing_html(),
    shots=["Your rivers", "River detail", "Map", "Flood warning"]
)
page("afon/index.html", "Afon — River levels and flood warnings",
     "Afon shows river levels and flood warnings for the places you care about, explained in plain English. For iPhone and iPad.",
     afon_body, "Contains public sector information licensed under the Open Government Licence v3.0. Rain forecasts from Apple Weather. ",
     app="afon")

# ---------------------------------------------------------------- Concourse (agreed release 1)
concourse_body = app_page(
    "concourse", "Concourse",
    "Live UK train times, beautifully simple.",
    "Every train, at a glance.",
    "Live information for every National Rail station, without the clutter.",
    [
        ("board", "Live departures and arrivals", "Real-time boards for every National Rail station, with platforms and expected times."),
        ("near", "Your nearest station, live", "Open the app and the next trains from the station nearest you are already there."),
        ("destination", "Where are you going?", "Pick a destination and see only the trains that get you there."),
        ("route", "Plan a journey", "Any station to any station: now, leaving at or arriving by a time, up to two weeks ahead, direct or with one change, allowing each station's official time to change trains. See who runs each train and what kind of train it is (and on the day, how many coaches), leave out any operator you'd rather avoid, and follow the whole journey with one tap."),
        ("near", "Live Map", "Every National Rail train on the move along the real track, in its company's colour, with late ones marked in amber. Tap one to see where it's going, where it was last reported and where it stops next. In London, add the Tube, DLR and trams, or see them on their own. Turn on freight and other trains to see everything else on the move too. Between reports, a train's place is estimated, and it's never shown past a station it hasn't been reported at."),
        ("saved", "Stations and journeys", "Save your stations and regular journeys, so the trains you care about come first."),
        ("stops", "Every stop, explained", "Live times, platforms, where the train is now, whether it's catching up, and where it divides."),
        ("info", "Station information", "Facilities, step-free access and help points for every station, one tap away."),
        ("track", "Track your train", "Follow your train on the Lock Screen and in the Dynamic Island, with an alert if the platform changes or it's cancelled."),
        ("bell", "Follow someone's train", "Choose a train today or in the next two weeks, perhaps one family are catching, and get a notification for its platform, delays, and when it leaves and arrives. It goes on your Lock Screen by itself 30 minutes before it leaves."),
        ("stop", "Meet someone off a train", "Notifications for its platform where you're waiting, any delay, and when it gets in, with the train on your Lock Screen before it arrives."),
        ("mail", "Share your train", "Send a link that opens Concourse ready to follow your train, so family don't have to find it."),
        ("repay", "Delay Repay, made easy", "When your train is late enough to claim, Concourse says so. With Concourse+, it shows what you can claim and has your journey details ready for the form."),
        ("earlier", "Earlier trains", "Trains from the last hour too, so you can check whether someone's train left on time."),
        ("search", "Search", "Find any station by name or code, with your recent and nearby stations ready."),
        ("warning", "Disruption", "Problems at your stations, shown once each, in red when no trains are running."),
        ("offline", "Works without signal", "The last board for each station is kept, marked with when it was saved."),
        ("voice", "Siri and Shortcuts", "\u201cWhen\u2019s my next train on Concourse?\u201d Siri gives you the time, platform and any delay for your saved journey, the right way round for the time of day."),
        ("tablet", "Made for iPad", "Your journeys and stations beside the board you're looking at."),
    ],
    "Concourse has no account, no ads and no tracking. Your location stays on your device, and your saved stations and journeys sync only through your own iCloud.",
    "Concourse is an independent app and isn't affiliated with National Rail, Transport for London or any train operator. "
    "Always check station information before you travel.",
    extra=steps_html([
        ("Pick your stations", "Nearby stations appear automatically, worked out on your iPhone or iPad. Save the ones you use and your regular journeys."),
        ("Live from the rail network", "Times, platforms and disruption come from National Rail's live data. A train you track or follow updates within seconds of a change: a new platform, a delay, a cancellation."),
        ("Tap any train for the full story", "Every stop, live expected times, how many coaches, and the reason for any delay or cancellation."),
    ]) + audience_html("Made for anyone who takes the train.", [
        "Daily commuters", "Weekly office-goers", "Day-trippers", "Students heading home",
        "People meeting someone off a train", "Anyone tired of cluttered rail apps"]) + roadmap_html(
        ["Live departures and arrivals", "Your nearest station, live", "Where are you going?", "Saved stations and two saved journeys",
         "Every stop, with dividing trains", "Platforms marked Expected until they're confirmed", "Sleeper trains marked: the Night Riviera and the Caledonian Sleeper", "Where a delay happened, and trains due at your platform first", "Where your train is between stops: the junctions and stations it has passed", "Station information", "Earlier trains", "Search", "Live Map: every train on the move, and the Tube in London",
         "Track your train on the Lock Screen", "A Delay Repay hint when your train is late enough to claim",
         "Plan a journey: now, leave at or arrive by, with one change, up to two weeks ahead", "Avoid an operator when planning", "Follow a whole journey", "Follow a train today or in the next two weeks", "Followed trains on your Lock Screen", "Meet someone off a train", "Share your train with family",
         "Severe disruption in red, from National Rail's own severity", "Works without signal", "Siri and Shortcuts", "iPad",
         ("Where is my train: your train on the map from the moment you open it, placed by the signalling system and moving smoothly between its reports", "Concourse+"), ("Help claiming Delay Repay", "Concourse+"), ("Follow several trains at once", "Concourse+"),
         ("Save as many journeys as you like", "Concourse+")],
        ["Home Screen widgets", "Each operator's service status at a glance",
         "Step-free and accessibility details for each train: wheelchair spaces, accessible toilet, bike spaces",
         ("Engineering works alerts for your journeys", "Concourse+"),
         ("Alerts when an incident affects a train you follow", "Concourse+"),
         ("Know your train: coaches, formation and unit numbers", "Concourse+")],
        ["Journeys with two or more changes", "Apple Watch"],
        now_title="1.0 · at launch",
        lead="Concourse is free. Concourse+ adds extras for regular travellers: £1.99 a month or £14.99 a year, with a free week to try it, shared with your family."),
    shots=["Trains", "Departures", "Your train", "Station information"]
)
page("concourse/index.html", "Concourse — Live UK train times",
     "Concourse shows live UK train times for every National Rail station, beautifully simple. For iPhone and iPad.",
     concourse_body, "Powered by TfL Open Data. Contains OS data © Crown copyright and database rights. Track © OpenStreetMap contributors. Concourse is not affiliated with National Rail, Transport for London or any train operator. ", app="concourse")

# ---------------------------------------------------------------- Settee (agreed release 1)
settee_body = app_page(
    "settee", "Settee",
    "A beautiful remote for Kodi.",
    "The remote Kodi deserves.",
    "Everything you need to run Kodi from the sofa, designed for iPhone and iPad.",
    [
        ("finds", "Finds Kodi for you", "Settee spots Kodi on your home network automatically. No IP addresses to type, nothing extra to install."),
        ("touch", "Touch remote", "Swipe and tap, or switch to an Apple-style direction pad, with play, pause, seek and volume always to hand."),
        ("type", "Type from your phone", "Search boxes and logins on the TV, typed on your iPhone or iPad."),
        ("play", "Now playing", "Artwork, progress, a smooth scrubber and volume for whatever's on."),
        ("library", "Your library, free", "Browse your films, TV shows and music, search across all of it, and tap to play. Free for everyone, with no trial to run out."),
        ("coming", "Featured and Recently Added", "New films you haven't watched, big at the top, with Recently Added and Newly Released rows, new episodes on TV, and a shuffle for when you can't decide."),
        ("info", "Cast, credits and picture quality", "Cast, director, certificate and rating on every film and episode, with 4K, HDR, Dolby Vision and 5.1 badges when the file has them."),
        ("choose", "Sort and jump", "Sort by title, recently added, year or rating, and slide down the letters to jump through a long library."),
        ("resume", "Pick up where you left off", "Continue Watching and Up Next, with Resume or Start Over on anything you've started."),
        ("watched", "Watched and unwatched", "Mark things watched, even if you saw them somewhere else."),
        ("tidy", "Keep the library tidy", "Update or clean Kodi's library from your phone, with a quiet note when it's done."),
        ("sleep", "Sleep timer", "Kodi stops by itself after a set time or at the end of what's on. It's Kodi's own timer, so it works with your phone locked."),
        ("queue", "Up Next", "Queue films and episodes to play straight after what's on, and see what's coming."),
        ("lockscreen", "On your Lock Screen", "What's playing, how long is left, and play and pause, on the Lock Screen and in the Dynamic Island."),
        ("controls", "In Control Centre", "Play and pause, skip, and turn Kodi up or down without opening Settee, from Control Centre, the Lock Screen or the Action button."),
        ("voice", "Siri and Shortcuts", "\u201cPause Settee\u201d, \u201cTurn Settee up\u201d or \u201cWhat\u2019s playing on Settee\u201d. Every action is in the Shortcuts app too, and the sleep timer by voice comes with Settee+."),
        ("tablet", "Made for iPad", "On iPad, the remote sits beside your library, so you never leave it to pause or turn it up."),
        ("subtitles", "Subtitles and audio", "Turn subtitles on or off, choose their language, or pick another soundtrack."),
        ("tv", "More than one Kodi", "Add the living room and the bedroom, then switch between them."),
        ("controls", "Sleep, restart or turn off", "Put the Kodi box to sleep, restart it or turn it off from your phone, when Kodi allows it."),
    ],
    "Settee talks only to Kodi on your own network. Nothing is sent to me, and there's no account, no ads and no tracking.",
    "Settee is an independent app and isn't affiliated with or endorsed by the Kodi project or the XBMC Foundation. "
    "Kodi® is a registered trademark of the XBMC Foundation.",
    extra=steps_html([
        ("Turn on remote control in Kodi", "One switch in Kodi's settings: Services, then Control, then allow remote control over HTTP."),
        ("Open Settee on the same Wi-Fi", "It finds Kodi by itself. No IP addresses, no port numbers, no fiddling."),
        ("Sit back", "Browse your library, carry on with what you were watching, and control it all from your phone."),
    ]) + audience_html("Made for Kodi households.", [
        "Kodi on Apple TV or a media PC", "Home cinema setups", "Families sharing one library",
        "Anyone who's lost the remote down the sofa"]) + roadmap_html(
        ["Automatic Kodi discovery", "Touch remote and direction pad", "Keyboard input", "Now playing with artwork",
         "Films, TV and music, with search", "Continue Watching and Up Next", "Resume or Start Over", "Mark as watched",
         "Featured films and Recently Added", "Cast, credits and 4K, HDR and 5.1 badges", "Sort and A–Z index", "Sleep, restart or turn off Kodi",
         "Library update and clean", "Subtitles and audio", "More than one Kodi", "Volume with your phone's buttons", ("Sleep timer", "Settee+"), ("A queue of what's next", "Settee+"), ("Lock Screen and Dynamic Island", "Settee+"), ("iPad", "Settee+"),
         "Control Centre buttons", "Siri and Shortcuts", ("Sleep timer by voice", "Settee+"), "Wake your Kodi box from your phone", "Try it without Kodi"],
        [("Home Screen widget", "Settee+")],
        ["Apple Watch remote"],
        now_title="1.0 · at launch",
        lead="Settee covers everything you do from the sofa. The remote and your whole library are free; Settee+ adds Up Next, the sleep timer, the Lock Screen and the iPad layout for £1.99, once, after a 7-day free trial. Here's where it goes next."),
    shots=["Library", "Film and episode details", "Remote", "Now Playing", "TV", "Every season"],
    ipad_shots=["Your library, with the remote beside it", "Film details, cast and badges"],
    ipad_note="With Settee+, the remote sits beside your library on iPad."
)
page("settee/index.html", "Settee — A beautiful remote for Kodi",
     "Settee is a beautiful, Apple-native remote for Kodi on iPhone and iPad.",
     settee_body, "Kodi® is a registered trademark of the XBMC Foundation. Settee is not affiliated with or endorsed by the Kodi project. ",
     app="settee")

# ---------------------------------------------------------------- Lineside (in development)
lineside_body = app_page(
    "lineside", "Lineside",
    "Railtours and railway specials, live.",
    "Know what's coming down the line.",
    "The trains you won't find on a departure board, from Network Rail's own timetable and live running.",
    [
        ("today", "Today's specials", "Railtours, empty coaches, light engines, test trains and freight specials running today, in time order."),
        ("choose", "Choose your trains", "Railtours, empty coaches and light engines to start. Add test trains, freight specials and booked freight in Settings."),
        ("live", "Live running", "Once a train is on its way, see where it was last reported and how early or late it's running."),
        ("near", "Nearest to you", "For each train, the station on its route closest to you, worked out on your iPhone or iPad."),
        ("spots", "Spots", "Save the stations you watch from and see everything due past them today."),
        ("bell", "Spot alerts", "A notification before a train passes one of your spots, and when a late-notice special is added."),
        ("light", "Light at your spot", "Front lit, side lit or into the sun, from the direction of the track and the sun at the planned time, with Apple Weather's forecast."),
        ("track", "Follow Live", "Follow a train on your Lock Screen, with an alert when it's reported a few minutes before your spot."),
        ("coming", "Coming up", "Everything planned for the next seven days, day by day."),
        ("search", "Search", "Find a train by headcode, place or operator."),
        ("late", "Late-notice trains", "Specials planned at short notice appear as soon as Network Rail publishes them."),
        ("route", "Live map", "Every railtour, light engine, test train and freight special running now, on one map, coloured by type, and everyday freight too if you choose it. Tap one to see when it's due at your spot."),
        ("live", "Watch it move", "Each train moves along its route on the real tracks. Between reports its place is estimated, and it's never shown past somewhere it hasn't been reported."),
        ("honest", "Honest times", "Times exactly as planned and reported, never guessed. If something isn't in the data, Lineside says so."),
        ("tablet", "Made for iPad", "Your trains on one side and the one you tap on the other: its times, route and Follow Live."),
    ],
    "Lineside has no account, no ads and no tracking. Your location stays on your device, your spots sync only through your own iCloud, and the nearest station on each route is worked out there too.",
    "<strong>Stay safe and legal.</strong> Watch from stations, public footpaths and bridges, and never go onto the railway. "
    "Lineside is an independent app and isn't affiliated with Network Rail or any train or charter operator.",
    extra=steps_html([
        ("Choose what you're interested in", "Railtours, light engines and empty coaches to start. Add test trains, freight specials or booked freight near you in Settings."),
        ("Lineside reads Network Rail's data", "The full timetable is checked every night, with late-notice plans and live train movements as they happen."),
        ("Be in the right place", "See which station on the route is nearest you, when the train's due, and whether it's running early or late."),
    ]) + audience_html("Made for people who love trains.", [
        "Railway photographers", "Railtour passengers", "Families waving someone off", "Enthusiasts and spotters",
        "Heritage railway fans", "Anyone who heard a loco go past and wondered what it was"]) + roadmap_html(
        ["Today's specials, live", "Five train types to choose from", "Nearest station on each route", "Spots, with alerts",
         "Light at your spot, with the weather", "Follow a train live on your Lock Screen", "A live map of every special, and everyday freight", "Trains moving along their real route",
         "Coming up: the next seven days", "Search", "Late-notice trains", "iPad"],
        ["Passing times at spots between stations, from the live staff boards",
         "Follow Live updates straight from the signalling system, often a little sooner"],
        ["A log of what you've seen", "Home Screen widgets", "Apple Watch",
         "Locomotive details, if they're ever published as open data"],
        now_title="1.0 · at launch",
        lead="Lineside 1.0 is free. Here's what it does, and where it goes next."),
    shots=["Today", "Train detail", "Spots", "Coming Up"]
)
page("lineside/index.html", "Lineside — Railtours and railway specials, live",
     "Lineside shows railtours, light engines, test trains and freight specials running today, live, with the nearest station on each route. For iPhone and iPad.",
     lineside_body, "Contains information of Network Rail Infrastructure Limited licensed under the Open Government Licence v3.0, through the Rail Data Marketplace. Track shapes © <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a> contributors. Lineside is not affiliated with Network Rail or any train or charter operator. ",
     app="lineside")

kerbside_body = app_page(
    "kerbside", "Kerbside",
    "Bus times, done properly.",
    "Know where your bus really is.",
    "Kerbside uses the Bus Open Data Service, the government's open data for local buses in England: timetables, and where each bus actually is. Swindon, Wiltshire and Gloucestershire are in testing now; the rest of England follows.",
    [
        ("stop", "Stops near you", "The stops around you, nearest first, each with its buses for the next three hours."),
        ("bus", "Where your bus really is", "Its last reported position on the map, how many stops away it is, and how late or early it was at the last stop. Never a guessed countdown."),
        ("track", "Track this bus", "Your bus on the Lock Screen and in the Dynamic Island, with an alert a few stops before yours."),
        ("warning", "Disruptions", "Diversions and closed stops, as councils and bus companies publish them."),
        ("bell", "Disruption alerts", "A notification when a disruption starts at one of your saved stops, or on a line that calls there."),
        ("favourites", "Favourite stops", "Star the stops you use and see their next buses as soon as you open the app."),
        ("route", "Every line", "Each line's buses running now, and its stops in each direction."),
        ("map", "Live map", "Every bus reporting around you, local buses in copper and coaches in plum, each with an arrow the way it's heading, and stops when you zoom in. Buses silent for 15 minutes are left off."),
        ("search", "Search", "Find a stop by its name or street, or a line by its number."),
        ("widget", "Saved Stops widget", "Your stops' next buses on the Home Screen."),
        ("tablet", "Made for iPad", "Your stops and lines beside the board you're looking at."),
        ("honest", "Honest times", "Scheduled times from the timetable, live positions as reported. If a bus isn't reporting, Kerbside says so."),
    ],
    "Kerbside will have no account, no ads and no tracking. Your location stays on your device, and your saved stops sync only through your own iCloud.",
    "<strong>Coming soon.</strong> Kerbside is being tested in Swindon, Wiltshire and Gloucestershire now. Email <a href=\"mailto:support@southby.app?subject=Kerbside\">support@southby.app</a> if you'd like to hear when it's ready to try.",
    extra=roadmap_html(
        ["Stops near you, with the next three hours", "Where each bus is, in stops away", "Favourite stops",
         "Every line, with its buses now", "Live map", "Search", "How late a bus is, measured at the stop it last passed",
         "Track this bus on your Lock Screen", "Disruptions and closed stops", "Disruption alerts for your stops",
         "Saved Stops widget", "iPad",
         "Swindon, Wiltshire and Gloucestershire"],
        ["The rest of England", "London times from TfL"],
        ["Apple Watch"],
        now_title="1.0 · at launch",
        lead="Kerbside 1.0 starts small and honest. Here's where it goes next."),
)
page("kerbside/index.html", "Kerbside — Bus times, done properly",
     "Kerbside: bus times with where your bus really is. Testing in Swindon, Wiltshire and Gloucestershire now, coming soon from southby.app.",
     kerbside_body, "Will contain public sector information from the Bus Open Data Service, licensed under the Open Government Licence v3.0. ",
     app="kerbside")

# ---------------------------------------------------------------- Interchange (in development)
interchange_body = app_page(
    "interchange", "Interchange",
    "London, live, with step-free first.",
    "Get around London, step-free if you need it.",
    "Interchange uses Transport for London's own open data: live trains and buses, line status in TfL's words, and every lift and platform as TfL records them. It's Concourse's companion for London.",
    [
        ("near", "Nearby", "The station nearest you with its next trains, then the stations and bus stops around you."),
        ("tube", "Live trains", "TfL's own predictions at every station, by line and direction."),
        ("stepfree", "Step-free first", "Lifts, and how you board at each platform: level access, ramps, and the step and gap where TfL has measured them. Turn on Step-free First to see them before the trains."),
        ("warning", "Lifts out", "Every lift out of service across the network, in TfL's own words."),
        ("bus", "Buses instead", "When a lift is out, the bus stops near the station and their next buses, as a step-free way on."),
        ("live", "Every line", "Each line's status in TfL's own words, with planned closures and strikes coming up, and its stops, with lifts that are out marked."),
        ("route", "Live Tube Map", "Every train on the move along the lines' real routes: Tube, DLR, Overground, Elizabeth line and trams. Tap one to see where it's going and when it reaches the next station. Between stations, its place is estimated from TfL's own times."),
        ("stop", "London buses", "Every bus stop, with its next buses, and where each bus goes next."),
        ("bell", "Alerts", "When one of your lines starts or stops having problems, and when a lift at one of your saved stations goes out or comes back."),
        ("search", "Search", "Find a station, a line, a bus stop, or a place and the stations nearest it."),
        ("track", "Track a train", "Follow a train to your platform on the Lock Screen, with TfL's predictions and an alert 2 or 5 minutes before."),
        ("busy", "How busy it is", "TfL's crowding data: busier or quieter than usual right now, and the busiest times."),
        ("destination", "Plan a step-free journey", "TfL's Journey Planner with its step-free option, and buses instead when a lift is out."),
        ("widget", "My Lines widget", "The status of your lines on the Home Screen."),
        ("tablet", "Made for iPad", "Each list on one side and what you tap on the other."),
        ("route", "Works with Concourse", "At stations with National Rail trains, open Concourse for the departures."),
        ("honest", "Honest information", "Shown exactly as TfL publishes it. Where TfL hasn't recorded something, Interchange doesn't guess."),
    ],
    "Interchange has no account, no ads and no tracking. The stations and stops near you are worked out on your iPhone or iPad, so your location never leaves it. Your saved stations, stops and lines sync only through your own iCloud.",
    "<strong>In TestFlight now.</strong> Email <a href=\"mailto:support@southby.app?subject=Interchange\">support@southby.app</a> if you'd like to try it. "
    "Interchange is an independent app and isn't affiliated with Transport for London.",
    extra=audience_html("Made for getting around London.", [
        "Wheelchair users", "Parents with buggies", "Anyone with heavy luggage", "Commuters",
        "Visitors to London", "Concourse users heading into London"]),
)
page("interchange/index.html", "Interchange — London, live, with step-free first",
     "Interchange: London's Tube, trains and buses, live, with step-free information first. Coming soon from southby.app.",
     interchange_body, "Powered by TfL Open Data. Contains OS data © Crown copyright and database rights. Track © OpenStreetMap contributors. Interchange is not affiliated with Transport for London. ",
     app="interchange")

# ---------------------------------------------------------------- Glovebox (in development)
glovebox_body = app_page(
    "glovebox", "Glovebox",
    "MOT, tax and recalls for your vehicles.",
    "Never miss an MOT or tax date.",
    "Glovebox uses the official records for vehicles in Great Britain: MOT history and safety recalls from the DVSA, and vehicle tax from the DVLA. Add your car, van or motorbike by its registration and everything you need is in one place.",
    [
        ("car", "Your garage", "Each vehicle with its number plate, MOT and tax at a glance, and the days left on each."),
        ("dates", "MOT and tax dates", "When the MOT and tax run out, with the MOT shown as a gauge running down over its year."),
        ("bell", "Reminders", "A month, two weeks and a day before the MOT or tax is due, worked out on your iPhone or iPad."),
        ("history", "MOT history", "Every MOT with its result, mileage and advisories, with the tester's notes in plainer English."),
        ("full", "Mileage", "The mileage at each MOT on a chart, with a clear flag if it ever went down."),
        ("warning", "Recalls", "Any open safety recall the DVSA has for the vehicle, so you know if it needs fixing."),
        ("saved", "Your own dates", "Insurance, servicing and anything else, each with its own reminders. Add any date to Calendar."),
        ("share", "Share its history", "A one-page PDF of the vehicle's MOT history, ready to share when you sell."),
        ("near", "MOT centres near you", "When an MOT is due within a month, the nearest centres approved to test that vehicle, from DVSA's list. Only a rough area is sent."),
        ("tablet", "Made for iPad", "Your garage beside the vehicle you're looking at, and fuel prices side by side."),
        ("search", "Look up any vehicle", "Enter any registration to see its MOT, tax and recalls."),
        ("fuel", "Fuel prices near you", "Live prices within 10 miles for your vehicle's fuel, cheapest first, from the government's Fuel Finder scheme, each with when it last changed. Only a rough area is sent, never where you are."),
        ("buying", "Buying Check", "With Glovebox+, the things a buyer would want to know about a vehicle you look up, straight from the DVSA and DVLA. Nothing guessed or scored."),
        ("advisory", "Watch out for", "With Glovebox+, advisories that keep coming back MOT after MOT."),
        ("chart", "This model at its MOTs", "With Glovebox+, how many of the same make, model and year failed first time last year, against everything that age, and where most failures were."),
        ("honest", "Honest information", "Exactly what the DVSA and DVLA record. If something isn't in their records, Glovebox says so."),
    ],
    "Glovebox has no account, no ads and no tracking. Your vehicles and dates stay on your devices, synced only through your own iCloud. Only a registration is sent, to look it up, and for fuel prices only a rough area about 12 miles across, never where you are.",
    "<strong>Coming soon.</strong> Glovebox is being tested now. Two vehicles are free; Glovebox+ adds as many as you like, Buying Check, Watch Out For, how the model does at its MOTs and your choice of reminder times. "
    "Email <a href=\"mailto:support@southby.app?subject=Glovebox\">support@southby.app</a> if you'd like to hear when it's ready to try. "
    "Glovebox is an independent app and isn't affiliated with the DVSA or DVLA.",
)
page("glovebox/index.html", "Glovebox — MOT, tax and recalls for your vehicles",
     "Glovebox: MOT, tax and recalls for your cars, vans and motorbikes, with reminders before anything runs out. Coming soon from southby.app.",
     glovebox_body, "Contains public sector information from the DVSA and DVLA, licensed under the Open Government Licence v3.0. Fuel prices from the UK Government's Fuel Finder scheme. Glovebox is not affiliated with the DVSA, the DVLA or Fuel Finder. ",
     app="glovebox")

# ---------------------------------------------------------------- Flurry (in development)
flurry_body = app_page(
    "flurry", "Flurry",
    "Is it snowing? See for yourself.",
    "Where it's snowing, from people who can see it.",
    "Flurry puts the UK's snow on one map: weather stations and airports reporting snow right now, people reporting it from where they are, and the Met Office's own warnings and chance of snow. Every report says where it came from, and nothing is guessed.",
    [
        ("near", "Where you are, and your places", "The snow where you are at the top, as Apple's Weather app does, then up to five saved places, such as work and family: the Met Office's chance of snow, any warnings, what the nearest weather station sees now and what people nearby are reporting."),
        ("bell", "Snow alerts", "A notification when a Met Office snow or ice warning covers one of your places, when the chance of snow reaches a level you choose, or when snow is reported nearby. Choose which places."),
        ("map", "Snow on the map", "Zoomed out, a glow wherever snow is being reported: brighter where there are more reports, heavier snow and weather stations backing it up. Zoom in to see each weather station, airport and person's report."),
        ("snow", "Snowing here?", "Two taps to say it's snowing where you are, how heavy and whether it's settling, or that it's stopped. Only the first part of your postcode is sent."),
        ("forecast", "Rain or snow?", "The Met Office's chance of rain or snow for each place, hour by hour for the next three days, with snow's share in white, so you can see whether it'll be wet or white."),
        ("warning", "Snow and ice warnings", "Met Office warnings on the map and for your area, exactly as issued, checked every two minutes."),
        ("share", "Share with #uksnow", "After you report, a card to share: \"#uksnow SN25 6/10\", the way people have posted snow since 2009."),
        ("live", "#uksnow", "Public #uksnow posts from Bluesky and Mastodon, placed by their postcode area, like the original snow map."),
        ("earlier", "Reports fade", "A report is a snapshot, so people's reports fade over three hours, then move to Earlier Today."),
        ("chart", "Hour by hour", "A chart of each hour's chance of snow, so you can see when it's most likely."),
        ("widget", "Widgets", "With Flurry+, your place's chance of snow, any warning and the next three days on your Home Screen and Lock Screen."),
        ("bell", "Extra snow alerts", "With Flurry+, alerts for heavy snow, snow settling nearby and snow likely within the hour, and up to ten places."),
        ("tablet", "Made for iPad", "The map and the reports side by side."),
        ("honest", "Never guessed", "Flurry only shows what someone has reported or the Met Office has forecast, each labelled with where it came from."),
    ],
    "Flurry has no account, no ads and no tracking. Your location stays on your iPhone or iPad. When you report snow, only the first part of your postcode, how heavy it is and whether it's settling are sent; alerts need only each place's postcode area and an Apple push code. Place names stay on your phone.",
    "<strong>Coming soon.</strong> Flurry is being tested now, ready for the snow. "
    "Email <a href=\"mailto:support@southby.app?subject=Flurry\">support@southby.app</a> if you'd like to hear when it's ready to try. "
    "Flurry is an independent app and isn't affiliated with the Met Office.",
    extra=roadmap_html(
        ["Your places (up to five): chance of snow, warnings, nearest station and reports nearby", "Snow alerts for each place",
         "Snow seen at weather stations and airports", "Snowing here?, settling and Not snowing", "#uksnow posts on the map",
         "Share your report with #uksnow", "Met Office chance of snow, hour by hour", "Met Office snow and ice warnings", "iPad",
         ("Home Screen and Lock Screen widgets", "Flurry+"), ("Heavy snow, settling and snow-within-the-hour alerts", "Flurry+"),
         ("Up to ten places", "Flurry+")],
        ["Gritting near you: your council's own gritting page", "Snow on your Lock Screen while it's falling (Live Activity)",
         "Report snow with Siri"],
        ["Rain or snow on the radar", "Apple Watch"],
        now_title="1.0 · at launch",
        lead="Flurry 1.0 is ready for the first snow. Here's where it goes next."),
)
page("flurry/index.html", "Flurry — Is it snowing? See for yourself",
     "Flurry: where it's snowing in the UK right now, from weather stations, airports and people, with the Met Office's warnings and chance of snow. Coming soon from southby.app.",
     flurry_body, "Contains Met Office data © Crown copyright, licensed under CC BY-SA 4.0. Met Office Weather Warnings © Crown copyright. Airport reports from the NOAA Aviation Weather Center. Contains OS data © Crown copyright and database right; Royal Mail data © Royal Mail copyright and database right; National Statistics data © Crown copyright and database right. Flurry is not affiliated with the Met Office. ",
     app="flurry")

# ---------------------------------------------------------------- About
about_body = """  <main class="wrap">
    <article class="prose">
      <h1>About southby.app</h1>
      <p class="updated">Small apps, made properly.</p>

      <p class="intro">southby.app is a small, independent app studio in Swindon, run by me, Michael. I make Apple-native apps for everyday life in Britain: rivers, trains, railtours and the telly. Every one follows the same six principles.</p>

      <ol class="principle-list">
        <li>
          <h2>Apple-native</h2>
          <p>Built with Apple's own tools and design language, so each app feels familiar from the first tap. Widgets, dark mode, Dynamic Type and VoiceOver aren't extras; they're part of the job.</p>
        </li>
        <li>
          <h2>Private by design</h2>
          <p>No accounts, no adverts, no tracking, no analytics. If an app needs your location, it's used on your device and never sent to me. The <a href="/privacy/">privacy policy</a> is short because there's very little to say.</p>
        </li>
        <li>
          <h2>Open data, honestly credited</h2>
          <p>Afon, Concourse and Lineside turn public UK data into something genuinely easy to use. They always say where the data comes from, and never pretend to be the official source.</p>
        </li>
        <li>
          <h2>Small and focused</h2>
          <p>Each release does a few things properly rather than many things badly. New features arrive when they're ready, and each app's page shows what's coming next.</p>
        </li>
        <li>
          <h2>Fair pricing</h2>
          <p>No adverts, ever. If an app has paid extras, they'll be optional and clearly priced, and the app will still be useful without them.</p>
        </li>
        <li>
          <h2>A real person behind it</h2>
          <p>Email <a href="mailto:support@southby.app">support@southby.app</a> and you'll hear back from the person who built the app, usually within a couple of working days.</p>
        </li>
      </ol>

      <h2>Who's behind it</h2>
      <p>I've spent my career in IT and make apps in my own time, starting with things I wanted to use myself: <a href="/afon/">Afon</a> for river levels and flood warnings, <a href="/concourse/">Concourse</a> for live train times, <a href="/settee/">Settee</a> for controlling Kodi from the sofa, and <a href="/lineside/">Lineside</a> for railtours and railway specials.</p>
    </article>
  </main>"""
page("about/index.html", "About — southby.app",
     "How southby.app makes apps: Apple-native, private by design, built on open data, small and focused, fairly priced.", about_body)

# ---------------------------------------------------------------- Support

support_body = f"""  <main class="wrap">
    <article class="prose">
      <h1>Support</h1>
      <p class="updated">Here to help with Afon, Concourse, Settee, Lineside, Glovebox and Flurry.</p>

      <div class="callout">
        <p><strong>Email:</strong> <a href="mailto:support@southby.app">support@southby.app</a><br>
        southby.app is just me, so I usually reply within a couple of working days. Please mention which app you're using, your device and your iOS version.</p>
      </div>

      <h2>Afon</h2>
{faq_lines("afon")}

      <h2>Concourse</h2>
{faq_lines("concourse")}

      <h2>Settee</h2>
{faq_lines("settee")}

      <h2>Lineside</h2>
{faq_lines("lineside")}

      <h2>Glovebox</h2>
{faq_lines("glovebox")}

      <h2>Flurry</h2>
{faq_lines("flurry")}

      <h2>All apps</h2>
{qa("Do I need an account?", "No. None of my apps have accounts. Your settings and saved items are stored on your device.")}
{qa("How do I request a refund?", 'App Store purchases are handled by Apple. Request a refund at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.')}

      <h2>Privacy</h2>
      <p>For questions about your data, see the <a href="/privacy/">privacy policy</a> or email <a href="mailto:privacy@southby.app">privacy@southby.app</a>.</p>
    </article>
  </main>"""
page("support/index.html", "Support — southby.app",
     "Get help with Afon, Concourse, Settee, Lineside, Glovebox and Flurry.", support_body)

# ---------------------------------------------------------------- Privacy
privacy_body = """  <main class="wrap">
    <article class="prose">
      <h1>Privacy Policy</h1>
      <p class="updated">Last updated: 27 December 2026</p>

      <div class="callout">
        <p><strong>In short:</strong> My apps don't have accounts, adverts, analytics or tracking. I don't collect, sell or share your personal data. Anything an app needs, such as your location, saved places or Kodi address, stays on your devices: your location on the device itself, and saved items and settings there and in your own iCloud account if you use iCloud, where I can't see them. The exceptions are notifications you choose to turn on (Afon's flood warnings, Concourse's tracked and followed trains, Lineside's spot alerts and Follow Live, and Flurry's snow alerts): these need an Apple push code and what the notification is about, never your location. If you follow a train in Concourse you can add a first name for its notifications; it's deleted soon after the train arrives. Glovebox sends my server the registration of a vehicle you add or look up, and nothing else. Flurry sends my server the first part of a postcode (such as SN25): with how heavy the snow is when you report it, or to get the snow forecast and reports for each of your places and where you are; its snow alerts also need an Apple push code, and to name the town you're in it asks Apple's Maps service. Otherwise, the only personal data I receive is what you choose to send me by email.</p>
      </div>

      <h2>Who I am</h2>
      <p>Southby is the trading name of Michael Southby, an individual developer based in the United Kingdom. For the purposes of UK data protection law (the UK GDPR and the Data Protection Act 2018), I am the data controller for any personal data described in this policy.</p>
      <p>Contact: <a href="mailto:privacy@southby.app">privacy@southby.app</a></p>

      <h2>This policy covers</h2>
      <ul>
        <li>Afon for iPhone and iPad</li>
        <li>Concourse for iPhone and iPad</li>
        <li>Settee for iPhone and iPad</li>
        <li>Lineside for iPhone and iPad</li>
        <li>Glovebox for iPhone and iPad</li>
        <li>Flurry for iPhone and iPad</li>
        <li>Kerbside for iPhone and iPad</li>
        <li>Any other app published by southby.app that links to this policy</li>
        <li>This website, southby.app</li>
      </ul>

      <h2>What all my apps have in common</h2>
      <ul>
        <li>No accounts or sign-in.</li>
        <li>No advertising, analytics or third-party tracking code.</li>
        <li>Location, if you allow it, is used on your device only. It is never sent to me or stored by me. You can change this at any time in Settings → Privacy &amp; Security → Location Services.</li>
        <li>Saved items and settings are stored on your device and, if you're signed in to iCloud, synced through your own iCloud account (iCloud's key-value storage, and iCloud Keychain for passwords and API keys) so they're the same on your iPhone and iPad. Apple handles iCloud under its own privacy policy; nothing synced this way comes to me, and I can't access it. Your location and push codes are never synced. Each app's Settings shows whether iCloud sync is on.</li>
        <li>Notifications are generated on your device, except Afon's flood warning notifications, Concourse's train tracking, Lineside's spot alerts and Flurry's snow alerts, explained below.</li>
      </ul>

      <h2>Afon</h2>
      <p>Afon gets river levels and flood warnings from the Environment Agency's public flood-monitoring service and Natural Resources Wales, and rain forecasts from Apple's WeatherKit service. To make this fast and reliable, these requests go through a small server I run (api.southby.app), which collects the data and passes it on.</p>
      <p>Your device only ever asks my server for information about specific river gauges, or for the full list of gauges and flood warnings for England and Wales. It never sends your location, your saved rivers or any identifier from Afon. Working out which gauges and warnings are near you happens on your device. When a rain forecast is needed, my server asks Apple about the area around a gauge, not about you. To find the flood warning areas near your places for notifications, your device asks the Environment Agency and, in and near Wales, the Welsh Government's DataMapWales service directly, so that never passes through my server. With Afon+, tide readings also come straight from the Environment Agency: your device downloads the list of tide gauges and the readings for the one nearest the river gauge you're looking at.</p>
      <p>Like any web server, mine sees your device's IP address. I don't link it to you or use it for anything except keeping the service secure and working, and server logs are deleted within 14 days. If my server can't be reached, Afon may contact the Environment Agency's service directly instead, which will also see your IP address; the Environment Agency's own privacy notice applies to its services.</p>
      <p><strong>Flood warning notifications.</strong> If you turn these on, Afon works out on your device which flood warning areas are near your places, then sends my server those area codes and an Apple push code (a "device token") so a notification can reach your device through Apple's push service. Your location and saved places are never sent. The push code doesn't identify you, and I don't link it to anything else. I keep it only to send these notifications; if Afon hasn't been in touch for 60 days it's deleted automatically, and it's removed as soon as you turn notifications off. My lawful basis is your consent, which you can withdraw at any time in Afon or in iOS Settings. Apple delivers the notifications under its own privacy policy.</p>

      <h2>Concourse</h2>
      <p>To show live train times, Concourse requests information about the stations and services you look at from National Rail's data services. These requests may pass through a small server I run, which forwards them and returns the results. The request contains only the station or service you asked about (and, when you plan a journey, the two stations, the day and time you choose, and any train companies you've chosen to avoid; when you open a train on the map, its timetable code and date), never your location or any identifier from Concourse. The Live Map asks my server for the trains in the part of the country it's showing, rounded out to whole degrees of latitude and longitude (each about 65 to 110 km). Zoomed out, it asks for every train in the country instead. It also says whether you've turned on freight and other trains. It opens round you if you've allowed location, so the area can suggest broadly which part of the country you're in, but never your position. Tapping a train sends its timetable code and date. The Tube, on Concourse's Live Map and in Interchange's Live Tube Map, comes as every train in London at once, so asking for it says nothing about where you are or which part of London you're looking at. Like any web server, mine sees your device's IP address. I don't link it to you or use it for anything except keeping the service secure and working, and server logs are deleted within 14 days.</p>
      <p><strong>Tracking a train.</strong> If you choose "Track This Train", Concourse shows the train on your Lock Screen and in the Dynamic Island (a Live Activity). To keep it up to date, Concourse sends my server the train's National Rail service code, your two station codes and an Apple push code for that one Live Activity, so updates can reach your device through Apple's push service. Your location is never sent, and the push code doesn't identify you. I keep these only while the train is being tracked: they're deleted when the train arrives, if it's cancelled, when you stop tracking, or after 8 hours at most. Apple delivers the updates under its own privacy policy.</p>
      <p><strong>Following and meeting a train.</strong> If you follow a train (perhaps one someone else is catching) or meet someone off one, Concourse sends my server that train's details (the day, the two station codes, its timetabled times and, once it's running, its National Rail service code), an Apple push code (a "device token") so notifications can reach your device through Apple's push service, and, only if you type one, a first name to use in the notifications. So the train can appear on your Lock Screen by itself, Concourse also sends an Apple push code for starting a Live Activity and the words to show on it (the operator, the station names and the timetabled time), and my server starts it 30 minutes before the train leaves, or before it arrives if you're meeting it. Your location is never sent. I keep these only to send the notifications: they're deleted a couple of hours after the train arrives or is cancelled, when you stop following it, and in any case within a day of the train being due. My lawful basis is your consent, which you can withdraw at any time by stopping following the train or in iOS Settings. Apple delivers the notifications under its own privacy policy.</p>
      <p><strong>Sharing a train.</strong> "Share So Others Can Follow" creates a link containing only the train's details (the day, station codes, timetabled times and, on the day, its service code). It contains no name or location. Opening it shows a page on this website, or opens Concourse if it's installed.
      <p>Concourse+ is a subscription handled by Apple through the App Store. Concourse checks it on your device; nothing about your subscription is sent to me.</p>

      <h2>Lineside</h2>
      <p>Lineside gets railtours and other specials from a small server I run (api.southby.app), which reads Network Rail's open timetable and live running data. Your device asks it for the trains of the types you've chosen on a given day, the trains past the stations you've saved as spots, where a train you've opened is, and anything you search for. These requests contain only those choices, station codes and search words, never your location or any identifier from Lineside. The live map also sends the part of the country it's showing, rounded out to whole degrees of latitude and longitude (each about 65 to 110 km). It opens round you if you've allowed location, so that can suggest broadly which part of the country you're in, but never your position. Working out which station on each route is nearest you happens on your device. If Freight is switched on in Settings, Today also sends the codes of the stations within your chosen "near you" distance, so it can show freight trains near you. That list narrows down roughly where you are, though not your exact position; turn Freight off if you'd rather it wasn't sent. Like any web server, mine sees your device's IP address. I don't link it to you or use it for anything except keeping the service secure and working, and server logs are deleted within 14 days.</p>
      <p><strong>Weather.</strong> Lineside shows Apple Weather's forecast for a station at the time a train is due. To get it, your device sends Apple the position of that station (never your own position) through Apple's WeatherKit service, which handles it under Apple's own privacy policy. Nothing about this comes to me.</p>
      <p><strong>Spot alerts.</strong> If you turn these on, Lineside sends my server your spots' station codes, the train types you've chosen, how much warning you want and an Apple push code (a "device token"), so a notification can reach your device through Apple's push service. Your location is never sent, and the push code doesn't identify you. I keep these only to send the alerts; they're deleted as soon as you turn alerts off, and automatically if Lineside hasn't been in touch for 60 days. My lawful basis is your consent, which you can withdraw at any time in Lineside or in iOS Settings. Apple delivers the notifications under its own privacy policy.</p>
      <p><strong>Follow Live.</strong> If you follow a train on your Lock Screen, Lineside sends my server the train, the station code of the spot it's coming past and an Apple push code for that one Live Activity, so its updates can reach your device. Your location is never sent, and the push code doesn't identify you. It's deleted when the train has passed your spot, is cancelled or stops short, when you end the Live Activity, and in any case after 8 hours. My lawful basis is your consent: following is something you start, and you can stop it at any time.</p>

      <h2>Glovebox</h2>
      <p>Glovebox gets MOT history and recalls from the DVSA and vehicle tax from the DVLA through a small server I run (api.southby.app). To look a vehicle up, your device sends my server only its registration: never your location, your other vehicles or any identifier from Glovebox. The registration is sent in the body of the request, so it doesn't appear in web server logs, and my server never logs it. To avoid asking the DVSA and DVLA again for the same vehicle, my server keeps each answer in memory for up to six hours, then forgets it; it's never written to disk. To stop the service being used to work through the DVSA's and DVLA's records, it limits how many new lookups one address can make in an hour, keeping addresses only as a one-way hash, only in memory and only for an hour.</p>
      <p><strong>Fuel prices.</strong> If you use the Fuel tab and allow location, your device works out a grid square about 12 miles (20 km) across that you're in, and sends my server only that square's number, never your location. My server answers with the forecourts in that square and the squares around it, and your device works out which are nearest. The square isn't stored or logged by me, and Glovebox doesn't track where you go. My server gets the prices from the UK Government's Fuel Finder service; nothing about you is sent to it. You can say no to location and use the rest of Glovebox as before.</p>
      <p><strong>MOT centres.</strong> When a vehicle's MOT is due within a month, Glovebox can show the testing centres near you. It works the same way as fuel prices: your device sends my server only the number of the grid square about 12 miles (20 km) across that you're in, and the vehicle's MOT test class (car, motorbike and so on), never your location or the vehicle's registration. My server answers with the approved centres in that area, and your device works out which are nearest.</p>
      <p>Your vehicles, their names and your own dates are kept on your device and synced through your own iCloud to your other devices; your reminder settings sync the same way. MOT and tax reminders are worked out and scheduled on your device, with no server involved. Adding a date to Calendar uses Apple's own screen, so Glovebox never has access to your calendars. A shared MOT history PDF is made on your device and goes only where you send it.</p>
      <p>Glovebox+ is a subscription handled by Apple through the App Store. Glovebox checks it on your device; nothing about your subscription is sent to me.</p>

      <h2>Flurry</h2>
      <p>Flurry gets snow reports, warnings and forecasts from a small server I run (api.southby.app), which collects them from the Met Office, airports' weather reports and public #uksnow posts on Bluesky and Mastodon. Showing the map sends nothing about you.</p>
      <p><strong>Reporting snow.</strong> When you say it's snowing, or that it's stopped, Flurry sends my server only the first part of your postcode (a postcode district, such as SN25), how heavy the snow is, from 0 to 10, and whether it's settling on the ground. If you use your location to find your postcode district, Flurry works it out on your device from a list of every district's centre that it downloads; your location is never sent. Reports are shown to everyone on the map for three hours and kept for a day, then deleted. They aren't linked to you or your device. To stop the same person reporting over and over, my server remembers the address a report came from for 15 minutes, in memory only, then forgets it.</p>
      <p><strong>Your places.</strong> If you save places to keep an eye on (up to five, each a name you choose and a postcode district), they're stored on your device. To show each place's chance of snow, the nearest weather station's latest report and the reports near it, Flurry asks my server about each district, sending only the district; a place's name is never sent. Whether a Met Office warning covers a place is worked out on your device.</p>
      <p><strong>Where you are.</strong> If you allow location, the top of Places shows the snow where you are, as Apple's Weather app does. Flurry works out your postcode district on your device and asks my server about that district only, as it does for a saved place; your location is never sent to my server. To show the town's name (such as Swindon), Flurry asks Apple's Maps service, which receives your location for that purpose under Apple's own privacy policy.</p>
      <p><strong>Snow alerts.</strong> If you turn these on, Flurry sends my server the postcode district of each place you've chosen alerts for (up to five, never their names), which alerts you've chosen (warnings, a chance-of-snow level, snow nearby, and with Flurry+ heavy snow, snow settling nearby and snow within the hour) and an Apple push code (a "device token"), so a notification can reach your device through Apple's push service. Your location is never sent, and the push code doesn't identify you. My server keeps these only to send the alerts, with a note of which alerts it has sent so none repeats, kept for three days. They're deleted as soon as you turn alerts off, and automatically if Flurry hasn't been in touch for 60 days. My lawful basis is your consent, which you can withdraw at any time in Flurry or in iOS Settings. Apple delivers the notifications under its own privacy policy.</p>
      <p>Like any web server, mine sees your device's IP address. I don't link it to you or use it for anything except keeping the service secure and working, and server logs are deleted within 14 days.</p>
      <p><strong>iCloud.</strong> Your places and settings sync through your own iCloud account to your other devices, if you use iCloud. They go to Apple, not to me, and I can't see them.</p>
      <p><strong>Widgets.</strong> Flurry's widgets show your first place. The app shares that place's name and postcode district with its widgets on your device (an App Group), and the widget asks my server for that district's forecast and the current warnings, sending only the district, as the app does.</p>
      <p>Flurry+ is a one-off purchase handled by Apple through the App Store. Flurry checks it on your device; nothing about your purchase is sent to me.</p>

      <h2>Kerbside</h2>
      <p>Kerbside gets bus timetables, live bus positions and disruptions from a small server I run (api.southby.app), which collects them from the Department for Transport's Bus Open Data Service. To show buses, stops and lines, Kerbside sends my server the area of the map you're looking at, a stop or line code, or what you've typed into search. "Near You" is worked out on your device and sent only as an area of the map around you, never your location itself. Your saved stops are stored on your device and synced through your own iCloud.</p>
      <p><strong>Tracking a bus.</strong> If you choose "Track This Bus", Kerbside shows the bus on your Lock Screen and in the Dynamic Island (a Live Activity). To keep it up to date, Kerbside sends my server the journey's timetable code and date, the code of your stop, how many stops' warning you want and an Apple push code for that one Live Activity, so updates can reach your device through Apple's push service. Your location is never sent, and the push code doesn't identify you. I keep these only while the bus is being tracked: they're deleted when it passes your stop, when you stop tracking, or after 3 hours at most. Apple delivers the updates under its own privacy policy.</p>
      <p><strong>Disruption alerts.</strong> If you turn these on, Kerbside sends my server the codes of your saved stops, whether you want alerts about the stop itself only, and an Apple push code (a "device token"), so a notification can reach your device through Apple's push service. Your location is never sent, and the push code doesn't identify you. My server keeps these only to send the alerts, with a note of which disruptions it has already seen at those stops so none repeats. They're deleted as soon as you turn alerts off, and automatically if Kerbside hasn't been in touch for 60 days. My lawful basis is your consent, which you can withdraw at any time in Kerbside or in iOS Settings. Apple delivers the notifications under its own privacy policy.</p>
      <p>Like any web server, mine sees your device's IP address. I don't link it to you or use it for anything except keeping the service secure and working, and server logs are deleted within 14 days.</p>

      <h2>Settee</h2>
      <p>Settee communicates only with Kodi on your own local network. It needs iOS's Local Network permission to find and control Kodi, and it doesn't contact any other device or service. When you tap Wake, it sends a standard Wake-on-LAN message across your home network to switch Kodi on; that message never leaves your network. The address of your Kodi (including its network hardware address, which Settee learns from Kodi so it can wake it), and any username and password you enter for it, are stored on your device and synced through your own iCloud to your other devices, with the password kept in iCloud Keychain. Nothing about your library, what you watch or your network is sent to me.</p>
      <p>Settee+ and its free trial are one-off purchases handled by Apple through the App Store. Settee checks them on your device; nothing about your purchase is sent to me.</p>

      <h2>Information from Apple</h2>
      <p>Apple may provide me with aggregated, anonymous App Store information, such as download numbers. If you have chosen to share analytics with app developers in your device settings, Apple may also share anonymised crash reports and usage statistics. I use these only to fix problems and improve the apps. They do not identify you.</p>

      <h2>When you contact me</h2>
      <p>If you email support@southby.app or privacy@southby.app, I receive your email address, your name if you include it, and whatever you write. I use this only to reply and help with your query. My lawful basis is legitimate interests: responding to people who get in touch. I keep support emails for up to 24 months, then delete them, unless I need them longer to resolve an ongoing issue. Email is delivered through my email provider, which processes it on my behalf.</p>

      <h2>This website</h2>
      <p>southby.app uses no cookies, analytics or tracking. The site is hosted by GitHub Pages, and GitHub may log visitors' IP addresses for security and operational purposes under its own privacy statement.</p>

      <h2>Sharing your data</h2>
      <p>I do not sell, rent or share personal data with anyone, except where required by law.</p>

      <h2>International transfers</h2>
      <p>My service providers (such as my email, website and server hosts) may process data outside the UK. Where they do, appropriate safeguards required by UK data protection law apply.</p>

      <h2>Your rights</h2>
      <p>Under UK data protection law you have the right to ask for a copy of your personal data, and to ask me to correct, delete or restrict it, or to object to how I use it. Since my apps don't collect personal data, this mainly applies to emails you've sent me. To make a request, email <a href="mailto:privacy@southby.app">privacy@southby.app</a>. I'll respond within one month.</p>
      <p>If you're unhappy with how I've handled your data, you can complain to the Information Commissioner's Office at <a href="https://ico.org.uk/make-a-complaint/">ico.org.uk</a>. I'd appreciate the chance to put things right first.</p>

      <h2>Children</h2>
      <p>My apps are suitable for general audiences and do not knowingly collect personal data from anyone, including children.</p>

      <h2>Changes to this policy</h2>
      <p>If an app's data practices change, for example if a future feature needs a server, I'll update this policy before the change goes live and revise the date at the top of this page.</p>
    </article>
  </main>"""
page("privacy/index.html", "Privacy Policy — southby.app",
     "How southby.app's apps, Afon, Concourse, Settee, Lineside, Glovebox, Flurry and Kerbside, handle your personal data.", privacy_body)

# ---------------------------------------------------------------- Concourse: a shared train
# "Share So Others Can Follow" links (https://southby.app/concourse/follow/?d=…&f=…) open Concourse where
# it's installed (a universal link, see the apple-app-site-association file below) and this page otherwise.
page("concourse/follow/index.html", "Follow a train — Concourse",
     "Someone has shared a train with you. Open the link on an iPhone or iPad with Concourse to follow it.",
     """  <main>
    <div class="wrap hero">
      <span class="icon lg" aria-hidden="true"><img src="/assets/icons/concourse.svg?v=""" + str(VERSION) + """" alt="" width="120" height="120"></span>
      <h1>Follow this train.</h1>
      <p>Someone has shared a train with you. Open this link on an iPhone or iPad with Concourse and you'll get a notification for its platform, any delay, when it leaves and when it arrives.</p>
      <a class="btn" href="/concourse/">About Concourse</a>
    </div>
  </main>""", app="concourse")

# Universal links: lets "Share So Others Can Follow" links open the Concourse app. GitHub Pages only
# publishes the hidden .well-known folder because _config.yml includes it.
os.makedirs(os.path.join(ROOT, ".well-known"), exist_ok=True)
with open(os.path.join(ROOT, ".well-known", "apple-app-site-association"), "w") as f:
    f.write("""{
  "applinks": {
    "details": [
      {
        "appIDs": ["L9U83YL7ZP.app.southby.concourse"],
        "components": [{ "/": "/concourse/follow/*", "comment": "Share So Others Can Follow" }]
      }
    ]
  }
}
""")
with open(os.path.join(ROOT, "_config.yml"), "w") as f:
    f.write('# GitHub Pages: publish the .well-known folder (universal links). Written by _build/build_site.py.\ninclude: [".well-known"]\n')

# ---------------------------------------------------------------- 404
page("404.html", "Page not found — southby.app", "Page not found.",
     """  <main>
    <div class="wrap hero">
      <h1>Not found.</h1>
      <p>That page doesn't exist. <a href="/">Go to the home page</a>.</p>
    </div>
  </main>""")

print("built")
