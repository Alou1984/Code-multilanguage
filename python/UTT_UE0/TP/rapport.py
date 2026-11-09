'''

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Nom du fichier PDF
nom_pdf = "Tp_rapport_Papa_Alassane_SECK.pdf"

# Création du document PDF
pdf = canvas.Canvas(nom_pdf, pagesize=A4)

# Dimensions de la page A4
largeur, hauteur = A4

# =========================
# PAGE DE GARDE
# =========================

pdf.setFont("Helvetica-Bold", 22)
pdf.drawCentredString(
    largeur / 2,
    hauteur - 150,
    "Rapport de projet Python"
)

pdf.setFont("Helvetica-Bold", 16)
pdf.drawCentredString(
    largeur / 2,
    hauteur - 200,
    "Conversion CSV vers JSON"
)

pdf.setFont("Helvetica", 12)
pdf.drawCentredString(
    largeur / 2,
    hauteur - 260,
    "UTT - UE0"
)

pdf.drawCentredString(
    largeur / 2,
    hauteur - 290,
    "TP Python"
)

# Nouvelle page
pdf.showPage()

# =========================
# INTRODUCTION
# =========================

pdf.setFont("Helvetica-Bold", 16)
pdf.drawString(50, hauteur - 70, "1. Introduction")

pdf.setFont("Helvetica", 11)

texte = [
    "L'objectif de ce projet est de développer un programme Python",
    "permettant de lire plusieurs fichiers CSV contenant des tickets",
    "de caisse et de les transformer en fichiers au format JSON.",
    "",
    "Les tickets sont ensuite regroupés par magasin.",
    "Un fichier JSON est créé pour chaque magasin.",
]

y = hauteur - 110

for ligne in texte:
    pdf.drawString(50, y, ligne)
    y -= 20

# =========================
# ORGANISATION DU PROGRAMME
# =========================

pdf.setFont("Helvetica-Bold", 16)
pdf.drawString(50, y - 20, "2. Organisation du programme")

pdf.setFont("Helvetica", 11)

y -= 60

texte = [
    "Le programme est organisé autour de trois classes principales :",
    "",
    "- Article : représente un article acheté.",
    "- Ticket : représente un ticket de caisse.",
    "- ConvertisseurCSVJSON : assure la lecture des fichiers CSV,",
    "  le regroupement des tickets et la création des fichiers JSON.",
]

for ligne in texte:
    pdf.drawString(50, y, ligne)
    y -= 20

# Sauvegarde du PDF
pdf.save()

print("Rapport PDF créé :", nom_pdf)
'''
from pathlib import Path
import runpy

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Image,
    Table,
    TableStyle,
    Preformatted,
)

# ============================================================
# 1. CHEMINS
# ============================================================

DOSSIER_PROJET = Path(__file__).resolve().parent

NOM_PDF = "Tp_rapport_Papa_Alassane_SECK.pdf"
CHEMIN_PDF = DOSSIER_PROJET / NOM_PDF

CHEMIN_PROGRAMME = DOSSIER_PROJET / "CSV_to_Json.py"

CHEMIN_DIAGRAMMES = DOSSIER_PROJET / "diagrammes"
CHEMIN_CLASSES = CHEMIN_DIAGRAMMES / "classes.png"
CHEMIN_INSTANCES = CHEMIN_DIAGRAMMES / "instances.png"

CHEMIN_INPUT = DOSSIER_PROJET / "input"
CHEMIN_OUTPUT = DOSSIER_PROJET / "output"


# ============================================================
# 2. EXECUTION DU PROGRAMME CSV_to_Json.py
# ============================================================

tickets = []
magasins = {}
erreur = None

try:
    resultats = runpy.run_path(str(CHEMIN_PROGRAMME))

    # Variables créées dans CSV_to_Json.py
    tickets = resultats.get("tickets", [])
    magasins = resultats.get("magasins", {})

except Exception as e:
    erreur = e


# ============================================================
# 3. RESULTATS
# ============================================================

if CHEMIN_INPUT.exists():
    fichiers_csv = sorted(CHEMIN_INPUT.glob("*.csv"))
else:
    fichiers_csv = []

