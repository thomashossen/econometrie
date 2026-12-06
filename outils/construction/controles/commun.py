"""Outils communs aux contrôles du site : chemins, serveur local, navigateur.

Les contrôles se lancent depuis n'importe quel dossier. Le site contrôlé est, dans l'ordre :
la variable d'environnement ECO_SITE, le dépôt qui contient ce dossier (outils/construction/controles),
sinon config.REPO (dossier de construction de l'auteur).
"""
import contextlib
import functools
import http.server
import io
import os
import socket
import sys
import threading

ICI = os.path.dirname(os.path.abspath(__file__))
CONSTRUCTION = os.path.dirname(ICI)
sys.path.insert(0, CONSTRUCTION)


def _site():
    if os.environ.get('ECO_SITE'):
        return os.path.abspath(os.environ['ECO_SITE'])
    parent = os.path.dirname(CONSTRUCTION)
    if os.path.basename(CONSTRUCTION) == 'construction' and os.path.basename(parent) == 'outils':
        return os.path.dirname(parent)
    import config
    return config.REPO


SITE = _site()
WORK = os.path.join(CONSTRUCTION, 'work')
COURS = ('econometrie', 'intelligence-artificielle', 'data-mining', 'econometrie-appliquee')

# codes de sortie communs : 0 aucun problème, 1 problèmes trouvés, 2 contrôle impossible (outil absent)
OK, PROBLEMES, IMPOSSIBLE = 0, 1, 2


def pages_cours(anglais=True):
    """Adresses relatives (depuis la racine du site) des pages des quatre cours, français puis anglais."""
    out = []
    for prefixe in ([''] + (['en/'] if anglais else [])):
        for c in COURS:
            d = os.path.join(SITE, prefixe + c)
            if os.path.isdir(d):
                out += sorted(prefixe + c + '/' + f for f in os.listdir(d) if f.endswith('.html'))
    return out


def impossible(message):
    print('CONTRÔLE IMPOSSIBLE :', message)
    sys.exit(IMPOSSIBLE)


def playwright():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        impossible('module playwright absent (pip install playwright, puis python -m playwright install chromium)')
    return sync_playwright


def _port_libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


class _Silencieux(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class _GitHubPages(_Silencieux):
    """Imite GitHub Pages : site servi sous /econometrie/, page 404.html pour une adresse inconnue."""
    BASE = '/econometrie/'

    def translate_path(self, path):
        p = path.split('?')[0].split('#')[0]
        if p.startswith(self.BASE):
            p = '/' + p[len(self.BASE):]
        return super().translate_path(p)

    def send_head(self):
        chemin = self.translate_path(self.path)
        if os.path.isdir(chemin):
            chemin = os.path.join(chemin, 'index.html')
        if not os.path.exists(chemin):
            corps = open(os.path.join(SITE, '404.html'), 'rb').read()
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(corps)))
            self.end_headers()
            return io.BytesIO(corps)
        return super().send_head()


class _Serveur(http.server.ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        pass                        # connexion coupée par le navigateur (BrokenPipeError) : sans importance


@contextlib.contextmanager
def serveur(github=False):
    """Serveur HTTP local sur un port libre ; renvoie l'adresse de base (avec /econometrie/ si github)."""
    port = _port_libre()
    classe = _GitHubPages if github else _Silencieux
    srv = _Serveur(('127.0.0.1', port), functools.partial(classe, directory=SITE))
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        yield 'http://127.0.0.1:%d/%s' % (port, 'econometrie/' if github else '')
    finally:
        srv.shutdown()
