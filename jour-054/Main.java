/*
 * Jour 054 — Gestionnaire de tâches (to-do) avec priorités, sauvegardé en fichier
 *
 * Problème : entre les cours, les projets freelance et les commandes, on
 * oublie des tâches importantes et on traite d'abord les plus faciles.
 * Solution : chaque tâche a une priorité (HAUTE, MOYENNE, BASSE) et une
 * échéance. Une PriorityQueue les ordonne : d'abord la priorité, puis la date
 * la plus proche. Les tâches sont enregistrées dans un fichier texte et les
 * tâches en retard sont signalées.
 * On apprend : PriorityQueue et Comparator composés, les enums, LocalDate et
 * la sérialisation simple d'objets dans un fichier.
 */
import java.io.IOException;
import java.nio.file.*;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.*;

public class Main {
    enum Priorite { HAUTE, MOYENNE, BASSE }

    record Tache(String titre, Priorite priorite, LocalDate echeance) {
        String versLigne() { return priorite + "|" + echeance + "|" + titre; }
        static Tache depuisLigne(String l) {
            String[] p = l.split("\\|", 3);
            return new Tache(p[2], Priorite.valueOf(p[0]), LocalDate.parse(p[1]));
        }
    }

    static final Comparator<Tache> ORDRE = Comparator.comparing(Tache::priorite).thenComparing(Tache::echeance);

    static void sauver(Path f, Collection<Tache> taches) throws IOException {
        Files.write(f, taches.stream().map(Tache::versLigne).toList());
    }

    static PriorityQueue<Tache> charger(Path f) throws IOException {
        PriorityQueue<Tache> file = new PriorityQueue<>(ORDRE);
        for (String l : Files.readAllLines(f)) if (!l.isBlank()) file.add(Tache.depuisLigne(l));
        return file;
    }

