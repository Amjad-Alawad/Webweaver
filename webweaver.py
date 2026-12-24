#!/usr/bin/env python3
"""WebWeaver: endpoint ve parametre kesif araci (yalnizca izinli hedeflerde kullanin)."""
import argparse, html, json, os, re, shutil, sys, time
from collections import defaultdict
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, parse_qsl
from concurrent.futures import ThreadPoolExecutor
import requests

P, G, Y, D, X = "\033[1;95m", "\033[1;92m", "\033[1;93m", "\033[90m", "\033[0m"
C, R, W = "\033[1;96m", "\033[1;91m", "\033[1;97m"
ART = r"""
                      {w}⢳⣀{s}⣤{w}⣀⣀⣀⣀⣀⣀ ⣀⡤⠚⠁   {s}⢸⡇   {w}⠈⠓⢤⣀ ⣀⣀⣀⣀⣀⣀{s}⣤{w}⣀⡞
                     {w}⢠⠏{s}⢸⡟    {w}⠈⠉⠉⠁      {s}⢸⡇      {w}⠈⠉⠉⠁    {s}⢻⣇{w}⠹⡄
                    {w}⢠⠏{s}⢀⣿⠃{w}⣄             {s}⢸⡇             {w}⢠{s}⠈⣿⡀{w}⠹⡄
{w}⡀                  ⢠⠏ {s}⣾⣿⡄{w}⠘⣆           ⢀{s}⢸⡇{w}⡀           ⣰⠃{s}⢠⣿⣿ {w}⠹⡄                  ⢀
{w}⠉⠓⢤⣀              ⢠⠏  {s}⠘⣿⣿⡄{w}⠈⢦       ⢀⡤⠚⠁{s}⢸⡇{w}⠈⠓⢤⡀       ⡴⠃{s}⢠⣿⣿⠃  {w}⠹⡄              ⣀⡤⠖⠉
   {w}⠈⠑⠦⣄⡀      ⢀⣠⠴⠚⠉    {s}⠘⣿⣿⡄{w}⡼⢯⠉⠉⠙⠛⠓⠚⠁{s}⢀⣀⣤⣼⣧⣤⣀⡀{w}⠈⠓⠚⠛⠋⠉⠉⡽⢧{s}⢠⣿⣿⠃    {w}⠉⠓⠦⣄⡀      ⢀⣠⠴⠊⠁
       {w}⠉⠲⢤⣀⡠⠔⠊⠁         {s}⠘⣿⣿⡄ {w}⢳⡀   {s}⣠⣶⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄   {w}⢀⡞ {s}⢠⣿⣿⠃         {w}⠈⠑⠢⢄⣀⡤⠖⠉
          {w}⢿⠑⠦⣄           {s}⠘⣿⣿⡄ {w}⠳⡄{s}⢀⣼⣿⣿⣿⣿⠟⠉⠉⠻⣿⣿⣿⣿⣧⡀{w}⢀⠞ {s}⢠⣿⣿⠃           {w}⣠⠴⠚⡿
       {s}⣤⡀ {w}⢸   ⠙⠲⢤⡀   ⣀⡤⠖⠋⠁{s}⠸⣿⣿⣧⡀{w}⠹{s}⣾⣿⣿⣿⣿⣿⣦⡀⢀⣴⣿⣿⣿⣿⣿⣷{w}⠏{s}⢀⣴⣿⣿⡇{w}⠈⠙⠲⢤⣀   ⢀⡤⠖⠋   ⡇ {s}⢀⣤
       {s}⠈⠻⣦⡀      {w}⠈⠓⡶⣏⠁     {s}⠙⣿⣿⣷⣴⣿⣿⣿⣿⣿⣿⠟⠁⠈⠻⣿⣿⣿⣿⣿⣿⣧⣾⣿⣿⠋     {w}⠈⣙⢶⠚⠁      {s}⢀⣴⠟⠁
         {s}⠈⠻⣦⡀      {w}⡇ ⠙⠲⢄⡀   {s}⠈⢻⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀{w}⡇{s}⣠⣾⣿⣿⣿⣿⣿⣿⣿⡟⠁   {w}⢀⡠⠖⠋⠁⢸      {s}⢀⣴⠟⠁
          {w}⢸{s}⠈⣿⣿⣿⣿⣶⣶⣶⣶⣦⣴⣦⣄⡀{w}⠓⢦⣤⠖⠋{s}⠙⣿⣿⣿⣿⣿⣿⣿⡿⠛⠚⢿⣿⣿⣿⣿⣿⣿⣿⠏{w}⠉⠒⣤⡴⠚{s}⢀⣠⣴⣦⣤⣴⣶⣶⣶⣶⣿⣿⣿⠁{w}⡇
         {w}⣠⠋   {s}⠈⠉⠉⠉⠉⠛⠛⠿⢿⣿⣿⣷⣦⣄{w}⠙⠲⢄{s}⠈⢿⣿⣿⣿⣿⣿⣄{w}⢸⡇{s}⣠⣿⣿⣿⣿⣿⡿⠁{w}⣠⠔⠋{s}⣀⣤⣾⣿⣿⣿⠿⠛⠛⠋⠉⠉⠉⠉   {w}⠙⣆
        {w}⡴⠁        ⡴⠁   {s}⠈⠛⠿⣿⣿⣿⣶⣤⣀⠈⢻⣿⣿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣿⡿⠁⣀⣤⣶⣿⣿⣿⠿⠛⠉   {w}⠈⢧        ⠈⢦
      {w}⢀⠞        ⢀⠞       ⢀⠞{s}⠉⠛⠿⣿⣿⣿⣶⣽⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣫⣴⣾⣿⣿⡿⠟⠋{w}⠳⡀       ⠳⡀        ⠳⡀
{w}⠶⠶⠶⠶⠶⠶⣿⠶⠶⠶⠶⠶⠶⠶⠶⠶⣿⠶⠶⠶⠶⠶⠶⠶⠶⣿⠶⠶⠶⠶{s}⠈⠙⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠋⠁{w}⠶⠶⠶⠶⣿⠶⠶⠶⠶⠶⠶⠶⠶⣿⠶⠶⠶⠶⠶⠶⠶⠶⠶⣿⠶⠶⠶⠶⠶⠶
      {w}⠈⢦        ⠈⢦    {s}⢀⣀⣀⣀⣀⣤⣤⣤⣤⣤⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣤⣤⣤⣤⣤⣄⣀⣀⣀⣀⡀    {w}⡴⠃        ⡴⠃
        {w}⠳⡀        ⢳⡀{s}⢀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠿⠿⣿⣤⡿⠛⢿⡿⠛⢿⣤⣿⡿⠿⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⡀{w}⢀⡞⠁       ⢀⡞⠁
         {w}⠙⣄       {s}⣠⣾⣿⡿⠋⠉⠉⠁{w}⢰⡇⣠⠴⠊⠁ {s}⣠⣾⣿⣿⣷⣤⣾⣷⣤⣾⣿⣿⣷⣄ {w}⠈⠑⠦⣄⣸⡆{s}⠉⠉⠉⠙⠿⣿⣷⣄       {w}⣠⠏
          {w}⢸⡆   {s}⣀⣴⣿⡿⠟⠁   {w}⢀⡤⠞⠛⠤⣀ {s}⢀⣴⣿⣿⣿⣿⣿⣿⣿⢿⣿⣿⣿⣿⣿⣿⣧⡀ {w}⣀⠤⠛⠳⢤⡀   {s}⠈⠻⢿⣿⣦⣀   {w}⢰⡇
          {w}⢸⠃ {s}⣠⣾⣿⠿⠋ {w}⡇ ⣠⠴⠚⠁     {s}⣰⣿⣿⡿⢫⣿⡿⢹⣿⡇⠸⣿⣏⢿⣿⣞⢿⣿⣿⣦     {w}⠈⠓⠦⣄ ⢸ {s}⠙⠻⣿⣷⣤ {w}⠘⡇
          {s}⣀⣴⡾⠛⠛⠁ {w}⢀⡠⠷⣏⡀      {s}⢠⣾⣿⣿⠟{w}⣏{s}⢿⣿⡁⢿⣿{w}⢸⡇{s}⣿⡿⢈⣿⡿{w}⣹{s}⠹⣿⣿⣷⣄      {w}⢀⣹⠾⢤⡀ {s}⠈⠛⠛⠷⣦⣀
        {s}⠰⠿⠋⠁  {w}⣀⠴⠚⠉   ⠉⠓⠦⣄⡀ {s}⢰⣿⣿⡟⠁{w}⠋  {s}⢻⣷⡀⠙⠷⠾⠋⢀⣾⡿  {w}⠙{s}⠈⠻⣿⣿⡇ {w}⢀⣠⠴⠚⠉   ⠈⠓⠦⣄  {s}⠈⠙⠻⠆
          {w}⣾⡠⠖⠋⠁          ⢳⡀{s}⣼⣿⠏{w}⡰⠃   {s}⠈⠛⠁ {w}⢸⡇ {s}⠈⠛⠁   {w}⠘⢦{s}⠹⣿⣷{w}⢀⡞           ⠙⠲⢄⣷
       {w}⣀⠴⠚⠉⠑⠢⢄⡀           {s}⢰⣿⡟{w}⡼⠁        ⢸⡇        ⠈⢧{s}⢻⣿⣇           {w}⢀⡠⠔⠊⠉⠓⠦⣀
   {w}⢀⣠⠔⠋⠁      ⠈⠙⠲⢤⣀      {s}⢀⣿⣿⠁{w}⣁⣀⣠⣤⡤⢤⡀   ⢸⡇   ⢀⡤⢤⣤⣄⣀⣀⣳{s}⢿⣿⡄      {w}⣀⡤⠖⠋⠁      ⠈⠙⠲⢄⡀
{w}⣀⡤⠚⠉              ⠈⢧     {s}⣼⣿⠇       {w}⠈⠓⢤⡀⢸⡇⢀⡤⠚⠁       {s}⠘⣿⣷     {w}⣰⠃              ⠉⠓⠤⣀
{w}⠁                  ⠈⢧   {s}⣸⣿⡟           {w}⠈⢻⡟⠁           {s}⢹⣿⣇   {w}⣰⠃                  ⠈
                    {w}⠈⢧ {s}⢀⣿⠿⠁            {w}⢸⡇             {s}⠿⣿⡀ {w}⣰⠃
                     {w}⠈{s}⣠⡿⠃    {w}⢀⣀⣀⡀      ⢸⡇      ⢀⣀⣀⡀    {s}⠈⢿⣄{w}⠃
                     {s}⣴⡟⠁{w}⠉⠉⠉⠉⠉⠉⠉ ⠉⠓⢤⡀   ⢸⡇   ⢀⡤⠚⠁ ⠉⠉⠉⠉⠉⠉⠉⠉{s}⠻⣦
                   {s}⢀⣾⠏{w}⠁            ⠈⠓⢤⡀⢸⡇⢀⡤⠚⠁            ⠈{s}⠙⣷⡀
                   {s}⠈⠁                 {w}⠈⢻⡟⠁                 {s}⠈⠁
                  {w}⢠⠞                   ⢸⡇                   ⠱⡄
"""
LETTERS = [
    "#...#.#####.####..#...#.#####..###..#...#.#####.####.",
    "#...#.#.....#...#.#...#.#.....#...#.#...#.#.....#...#",
    "#...#.#.....#...#.#...#.#.....#...#.#...#.#.....#...#",
    "#.#.#.####..####..#.#.#.####..#####.#...#.####..####.",
    "#.#.#.#.....#...#.#.#.#.#.....#...#.#...#.#.....#.#..",
    "##.##.#.....#...#.##.##.#.....#...#..#.#..#.....#..#.",
    "#...#.#####.####..#...#.#####.#...#...#...#####.#...#",
]

