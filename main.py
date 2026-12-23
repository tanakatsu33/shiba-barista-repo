"""Deterministic, offline Pillow illustration: a Shiba's careful first pour."""
import math
import os
from PIL import Image, ImageDraw, ImageFilter

S = 3
W = H = 1024
im = Image.new('RGB', (W*S, H*S), '#624333')
d = ImageDraw.Draw(im)


def box(b):
    return tuple(round(v*S) for v in b)


def ellipse(b, fill, outline=None, width=1):
    d.ellipse(box(b), fill, outline, round(width*S))


def line(points, fill, width=1):
    d.line([(round(x*S), round(y*S)) for x, y in points], fill, round(width*S), joint='curve')


def path(commands, fill=None, stroke=None, width=1):
    pts = []
    cur = (0, 0)
    for cmd in commands:
        if cmd[0] == 'M':
            cur = cmd[1:]
            pts.append(cur)
        elif cmd[0] == 'L':
            cur = cmd[1:]
            pts.append(cur)
        elif cmd[0] == 'C':
            p0 = cur
            p1, p2, p3 = cmd[1:3], cmd[3:5], cmd[5:7]
            for j in range(1, 41):
                t = j/40
                u = 1-t
                pts.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                            u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
            cur = p3
    scaled = [(round(x*S), round(y*S)) for x, y in pts]
    if fill:
        d.polygon(scaled, fill)
    if stroke:
        d.line(scaled, stroke, round(width*S), joint='curve')


# Quiet plaster, a little lighter behind the character.
for y in range(H):
    t = y/H
    color = (int(119-34*t), int(83-24*t), int(61-16*t))
    d.rectangle((0,y*S,W*S,(y+1)*S), fill=color)
# Soft pendant halos are the only blurred elements.
glow = Image.new('RGB', im.size, 'black')
g = ImageDraw.Draw(glow)
for cx, cy in [(128, 183), (885, 155)]:
    g.ellipse(box((cx-114,cy-103,cx+114,cy+103)), fill='#684322')
glow = glow.filter(ImageFilter.GaussianBlur(44*S))
from PIL import ImageChops
im = ImageChops.add(im, glow)
d = ImageDraw.Draw(im)
# Café shelf and simple pottery silhouettes.
line([(20,346),(1005,346)], '#442f26', 17)
line([(20,336),(1005,336)], '#b2855c', 8)
for x, y, color in [(50,276,'#c5b794'), (117,267,'#9baf95'), (824,272,'#c7a67b'), (907,260,'#b8b49a')]:
    d.rounded_rectangle(box((x,y,x+49,331)), radius=9*S, fill=color)
    ellipse((x+36,y+12,x+66,y+43), None, color, 7)
    line([(x+9,y+7),(x+37,y+7)], '#e2cfaa', 3)
for x, y in [(128,181),(885,153)]:
    line([(x,0),(x,y-48)], '#332b25', 5)
    path([('M',x-57,y),('C',x-48,y-60,x+48,y-60,x+57,y),('L',x-57,y)], '#263a33')
    ellipse((x-57,y-7,x+57,y+13), '#e9bc70')
    ellipse((x-38,y-4,x+38,y+8), '#ffe9ac')

# Counter, with deliberately sparse flowing wood grain.
path([('M',0,803),('L',1024,777),('L',1024,1024),('L',0,1024)], '#ad6c40')
line([(0,803),(1024,777)], '#e5ad70', 8)
for y in [835,879,944,999]:
    path([('M',0,y),('C',230,y-19,350,y+18,532,y-1),('C',713,y-22,862,y+9,1024,y-7)], stroke='#915330', width=3)
