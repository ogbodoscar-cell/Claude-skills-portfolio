# -*- coding: utf-8 -*-
"""Worked example: the carousel Oscar approved on 4 December 2026 (AI voice scams).
Read it to learn the level of finish. Do NOT reuse its scenes, cast or layout for another article."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import kit

CAST = {
 "officer":   {"body": "Device", "face": "Concerned", "hair": "Bun", "accessory": "GlassRound"},
 "shock":     {"body": "PointingUp", "face": "Fear", "hair": "Bun", "accessory": "GlassRound"},
 "fraud2":    {"body": "Hoodie", "face": "Cheeky", "hair": "HatHip", "accessory": "SunglassWayfarer", "facialHair": "Goatee"},
 "boss":      {"body": "BlazerBlackTee", "face": "Smile", "hair": "FlatTop", "facialHair": "FullMedium"},
 "colleague": {"body": "Paper", "face": "Calm", "hair": "Afro", "accessory": "GlassClubmaster"},
 "officerOk": {"body": "Device", "face": "Smile", "hair": "Bun", "accessory": "GlassRound"},
 "worried":   {"body": "ArmsCrossed", "face": "ConcernedFear", "hair": "Bun", "accessory": "GlassRound"},
}
c = kit.Carousel("Your CEO is calling. Or is it?", CAST, key="ai-voice-scams")

# 1 cover

c.page('navy', c.head('Your CEO is calling.', 'Or is it?', 104),
     c.e('AI can now copy a voice, so a familiar one should no longer be enough to release your money.', 'say'),
     '<div class="glow" style="left:560px;bottom:-120px"></div>'
     + c.fig('fraud2', 640, 420) + c.fig('officer', 20, 440)
     + '<div class="bubble tail-r" style="left:480px;bottom:575px">' + c.e('“Send ₦50 million. Now!”', 'bt') + '</div>', 715)
# 2
c.page('white', c.head('It starts with an', 'urgent request'),
     c.e('A message and a call seem to come from your boss, and a good finance officer naturally wants to help.', 'say'),
     c.fig('officer', 590, 470)
     + '<div class="bubble msg" style="left:70px;bottom:510px">' + c.e('Are you at your desk?', 'bt') + '</div>'
     + '<div class="bubble msg" style="left:70px;bottom:385px">' + c.e('I need ₦50 million sent today.', 'bt') + '</div>'
     + '<div class="bubble msg hot" style="left:70px;bottom:260px">' + c.e('Please hurry!', 'bt') + '</div>'
     + '<div class="credit" style="left:70px;bottom:60px;width:500px">' + c.e('An illustration of a scenario described by the Central Bank’s risk management director.', '') + '</div>', 640)
# 3
bars = ''.join(f'<i style="height:{h}px"></i>' for h in (40, 90, 150, 70, 120, 50))
c.page('navy', c.head('But that voice', 'may be a copy'),
     c.e('AI can clone voices and fake videos, so ask whether you can prove it is real, and not merely whether it sounds real.', 'say'),
     '<div class="portrait" style="left:60px;bottom:170px"><div class="face">' + c.figs['boss'] + '</div></div>'
     + f'<div class="wave" style="left:455px;bottom:270px">{bars}</div>' + c.fig('fraud2', 610, 450)
     + '<div class="tag" style="left:75px;bottom:75px">' + c.e('What you hear', '') + '</div>'
     + '<div class="tag red" style="left:560px;bottom:75px">' + c.e('Who may be talking', '') + '</div>', 690)
# 4
c.page('white', c.head('And your own staff', 'press send'),
     c.e('Nobody needs to hack your account, because your officer passes every security check and makes the payment personally.', 'say'),
     '<div class="phone" style="left:90px;bottom:-40px">' + c.e('New transfer', 'pt') + c.e('₦50,000,000', 'amt') + c.e('To: new account', 'to')
     + '<div class="ok">✓ Password</div><div class="ok">✓ Security code</div><div class="send">' + c.e('SEND', '', 'span') + '</div></div>'
     + c.fig('shock', 590, 470), 680)
# 5
WINGS = '<svg viewBox="0 0 400 160"><g fill="#FFFFFF" stroke="#94712A" stroke-width="5" stroke-linejoin="round"><path d="M100 80C70 20 30 8 6 14c12 12 14 22 24 26-12 2-18 4-22 8 14 6 20 14 34 14-8 6-12 10-14 16 22 10 46 12 72 2Z"/><path d="M300 80c30-60 70-72 94-66-12 12-14 22-24 26 12 2 18 4 22 8-14 6-20 14-34 14 8 6 12 10 14 16-22 10-46 12-72 2Z"/></g><rect x="90" y="40" width="220" height="110" rx="14" fill="#E6C77C" stroke="#FFFFFF" stroke-width="8"/><text x="200" y="122" text-anchor="middle" font-family="LXSerif,Georgia,serif" font-weight="700" font-size="74" fill="#17275C">₦</text></svg>'
notes = ''.join(f'<div class="note" style="left:{x}px;bottom:{y}px;transform:rotate({r}deg) scale({s})">{WINGS}</div>'
                for x, y, r, s in ((430, 225, -10, 1.0), (680, 345, 14, .92), (450, 465, -18, .7), (730, 535, 18, .62), (665, 175, 8, .85)))
c.page('navy', c.head('Do not count', 'on a refund'),
     c.e('The Central Bank’s draft rules attach conditions, such as a report within 72 hours, and do not clearly cover companies, so ask your bank in writing.', 'say'),
     notes + c.fig('worried', 20, 450)
     + '<div class="credit light" style="left:500px;bottom:34px;width:510px">' + c.e('Draft rules of November 2025. No final version found at 29 November 2026.', '') + '</div>', 690)
# 6
steps = ['End the call.', 'Ring back on a number you already have.', 'Get a second person to check the account.', 'Write down who checked.']
cards = ''.join(f'<div class="step"><b>{k}</b>' + c.e(t, '') + '</div>' for k, t in enumerate(steps, 1))
c.page('white', c.head('So hang up,', 'and then check'),
     c.e('A “yes” on the same call does not count, so follow these four steps.', 'say'),
     f'<div class="steps">{cards}</div>' + c.fig('officerOk', 700, 390), 590)
# 7
c.page('navy', c.head('Set your guard', 'before it rings'),
     c.e('Use two approvers for large sums, lower any payment limit that is higher than you need, and check hardest when a request is new, unusual, urgent or secret.', 'say'),
     c.fig('officerOk', 30, 450) + c.fig('colleague', 600, 450, 0, 'transform:scaleX(-1)')
     + '<div class="shield"><svg viewBox="0 0 200 230"><path d="M100 6 192 40v70c0 60-40 95-92 114C48 205 8 170 8 110V40Z" fill="#C5A35C" stroke="#FFFFFF" stroke-width="8"/><path d="m55 112 32 32 60-65" fill="none" stroke="#17275C" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></svg></div>', 740)
# 8 the question that matters
c.page('white', c.head('If a fake you asked for ₦50 million today,', 'would your team pay?', 80),
     c.e('A confident answer names the check that would stop the payment, and the person who must carry it out.', 'say'),
     '<div class="portrait" style="left:80px;bottom:170px"><div class="face">' + c.figs['boss'] + '</div></div>'
     + '<div class="portrait twin" style="left:630px;bottom:170px"><div class="face">' + c.figs['boss'] + '</div></div>'
     + '<div class="qmark">?</div>'
     + '<div class="tag dark" style="left:200px;bottom:75px">' + c.e('You', '') + '</div>'
     + '<div class="tag red" style="left:705px;bottom:75px">' + c.e('A fake you', '') + '</div>', 770)
# 9 who can help
c.page('navy', c.head('Not sure of', 'your answer?', 90),
     c.e('Lexamor Partners is an AI transformation consultancy, and we can help you find that answer before a fraudster does, so reach out to us.', 'say')
     + '<div class="contact"><b>Email</b>' + c.e('Lexamorpartners@gmail.com', 'big') + '<b>Phone</b>' + c.e('+234 902 080 1777', 'big')
     + c.e('lexamorpartners.substack.com', 'web') + '</div>',
     c.fig('boss', 90, 270) + c.fig('officerOk', 700, 270, 0, 'transform:scaleX(-1)')
     + '<div class="disc">' + c.e('General information, and not legal advice.', '') + '</div>', 1000)

c.build('AI voice scams carousel')
