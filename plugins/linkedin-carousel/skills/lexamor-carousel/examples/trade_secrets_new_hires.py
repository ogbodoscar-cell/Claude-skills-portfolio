# -*- coding: utf-8 -*-
"""Worked example: story and writing Oscar approved on 5 December 2026 (trade secrets and new hires).
Learn the method from it. Do NOT reuse its scenes, cast or layout for another article."""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import kit

CAST = {
 "hire":    {"body": "ButtonShirt", "face": "SmileBig", "hair": "MediumBangs"},
 "boss":    {"body": "PoloSweater", "face": "Smile", "hair": "ShortWavy", "facialHair": "FullMedium"},
 "oldco":   {"body": "PointingUp", "face": "Serious", "hair": "ShortCurly", "accessory": "GlassClubmaster"},
 "judge":   {"body": "Turtleneck", "face": "Solemn", "hair": "GrayBun", "accessory": "GlassRound"},
 "seeker":  {"body": "Explaining", "face": "Suspicious", "hair": "Afro", "accessory": "GlassRoundThick"},
 "mover":   {"body": "SportyShirt", "face": "Cheeky", "hair": "MediumBangs"},
 "puzzled": {"body": "Whatever", "face": "Concerned", "hair": "Twists"},
 "cust1":   {"body": "Dress", "face": "Concerned", "hair": "Bun"},
 "cust2":   {"body": "Sweater", "face": "Suspicious", "hair": "FlatTop", "facialHair": "Goatee"},
 "join":    {"body": "Coffee", "face": "Smile", "hair": "LongCurly"},
 "leave":   {"body": "Shirt", "face": "Calm", "hair": "Short", "accessory": "GlassRound"},
 "owner":   {"body": "ArmsCrossed", "face": "ConcernedFear", "hair": "Turban", "accessory": "GlassClubmaster"},
 "helper":  {"body": "BlazerBlackTee", "face": "Smile", "hair": "FlatTop", "facialHair": "FullMedium"},
 "helper2": {"body": "Paper", "face": "Smile", "hair": "BunFancy"},
}