def banner():
    width = shutil.get_terminal_size().columns
    red, gray = "\033[1;91m", "\033[90m"
    n = 2 if width >= 106 else 1
    name = "\n".join("".join(("█" if c == "#" else " ") * n for c in row) for row in LETTERS)
    spider = ART.replace("{s}", red).replace("{w}", gray) if width >= 80 else ""
    return (f"{spider}\n{red}{name}{X}\n\n{P}endpoint & parametre keşfi | bug bounty recon{X}\n"
            f"{W}by Amjad Alawad{X} {D}· github.com/Amjad-Alawad/Webweaver{X}\n")

PATH_RE = re.compile(r"""["'`]((?:https?://[^"'`\s<>]+)|(?:/(?!/)[A-Za-z0-9_\-./]+(?:\?[^"'`\s<>]*)?))["'`]""")
KEY_PATH = re.compile(r"api|admin|auth|login|token|upload|debug|graphql|internal|config|backup|user|account|redirect|export", re.I)
KEY_PARAM = re.compile(r"^(id|uid|user(_?id)?|url|uri|next|redirect\w*|return\w*|file|path|page|q|query|search|token|key|api_?key|cmd|debug|admin|role|callback)$", re.I)
SKIP = re.compile(r"\.(png|jpe?g|gif|svg|ico|css|woff2?|ttf|mp4|pdf|zip)$", re.I)
LOGOUT = re.compile(r"log-?out|sign-?out|delete|remove", re.I)

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.forms, self.form = [], [], None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("a", "link") and a.get("href"): self.links.append(a["href"])
        if tag in ("script", "iframe") and a.get("src"): self.links.append(a["src"])
        if tag == "form":
            self.form = {"action": a.get("action") or "", "method": (a.get("method") or "GET").upper(), "params": []}
            self.forms.append(self.form)
        if tag in ("input", "select", "textarea") and self.form and a.get("name"):
            self.form["params"].append(a["name"])
    def handle_endtag(self, tag):
        if tag == "form": self.form = None