path([('M',40,915),('C',113,888,186,914,239,909),('C',298,903,331,887,387,899)], stroke='#c48a53', width=3)
ellipse((90,952,188,971), None, '#975b35', 3)
ellipse((113,957,164,966), None, '#975b35', 2)
# Character shoulders, cream sleeves, green apron.
path([('M',237,527),('C',150,557,125,702,147,819),('C',310,857,508,856,620,818),('C',639,669,583,558,510,527)], '#f3ddb4', '#563a2a', 5)
path([('M',266,542),('L',304,552),('L',290,654),('L',469,654),('L',488,541),('L',526,554),('L',548,820),('C',465,850,291,852,209,818),('L',241,641)], '#234f44', '#193b34', 5)
path([('M',269,557),('L',285,562),('L',270,647)], stroke='#76a087', width=5)
line([(497,563),(488,625)], '#76a087', 5)
ellipse((263,632,279,648), '#d3a55e')
ellipse((477,629,493,645), '#d3a55e')
# Spoon tucked into stitched pocket.
line([(339,750),(329,698)], '#c8d4ca', 8)
ellipse((316,676,337,706), '#e8eee1', '#819d91', 2)
path([('M',289,736),('L',394,736),('L',387,800),('C',359,818,320,816,294,798),('L',289,736)], '#326456', '#163e35', 3)
line([(299,745),(384,745),(379,792)], '#86a38a', 2)
# Ear silhouettes first: tall, broad and distinctly triangular.
path([('M',230,301),('C',184,233,170,128,197,76),('C',218,64,306,128,341,199),('L',230,301)], '#c97632', '#573b2a', 6)
path([('M',479,203),('C',529,126,609,74,630,90),('C',650,143,637,232,592,297),('L',479,203)], '#c97632', '#573b2a', 6)
path([('M',216,117),('C',210,170,220,219,241,242),('L',295,197),('C',271,160,241,130,216,117)], '#f8dfb2')
path([('M',607,130),('C',574,147,547,174,527,206),('L',584,245),('C',602,208,612,164,607,130)], '#f8dfb2')
path([('M',221,139),('L',236,211),('L',268,194)], '#dda477')
path([('M',596,151),('L',557,198),('L',582,217)], '#dda477')
# Full amber head with cheek tufts.
path([('M',218,262),('C',237,178,337,151,421,162),('C',516,151,595,203,612,288),('C',639,335,630,386,651,421),('L',625,415),('L',635,450),('L',607,443),('C',589,527,516,576,414,584),('C',309,589,227,551,202,477),('L',171,476),('L',187,452),('L',159,449),('C',188,401,179,318,218,262)], '#db8d3d', '#583c2b', 6)
# Lit forehead and brow planes.
path([('M',226,302),('C',238,212,333,181,414,190),('C',502,175,573,222,591,286),('C',541,251,496,258,464,299),('C',426,321,394,323,363,299),('C',319,260,264,272,226,302)], '#eaa54d')
path([('M',204,379),('C',233,402,264,391,290,370),('C',307,421,351,431,411,432),('C',482,426,518,401,543,367),('C',566,392,599,398,622,377),('C',629,459,567,549,443,563),('C',321,579,232,525,213,470),('L',190,466),('L',207,450),('L',184,448)], '#ffebc8')
# Cream eyebrow markings and downcast almond eyes.
path([('M',268,321),('C',282,303,312,304,329,320)], stroke='#ffe1a5', width=16)
path([('M',482,312),('C',499,288,530,290,546,310)], stroke='#ffe1a5', width=15)
path([('M',262,350),('C',282,335,317,338,340,361),('C',315,378,283,374,262,350)], '#302e27')
path([('M',477,353),('C',499,332,531,331,554,341),('C',535,366,503,374,477,353)], '#302e27')
ellipse((312,356,329,374), '#0f2522')
ellipse((510,351,527,369), '#0f2522')
ellipse((314,357,320,363), '#fff3d3')
ellipse((512,352,518,358), '#fff3d3')
path([('M',479,284),('C',497,270,519,272,535,281)], stroke='#72462c', width=6)
# Round muzzle pads and glossy nose.
ellipse((300,393,425,500), '#fff1d3')
ellipse((399,389,525,497), '#fff1d3')
path([('M',375,410),('C',391,397,429,397,445,409),('C',449,422,427,442,410,444),('C',395,441,373,424,375,410)], '#29312b')
ellipse((389,406,418,414), '#647165')
path([('M',411,440),('L',412,464),('C',434,477,455,473,469,459)], stroke='#66452f', width=4)
path([('M',411,464),('C',393,477,372,477,358,466)], stroke='#66452f', width=4)
path([('M',451,469),('C',463,463,475,464,476,475),('C',475,494,456,496,451,469)], '#df8e82', '#864b3e', 2)
line([(465,474),(464,485)], '#b4615e', 2)
for x,y in [(332,434),(344,450),(482,433),(488,448)]:
    ellipse((x,y,x+4,y+4), '#ad855a')
