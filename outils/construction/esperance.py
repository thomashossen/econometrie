"""Notation de l'espérance : le cours écrit E[·] (crochets) partout. crochets() remplace, dans un texte LaTeX
(éventuellement échappé dans une chaîne JavaScript, où chaque barre oblique est doublée), les parenthèses qui
suivent \\mathbb{E} ou \\mathbb E (avec \\left, \\big, \\Big… éventuels) par des crochets, en cherchant la
parenthèse fermante correspondante. Les délimiteurs \\( et \\) des formules ne sont pas des parenthèses."""
import re

_OUVRE = re.compile(r'\\+mathbb\s*(?:\{\s*E\s*\}|\s+E)\s*(\\+(?:left|bigl?|Bigl?|biggl?|Biggl?)\s*)?\(')


def _echappee(s, i):
    """La parenthèse en position i est-elle un délimiteur \\( ou \\) (précédée d'une barre oblique) ?"""
    return i > 0 and s[i - 1] == '\\'


def crochets(s):
    if 'mathbb' not in s:
        return s
    t = list(s)
    for m in _OUVRE.finditer(s):
        i = m.end() - 1
        prof = 0
        for j in range(i, len(s)):
            c = s[j]
            if c in '()' and _echappee(s, j) and j != i:
                if c == ')' and prof > 0:
                    break      # fin de formule avant la fermeture : on ne touche à rien
                continue
            if c == '(':
                prof += 1
            elif c == ')':
                prof -= 1
                if prof == 0:
                    t[i], t[j] = '[', ']'
                    break
    return ''.join(t)


def sans_crochets(s):
    """Nombre d'espérances encore écrites avec des parenthèses."""
    return len(_OUVRE.findall(crochets(s)))


if __name__ == '__main__':
    essais = [r'\mathbb{E}(X)', r'\mathbb{E}(aX+b)=a\,\mathbb{E}(X)+b', r'\\(\\mathbb{E}(v_t|\\mathcal F_{t-1})\\)',
              r'\mathbb{E}\big(v_{t-h}\mathbb{E}(v_t|\mathcal F_{t-1})\big)=0', r'\mathbb{E}\left(\dfrac{1}{n}(X+Y)\right)^2',
              r'\mathbb E(Y\,|\,X)=2', r'\mathcal E(\lambda)']
    for e in essais:
        print(e, '->', crochets(e))
