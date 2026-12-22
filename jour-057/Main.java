/*
 * Jour 057 — Pile (stack) : vérifier l'équilibre des parenthèses d'une formule
 *
 * Problème : une formule de tableur, une expression mathématique ou un code
 * source avec une parenthèse, un crochet ou une accolade mal fermé ne
 * fonctionne pas, et l'erreur est difficile à repérer à l'œil.
 * Solution : on parcourt le texte ; chaque symbole ouvrant est empilé avec sa
 * position ; chaque symbole fermant doit correspondre au sommet de la pile.
 * À la fin, la pile doit être vide. On indique précisément la position et le
 * type de l'erreur, en ignorant ce qui est entre guillemets.
 * On apprend : la structure de pile (LIFO) avec ArrayDeque, les records, les
 * correspondances avec une Map et le signalement précis des erreurs.
 */
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.Map;

public class Main {
    record Ouvrant(char symbole, int position) {}

    static final Map<Character, Character> PAIRES = Map.of(')', '(', ']', '[', '}', '{');