def clean(s):  # hedeften gelen metin terminali bozmasin
    return "".join(c for c in s if c.isprintable())

def wayback(host, limit=500):
    """Internet Archive'daki eski adresler (hedefe istek gitmez)."""
    try:
        r = requests.get("https://web.archive.org/cdx/search/cdx", timeout=30, params={
            "url": f"{host}/*", "fl": "original", "collapse": "urlkey", "limit": limit})
        r.raise_for_status()
        return r.text.split()
    except requests.RequestException as err:
        print(f"{Y}Wayback alinamadi: {clean(str(err))}{X}", file=sys.stderr)
        return []

def crawl(start, depth, limit, rate, threads, headers, use_wayback):
    host = urlsplit(start).netloc
    found = defaultdict(lambda: {"methods": set(), "params": set(), "status": None})
    queue, seen, count = [(start, 0)], {start}, 0
    session = requests.Session()
    session.headers["User-Agent"] = "WebWeaver/2.0"
    session.headers.update(headers)

    def add(url, level, method="GET", params=()):
        try:
            u = urlsplit(url)
        except ValueError:
            return
        if u.scheme not in ("http", "https") or u.netloc != host or SKIP.search(u.path):
            return
        e = found[u.path or "/"]
        e["methods"].add(method)
        e["params"].update(params)
        e["params"].update(k for k, _ in parse_qsl(u.query, keep_blank_values=True))
        url = url.split("#")[0]
        if method == "GET" and level <= depth and url not in seen and not LOGOUT.search(url):
            seen.add(url)
            queue.append((url, level))

    def fetch(url):
        try:
            return session.get(url, timeout=10, allow_redirects=False)
        except requests.RequestException as err:
            print(f"{Y}hata: {clean(str(err))}{X}", file=sys.stderr)

    add(start, 0)
    add(urljoin(start, "/robots.txt"), 1)
    add(urljoin(start, "/sitemap.xml"), 1)
    if use_wayback:
        for old in wayback(host):
            add(old, 1)

    with ThreadPoolExecutor(max_workers=threads) as pool:
        while queue and count < limit:
            batch = queue[:min(threads, limit - count)]
            del queue[:len(batch)]
            jobs = []
            for url, level in batch:
                count += 1
                print(f"{D}[{count}] {clean(url)}{X}", file=sys.stderr)
                jobs.append((url, level, pool.submit(fetch, url)))
                time.sleep(1 / rate)  # toplam hiz siniri
            for url, level, job in jobs:
                r = job.result()
                if r is None:
                    continue
                path = urlsplit(url).path or "/"
                if path in found:
                    found[path]["status"] = r.status_code
                if r.is_redirect:
                    add(urljoin(url, r.headers["location"]), level)
                kind = r.headers.get("content-type", "")
                if "html" in kind:
                    page = Page()
                    page.feed(r.text)
                    for link in page.links:
                        add(urljoin(url, link), level + 1)
                    for f in page.forms:
                        add(urljoin(url, f["action"]), level + 1, f["method"], f["params"])
                if path == "/robots.txt" and r.ok:
                    for p in re.findall(r"(?im)^(?:dis)?allow:\s*(/[^\s*$]*)", r.text):
                        add(urljoin(url, p), level + 1)
                if "xml" in kind:
                    for loc in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", r.text):
                        add(loc, level + 1)
                if any(t in kind for t in ("html", "javascript", "json")):
                    for m in PATH_RE.findall(r.text):
                        add(urljoin(url, m), level + 1)
    return found

