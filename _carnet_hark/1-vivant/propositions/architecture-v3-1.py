"""Architecture de DG, v3.1 (28/12/2026) : v3 figée + plancher renforcé + plafond (chemin studio).
Régénérer : python3 architecture-v3-1.py  (matplotlib). Écrit architecture-v3-1.png à côté du script."""
# Historique : dessin de l'architecture v3.1 (D68). La référence actuelle est architecture-v3-2-2026-12-28.md (D71). Ne pas régénérer pour la suite.
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

GOV = "#2F5D8A"; GOV_L = "#E3ECF5"
DES = "#B4552D"; DES_L = "#F7E7DE"
MIX = "#4A4A4A"; MIX_L = "#EFEFEC"
HUM = "#3E7B4F"; HUM_L = "#E2F0E5"
ERR = "#A32D2D"; ERR_L = "#F6E0E0"
NEW = "#C98A00"
BG = "#FBFAF7"

fig = plt.figure(figsize=(9, 21.5), dpi=150)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 239); ax.axis("off")
fig.patch.set_facecolor(BG)


def box(x, y, w, h, title, sub="", fc=MIX_L, ec=MIX, ts=11.5, ss=8.8, new=False, dashed=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.6", fc=fc, ec=ec, lw=1.6,
                                linestyle="--" if dashed else "-"))
    if sub:
        ax.text(x + w/2, y + h - 2.0, title, ha="center", va="top", fontsize=ts, color=ec, weight="bold")
        ax.text(x + w/2, y + h - 2.0 - ts*0.3, sub, ha="center", va="top", fontsize=ss, color="#333", linespacing=1.35)
    else:
        ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=ts, color=ec, weight="bold")
    if new:
        star(x + 1.2, y + h + 0.3)


def star(x, y):
    ax.add_patch(FancyBboxPatch((x, y - 1.0), 6.2, 2.0, boxstyle="round,pad=0.1,rounding_size=0.6", fc=NEW, ec=NEW))
    ax.text(x + 3.1, y, "28/12", ha="center", va="center", fontsize=6.6, color="white", weight="bold")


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


ax.text(50, 236, "Architecture de DG  ·  v3.1 figée", ha="center", va="top", fontsize=20, weight="bold", color="#1E1E1E")
ax.text(50, 231.3, "v3 figée + plancher renforcé + plafond (chemin studio)  ·  28/12/2026", ha="center", va="top",
        fontsize=11, color="#555")

lx = 3
for c, l, t in [(GOV, GOV_L, "Gouvernance"), (DES, DES_L, "Design"), (HUM, HUM_L, "La personne"), (ERR, ERR_L, "Échec")]:
    ax.add_patch(FancyBboxPatch((lx, 224.4), 3, 2.2, boxstyle="round,pad=0.1,rounding_size=0.5", fc=l, ec=c, lw=1.3))
    ax.text(lx + 4.2, 225.5, t, va="center", fontsize=9.5, color=c, weight="bold")
    lx += 19
star(lx - 1, 225.5)
ax.text(lx + 6.2, 225.5, "nouveau", va="center", fontsize=9.5, color=NEW, weight="bold")
ax.text(50, 221.3, "R · S · P  =  modes qui passent par l'étape (Retouche, Simple, Pistes)",
        ha="center", fontsize=8.6, color=MIX)

box(6, 201, 88, 16, "1 · Constitution  (≈ 2,4 Ko, toujours lue)",
    "Conflits : vérité > accessibilité > demande et charte > singularité et finition\n"
    "rien d'inventé, aucune image générée présentée comme vraie photo · une question au plus\n3 tours puis ÉCHEC · jamais « réussi » soi-même · "
    "livraison PROUVÉ / NON VÉRIFIÉ / ÉCHEC\nambition et méthode dans le texte lu : à trancher par ablation",
    fc=GOV_L, ec=GOV, ts=12, ss=8.7)
ax.text(48.5, 198.9, "choisit un mode et annonce son coût", ha="right", va="center", fontsize=9.2, color="#555",
        style="italic")
modes = [("Retouche", "mini-contrat, change le minimum\nbudget ≤ 2× visé, à mesurer", False),
         ("Simple", "un concept construit\nbudget ≤ 2× visé, à mesurer", False),
         ("Pistes = chemin studio", "matière, références, 3 écrans,\nchoix, critique · budget levé, annoncé", True)]