# Little barista cap, nestled between ears.
path([('M',316,194),('C',313,153,332,133,376,130),('L',427,131),('C',465,133,486,154,482,188),('C',431,208,373,211,316,194)], '#233d34', '#193229', 5)
path([('M',315,188),('C',373,193,432,189,481,179),('C',511,177,522,188,496,201),('C',429,222,357,219,315,202)], '#315546', '#193229', 4)
path([('M',338,153),('C',374,141,407,144,429,149)], stroke='#547360', width=4)
# Sleeve behind the raised pitcher.
path([('M',202,580),('C',153,576,145,639,176,690),('C',208,717,257,705,291,668),('L',277,611)], '#f6dfb6', '#61452e', 4)
# Steel handle: visible negative space.
path([('M',404,584),('C',330,555,309,611,340,652),('C',354,672,386,674,424,661)], stroke='#223c39', width=25)
path([('M',404,584),('C',330,555,309,611,340,652),('C',354,672,386,674,424,661)], stroke='#b6cac3', width=15)
# Tilted pitcher body, spout reaching right.
path([('M',396,552),('C',440,566,500,567,551,547),('L',607,572),('L',644,610),('L',596,604),('C',575,638,550,694,522,713),('C',480,729,418,699,412,676),('L',396,552)], '#abc0b8', '#263d38', 5)
path([('M',412,576),('C',425,619,422,662,439,690),('C',450,704,474,711,491,709),('C',460,663,470,622,485,580)], '#e5ece2')
path([('M',503,580),('C',516,623,501,675,491,709),('L',522,706),('C',545,681,563,638,579,605)], '#77958e')
path([('M',396,552),('C',432,530,510,530,551,547),('L',607,572),('C',543,569,465,589,396,552)], '#e4e9db', '#324b43', 4)
path([('M',414,552),('C',454,543,507,544,543,552),('L',567,562),('C',519,568,459,570,414,552)], '#718e82')
path([('M',430,554),('C',462,547,505,550,533,556),('C',502,562,459,564,430,554)], '#fff2d5')
line([(605,575),(637,606)], '#f9f4df', 5)
# Both fluffy paws wrap around the pitcher, not human hands.
path([('M',238,604),('C',258,576,303,563,331,579),('C',351,589,359,611,345,626),('C',358,640,347,655,333,656),('C',333,671,312,677,298,670),('C',271,689,236,661,231,640)], '#df974b', '#65432b', 4)
path([('M',238,639),('C',257,663,277,670,298,657),('C',314,665,329,654,330,645)], stroke='#ffdda5', width=9)
line([(321,601),(334,615)], '#9e632f', 3)
line([(311,621),(330,636)], '#9e632f', 3)
path([('M',535,648),('C',546,623,564,604,583,614),('C',601,621,592,643,580,651),('C',597,647,606,662,592,679),('C',573,703,549,712,527,700),('C',517,691,523,668,535,648)], '#e3a254', '#65432b', 4)
path([('M',538,690),('C',555,692,579,679,587,665)], stroke='#ffe0ac', width=8)
# Saucer and cast shadow anchor the generous foreground cup.
ellipse((510,885,1005,997), '#74482f')
ellipse((498,868,1003,981), '#e6c8a0', '#754d35', 4)
ellipse((526,880,979,957), '#f5dfba')
ellipse((561,897,937,955), None, '#c19c72', 3)
# Cup handle behind bowl.
ellipse((873,771,1012,911), '#f5ddba', '#77513a', 5)
ellipse((907,799,985,878), '#925d3b', '#c49b71', 5)
# Bowl side.
path([('M',523,770),('C',527,829,548,893,588,922),('C',664,965,819,961,882,916),('C',921,880,943,824,947,770),('L',523,770)], '#e4ba89', '#765039', 5)
path([('M',540,797),('C',551,844,566,889,599,908),('C',635,929,686,934,717,935),('C',624,902,624,859,620,819)], '#f9dfb8')
path([('M',908,814),('C',898,868,877,903,845,922),('C',892,907,921,860,929,805)], '#c58f60')
# Elliptical rim and unambiguous dark crema surface.
ellipse((517,674,952,862), '#fff0d3', '#79543a', 5)
ellipse((536,688,934,843), '#b46a32')
ellipse((545,697,925,834), '#864923')
ellipse((555,702,918,829), '#a45d2c')
path([('M',565,750),('C',575,717,624,704,660,706)], stroke='#d99c52', width=4)
path([('M',831,815),('C',871,804,893,790,902,770)], stroke='#c88943', width=3)
# Rosetta: mirrored cream leaves, in the perspective plane of the coffee.
for i, span in enumerate([33, 62, 86, 104, 98, 78, 50]):
    y = 800-i*12
    x = 739
    path([('M',x,y+8),('C',x-28,y-8,x-span,y-18,x-span,y-8),('C',x-span,y+2,x-25,y+11,x,y+8)], '#fff5dc')
    path([('M',x,y+8),('C',x+28,y-8,x+span,y-18,x+span,y-8),('C',x+span,y+2,x+25,y+11,x,y+8)], '#fff5dc')