CRIT_PATH = re.compile(r"admin|debug|internal|config|backup|upload|token|export|graphql", re.I)
CRIT_PARAM = re.compile(r"^(cmd|file|path|url|uri|next|redirect\w*|return\w*|token|api_?key|key|debug|admin|role|callback)$", re.I)
LEVELS = [("KRİTİK", "#ff4d5e"), ("ORTA", "#ffc83d"), ("DÜŞÜK", "#3ddc84")]

def level(r):
    if CRIT_PATH.search(r["path"]) or any(CRIT_PARAM.match(p) for p in r["params"]):
        return "KRİTİK"
    return "ORTA" if r["important"] else "DÜŞÜK"

def write_report(rows, target, name):
    stamp = time.strftime("%d.%m.%Y %H:%M")
    note = "Seviyeler yalnızca yol ve parametre isimlerine göre verilir; açık olduğunu kanıtlamaz."
    txt = [f"WebWeaver Raporu (by Amjad Alawad)\nHedef : {target}\nTarih : {stamp}\n{note}"]
    body = [f"<h1>&#128375; WebWeaver Raporu</h1><p>{html.escape(target)} · {stamp}</p><p>{note}</p>"]
    for lv, color in LEVELS:
        group = [r for r in rows if r["level"] == lv]
        txt.append(f"\n=== {lv} ({len(group)}) ===")
        body.append(f"<h2 style='color:{color}'>{lv} ({len(group)})</h2><table><tr><th>Metot</th><th>Durum</th><th>Endpoint</th><th>Parametreler</th></tr>")
        for r in group:
            m, p, q = ",".join(r["methods"]), clean(r["path"]), clean(", ".join(r["params"])) or "-"
            txt.append(f"{m:<9} {p} [{r['status'] or '-'}]\n          parametreler: {q}")
            body.append(f"<tr><td>{html.escape(m)}</td><td>{r['status'] or '-'}</td><td style='color:{color}'>{html.escape(p)}</td><td>{html.escape(q)}</td></tr>")
        body.append("</table>")
    style = "<meta charset='utf-8'><style>body{background:#0f1117;color:#eee;font-family:monospace;padding:24px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #333;padding:8px;text-align:left;word-break:break-all}</style>"
    for ext, content in (("txt", "\n".join(txt)), ("html", style + "".join(body))):
        with open(f"{name}.{ext}", "w", encoding="utf-8") as f:
            f.write(content)

