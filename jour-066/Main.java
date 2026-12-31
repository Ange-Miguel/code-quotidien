/*
 * Jour 066 — Système de réservation de places de bus
 *
 * Problème : une compagnie de transport Cotonou–Parakou vend des places sur
 * papier ; des places sont vendues deux fois et on ne sait pas combien il en
 * reste par trajet.
 * Solution : chaque voyage a un plan de sièges (4 par rangée, couloir au
 * milieu). On peut réserver un siège précis ou le premier libre (fenêtre de
 * préférence), annuler, et afficher le plan. Chaque réservation reçoit un
 * code unique. Les méthodes sont synchronisées pour éviter les doubles
 * ventes si plusieurs guichets réservent en même temps.
 * On apprend : les tableaux à deux dimensions, les Optional, la génération de
 * codes, la synchronisation des accès concurrents et l'affichage d'un plan.
 */
import java.util.*;

public class Main {
    static class Voyage {
        final String trajet;
        final String[][] sieges;            // null = libre, sinon code de réservation
        final Map<String, String> passagers = new HashMap<>();
        private int compteur = 0;

        Voyage(String trajet, int rangees) { this.trajet = trajet; sieges = new String[rangees][4]; }

        synchronized Optional<String> reserver(String passager, int rangee, int colonne) {
            if (rangee < 0 || rangee >= sieges.length || colonne < 0 || colonne > 3 || sieges[rangee][colonne] != null)
                return Optional.empty();
            String code = String.format("%s-%03d", trajet.substring(0, 3).toUpperCase(Locale.ROOT), ++compteur);
            sieges[rangee][colonne] = code;
            passagers.put(code, passager + " (siège " + nomSiege(rangee, colonne) + ")");
            return Optional.of(code);
        }

        synchronized Optional<String> reserverPremierLibre(String passager, boolean fenetre) {
            int[] colonnes = fenetre ? new int[]{0, 3, 1, 2} : new int[]{1, 2, 0, 3};
            for (int c : colonnes)
                for (int r = 0; r < sieges.length; r++)
                    if (sieges[r][c] == null) return reserver(passager, r, c);
            return Optional.empty();
        }

        synchronized boolean annuler(String code) {
            for (String[] rangee : sieges)
                for (int c = 0; c < 4; c++)
                    if (code.equals(rangee[c])) { rangee[c] = null; passagers.remove(code); return true; }
            return false;
        }

        static String nomSiege(int r, int c) { return (r + 1) + "" + "ABCD".charAt(c); }

