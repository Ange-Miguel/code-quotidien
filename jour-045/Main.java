/*
 * Jour 045 — Calcul de la quantité de ciment et de sable pour une dalle
 *
 * Problème : pour couler une dalle (terrasse, sol de boutique, fondation
 * légère), il faut commander le bon nombre de sacs de ciment, de brouettes de
 * sable et de gravier. Une erreur coûte cher ou bloque le chantier.
 * Solution : volume = longueur × largeur × épaisseur. On applique un dosage
 * classique de béton (350 kg de ciment par m³, 400 L de sable, 800 L de
 * gravier, 175 L d'eau), majoré de 5 % pour les pertes, et on convertit en
 * sacs de 50 kg et en brouettes de 60 L. Valeurs indicatives à faire valider
 * par un professionnel.
 * On apprend : les enums avec attributs, l'arrondi au supérieur (Math.ceil)
 * et la conversion d'un besoin en unités d'achat.
 */
import java.util.Locale;

public class Main {
    enum Dosage {
        DALLE(350, 400, 800), FONDATION(300, 400, 800), CHAPE(400, 1000, 0);
        final int cimentKgParM3, sableLParM3, gravierLParM3;
        Dosage(int c, int s, int g) { cimentKgParM3 = c; sableLParM3 = s; gravierLParM3 = g; }
    }

    static final double PERTES = 1.05;
    static final int SAC_KG = 50, BROUETTE_L = 60, PRIX_SAC = 5_200;

