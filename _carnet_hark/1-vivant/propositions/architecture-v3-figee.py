import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

GOV = "#2F5D8A"; GOV_L = "#E3ECF5"
DES = "#B4552D"; DES_L = "#F7E7DE"
MIX = "#4A4A4A"; MIX_L = "#EFEFEC"
HUM = "#3E7B4F"; HUM_L = "#E2F0E5"
ERR = "#A32D2D"; ERR_L = "#F6E0E0"
BG = "#FBFAF7"

fig = plt.figure(figsize=(9, 18), dpi=150)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 200); ax.axis("off")
fig.patch.set_facecolor(BG)

def box(x, y, w, h, title, sub="", fc=MIX_L, ec=MIX, ts=11.5, ss=8.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.6", fc=fc, ec=ec, lw=1.6))
    if sub:
        ax.text(x + w/2, y + h - 2.0, title, ha="center", va="top", fontsize=ts, color=ec, weight="bold")
        ax.text(x + w/2, y + h - 2.0 - ts*0.3, sub, ha="center", va="top", fontsize=ss, color="#333", linespacing=1.35)
    else:
        ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=ts, color=ec, weight="bold")

def badges(x_right, y_top, modes):
    x = x_right - 1.2
    for m in reversed(["R", "S", "P"]):
        on = m in modes
        x -= 3.6
        ax.add_patch(FancyBboxPatch((x, y_top + 0.7), 2.8, 2.0, boxstyle="round,pad=0.15,rounding_size=0.6",
                                    fc=MIX if on else "none", ec=MIX if on else "#BBB", lw=1))
        ax.text(x + 1.4, y_top + 1.7, m, ha="center", va="center", fontsize=7.5,
                color="white" if on else "#BBB", weight="bold")

def arrow(x1, y1, x2, y2, c="#555", ls="-", rad=0.0, lw=1.5, both=False):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="<|-|>" if both else "-|>", mutation_scale=13,
                                 color=c, lw=lw, linestyle=ls, connectionstyle=f"arc3,rad={rad}"))

ax.text(50, 197, "Architecture de DG  ·  v3 figée", ha="center", va="top", fontsize=20, weight="bold", color="#1E1E1E")
ax.text(50, 192.3, "Deux piliers, la vérité prime  ·  six pièces  ·  trois modes", ha="center", va="top", fontsize=11, color="#555")

lx = 5
for c, l, t in [(GOV, GOV_L, "Gouvernance"), (DES, DES_L, "Design"), (HUM, HUM_L, "La personne"), (ERR, ERR_L, "Échec")]:
    ax.add_patch(FancyBboxPatch((lx, 185.4), 3, 2.2, boxstyle="round,pad=0.1,rounding_size=0.5", fc=l, ec=c, lw=1.3))
    ax.text(lx + 4.2, 186.5, t, va="center", fontsize=9.5, color=c, weight="bold")
    lx += 24
ax.text(50, 182.3, "R · S · P  =  modes qui passent par l'étape (Retouche, Simple, Pistes)", ha="center", fontsize=8.8, color=MIX)

box(6, 166, 88, 13, "1 · Constitution  (≈ 2 Ko, toujours lue)",
    "Ambition studio · conflits : vérité > accessibilité > demande > singularité\n"
    "8 règles : rien d'inventé · fait du sujet visible · une question max · 3 tours\n"
    "jamais « réussi » soi-même · livraison PROUVÉ / NON VÉRIFIÉ / ÉCHEC", fc=GOV_L, ec=GOV, ts=12)
ax.text(48.5, 163.4, "choisit un mode et annonce son coût", ha="right", va="center", fontsize=9.2, color="#555", style="italic")
for i, (t, s) in enumerate([("Retouche", "mini-contrat, change le minimum"), ("Simple", "un concept construit"), ("Pistes", "3 esquisses, la personne choisit")]):
    box(6 + i*30, 151, 28, 9, t, s, ts=11, ss=8.4)
arrow(50, 166, 50, 160.3)

cx, cw = 27, 46
R = cx + cw
steps = [
    (135, 12, "2 · Sujet + contrat", "S, P : faits fourni / sourcé / supposé · contrat 5 lignes\nR : mini-contrat : ce qui change, ce qui ne bouge pas,\nfaits marqués (aucun prix ni avis ajouté)", GOV_L, GOV, "RSP"),
    (118.5, 13, "3 · Direction artistique", "références · version « toute IA » + clichés\n3 concepts divergents\nS : on en construit un · P : 3 esquisses 390 / 1440", DES_L, DES, "SP"),
    (105.9, 9.7, "Construction", "S, P : états vide, erreur, chargement,\nmouvement réduit · R : changement minimal", DES_L, DES, "RSP"),
    (88, 14, "4 · Tribunal", "Machine : bloquants, ≤ 3 tours\nŒil neuf : ≤ 3 défauts (R : si la composition change)\nMachine repasse", GOV_L, GOV, "RSP"),
    (75, 9.5, "5 · Finition", "détail signature · lots au symptôme · un tour\nun lot qui casse est annulé", DES_L, DES, "SP"),
    (65, 6.5, "Contrôle final : la machine repasse", "", GOV_L, GOV, "RSP"),
    (53, 8, "Livraison", "PROUVÉ / NON VÉRIFIÉ / ÉCHEC + suppositions", GOV_L, GOV, "RSP"),
]
for y, h, t, s, fc, ec, m in steps:
    box(cx, y, cw, h, t, s, fc=fc, ec=ec, ts=11 if s else 10.5)
    badges(R, y + h, m)