if CHEMIN_OUTPUT.exists():
    fichiers_json = sorted(CHEMIN_OUTPUT.glob("*.JSON"))
    fichiers_json += sorted(CHEMIN_OUTPUT.glob("*.json"))
else:
    fichiers_json = []

nombre_csv = len(fichiers_csv)
nombre_tickets = len(tickets)
nombre_magasins = len(magasins)
nombre_json = len(fichiers_json)


# ============================================================
# 4. STYLES
# ============================================================

styles_base = getSampleStyleSheet()

style_titre = ParagraphStyle(
    "Titre",
    parent=styles_base["Title"],
    fontName="Helvetica-Bold",
    fontSize=22,
    leading=28,
    alignment=TA_CENTER,
    spaceAfter=20,
)

style_sous_titre = ParagraphStyle(
    "SousTitre",
    parent=styles_base["Heading2"],
    fontSize=15,
    leading=19,
    alignment=TA_CENTER,
    spaceAfter=15,
)

style_h1 = ParagraphStyle(
    "H1",
    parent=styles_base["Heading1"],
    fontSize=16,
    leading=20,
    spaceBefore=8,
    spaceAfter=10,
)

style_h2 = ParagraphStyle(
    "H2",
    parent=styles_base["Heading2"],
    fontSize=13,
    leading=17,
    spaceBefore=8,
    spaceAfter=7,
)

style_texte = ParagraphStyle(
    "Texte",
    parent=styles_base["BodyText"],
    fontSize=10.5,
    leading=15,
    spaceAfter=8,
)

style_legende = ParagraphStyle(
    "Legende",
    parent=styles_base["BodyText"],
    fontSize=9,
    leading=12,
    alignment=TA_CENTER,
    spaceBefore=4,
    spaceAfter=10,
)

style_petit = ParagraphStyle(
    "Petit",
    parent=styles_base["BodyText"],
    fontSize=8.5,
    leading=11,
)


# ============================================================
# 5. PIED DE PAGE
# ============================================================

def pied_de_page(canvas, document):

    canvas.saveState()

    canvas.setFont("Helvetica", 8)

    canvas.drawCentredString(
        A4[0] / 2,
        1 * cm,
        f"TP Python - Conversion CSV vers JSON - Page {document.page}"
    )

    canvas.restoreState()


# ============================================================
# 6. CREATION DU DOCUMENT
# ============================================================

document = SimpleDocTemplate(
    str(CHEMIN_PDF),
    pagesize=A4,
    leftMargin=1.7 * cm,
    rightMargin=1.7 * cm,
    topMargin=1.7 * cm,
    bottomMargin=1.7 * cm,
)

contenu = []


# ============================================================
# 7. PAGE DE GARDE
# ============================================================

contenu.append(Spacer(1, 3 * cm))

contenu.append(
    Paragraph(
        "RAPPORT DE TP PYTHON",
        style_titre
    )
)

contenu.append(
    Paragraph(
        "Conversion de fichiers CSV vers JSON",
        style_sous_titre
    )
)

contenu.append(Spacer(1, 1.5 * cm))

contenu.append(
    Paragraph(
        "<b>Étudiant :</b> Papa Alassane SECK",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "<b>UE :</b> UE0 - Python",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "<b>Projet :</b> Transformation et regroupement de tickets de caisse",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "<b>Programme :</b> CSV_to_Json.py",
        style_texte
    )
)

contenu.append(Spacer(1, 1.5 * cm))

contenu.append(
    Paragraph(
        "Objectif du TP : lire plusieurs fichiers CSV, construire des objets "
        "Article et Ticket, regrouper les tickets par magasin et générer "
        "un fichier JSON pour chaque magasin.",
        style_texte
    )
)

contenu.append(PageBreak())


# ============================================================
# 8. INTRODUCTION
# ============================================================

contenu.append(
    Paragraph(
        "1. Introduction",
        style_h1
    )
)

contenu.append(
    Paragraph(
        "Ce projet consiste à développer un programme Python permettant de "
        "transformer plusieurs fichiers CSV contenant des tickets de caisse "
        "en fichiers au format JSON.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "Chaque ligne du fichier CSV représente un ticket. Le programme "
        "récupère les informations du ticket et les articles associés, "
        "puis crée des objets Python grâce à la programmation orientée objet.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "Dans une deuxième étape, les tickets sont regroupés par magasin. "
        "Un fichier JSON distinct est ensuite généré pour chaque magasin.",
        style_texte
    )
)


