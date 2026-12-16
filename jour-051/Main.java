/*
 * Jour 051 — Carnet d'adresses enregistré dans un fichier
 *
 * Problème : garder les coordonnées de ses clients, fournisseurs et
 * camarades dans un fichier qu'on peut sauvegarder, lire et rechercher, au
 * lieu de les perdre avec un téléphone.
 * Solution : chaque contact est un record (nom, téléphone, e-mail, ville). Le
 * carnet est enregistré au format CSV avec échappement des guillemets et des
 * virgules, relu au démarrage, trié par nom et interrogeable par recherche
 * partielle insensible à la casse.
 * On apprend : la persistance en CSV, l'échappement de caractères, les
 * TreeMap pour garder un ordre trié et la gestion des fichiers temporaires.
 */
import java.io.IOException;
import java.nio.file.*;
import java.util.*;

public class Main {
    record Contact(String nom, String telephone, String email, String ville) {}

    private final TreeMap<String, Contact> contacts = new TreeMap<>(String.CASE_INSENSITIVE_ORDER);