def main():
    ap = argparse.ArgumentParser(description="Endpoint ve parametre kesfi")
    ap.add_argument("url")
    ap.add_argument("-d", "--depth", type=int, default=2)
    ap.add_argument("-m", "--max", type=int, default=100, help="en fazla istek")
    ap.add_argument("-r", "--rate", type=float, default=3, help="saniyede en fazla istek")
    ap.add_argument("-t", "--threads", type=int, default=5)
    ap.add_argument("-H", "--header", action="append", default=[], help="'Ad: deger' (cerez, token)")
    ap.add_argument("--wayback", action="store_true", help="arsivdeki eski adresleri de ekle")
    ap.add_argument("-o", "--output", help="JSON dosyasi")
    a = ap.parse_args()
    url = a.url if "://" in a.url else "https://" + a.url
    os.system("")  # Windows terminalinde renkleri acar
    if a.rate <= 0 or a.threads < 1:
        ap.error("--rate ve --threads pozitif olmali")
    if any(":" not in h for h in a.header):
        ap.error("baslik 'Ad: deger' biciminde olmali")
    headers = {k.strip(): v.strip() for k, v in (h.split(":", 1) for h in a.header)}
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(banner())
    found = crawl(url, a.depth, a.max, a.rate, a.threads, headers, a.wayback)
    rows = []
    for path, e in found.items():
        hot = sorted(p for p in e["params"] if KEY_PARAM.match(p))
        rows.append({"path": path, "methods": sorted(e["methods"]), "params": sorted(e["params"]), "status": e["status"],
                     "important": bool(hot or KEY_PATH.search(path))})
    rows.sort(key=lambda r: (not r["important"], r["path"]))
    def title(text):
        print(f"\n{P}{'=' * 60}\n  {text}\n{'=' * 60}{X}")

    for r in rows:
        r["level"] = level(r)
    colors = {"KRİTİK": R, "ORTA": Y, "DÜŞÜK": G}
    for lv, color in colors.items():
        group = [r for r in rows if r["level"] == lv]
        title(f"{color}{lv} ENDPOINTLER ({len(group)})")
        for r in group:
            print(f" {color}█{X} {C}{','.join(r['methods']):<9}{X} {color}{clean(r['path'])}{X} {D}[{r['status'] or '-'}]{X}")
    print(f"\n {W}ÖZET:{X} " + "  ".join(f"{c}{lv}: {sum(r['level'] == lv for r in rows)}{X}" for lv, c in colors.items()))

    params = defaultdict(list)
    for r in rows:
        for p in r["params"]:
            params[p].append(r["path"])
    title(f"PARAMETRELER ({len(params)})")
    for p in sorted(params, key=lambda p: (not KEY_PARAM.match(p), p.lower())):
        mark, color = (f"{R}★", Y) if KEY_PARAM.match(p) else (f"{D}·", W)
        print(f" {mark} {color}{clean(p):<20}{X} {D}->{X} {G}{clean(', '.join(params[p]))}{X}")
    print(f"\n {R}★{X} = onemli (isme gore)")
    name = f"rapor_{re.sub(r'[^A-Za-z0-9.-]', '_', urlsplit(url).netloc)}_{time.strftime('%Y%m%d_%H%M%S')}"
    write_report(rows, url, name)
    with open(f"{name}.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2, ensure_ascii=False)
    with open(f"{name}_params.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(sorted({p for r in rows for p in r["params"]})))
    print(f"{G}Ek dosyalar: {name}.json ve {name}_params.txt{X}")
    print(f"{G}Rapor kaydedildi: {name}.html ve {name}.txt{X}")
    if a.output:
        with open(a.output, "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=2, ensure_ascii=False)
        print(f"\n{G}Kaydedildi: {a.output}{X}")

if __name__ == "__main__":
    main()