for i, (t, s, n) in enumerate(modes):
    box(6 + i*30, 185, 28, 11, t, s, ts=10.5, ss=8.1, new=n, fc=DES_L if n else MIX_L, ec=DES if n else MIX)
arrow(50, 202, 50, 196.3)

cx, cw = 27, 46
R = cx + cw
steps = [
    (167, 12, "2 · Sujet + contrat", "S, P : faits fourni / sourcé / supposé · contrat 5 lignes\nR : mini-contrat : ce qui change, ce qui ne bouge pas,\nfaits marqués (aucun prix ni avis ajouté)", GOV_L, GOV, "RSP", False, False),
    (151, 12, "Matière + références", "photos fournies → au centre de l'idée\nabsentes → matière honnête (SVG, typo, image marquée)\n+ liste de prises de vue · 3 à 5 références montrées", DES_L, DES, "SP", True, False),
    (133, 14, "3 · Direction artistique", "version « toute IA » + clichés · 3 concepts sur 3 axes\nS : on en construit un\nP : 3 premiers écrans rendus, dont l'ordinaire bien fait", DES_L, DES, "SP", False, False),
    (118, 11.5, "Construction", "S, P : états vide, erreur, chargement, mouvement réduit\nR : changement minimal\ncontrat de style dans les variables CSS", DES_L, DES, "RSP", False, False),
    (97, 17, "4 · Tribunal", "Machine : bloquants, ≤ 3 tours\n+ vérité : chaque chiffre, prix, nom, avis retrouvé\ndans le brief ou une source  ·  + portée (R)\nŒil neuf : ≤ 3 défauts  ·  la machine repasse", GOV_L, GOV, "RSP", True, False),
    (81, 12, "Critique de DA  (2 tours)", "la personne qui commande : faible, tiède, de trop\nla machine repasse après chaque tour\non garde la dernière version saine", DES_L, DES, "P", True, False),
    (66, 11, "5 · Finition", "détail signature · lots au symptôme · un tour\n+ courte passe bornée (liste fixe)\nun lot qui casse est annulé", DES_L, DES, "SP", False, False),
    (55.5, 6.5, "Contrôle final : la machine repasse", "", GOV_L, GOV, "RSP", False, False),
    (43.5, 8, "Livraison", "PROUVÉ / NON VÉRIFIÉ / ÉCHEC + suppositions", GOV_L, GOV, "RSP", False, False),
]
for y, h, t, s, fc, ec, m, n, d in steps:
    box(cx, y, cw, h, t, s, fc=fc, ec=ec, ts=11 if s else 10.5, ss=8.4, new=n, dashed=d)
    badges(R, y + h, m)
arrow(50, 185, 50, 182.3)
for a, b in zip(steps, steps[1:]):
    arrow(50, a[0], 50, b[0] + b[1] + 0.3)

# Colonne de gauche
box(3, 134.5, 19, 11, "La personne", "choisit sur rendu\n(3 premiers écrans,\nPistes)", fc=HUM_L, ec=HUM, ts=10.5, ss=8.2)
arrow(22.3, 140, 26.7, 140, c=HUM, both=True)
box(3, 102, 19, 13, "Œil neuf", "agent séparé, voit\nles captures, pas\nle raisonnement\n(à écrire)", fc=GOV_L, ec=GOV, ts=10.5, ss=8.2)
arrow(22.3, 107, 26.7, 105, c=GOV)
box(3, 58, 19, 40, "Machine", "repasse aussi après\nchaque tour de DA\n\nexiste :\nporte.py\ndetecteur.py\nasserts · compteur\n\n28/12 :\nverite.py (brouillon)\nportée avant/après\n(à écrire)\n\nà tester :\nstyle = variables CSS\nseules, avec / sans", fc=GOV_L, ec=GOV, ts=10.5, ss=8.0)
arrow(22.3, 96, 26.7, 101, c=GOV)
arrow(22.3, 59, 26.7, 59, c=GOV)
arrow(22.3, 87, 26.7, 87, c=GOV)
box(3, 37, 19, 13, "La personne", "juge le goût\nchaque demande =\nchoix ou réparation", fc=HUM_L, ec=HUM, ts=10.5, ss=8.2)
arrow(26.7, 46, 22.3, 45, c=HUM)

