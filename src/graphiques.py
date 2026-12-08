"""Style commun des graphiques (palette validée, marques fines, grille discrète)."""
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

from src.chargement import DOSSIER_FIGURES

# Palette catégorielle (ordre fixe) : bleu = série principale, orange = accent.
BLEU = "#257de0"
ORANGE = "#f47230"
GRIS = "#9c9c9c"
TEXTE = "#191919"
TEXTE_SECONDAIRE = "#666666"

# Palette séquentielle à une seule teinte (clair -> foncé) pour les cartes de chaleur.
CARTE_BLEUE = LinearSegmentedColormap.from_list("bleu_sequentiel", ["#eaf2fc", BLEU, "#0b3f80"])


def appliquer_style() -> None:
    """Applique le style commun à tous les graphiques du projet."""
    plt.rcParams.update({
        "figure.dpi": 110,
        "savefig.dpi": 150,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": GRIS,
        "axes.labelcolor": TEXTE_SECONDAIRE,
        "axes.titlecolor": TEXTE,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": "#e6e6e6",
        "grid.linewidth": 0.8,
        "xtick.color": TEXTE_SECONDAIRE,
        "ytick.color": TEXTE_SECONDAIRE,
        "text.color": TEXTE,
        "lines.linewidth": 2,
        "font.size": 10,
    })


def sauver_figure(fig, nom_fichier: str) -> None:
    """Enregistre la figure dans le dossier figures/ (utilisée par le README)."""
    DOSSIER_FIGURES.mkdir(exist_ok=True)
    fig.savefig(DOSSIER_FIGURES / nom_fichier, bbox_inches="tight")
