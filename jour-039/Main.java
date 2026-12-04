/*
 * Jour 039 — Calcul de factorielle et nombre de combinaisons possibles
 *
 * Problème : combien de façons de choisir 5 numéros sur 90 au loto ? De ranger
 * 8 produits sur une étagère ? De former un bureau de 3 personnes parmi 12 ?
 * Ces nombres explosent vite et dépassent la capacité des types int et long.
 * Solution : factorielle avec BigInteger (précision illimitée), arrangements
 * A(n, k) = n!/(n−k)! et combinaisons C(n, k) calculées sans grande factorielle,
 * en multipliant et divisant pas à pas. On montre où « long » déborde.
 * On apprend : BigInteger, le dépassement de capacité, Math.multiplyExact et
 * le dénombrement (permutations, arrangements, combinaisons).
 */
import java.math.BigInteger;
import java.util.Locale;

public class Main {
    static BigInteger factorielle(int n) {
        BigInteger r = BigInteger.ONE;
        for (int i = 2; i <= n; i++) r = r.multiply(BigInteger.valueOf(i));
        return r;
    }

    static BigInteger combinaisons(int n, int k) {
        if (k < 0 || k > n) return BigInteger.ZERO;
        k = Math.min(k, n - k);
        BigInteger r = BigInteger.ONE;
        for (int i = 1; i <= k; i++)  // r reste entier à chaque étape
            r = r.multiply(BigInteger.valueOf(n - k + i)).divide(BigInteger.valueOf(i));
        return r;
    }

    static BigInteger arrangements(int n, int k) {
        BigInteger r = BigInteger.ONE;
        for (int i = 0; i < k; i++) r = r.multiply(BigInteger.valueOf(n - i));
        return r;
    }

    static int premierDebordementLong() {
        long f = 1;
        for (int i = 2; ; i++) {
            try {
                f = Math.multiplyExact(f, i);
            } catch (ArithmeticException e) {
                return i;
            }
        }
    }