# Colonne de droite
box(77, 120, 19, 41, "Savoir servi", "tiré au symptôme,\njamais lu d'office\n\nréférences montrées\n(2-sources/references)\n\nrecettes V1.8\n(v18-plafond)\nI3 · atelier-finition\n\n(liste des\ndéclencheurs\nà écrire)", fc=DES_L, ec=DES, ts=10.5, ss=8.0)
arrow(76.7, 156, 73.3, 157, c=DES)
arrow(76.7, 140, 73.3, 140, c=DES)
arrow(76.7, 124, 73.3, 124, c=DES)
arrow(77.4, 119.7, 73.3, 76, c=DES)
box(78.5, 97, 18, 14, "Sortie ÉCHEC", "encore bloquant\naprès 3 tours\n→ livré avec\nÉCHEC déclaré", fc=ERR_L, ec=ERR, ts=10.5, ss=8.2)
arrow(73.3, 104, 78.2, 104, c=ERR)
box(78.5, 79, 18, 14, "La personne\nqui commande", "\n\nabsente → tours\nsautés, goût\nNON VÉRIFIÉ", fc=HUM_L, ec=HUM, ts=10, ss=8.0)
arrow(73.3, 87, 78.2, 87, c=HUM, both=True)
box(78.5, 52, 16, 11, "Repli", "bloque → dernière\nversion saine\nbloque encore → ÉCHEC", fc=ERR_L, ec=ERR, ts=10, ss=7.6)
arrow(73.3, 58.5, 78.2, 58.5, c=ERR)
arrow(84, 51.7, 73.3, 49, c=ERR)
ax.text(84.6, 50.2, "passe", fontsize=7, color=ERR, va="center")
ax.plot([96.9, 97.6, 97.6, 80], [104, 104, 46.5, 46.5], color=ERR, lw=1.5)
arrow(80, 46.5, 73.3, 46.5, c=ERR)

# Jurisprudence
box(6, 11, 88, 19, "6 · Jurisprudence  (hors run, entre les tâches)",
    "Cas = réparation demandée · défaut confirmé par l'œil neuf · faux positif\n"
    "Catégorie : juste · métier · contexte · goût\n"
    "« juste » → contrôle dès 1 cas reproductible, jamais d'expiration (retest à chaque nouveau modèle)\n"
    "métier / contexte → 3 cas · 2 briefs · 2 personnes ; inutile en 20 runs → expire  ·  goût → jamais promu\n"
    "choix de la personne (critique de DA) = pour ce projet, pas une règle (D66)",
    fc=GOV_L, ec=GOV, ts=12, ss=9.0)
arrow(12.5, 36.7, 16, 30.5, c=HUM)
ax.annotate("", xy=(1.3, 80), xytext=(1.3, 30.5), arrowprops=dict(arrowstyle="-", color=GOV, lw=1.4, ls="--"))
ax.annotate("", xy=(2.7, 80), xytext=(1.3, 80), arrowprops=dict(arrowstyle="-|>", color=GOV, lw=1.4))
ax.text(0.2, 55, "nouveaux contrôles", fontsize=7.5, color=GOV, rotation=90, va="center", ha="left")
ax.annotate("", xy=(99.2, 140), xytext=(99.2, 30.5), arrowprops=dict(arrowstyle="-", color=DES, lw=1.4, ls="--"))
ax.annotate("", xy=(96.3, 140), xytext=(99.2, 140), arrowprops=dict(arrowstyle="-|>", color=DES, lw=1.4))
ax.text(99.9, 75, "nouveaux exemples", fontsize=7.5, color=DES, rotation=90, va="center", ha="right")

ax.text(50, 6.2, "Règle de fond : chaque pièce se juge avec et sans elle, dans l'ensemble. Le modèle seul reste le témoin.",
        ha="center", fontsize=9.2, color="#333", style="italic")
ax.text(50, 3.0, "Boussole du plafond : des pages de studio réelles. On mesure si l'on s'en rapproche, sans exiger de les battre.", ha="center", fontsize=9.2,
        color="#333", style="italic")

fig.savefig(Path(__file__).with_suffix(".png"), facecolor=BG)