path([('M',738,735),('C',701,718,712,700,730,712),('C',741,696,766,706,754,721),('L',738,735)], '#fff6de')
path([('M',739,718),('C',735,752,737,785,744,812)], stroke='#fff9e6', width=5)
# Milk arcs from the metal lip to the top of the rosetta.
path([('M',639,608),('C',661,633,670,675,710,720)], stroke='#70482d', width=13)
path([('M',639,607),('C',661,633,670,675,710,720)], stroke='#fff9e7', width=8)
ellipse((703,716,719,723), '#fff8e4')
# Steam is fine and restrained so it doesn't compete with the milk stream.
path([('M',812,686),('C',793,666,826,650,809,629),('C',795,611,805,600,818,589)], stroke='#dcc6a3', width=4)
path([('M',877,684),('C',897,663,863,650,878,628)], stroke='#cbb494', width=3)
path([('M',850,615),('C',812,589,829,571,845,586),('C',862,563,885,586,850,615)], stroke='#e5cda8', width=3)
# Sparse fur accents.
for pts in [[(236,400),(245,409)],[(250,414),(259,420)],[(574,409),(585,398)],[(558,423),(568,417)],[(356,245),(362,255)],[(372,237),(377,247)]]:
    line(pts, '#f8c87e', 3)
# Gentle edge vignette, analytically generated and fully deterministic.
small = Image.new('L', (256,256))
pix = small.load()
for y in range(256):
    for x in range(256):
        r = ((x-128)/171)**2 + ((y-119)/184)**2
        pix[x,y] = int(min(43, max(0, (r-.32)*32)))
mask = small.resize(im.size, Image.Resampling.BICUBIC)
im = Image.composite(Image.new('RGB',im.size,'#36291e'), im, mask)
im = im.resize((W,H), Image.Resampling.LANCZOS)
assert im.size == (1024,1024)
output = os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'), 'entry.png')
os.makedirs(os.path.dirname(output), exist_ok=True)
im.save(output, format='PNG')
if os.path.getsize(output) > 1_000_000:
    im.save(output, format='PNG', optimize=True)
assert os.path.getsize(output) < 1_048_576
