"""CCR-032W Cross Country Racers Winner's Trophy: the individual, engraved version of the CCR-032 ceremony trophy, one copy per winner.

Same design as the ceremony trophy: a three-tier black and gold base, a gold fire bowl of embers, five glowing flames and the flame CCR with the white edge.
It is built at K = 1.23, so the flame tips stand 1.60 m off the floor and reach a There avatar's chest (about 1.50 m on the female guide, 1.65 m on the male), as asked; the ceremony trophy is 2.9 m.
The name matters most here, so the plaque has its own texture: 256 x 64 for the plaque alone, against 160 x 42 on the ceremony trophy.

  python run.py xcrwinner --name "KATESHAPPY"        a copy with that name engraved, in <item>/Named/KATESHAPPY
The plain copy reads YOUR NAME HERE. Like CCR-031/032 it uses only the Cross Country Racers marks."""
from items.common import *
import items as _items
from items import xcrceremony as C

PLACE = "floor"
SHOT = dict(az=-24, el=10)
K = 1.23                                                                      # the whole trophy is built at this scale (ceremony trophy: 2.25)
CLOSE = (-8, 6, .62, (0, -.20 * K, .23 * K))
LAYOUT = dict(tex=[
    tex("XCRWinner", (256, 32), reg=dict(lower=(0, 0, 256, 20), env_gold=(0, 22, 126, 31), env_black=(130, 22, 256, 31))),
    tex("XCRWinnerPlaque", (256, 64), reg=dict(plaque=(0, 0, 256, 64))),
    tex("XCRWinnerFire", (32, 128), "glow", reg=dict(flame=(0, 0, 32, 96), ember=(0, 96, 32, 128))),
    tex("XCRWinnerEmblem", (512, 128), reg=dict(emblem=(0, 0, 512, 128)))])


def name():
    return (_items.plaque_name() or "YOUR NAME HERE").upper()


def paint(A):
    from PIL import Image
    a, p, g, e = A
    fill_std(A, dict(env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .34)))
    # the bottom tier: CROSS COUNTRY RACERS between gold lines, front and back
    c = Cv(a, "lower", .76, .09, lambda h, w: painted(h, w, "black", .16, .05, .01))
    for z in (.010, .080): c.fill(c.rect(-1, z - .002, 9, z + .002), "gold", .72)
    C.paste(c, C.WORD, .38, .045, .66); c.done()
    # the plaque, with the winner's name as large as it will go
    c = Cv(p, "plaque", .44, .15, lambda h, w: brushed(h, w, "gold", .64)); c.down(c.frame(.006, .006, .434, .144, .0025, .008), .6, .002)
    c.text("CROSS COUNTRY RACERS", .22, .121, .013, "black", .12, "engrave", fnt="din", spacing=.35, maxw=.36)
    c.down(name_mask(c, name(), .22, .0705, .046, .40), .42, .046 * .08)          # engraved like the other lines
    c.text("CHAMPIONSHIP TROPHY", .22, .021, .011, "black", .12, "engrave", fnt="din", spacing=.35, maxw=.24)
    for x in (.075, .365): c.down(c.poly(C.star(x, .023, .010)), .5, .002)
    c.done()
    # flames: red at the root to yellow at the tip, with lighter licks
    c = Cv(g, "flame", .30, .84, None); t = np.clip(c.Z / c.H, 0, 1)[..., None]
    k0, k1, k2 = (np.array(v, np.float32) / 255 for v in ((214, 26, 14), (250, 112, 12), (255, 222, 44)))
    col = np.where(t < .45, k0 + (k1 - k0) * (t / .45), k1 + (k2 - k1) * ((t - .45) / .55))
    lick = (np.sin(c.X * 36 + c.Z * 11 + 2.5 * np.sin(c.Z * 8)) > .55)[..., None]
    c.img[:] = np.clip(np.where(lick, col * 1.18 + .06, col), 0, 1); c.done()
    # embers in the bowl
    c = Cv(g, "ember", .52, .52, None); r = np.hypot(c.X - .26, c.Z - .26)[..., None] / .26
    coal = np.clip((fbm(c.h, c.w, (6, 6), 4, 3, True) - .38) / .30, 0, 1)[..., None]
    c.img[:] = np.clip((k2 + (k0 - k2) * np.clip(r, 0, 1) ** .8) * (1.05 - .40 * coal), 0, 1); c.done()
    # the letters: their shape is cut in the model, so beyond the edge the picture goes on in white
    h, w = e.dim("emblem"); arr = np.asarray(Image.open(C.LOGO).convert("RGBA").resize((w, h), Image.LANCZOS), np.float32) / 255; al = np.clip(arr[..., 3:] * 1.02, 0, 1)
    e.put("emblem", np.clip(arr[..., :3] * al + np.array((1, .98, .94), np.float32) * (1 - al), 0, 1))


def name_mask(c, t, x, zc, cap, maxw, spacing=.04):
    """The winner's name with its capitals centred on zc, whatever it holds: underscores hang below the baseline (a fifth of a capital)
    into the gap kept above the bottom line, instead of pushing the letters up and down as centring on the ink would. Long names shrink to maxw."""
    import gpaint
    from PIL import Image, ImageDraw
    fo = gpaint.font("race", 100); b = fo.getbbox("H", anchor="ls"); fs = cap * c.p * 100 / (b[3] - b[1]); fo = gpaint.font("race", fs)
    sp = spacing * cap * c.p; ws = [fo.getlength(ch) for ch in t]; tot = int(sum(ws) + sp * (len(t) - 1) + fs * 2); H_ = int(fs * 2.4); base = fs * 1.5
    im = Image.new("L", (tot, H_), 0); d = ImageDraw.Draw(im); px = fs
    for ch, w_ in zip(t, ws): d.text((px, base), ch, font=fo, fill=255, anchor="ls"); px += w_ + sp
    bb = im.getbbox()
    if not bb: return np.zeros((c.h, c.w), np.float32)
    im = im.crop((bb[0], 0, bb[2], H_)); k = min(1, maxw * c.p / im.width)
    if k < 1: im = im.resize((max(1, int(im.width * k)), max(1, int(H_ * k))), Image.LANCZOS)
    row = (c.H - zc) * c.p + cap * k * c.p / 2                                # the baseline row in the plaque picture
    out = Image.new("L", (c.w, c.h), 0); out.paste(im, (int(round(x * c.p - im.width / 2)), int(round(row - base * k))))
    return np.asarray(out, np.float32) / 255


def build(m):
    with m.at(Sc(K)): C.trophy(m)
    m.col_box((-.38 * K, -.27 * K, 0), (.38 * K, .27 * K, C.ZC * K)); m.col_box((-C.EW / 2 * K, -.27 * K, C.ZC * K), (C.EW / 2 * K, .27 * K, (C.ZD + .84) * K))