CSS = """
.a{position:absolute}
.paper{position:absolute;background:#fff;color:#17275C;border:5px solid #17275C;border-radius:18px;padding:22px 24px;box-shadow:0 16px 30px rgba(9,15,45,.25)}
.paper .pt{font:700 34px/1.2 LXSerif;margin-bottom:16px}
.paper i{display:block;height:12px;border-radius:6px;background:#D5D9E8;margin-top:14px}
.stamp{position:absolute;border:7px solid #B23A2E;color:#B23A2E;border-radius:14px;padding:6px 20px;background:rgba(255,255,255,.94);transform:rotate(-9deg);z-index:4}
.stamp p{font:700 36px LXSans;letter-spacing:3px;white-space:nowrap}
.plate{position:absolute;background:#fff;color:#17275C;border-radius:20px;border-bottom:12px solid #C5A35C;text-align:center;padding:18px 14px;z-index:3}
.plate p{font:700 34px/1.25 LXSans}
.note-card{position:absolute;background:#fff;color:#17275C;border-radius:26px;border-left:16px solid #C5A35C;padding:24px 32px;z-index:3}
.note-card p{font:600 33px/1.38 LXSans}
.proof{position:absolute;left:70px;width:590px;display:flex;flex-direction:column;gap:22px;z-index:3}
.proof .step{min-height:128px}.proof .step p{font-size:35px}
.src{position:absolute;z-index:3}.src p{font:400 27px/1.4 LXSans;opacity:.82}
.case{position:absolute;left:70px;width:940px;background:#17275C;color:#fff;border-radius:30px;padding:24px 36px 26px 250px;z-index:3;min-height:196px}
.case .yr{position:absolute;left:30px;top:50%;margin-top:-80px;width:180px;height:160px;border-radius:24px;background:#E6C77C;color:#17275C;display:flex;flex-direction:column;align-items:center;justify-content:center}
.case .yr .n{font:700 76px/1 LXSerif}.case .yr .u{font:700 28px/1.2 LXSans}
.case .name{font:700 33px/1.28 LXSerif;color:#E6C77C;margin-bottom:8px}
.case .what{font:400 30px/1.35 LXSans}
.sheet{position:absolute;width:640px;background:#fff;color:#17275C;border-radius:26px;overflow:hidden;box-shadow:0 22px 44px rgba(0,0,0,.35);z-index:3}
.sheet .top{background:#C5A35C;padding:18px 30px}.sheet .top p{font:700 36px LXSans}
.row{display:grid;grid-template-columns:1fr 1fr;padding:17px 30px;border-bottom:3px solid #E3E6F0}.row p{font:600 32px LXSans}.row p+p{opacity:.65}
.door{position:absolute;top:0;width:270px;height:420px;border-radius:135px 135px 0 0;border:14px solid #17275C;background:#EEF0F8}
.sign{position:absolute;color:#fff;border-radius:50px;padding:12px 26px;z-index:4}.sign p{font:700 32px LXSans;white-space:nowrap}
.four{position:absolute;left:70px;top:610px;width:940px;display:grid;grid-template-columns:1fr 1fr;gap:20px;z-index:3}
.four div{background:#17275C;color:#fff;border-radius:26px;padding:22px 28px;min-height:150px}
.four b{display:block;font:700 42px LXSerif;color:#E6C77C;margin-bottom:4px}.four p{font:400 30px/1.32 LXSans}
.key{position:absolute;width:218px;height:200px;border-radius:30px;background:#fff;color:#17275C;text-align:center;padding-top:22px;z-index:3}
.key svg{display:block;margin:0 auto 10px;width:82px;height:96px}.key p{font:700 30px/1.2 LXSans}
.key.open{background:#E6C77C}
"""

c = kit.Carousel("Trade secrets and new hires", CAST, key="trade-secrets-new-hires", extra_css=CSS)


