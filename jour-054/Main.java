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