# ============================================================
# 9. ANALYSE DES FICHIERS CSV
# ============================================================

contenu.append(
    Paragraph(
        "2. Analyse des données CSV",
        style_h1
    )
)

contenu.append(
    Paragraph(
        f"Le dossier <b>input</b> contient actuellement "
        f"<b>{nombre_csv}</b> fichier(s) CSV.",
        style_texte
    )
)

if fichiers_csv:

    tableau_csv = [["Fichier", "Taille (octets)"]]

    for fichier in fichiers_csv:

        try:
            taille = fichier.stat().st_size
        except OSError:
            taille = "Inconnue"

        tableau_csv.append(
            [fichier.name, str(taille)]
        )

    table = Table(
        tableau_csv,
        colWidths=[11 * cm, 4 * cm]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ])
    )

    contenu.append(table)
    contenu.append(Spacer(1, 10))

contenu.append(
    Paragraph(
        "Les lignes sont nettoyées puis découpées avec la méthode "
        "<b>split(';')</b>. Les premières colonnes contiennent les informations "
        "du ticket. Les articles sont ensuite lus par groupes de quatre valeurs : "
        "produit, catégorie, prix unitaire et quantité.",
        style_texte
    )
)


# ============================================================
# 10. CONCEPTION DES CLASSES
# ============================================================

contenu.append(
    Paragraph(
        "3. Conception du programme",
        style_h1
    )
)

contenu.append(
    Paragraph(
        "3.1 Classe Article",
        style_h2
    )
)

contenu.append(
    Paragraph(
        "La classe <b>Article</b> représente un produit acheté. "
        "Elle possède les attributs produit, categorie, prix_u et qte. "
        "La méthode <b>article_to_dict()</b> permet de transformer l'objet "
        "en dictionnaire.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "3.2 Classe Ticket",
        style_h2
    )
)

contenu.append(
    Paragraph(
        "La classe <b>Ticket</b> représente un ticket de caisse. "
        "Elle contient le magasin, la date, l'heure, le client, "
        "l'identifiant du ticket et une liste d'articles.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "La méthode <b>ajouter_article()</b> ajoute un article à la liste "
        "et augmente le nombre d'articles. La méthode "
        "<b>ticket_to_dict()</b> transforme le ticket en dictionnaire.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "3.3 Classe ConvertisseurCSVJSON",
        style_h2
    )
)

contenu.append(
    Paragraph(
        "La classe <b>ConvertisseurCSVJSON</b> réalise les opérations "
        "principales du projet : lecture des CSV, conversion des valeurs, "
        "regroupement des tickets par magasin et génération des fichiers JSON.",
        style_texte
    )
)


# ============================================================
# 11. DIAGRAMME DE CLASSES
# ============================================================

contenu.append(
    Paragraph(
        "3.4 Diagramme de classes",
        style_h2
    )
)

if CHEMIN_CLASSES.exists():

    image_classes = Image(str(CHEMIN_CLASSES))

    image_classes._restrictSize(
        17 * cm,
        14 * cm
    )

    contenu.append(image_classes)

    contenu.append(
        Paragraph(
            "Figure 1 - Diagramme de classes du programme.",
            style_legende
        )
    )

else:

    contenu.append(
        Paragraph(
            "Le fichier diagrammes/classes.png n'a pas été trouvé.",
            style_texte
        )
    )


# ============================================================
# 12. ALGORITHME
# ============================================================

contenu.append(PageBreak())

contenu.append(
    Paragraph(
        "4. Algorithme",
        style_h1
    )
)

contenu.append(
    Paragraph(
        "Le fonctionnement général du programme peut être décrit par "
        "le pseudo-code suivant :",
        style_texte
    )
)

