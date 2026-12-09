"""JBD Name Ornaments - put any name on any edition. Everything happens on this computer; nothing is sent anywhere.

Double-click "Make Name Ornaments.bat" for the window, or:
  python name_maker.py "Justin, HoodAvie" [all | royalgold,ruby] [pictures]
"""
import glob, os, queue, re, shutil, sys, threading, traceback
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
try:
    import numpy as np
    from PIL import Image
    import run, oname, opaint
except ImportError as e:
    print("\nThis tool needs Python with numpy, opencv-python and pillow. Missing:", e.name, "\n"); sys.exit(1)
OUT = os.path.join(run.SET, "Names")
STYLES = {"Automatic": None, "Flowing script": "script", "Bold script": "swing", "Classic capitals": "roman", "Storybook": "storybook", "Elegant italic": "italic"}


def split(text):
    out = []
    for n in re.split(r"[,;\n]+", text):
        n = re.sub(r"\s+", " ", n).strip()
        if n and n not in out:
            out.append(n)
    return out


def safe(name):
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", name).strip(" .") or "Name"
    return s + "_" if re.fullmatch(r"(?i)con|prn|aux|nul|com\d|lpt\d", s) else s


def check(name, font):
    """Characters the lettering does not have."""
    if font == "logo":
        return ""
    from PIL import ImageFont
    f = ImageFont.truetype(os.path.join(HERE, "fonts", oname.FONTS[font] + ".woff2"), 48); g = lambda c: (f.getmask(c).size, bytes(f.getmask(c)), f.getlength(c)); none = g(chr(0xffff))          # what the font draws for a letter it lacks
    return "".join(sorted({c for c in name if c != " " and g(c) == none}))


def font_for(name, k, style=None):
    return oname.pick_font(name, style or run.edition(k).NAME.get("font", "auto"))


def make(name, k, style=None, pictures=False):
    """One finished set: the same models, the new name picture, and previews that point at this folder."""
    if len(name) > 24:
        raise ValueError(f'"{name}" is longer than 24 characters; it would be too small to read')
    miss = check(name, font_for(name, k, style))
    if miss:
        raise ValueError(f'"{name}": this lettering has no {" ".join(miss)}')
    ed = run.edition(k); src, dst = run.folder_of(k), os.path.join(OUT, safe(name), ed.FOLDER); os.makedirs(dst, exist_ok=True); P = run.pics(ed, k); opaint.save(os.path.join(dst, P["name"]), run.name_picture(ed, name, style))
    for i, f in P.items():
        if i != "name":
            shutil.copy2(os.path.join(src, f), dst)
    for f in glob.glob(os.path.join(src, "*.model")):
        shutil.copy2(f, dst)
    folder = os.path.normpath(dst); bare = os.path.splitdrive(folder)[1]      # the Previewer puts the drive in front of a picture's path by itself: "E:" here too and it finds nothing ("not a power of two")
    here = lambda q: f"<{q[1]}>{os.path.join(folder if q[1] == 'Model' else bare, os.path.basename(q[2].replace(chr(92), '/')))}</{q[1]}>"
    for f in glob.glob(os.path.join(src, "*.preview")):
        t = open(f, encoding="utf-8").read(); t = re.sub(r"<(\w+map|Model)>([^<]*\.(?:png|model))</\1>", here, t); open(os.path.join(dst, os.path.basename(f)), "w", encoding="utf-8").write(t)
    if pictures:
        import present
        present.catalog(k, d=dst, n=oname.layout(name, font_for(name, k, style), ed.NAME.get("sep", "star"))[1])
    return dst


