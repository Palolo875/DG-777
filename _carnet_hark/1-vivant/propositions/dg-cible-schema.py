from PIL import Image, ImageDraw, ImageFont
import textwrap

W, H = 1200, 1690
S = 2
img = Image.new("RGB", (W*S, H*S), "#F6F4EF")
d = ImageDraw.Draw(img)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(p, n): return ImageFont.truetype(p, n*S)

INK = "#1E1E1E"; MUTED = "#6B6B6B"
C1 = ("#DCEBDF", "#2F7A45")   # contrôle
C2 = ("#E3E8F5", "#3A5BA8")   # savoir
C3 = ("#F6E3D3", "#B5602A")   # pistes
C0 = ("#FFFFFF", "#1E1E1E")
CG = ("#ECEAE4", "#5E5A52")

def text(x, y, s, font, fill=INK, width=None, lh=1.3):
    lines = []
    for para in s.split("\n"):
        if width:
            # wrap by pixel width
            words = para.split(" "); cur = ""
            for w_ in words:
                t = (cur + " " + w_).strip()
                if d.textlength(t, font=font) <= width*S: cur = t
                else: lines.append(cur); cur = w_
            lines.append(cur)
        else: lines.append(para)
    for i, l in enumerate(lines):
        d.text((x*S, y*S + i*font.size*lh), l, font=font, fill=fill)
    return len(lines)*font.size*lh/S

def box(x, y, w, h, col, title, body, tag=None):
    bg, fg = col
    d.rounded_rectangle([x*S, y*S, (x+w)*S, (y+h)*S], radius=18*S, fill=bg, outline=fg, width=3*S)
    ty = y + 18
    if tag:
        tw = d.textlength(tag, font=f(FB, 17))/S + 24
        d.rounded_rectangle([(x+w-tw-16)*S, (y+16)*S, (x+w-16)*S, (y+46)*S], radius=15*S, fill=fg)
        d.text(((x+w-tw-4)*S, (y+21)*S), tag, font=f(FB, 17), fill="white")
    hgt = text(x+22, ty, title, f(FB, 27), fill=fg, width=w-44-(tw if tag else 0))
    text(x+22, ty+hgt+8, body, f(FR, 21), fill=INK, width=w-44)

def arrow(x1, y1, x2, y2, col=INK, label=None, lx=None, ly=None):
    d.line([x1*S, y1*S, x2*S, y2*S], fill=col, width=4*S)
    import math
    a = math.atan2(y2-y1, x2-x1); L = 16
    p = [(x2*S, y2*S), ((x2-L*math.cos(a-0.45))*S, (y2-L*math.sin(a-0.45))*S), ((x2-L*math.cos(a+0.45))*S, (y2-L*math.sin(a+0.45))*S)]
    d.polygon(p, fill=col)
    if label:
        text(lx if lx else x2+12, ly if ly else (y1+y2)/2-12, label, f(FB, 19), fill=col)

# Titre
text(60, 50, "DG cible : ce que je propose", f(FB, 44))
text(60, 112, "Le modèle construit. Le contrôle vérifie. Le savoir n'arrive qu'au symptôme.", f(FR, 24), fill=MUTED, width=1080)

# Brief
box(60, 175, 1080, 120, C0, "Brief + noyau court (≤ 5 Ko)", "Rôle, deux modes, pièges. Aucun routage, aucune gouvernance.", "TOUJOURS")
arrow(600, 295, 600, 340)

# Mode
box(60, 340, 1080, 110, CG, "Choisir le mode, prix annoncé avant d'agir", "Mode simple : une piste.   Mode pistes : sur demande, au prix affiché.")
# split
arrow(330, 450, 330, 500, label="simple", lx=345, ly=462)
arrow(870, 450, 870, 500, col=C3[1], label="pistes", lx=885, ly=462)

# Couche 3 à droite
box(640, 500, 500, 230, C3, "Pistes (couche 3)", "2 à 3 esquisses divergentes, rendues sur une planche aveugle.\n\nToi, tu choisis. L'agent ne juge pas son propre goût.", "SUR DEMANDE")
arrow(870, 730, 870, 770, col=C3[1])
box(640, 770, 500, 110, C3, "Un tour d'atelier", "Finition de la piste choisie.")

# Modèle construit à gauche
box(60, 500, 520, 260, C0, "Le modèle construit", "Avec son propre savoir, comme le modèle seul qui a gagné aux bancs.\n\nRien n'est pré-chargé : pas de tronc, pas d'étapes à lire d'office.")
# merge
arrow(320, 760, 520, 930)
arrow(890, 880, 700, 930, col=C3[1])

# Couche 1
box(60, 930, 1080, 150, C1, "Contrôle (couche 1)", "Porte + détecteur + parcours.py : captures à chaque largeur, barres, unités coupées, contraste, cibles, états. Il dit OK, ALERTE ou BLOQUANT. Au plus 3 tours.", "TOUJOURS · ≤ 2×")

# loop symptôme
arrow(260, 1080, 260, 1130, col=C2[1], label="symptôme", lx=275, ly=1092)
box(60, 1130, 700, 150, C2, "Savoir au symptôme (couche 2)", "Une recette ou un exemple annoté + checklist de 5 points, servi pour CE défaut. Puis retour au contrôle.", "À LA DEMANDE")
# retour
d.line([760*S, 1205*S, 830*S, 1205*S, 830*S, 1100*S], fill=C2[1], width=4*S)
arrow(830, 1110, 830, 1082, col=C2[1])
text(845, 1140, "corrigé,\nre-vérifié", f(FB, 19), fill=C2[1])

# OK -> livraison
arrow(1020, 1080, 1020, 1330, col=C1[1], label="OK", lx=1035, ly=1200)
box(60, 1330, 1080, 110, C0, "Livraison honnête", "La page + ce qui est prouvé (PASS) et ce qui ne l'est pas (NON VÉRIFIÉ).")

# apprentissage
arrow(600, 1440, 600, 1480, col=MUTED)
box(60, 1480, 1080, 140, CG, "Apprendre, hors run", "Tes choix et corrections → si c'est mesurable, un nouveau contrôle (comme 7 et 8) ; sinon, un exemple annoté. Aucune pièce n'entre sans banc gagnant.")

text(60, 1648, "Projet DG · 27/12/2026 · proposition, pas encore tranchée", f(FR, 18), fill=MUTED)

img = img.resize((W, H), Image.LANCZOS)
img.save("/workspace/projects/348b0abe-8393-4118-b4d7-51c7e1645b07/work/dg-cible-schema.png")