algorithme = """DEBUT

    Créer une liste vide de tickets

    POUR chaque fichier CSV
        Ouvrir le fichier

        POUR chaque ligne
            Nettoyer la ligne

            SI la ligne est vide
                Passer à la ligne suivante
            FIN SI

            Découper la ligne avec ";"

            Récupérer :
                magasin
                date
                heure
                client
                id_ticket

            Créer un objet Ticket

            i <- 5

            TANT QUE i + 3 < longueur de la ligne

                Lire :
                    produit
                    categorie
                    prix
                    quantite

                SI les quatre valeurs sont renseignées
                    Créer un objet Article
                    Ajouter Article au Ticket
                FIN SI

                i <- i + 4

            FIN TANT QUE

            Ajouter Ticket à la liste

        FIN POUR

    FIN POUR

    Créer le dictionnaire magasins

    POUR chaque ticket

        SI le magasin existe déjà
            Ajouter le ticket à sa liste
        SINON
            Créer une nouvelle liste
            Ajouter le ticket
        FIN SI

    FIN POUR

    POUR chaque magasin

        Créer le fichier JSON

        POUR chaque ticket du magasin
            Transformer le ticket en dictionnaire
            Écrire le ticket dans le fichier
        FIN POUR

    FIN POUR

FIN"""

contenu.append(
    Preformatted(
        algorithme,
        style_petit
    )
)


# ============================================================
# 13. DIAGRAMME D'INSTANCES
# ============================================================

contenu.append(
    Paragraph(
        "5. Diagramme d'instances",
        style_h1
    )
)

contenu.append(
    Paragraph(
        "Le diagramme d'instances représente les objets créés pendant "
        "l'exécution du programme. Un ticket peut contenir plusieurs articles. "
        "Le dictionnaire magasins associe chaque magasin à une liste de tickets.",
        style_texte
    )
)

if CHEMIN_INSTANCES.exists():

    image_instances = Image(str(CHEMIN_INSTANCES))

    image_instances._restrictSize(
        17 * cm,
        12 * cm
    )

    contenu.append(image_instances)

    contenu.append(
        Paragraph(
            "Figure 2 - Diagramme d'instances.",
            style_legende
        )
    )

else:

    diagramme_instances = """magasins
 |
 +-- "Magasin"
       |
       +-- ticket1 : Ticket
              |
              +-- article1 : Article
              +-- article2 : Article
"""

    contenu.append(
        Preformatted(
            diagramme_instances,
            style_petit
        )
    )

    contenu.append(
        Paragraph(
            "Une image du diagramme d'instances peut être ajoutée "
            "dans diagrammes/instances.png.",
            style_legende
        )
    )


# ============================================================
# 14. RESULTATS
# ============================================================

contenu.append(
    Paragraph(
        "6. Résultats obtenus",
        style_h1
    )
)

if erreur is not None:

    contenu.append(
        Paragraph(
            "<b>Attention :</b> le programme CSV_to_Json.py n'a pas pu "
            "être exécuté lors de la génération du rapport.",
            style_texte
        )
    )

    contenu.append(
        Paragraph(
            f"Erreur rencontrée : {erreur}",
            style_petit
        )
    )

else:

    contenu.append(
        Paragraph(
            f"Nombre de fichiers CSV traités : <b>{nombre_csv}</b>",
            style_texte
        )
    )

    contenu.append(
        Paragraph(
            f"Nombre total de tickets : <b>{nombre_tickets}</b>",
            style_texte
        )
    )

    contenu.append(
        Paragraph(
            f"Nombre de magasins : <b>{nombre_magasins}</b>",
            style_texte
        )
    )

    contenu.append(
        Paragraph(
            f"Nombre de fichiers JSON générés : <b>{nombre_json}</b>",
            style_texte
        )
    )


# ============================================================
# 15. REPARTITION DES TICKETS PAR MAGASIN
# ============================================================

contenu.append(
    Paragraph(
        "6.1 Répartition des tickets par magasin",
        style_h2
    )
)

if magasins:

    tableau_magasins = [
        ["Magasin", "Nombre de tickets"]
    ]

    for nom_magasin, liste_tickets in sorted(
        magasins.items(),
        key=lambda element: str(element[0]).lower()
    ):

        nom = str(nom_magasin)

        if nom == "":
            nom = "(magasin vide)"

        tableau_magasins.append(
            [nom, str(len(liste_tickets))]
        )

    table = Table(
        tableau_magasins,
        colWidths=[10 * cm, 5 * cm]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ])
    )

    contenu.append(table)

