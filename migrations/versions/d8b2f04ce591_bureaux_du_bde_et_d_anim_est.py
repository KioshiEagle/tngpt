"""bureaux 2026-2027 du BDE (CETEN) et d'Anim'Est

Revision ID: d8b2f04ce591
Revises: c6a4e1b83f27
Create Date: 2026-08-07 12:18:44.913027

Premier remplissage d'`asso_roles`. Les rôles 5 à 13 avaient été saisis à la
main sur la base d'origine, donc aucune migration ne les créait : une base
neuve s'arrêtait ici sur une violation de clé étrangère. Ils sont désormais
insérés avec leur orthographe de l'époque (« évènements », « partenariats »,
« billeterie ») — f1a6de29c704 corrige billetterie plus loin dans la chaîne.

Les personnes extérieures à l'école — Anim'Est en recrute beaucoup — portent le
suffixe « (exté) » dans `personne`, faute d'une colonne dédiée. C'est une
information que la plaquette confirme (près de 200 bénévoles venant au-delà de
TELECOM Nancy) et qu'il aurait été dommage de perdre.

Trois personnes figuraient déjà dans `club_roles` sous une autre graphie ; les
lignes existantes sont alignées sur la forme retenue ici.
"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'd8b2f04ce591'
down_revision = 'c6a4e1b83f27'
branch_labels = None
depends_on = None


CETEN, ANIMEST = 0, 2
MANDAT = "2026-2027"

# Rôles saisis à la main sur la base d'origine, jamais portés en migration.
# Insérés sans écraser l'existant : la base d'origine les a déjà.
ROLES_SAISIS_A_LA_MAIN = [
    (5, "Responsable logistique"),
    (6, "Responsable évènements"),
    (7, "Vice-trésorier"),
    (8, "Vice-secrétaire"),
    (9, "Responsable prévention"),
    (10, "Responsable partenariats"),
    (11, "Responsable RSE"),
    (12, "Responsable billeterie"),
    (13, "Responsable sécurité"),
]

# Rôles absents de la table. Les identifiants prennent la suite des 5..13.
NOUVEAUX_ROLES = [
    (14, "Responsable passation"),
    (15, "Responsable boutique"),
    (16, "Responsable buvette et emplettes"),
    (17, "Responsable chorégraphie"),
    (18, "Responsable créateurs"),
    (19, "Responsable fil rouge"),
    (20, "Responsable graphisme"),
    (21, "Responsable informatique"),
    (22, "Responsable infrastructure"),
    (23, "Responsable maid café"),
]

# (asso_id, role_id, personne)
BUREAUX = [
    # --- BDE / CETEN ---
    (CETEN, 0, "ANONYME-AE Personne"),
    (CETEN, 1, "ANONYME-BH Personne"),
    (CETEN, 2, "ANONYME-DN Personne"),
    (CETEN, 7, "ANONYME-BO Personne"),
    (CETEN, 3, "ANONYME-DH Personne"),
    (CETEN, 8, "ANONYME-AK Personne"),
    (CETEN, 6, "NOBILE Tobias"),
    (CETEN, 6, "ANONYME-CE Personne"),
    (CETEN, 6, "ANONYME-BS Personne"),
    (CETEN, 5, "ANONYME-DO Personne"),
    (CETEN, 5, "ANONYME-DP Personne"),
    (CETEN, 10, "ANONYME-CT Personne"),
    (CETEN, 11, "ANONYME-CU Personne"),
    (CETEN, 14, "ANONYME-DA Personne"),
    (CETEN, 4, "ANONYME-BY Personne"),
    (CETEN, 4, "ANONYME-CF Personne"),
    # --- Anim'Est ---
    (ANIMEST, 0, "ANONYME-BZ Personne"),
    (ANIMEST, 0, "ANONYME-AP Personne"),
    (ANIMEST, 1, "ANONYME-AM Personne"),
    (ANIMEST, 1, "ANONYME-DG Personne"),
    (ANIMEST, 2, "ANONYME-BQ Personne"),
    (ANIMEST, 3, "ANONYME-BN Personne"),
    (ANIMEST, 3, "ANONYME-CN Personne"),
    (ANIMEST, 12, "ANONYME-AV Personne"),
    (ANIMEST, 15, "ANONYME-DL Personne"),
    (ANIMEST, 15, "ANONYME-CQ Personne"),
    (ANIMEST, 16, "ANONYME-CV Personne"),
    (ANIMEST, 16, "ANONYME-BF Personne"),
    (ANIMEST, 16, "ANONYME-CU Personne"),
    (ANIMEST, 17, "ANONYME-DJ Personne (exté)"),
    (ANIMEST, 4, "ANONYME-BS Personne"),
    (ANIMEST, 4, "ANONYME-AF Personne"),
    (ANIMEST, 4, "ANONYME-AJ Personne (exté)"),
    (ANIMEST, 18, "ANONYME-AR Personne"),
    (ANIMEST, 18, "ANONYME-BP Personne"),
    (ANIMEST, 6, "ANONYME-AZ Personne (exté)"),
    (ANIMEST, 6, "ANONYME-DF Personne (exté)"),
    (ANIMEST, 6, "ANONYME-CL Personne (exté)"),
    (ANIMEST, 19, "ANONYME-CO Personne"),
    (ANIMEST, 19, "ANONYME-CS Personne (exté)"),
    (ANIMEST, 20, "ANONYME-CM Personne"),
    (ANIMEST, 20, "ANONYME-CW Personne"),
    (ANIMEST, 21, "ANONYME-BG Personne"),
    (ANIMEST, 21, "ANONYME-AU Personne"),
    (ANIMEST, 22, "ANONYME-AY Personne"),
    (ANIMEST, 5, "ANONYME-CB Personne"),
    (ANIMEST, 5, "ANONYME-CI Personne"),
    (ANIMEST, 5, "ANONYME-BT Personne"),
    (ANIMEST, 23, "ANONYME-BV Personne (exté)"),
    (ANIMEST, 23, "ANONYME-AK Personne"),
    (ANIMEST, 13, "ANONYME-BC Personne"),
    (ANIMEST, 13, "ANONYME-DM Personne (exté)"),
]

# Graphies déjà présentes dans `club_roles`, alignées sur celles retenues ici :
# (ancienne, retenue).
UNIFICATIONS = [
    ("ANONYME-DO Personne", "ANONYME-DO Personne"),
    ("ANONYME-CU Personne", "ANONYME-CU Personne"),
]


def upgrade():
    for rid, nom in ROLES_SAISIS_A_LA_MAIN:
        op.execute(
            sa.text(
                "INSERT INTO roles (role_id, role_name) VALUES (:rid, :nom) "
                "ON CONFLICT DO NOTHING"
            ).bindparams(rid=rid, nom=nom)
        )
    op.bulk_insert(
        sa.table('roles',
                 sa.column('role_id', sa.Integer),
                 sa.column('role_name', sa.String)),
        [{'role_id': rid, 'role_name': nom} for rid, nom in NOUVEAUX_ROLES],
    )
    op.bulk_insert(
        sa.table('asso_roles',
                 sa.column('role_id', sa.Integer),
                 sa.column('asso_id', sa.Integer),
                 sa.column('mandat', sa.String),
                 sa.column('personne', sa.String)),
        [{'role_id': r, 'asso_id': a, 'mandat': MANDAT, 'personne': p}
         for a, r, p in BUREAUX],
    )
    for avant, apres in UNIFICATIONS:
        op.execute(
            sa.text(
                "UPDATE club_roles SET personne = :apres WHERE personne = :avant"
            ).bindparams(apres=apres, avant=avant)
        )


def downgrade():
    for avant, apres in UNIFICATIONS:
        op.execute(
            sa.text(
                "UPDATE club_roles SET personne = :avant WHERE personne = :apres"
            ).bindparams(apres=apres, avant=avant)
        )
    op.execute(
        sa.text("DELETE FROM asso_roles WHERE mandat = :m").bindparams(m=MANDAT)
    )
    # ROLES_SAISIS_A_LA_MAIN survit au downgrade : sur la base d'origine ces
    # rôles préexistent à cette révision, les retirer serait une perte.
    ids = ", ".join(str(rid) for rid, _ in NOUVEAUX_ROLES)
    op.execute(f"DELETE FROM roles WHERE role_id IN ({ids})")