# ------------------------------------------------------------------ window
def window():
    import tkinter as tk
    from tkinter import ttk
    from PIL import ImageTk
    BG, FG, GOLD, BOX = "#14201a", "#efe6d2", "#e3bd6a", "#1e3026"; GROUND = dict(royalgold="3d0a30", emerald="04301c", ruby="34000a", diamond="141a32", midnight="0c0a10", winter="0c2a66", candycane="f0e0c8", northstar="0c1c50")
    R = tk.Tk(); R.title("Name Ornaments"); R.configure(bg=BG); R.resizable(False, False); f = ("Segoe UI", 11); pad = dict(padx=22)
    lab = lambda t, **k: tk.Label(R, text=t, bg=BG, fg=k.pop("fg", FG), font=k.pop("font", f), anchor="w", justify="left", **k)
    lab("Name Ornaments", fg=GOLD, font=("Georgia", 22)).pack(fill="x", pady=(16, 0), **pad); lab("Type one or more names, with commas between them.").pack(fill="x", pady=(6, 2), **pad)
    names = tk.StringVar(value="Jaybeh"); e = tk.Entry(R, textvariable=names, font=("Segoe UI", 15), bg=BOX, fg="white", insertbackground="white", relief="flat"); e.pack(fill="x", ipady=7, **pad); pv = tk.Label(R, bg=BG, bd=0); pv.pack(pady=12, **pad)
    top = tk.Frame(R, bg=BG); top.pack(fill="x", **pad); tk.Label(top, text="Lettering", bg=BG, fg=FG, font=f).pack(side="left"); style = tk.StringVar(value="Automatic"); ttk.Combobox(top, textvariable=style, values=list(STYLES), state="readonly", width=18, font=f).pack(side="left", padx=10)
    tk.Label(top, text="Show on", bg=BG, fg=FG, font=f).pack(side="left", padx=(14, 0)); T = {run.edition(k).TITLE: k for k in run.KEYS}; show = tk.StringVar(value=list(T)[0]); ttk.Combobox(top, textvariable=show, values=list(T), state="readonly", width=22, font=f).pack(side="left", padx=10)
    lab("Make these editions", fg=GOLD).pack(fill="x", pady=(14, 2), **pad); g = tk.Frame(R, bg=BG); g.pack(fill="x", **pad); on = {}
    for i, (t, k) in enumerate(T.items()):
        on[k] = tk.BooleanVar(value=True); tk.Checkbutton(g, text=t, variable=on[k], bg=BG, fg=FG, selectcolor=BOX, activebackground=BG, activeforeground=GOLD, font=f, anchor="w", width=22).grid(row=i // 2, column=i % 2, sticky="w")
    pic = tk.BooleanVar(value=False); tk.Checkbutton(R, text="Also make the catalog pictures (about 15 seconds for each edition)", variable=pic, bg=BG, fg=FG, selectcolor=BOX, activebackground=BG, activeforeground=GOLD, font=f, anchor="w").pack(fill="x", pady=(8, 0), padx=18)
    msg = tk.StringVar(value=""); go = tk.Button(R, text="Make the ornaments", font=("Segoe UI", 13, "bold"), bg=GOLD, fg="#1a1408", activebackground="#f2d490", relief="flat", cursor="hand2"); go.pack(fill="x", ipady=8, pady=(14, 4), **pad); tk.Label(R, textvariable=msg, bg=BG, fg=FG, font=f, anchor="w", justify="left", wraplength=580, height=3).pack(fill="x", pady=(2, 12), **pad); st = dict(job=None, im=None, last=None); Q = queue.Queue()

    def draw():
        st["job"] = None; n = (split(names.get()) or [""])[0]; k = T[show.get()]; s = STYLES[style.get()]
        if not n:
            pv.configure(image=""); return
        bad = check(n, font_for(n, k, s)) if len(n) <= 24 else ""
        if bad or len(n) > 24:
            msg.set(f"This lettering has no  {' '.join(bad)}" if bad else "Names can have up to 24 characters."); return
        a = run.name_picture(run.edition(k), n, s); c = opaint.mix(np.broadcast_to(opaint.rgb(GROUND[k]), a.shape[:2] + (3,)), a[..., :3], a[..., 3]); st["im"] = ImageTk.PhotoImage(Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).resize((600, 150), Image.LANCZOS)); pv.configure(image=st["im"])
        if not st["last"]:
            msg.set("")

    def later(*_):
        st["last"] = None
        if st["job"]:
            R.after_cancel(st["job"])
        st["job"] = R.after(350, draw)

    def work(ns, ks, s, p):
        done, err = 0, []
        for n in ns:
            for k in ks:
                Q.put(lambda n=n, k=k, done=done: msg.set(f"Making {n} on {run.edition(k).TITLE} ...  {done + 1} of {len(ns) * len(ks)}"))
                try:
                    make(n, k, s, p)
                except Exception as x:
                    err.append(str(x)); traceback.print_exc()
                done += 1

        def end():
            go.configure(state="normal"); st["last"] = True; good = done - len(err); msg.set((f"Done: {good} ornaments, each in two sizes, in the Names folder. " if good else "") + ("  ".join(dict.fromkeys(err))[:260])); where = os.path.join(OUT, safe(ns[0])) if len(ns) == 1 else OUT
            if good and os.path.isdir(where):
                os.startfile(where)
        Q.put(end)

    def pump():                                                       # the window itself is only touched from here
        while not Q.empty():
            Q.get()()
        R.after(80, pump)

    def start():
        ns, ks = split(names.get()), [k for k in run.KEYS if on[k].get()]
        if not ns or not ks:
            msg.set("Type a name first." if not ns else "Tick at least one edition."); return
        go.configure(state="disabled"); threading.Thread(target=work, args=(ns, ks, STYLES[style.get()], pic.get()), daemon=True).start()
    go.configure(command=start); [v.trace_add("write", later) for v in (names, style, show)]; draw(); pump(); e.focus(); e.icursor("end")
    return R


if __name__ == "__main__":
    if len(sys.argv) > 1:
        ks = run.KEYS if len(sys.argv) < 3 or sys.argv[2] == "all" else sys.argv[2].split(","); bad = 0
        for n in split(sys.argv[1]):
            for k in ks:
                try:
                    print(os.path.relpath(make(n, k, None, "pictures" in sys.argv[3:]), run.SET), flush=True)
                except ValueError as x:
                    print("NOT MADE:", x); bad = 1
        sys.exit(bad)
    window().mainloop()