else:

    contenu.append(
        Paragraph(
            "Aucun magasin n'a été trouvé.",
            style_texte
        )
    )


# ============================================================
# 16. FICHIERS JSON PRODUITS
# ============================================================

contenu.append(
    Paragraph(
        "6.2 Fichiers JSON générés",
        style_h2
    )
)

if fichiers_json:

    liste_fichiers = []

    for fichier in fichiers_json:
        liste_fichiers.append(fichier.name)

    contenu.append(
        Preformatted(
            "\n".join(liste_fichiers),
            style_petit
        )
    )

else:

    contenu.append(
        Paragraph(
            "Aucun fichier JSON n'a été détecté dans le dossier output.",
            style_texte
        )
    )


# ============================================================
# 17. EXEMPLE D'UN TICKET
# ============================================================

if tickets:

    contenu.append(
        Paragraph(
            "6.3 Exemple d'un ticket",
            style_h2
        )
    )

    premier_ticket = tickets[0]

    donnees_ticket = [
        ["Attribut", "Valeur"],
        ["magasin", str(premier_ticket.magasin)],
        ["date", str(premier_ticket.date)],
        ["heure", str(premier_ticket.heure)],
        ["client", str(premier_ticket.client)],
        ["id_ticket", str(premier_ticket.id_ticket)],
        ["nb_articles", str(premier_ticket.nb_articles)],
    ]

    table = Table(
        donnees_ticket,
        colWidths=[5 * cm, 10 * cm]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
        ])
    )

    contenu.append(table)


# ============================================================
# 18. DIFFICULTES RENCONTREES
# ============================================================

contenu.append(PageBreak())

contenu.append(
    Paragraph(
        "7. Difficultés rencontrées et corrections",
        style_h1
    )
)

contenu.append(
    Paragraph(
        "<b>7.1 Boucle infinie :</b> lors de la lecture des articles, "
        "l'instruction <b>i += 4</b> était placée à l'intérieur du "
        "bloc conditionnel. Lorsque les données étaient vides, la variable "
        "i ne progressait plus. La correction consiste à placer "
        "<b>i += 4</b> après le bloc if.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "<b>7.2 Magasin vide :</b> lorsqu'un ticket possédait un nom de "
        "magasin vide, le programme pouvait créer un fichier dont le nom "
        "commençait par un underscore. La solution consiste à ignorer "
        "les tickets dont le magasin est vide.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "<b>7.3 Génération du JSON :</b> la bibliothèque json n'est pas "
        "utilisée dans la version retenue pour le TP. Le dictionnaire est "
        "converti manuellement en texte JSON avec <b>fichier.write()</b>.",
        style_texte
    )
)


# ============================================================
# 19. CONCLUSION
# ============================================================

contenu.append(
    Paragraph(
        "8. Conclusion",
        style_h1
    )
)

contenu.append(
    Paragraph(
        "Ce projet a permis de mettre en pratique plusieurs notions de Python : "
        "programmation orientée objet, lecture de fichiers CSV, listes, "
        "dictionnaires, boucles et génération de fichiers structurés.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "La séparation du programme en trois classes permet de distinguer "
        "les données représentées par Article et Ticket des opérations "
        "réalisées par ConvertisseurCSVJSON.",
        style_texte
    )
)

contenu.append(
    Paragraph(
        "Le regroupement des tickets par magasin permet enfin de produire "
        "un fichier JSON distinct pour chaque magasin, conformément aux "
        "objectifs du TP.",
        style_texte
    )
)


# ============================================================
# 20. GENERATION DU PDF
# ============================================================

document.build(
    contenu,
    onFirstPage=pied_de_page,
    onLaterPages=pied_de_page
)

print()
print("==========================================")
print(" RAPPORT PDF GENERE")
print("==========================================")
print(f"Fichier : {CHEMIN_PDF}")
print(f"CSV     : {nombre_csv}")
print(f"Tickets : {nombre_tickets}")
print(f"Magasins: {nombre_magasins}")
print(f"JSON    : {nombre_json}")
print("==========================================")