arrow(50, 151, 50, 148.3)
for a, b in zip(steps, steps[1:]):
    arrow(50, a[0], 50, b[0] + b[1] + 0.3)

# Left column
box(3, 120, 19, 10, "La personne", "choisit sur esquisses\n(Pistes)", fc=HUM_L, ec=HUM, ts=10.5, ss=8.4)
arrow(22.3, 125, 26.7, 125, c=HUM, both=True)
box(3, 94, 19, 13, "Œil neuf", "agent séparé, voit\nles captures, pas\nle raisonnement\n(à écrire)", fc=GOV_L, ec=GOV, ts=10.5, ss=8.2)
arrow(22.3, 99, 26.7, 97, c=GOV)
box(3, 64, 19, 26, "Machine", "porte.py\ndetecteur.py\nasserts\ncompteur\n(existe)", fc=GOV_L, ec=GOV, ts=10.5, ss=8.4)
arrow(22.3, 89, 26.7, 92, c=GOV)
arrow(22.3, 68, 26.7, 68, c=GOV)
box(3, 44, 19, 13, "La personne", "juge le goût\nchaque demande =\nchoix ou réparation", fc=HUM_L, ec=HUM, ts=10.5, ss=8.2)
arrow(26.7, 56, 22.3, 53, c=HUM)

# Right column
box(77, 104, 19, 26, "Savoir servi", "gestes +\nexemples annotés\nau bon moment\n\nrecettes V1.8\nréserves\n(déclencheurs\nà écrire)", fc=DES_L, ec=DES, ts=10.5, ss=8.2)
arrow(76.7, 126, 73.3, 126, c=DES)
arrow(76.7, 110, 73.3, 111, c=DES)
arrow(76.7, 105, 73.3, 81, c=DES)
box(77, 77, 19, 15, "Sortie ÉCHEC", "encore bloquant\naprès 3 tours\n→ livré avec\nÉCHEC déclaré", fc=ERR_L, ec=ERR, ts=10.5, ss=8.2)
arrow(73.3, 95, 76.7, 88, c=ERR)
box(77, 62, 16, 11, "Repli", "bloque → version\navant finition", fc=ERR_L, ec=ERR, ts=10, ss=8)
arrow(73.3, 68, 76.7, 67.5, c=ERR)
arrow(85, 73.3, 85, 76.7, c=ERR)
ax.text(86, 75, "bloque encore", fontsize=7, color=ERR, va="center")
arrow(80, 61.7, 73.3, 59.3, c=ERR)
ax.text(80.8, 60.2, "passe", fontsize=7, color=ERR, va="center")
ax.plot([95.3, 95.3, 80], [76.7, 56.5, 56.5], color=ERR, lw=1.5)
arrow(80, 56.5, 73.3, 56.5, c=ERR)

# Jurisprudence
box(6, 18, 88, 18, "6 · Jurisprudence  (hors run, entre les tâches)",
    "Cas = réparation demandée · défaut confirmé par l'œil neuf · faux positif\n"
    "Catégorie : juste · métier · contexte · goût\n"
    "« juste » → contrôle dès 1 cas reproductible (jamais d'expiration)\n"
    "métier / contexte → 3 cas · 2 briefs · 2 personnes · goût → jamais promu\n"
    "inutile en 20 runs → expire", fc=GOV_L, ec=GOV, ts=12, ss=9.2)
arrow(12.5, 43.7, 16, 36.5, c=HUM)
ax.annotate("", xy=(1.3, 77), xytext=(1.3, 36.5), arrowprops=dict(arrowstyle="-", color=GOV, lw=1.4, ls="--"))
ax.annotate("", xy=(2.7, 77), xytext=(1.3, 77), arrowprops=dict(arrowstyle="-|>", color=GOV, lw=1.4))
ax.text(0.2, 58, "nouveaux contrôles", fontsize=7.5, color=GOV, rotation=90, va="center", ha="left")
ax.annotate("", xy=(98.6, 117), xytext=(98.6, 36.5), arrowprops=dict(arrowstyle="-", color=DES, lw=1.4, ls="--"))
ax.annotate("", xy=(96.3, 117), xytext=(98.6, 117), arrowprops=dict(arrowstyle="-|>", color=DES, lw=1.4))
ax.text(99.6, 58, "nouveaux exemples", fontsize=7.5, color=DES, rotation=90, va="center", ha="right")

ax.text(50, 10.5, "Règle de fond : chaque pièce se juge avec et sans elle, dans l'ensemble.", ha="center", fontsize=9.6, color="#333", style="italic")
ax.text(50, 7.0, "Le modèle seul reste le témoin de l'ensemble.", ha="center", fontsize=9.6, color="#333", style="italic")

fig.savefig("/workspace/projects/fb8a399b-7a27-4336-ae29-a7e5b2e1a3f0/work/architecture-v3-figee.png", facecolor=BG)