def svg(w, h, body, left, bottom, z=3, extra=''):
    return (f'<svg class="a" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'style="left:{left}px;bottom:{bottom}px;z-index:{z};{extra}">{body}</svg>')


def folder(label, left, bottom, w=440):
    h = 300
    art = (f'<rect x="40" y="20" width="150" height="200" rx="8" fill="#fff" stroke="#17275C" stroke-width="6" transform="rotate(-9 115 120)"/>'
           f'<rect x="165" y="8" width="150" height="200" rx="8" fill="#fff" stroke="#17275C" stroke-width="6" transform="rotate(4 240 108)"/>'
           f'<rect x="280" y="26" width="130" height="190" rx="8" fill="#fff" stroke="#17275C" stroke-width="6" transform="rotate(12 345 121)"/>'
           f'<path d="M6 92h150l32 34h246v168H6Z" fill="#C5A35C" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>')
    return (svg(440, h, art, left, bottom, 3, f'width:{w}px;height:auto')
            + f'<div class="a" style="left:{left}px;width:{w}px;bottom:{bottom + round(52 * w / 440)}px;text-align:center;z-index:4;color:#17275C">'
            + c.e(label, '', 'p', f'font:700 {round(50 * w / 440)}px LXSerif') + '</div>')


# 1 cover: she walks in through the door carrying the folder
door = svg(520, 700, '<path d="M20 700V250C20 120 130 20 260 20s240 100 240 230v450Z" fill="#2B3F86" stroke="#C5A35C" stroke-width="14"/>', 30, -20, 1)
c.page('navy', c.head('Your new hire brought', 'her old files.', 82),
       c.e('Imagine your new sales manager arrives with a price list and a customer spreadsheet from the job she left on Friday. Is that a problem?', 'say'),
       door + c.fig('hire', 70, 420, 0, 'z-index:2') + folder('“Useful bits”', 70, 40, 420)
       + c.fig('boss', 650, 400)
       + '<div class="bubble msg" style="left:575px;bottom:535px">' + c.e('Welcome aboard!', 'bt') + '</div>', 700)

# 2 what is in the folder
papers = ''
for title, x, y, r in (('Price list', 55, 330, -6), ('Proposal template', 345, 385, 3), ('Customer list', 75, 70, 4)):
    papers += (f'<div class="paper" style="left:{x}px;bottom:{y}px;width:300px;height:238px;transform:rotate({r}deg)">'
               + c.e(title, 'pt') + '<i></i><i style="width:82%"></i><i style="width:64%"></i></div>')
c.page('white', c.head('Yes, they may be', 'trade secrets.', 94),
       c.e('A trade secret is private information that gives a business its edge, and if her old employer finds it in your hands, you can be pulled into a dispute.', 'say'),
       papers + c.fig('oldco', 610, 420)
       + '<div class="bubble msg hot" style="left:430px;bottom:215px;z-index:5">' + c.e('Those are ours!', 'bt') + '</div>', 690)

# 3 the US case
bench = ('<rect x="0" y="0" width="470" height="40" rx="12" fill="#E6C77C"/><rect x="26" y="40" width="418" height="190" fill="#C5A35C"/>'
         '<rect x="62" y="70" width="150" height="130" rx="10" fill="none" stroke="#17275C" stroke-width="8"/>'
         '<rect x="258" y="70" width="150" height="130" rx="10" fill="none" stroke="#17275C" stroke-width="8"/>')
gavel = ('<g transform="rotate(-28 80 60)"><rect x="20" y="20" width="100" height="56" rx="12" fill="#fff"/><rect x="62" y="70" width="18" height="92" rx="8" fill="#fff"/></g>')
c.page('navy', c.head('This is being fought', 'in a US court.', 92),
       c.e('In the US case of Apple Inc. v. Liu, Apple alleges that former employees took its secrets to OpenAI, their new employer. OpenAI and those employees deny wrongdoing.', 'say'),
       c.fig('judge', 385, 310, 285) + svg(470, 230, bench, 305, 270, 2) + svg(180, 170, gavel, 705, 480, 4)
       + '<div class="plate" style="left:50px;bottom:325px;width:235px">' + c.e('Apple says: you took them', '') + '</div>'
       + '<div class="plate" style="left:795px;bottom:325px;width:235px">' + c.e('Liu and OpenAI say: no', '') + '</div>'
       + '<div class="note-card" style="left:70px;right:70px;bottom:44px">'
       + c.e('No court has decided who is right, yet OpenAI, the new employer, reportedly agreed in October not to use the disputed material and to take forensic copies of 14 employees’ devices.', '') + '</div>', 720)
# 3's bench sits above the judge's lower half
c.pages[-1] = (c.pages[-1][0], c.pages[-1][1], c.pages[-1][2],
               c.pages[-1][3].replace('left:305px;bottom:270px;z-index:2', 'left:305px;bottom:250px;z-index:3'), c.pages[-1][4])

# 4 proof, turned round
steps = ['The information was truly confidential.', 'It was shared with a duty to keep it so.', 'Unauthorised use of it caused you harm.']
cards = ''.join(f'<div class="step"><b>{k}</b>' + c.e(t, '') + '</div>' for k, t in enumerate(steps, 1))
lens = ('<circle cx="95" cy="95" r="74" fill="rgba(197,163,92,.18)" stroke="#C5A35C" stroke-width="20"/>'
        '<path d="m150 150 66 66" stroke="#17275C" stroke-width="30" stroke-linecap="round"/>')
c.page('white', c.head('What if your own', 'files walk out?', 92),
       c.e('Two law firm commentaries say Nigeria has no dedicated trade secrets statute, so you lean on contracts and on breach of confidence, where you must prove three things.', 'say'),
       f'<div class="proof" style="top:715px">{cards}</div>' + c.fig('seeker', 690, 370) + svg(230, 230, lens, 665, 400, 4)
       + '<div class="src" style="left:70px;bottom:40px;width:590px">' + c.e('Advocaat Law Practice, October 2025, which sets out the three points, and Stren & Blan, June 2026.', '') + '</div>', 690)

# 5 the non-compete
barrier = ('<rect x="40" y="90" width="44" height="260" rx="10" fill="#fff"/>'
           + ''.join(f'<rect x="{80 + i * 86}" y="140" width="86" height="64" fill="{"#B23A2E" if i % 2 == 0 else "#fff"}"/>' for i in range(5))
           + '<circle cx="62" cy="172" r="42" fill="#C5A35C"/>')
usb = ('<g transform="rotate(-12 110 60)"><rect x="40" y="30" width="120" height="66" rx="14" fill="#E6C77C"/><rect x="156" y="42" width="48" height="42" fill="#fff"/>'
       '<path d="M8 40h22M0 64h30M12 88h18" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>')
c.page('navy', c.head('“But we have a', 'non-compete!”', 94),
       c.e('A non-compete is a clause that limits where a former employee may work. However, it cannot tell you which files are sitting on her drive.', 'say'),
       c.fig('mover', 40, 420) + svg(520, 350, barrier, 420, 20, 3)
       + svg(220, 130, usb, 720, 450, 4, 'width:300px;height:auto')
       + '<div class="tag dark" style="left:505px;bottom:60px;background:#fff;color:#17275C">' + c.e('Her next job: blocked', '') + '</div>'
       + '<div class="tag red" style="left:705px;bottom:375px">' + c.e('Your files: gone', '') + '</div>', 690)


# 6 how long
def case(top, num, unit, name, what):
    return (f'<div class="case" style="top:{top}px"><div class="yr">' + c.e(num, 'n') + c.e(unit, 'u') + '</div>'
            + c.e(name, 'name') + c.e(what, 'what') + '</div>')


c.page('white', c.head('And how long', 'can it last?', 88),
       c.e('Section 68(1)(e) of the Federal Competition and Consumer Protection Act 2018 does not prohibit a restraint of up to two years, and Olisa Agbakoba Legal argues it must still be reasonable.', 'say'),
       case(700, '1', 'year', 'Koumoulis v. Leventis Motors Limited, 1973',
            'As reported, the Supreme Court found it reasonable, which is the test.')
       + case(962, '5', 'years', 'La Casera Company Plc v. Gangadharam, 2025',
              'Per published commentary, upheld on appeal for similar work, but an endless ban was not.')
       + '<div class="src" style="left:70px;bottom:30px;width:940px">'
       + c.e('La Casera’s trial decision came before the 2018 Act, so it does not settle the two-year rule. Do not copy a number from a template.', '') + '</div>', 705)

# 7 the customer list is about people
rows = ''.join('<div class="row">' + c.e(a, '') + c.e(b, '') + '</div>' for a, b in
               (('Customer A', '080 ••• ••••'), ('Customer B', '081 ••• ••••'), ('Customer C', '090 ••• ••••')))
lock = ('<path d="M45 90V60a45 45 0 0 1 90 0v30" fill="none" stroke="#fff" stroke-width="22"/>'
        '<rect x="16" y="88" width="148" height="120" rx="20" fill="#C5A35C" stroke="#fff" stroke-width="8"/><circle cx="90" cy="138" r="17" fill="#17275C"/><rect x="82" y="144" width="16" height="36" fill="#17275C"/>')
c.page('navy', c.head('That customer list', 'is about people.', 90),
       c.e('It holds names and phone numbers, so under sections 24 and 25 of the Nigeria Data Protection Act 2023 you need a lawful basis to use it. On our reading, “she already had it” is not one.', 'say'),
       c.fig('cust1', 650, 270, 20) + c.fig('cust2', 850, 250, 20)
       + '<div class="sheet" style="left:60px;bottom:90px">' + '<div class="top">' + c.e('Customer spreadsheet', '') + '</div>' + rows + '</div>'
       + svg(180, 216, lock, 610, 340, 4), 765)

# 8 both doors
four = ''.join('<div><b>' + c.e(t, '', 'span') + '</b>' + c.e(d, '') + '</div>' for t, d in (
    ('Bag', 'Files and devices coming in or going out.'),
    ('Keys', 'Logins, shared drives and apps still open.'),
    ('Tools', 'AI chatbots, personal email and cloud storage.'),
    ('Book', 'Who confirmed what, written down and dated.')))
c.page('white', c.head('So check at', 'both doors.', 86),
       c.e('If her folder is already in, stop using it and get advice before anyone deletes or forwards it. Then check these whenever someone joins or leaves.', 'say'),
       f'<div class="four" style="top:640px">{four}</div>'
       + '<div class="a" style="left:110px;bottom:0;width:270px;height:300px"><div class="door" style="height:300px"></div></div>'
       + '<div class="a" style="left:700px;bottom:0;width:270px;height:300px"><div class="door" style="height:300px;border-color:#B23A2E"></div></div>'
       + c.fig('join', 150, 190) + c.fig('leave', 740, 190)
       + '<div class="sign" style="left:395px;bottom:190px;background:#17275C">' + c.e('← Joining', '') + '</div>'
       + '<div class="sign" style="left:480px;bottom:90px;background:#B23A2E">' + c.e('Leaving →', '') + '</div>', 630)


# 9 the question that matters
def key(left, label, is_open):
    shackle = 'M18 46V30a22 22 0 0 1 44 0v6' if is_open else 'M18 46V30a22 22 0 0 1 44 0v16'
    mark = ('<text x="40" y="84" text-anchor="middle" font-family="LXSerif" font-weight="700" font-size="40" fill="#fff">?</text>' if is_open
            else '<path d="m25 70 11 11 21-23" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    art = (f'<svg viewBox="0 0 80 100"><path d="{shackle}" fill="none" stroke="#17275C" stroke-width="10" stroke-linecap="round"/>'
           f'<rect x="6" y="44" width="68" height="52" rx="10" fill="{"#B23A2E" if is_open else "#1E7A46"}"/>{mark}</svg>')
    return f'<div class="key{" open" if is_open else ""}" style="left:{left}px;bottom:385px">' + art + c.e(label, '') + '</div>'


c.page('navy', c.head('When someone last left, how did you know', 'every login was closed?', 76),
       c.e('Section 31 of the Cybercrimes (Prohibition, Prevention, etc.) Act 2015 requires leaving staff to surrender all codes and access rights immediately, but you still need to know which logins exist.', 'say'),
       key(60, 'Email', False) + key(307, 'Shared drive', False) + key(554, 'Business apps', True) + key(801, 'AI tools', True)
       + c.fig('owner', 390, 290, -30)
       + '<div class="src" style="left:70px;bottom:50px;width:280px">' + c.e('Based on the copy of the Act we read.', '') + '</div>', 755)

# 10 who can help
c.page('white', c.head('Not sure of', 'your answer?', 90),
       c.e('Lexamor Partners is an AI transformation consultancy, and we can help you answer it and put clear rules around your files, logins and AI tools, so reach out to us.', 'say')
       + '<div class="contact" style="background:#17275C;color:#fff"><b>Email</b>' + c.e('Lexamorpartners@gmail.com', 'big') + '<b>Phone</b>' + c.e('+234 902 080 1777', 'big')
       + c.e('lexamorpartners.substack.com', 'web') + '</div>',
       c.fig('helper', 80, 230, -20) + c.fig('helper2', 770, 230, -20, 'transform:scaleX(-1)')
       + '<div class="disc" style="bottom:50px">' + c.e('General information, and not legal advice.', '') + '</div>', 1060)

c.build('Trade secrets and new hires carousel')
