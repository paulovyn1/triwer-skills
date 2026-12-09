"""Notion pela API (token em NOTION_API_TOKEN). O conteudo das paginas vai para arquivo .md e nada passa
pela conversa: so contagens e caminhos sao impressos. So biblioteca padrao do Python 3.9+.
Mac/Linux: use python3 no lugar de python.

Uso:
  python notion.py teste                     confere token e conexao (rode primeiro)
  python notion.py buscar <termo> [--tipo page|database] [--max 20]
  python notion.py ler <id|url> [--saida arquivo.md] [--profundo] [--stdout]
  python notion.py schema <id_do_banco>
  python notion.py base <id_do_banco> [--filtro texto] [--max 200] [--saida arquivo.md]
  python notion.py arquivar <id|url>         manda a pagina para a lixeira do Notion (reversivel)

Os .md vao para a pasta da variavel NOTION_SAIDA (padrao: ./notion-saida na pasta onde voce rodou).
"""
import argparse, json, os, re, sys, time, urllib.request, urllib.error

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

SAIDA = os.environ.get('NOTION_SAIDA') or os.path.join(os.getcwd(), 'notion-saida')
BASE = 'https://api.notion.com/v1'
VERSAO = '2022-06-28'


# ---------------------------------------------------------------- API
def api(metodo, caminho, corpo=None, tent=5):
    tok = os.environ.get('NOTION_API_TOKEN')
    if not tok:
        sys.exit('NOTION_API_TOKEN nao definida (abra um terminal novo depois do setx).')
    dados = json.dumps(corpo).encode('utf-8') if corpo is not None else None
    ultimo = ''
    for i in range(tent):
        req = urllib.request.Request(BASE + caminho, data=dados, method=metodo, headers={
            'Authorization': 'Bearer ' + tok, 'Notion-Version': VERSAO, 'Content-Type': 'application/json'})
        try:
            r = urllib.request.urlopen(req, timeout=60)
            time.sleep(0.34)
            return json.load(r)
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:500]
            if e.code == 429:
                time.sleep(float(e.headers.get('Retry-After', 5))); continue
            if e.code >= 500:
                ultimo = f'{e.code} {msg}'; time.sleep(2 + i * 2); continue
            raise RuntimeError(f'{e.code} {metodo} {caminho}: {msg}')
        except urllib.error.URLError as e:
            ultimo = str(e); time.sleep(3)
    raise RuntimeError(f'falhou {metodo} {caminho}: {ultimo}')


def pegar_id(s):
    h = re.findall(r'[0-9a-f]{32}', s.replace('-', '').lower())
    if not h:
        sys.exit('id/url invalido: ' + s)
    return h[-1]


def titulo_de(obj):
    if obj['object'] == 'database':
        return ''.join(t['plain_text'] for t in obj.get('title', []))
    for p in obj.get('properties', {}).values():
        if p['type'] == 'title':
            return ''.join(t['plain_text'] for t in p['title'])
    return ''


def filhos(bid):
    out, cur = [], None
    while True:
        d = api('GET', f'/blocks/{bid}/children?page_size=100' + (f'&start_cursor={cur}' if cur else ''))
        out += d['results']
        if not d['has_more']:
            return out
        cur = d['next_cursor']


def slug(s):
    s = re.sub(r'[\\/:*?"<>|\r\n]', ' ', s).strip()
    return re.sub(r'\s+', '-', s)[:80] or 'sem-titulo'


# ---------------------------------------------------------------- Notion -> Markdown
def rt_md(rts):
    s = ''
    for t in rts:
        txt = t['plain_text']
        if t['type'] == 'mention' and t['mention']['type'] == 'page':
            s += '[[' + txt + ']]'; continue
        a = t['annotations']
        if a['code']: txt = '`' + txt + '`'
        if a['bold']: txt = '**' + txt + '**'
        if a['italic']: txt = '*' + txt + '*'
        if a['strikethrough']: txt = '~~' + txt + '~~'
        if t.get('href') and t['type'] != 'mention': txt = f'[{txt}]({t["href"]})'
        s += txt
    return s


def bloco_md(b, nivel, prof, out):
    t = b['type']; d = b[t]; ind = '  ' * nivel
    if t == 'paragraph': out.append(ind + rt_md(d['rich_text']))
    elif t in ('heading_1', 'heading_2', 'heading_3'):
        out.append('\n' + '#' * int(t[-1]) + ' ' + rt_md(d['rich_text']))
    elif t == 'bulleted_list_item': out.append(f'{ind}- ' + rt_md(d['rich_text']))
    elif t == 'numbered_list_item': out.append(f'{ind}1. ' + rt_md(d['rich_text']))
    elif t == 'to_do': out.append(f'{ind}- [{"x" if d["checked"] else " "}] ' + rt_md(d['rich_text']))
    elif t == 'toggle': out.append(f'{ind}- ' + rt_md(d['rich_text']))
    elif t == 'quote': out.append(ind + '> ' + rt_md(d['rich_text']).replace('\n', '\n> '))
    elif t == 'callout':
        ic = (d.get('icon') or {}).get('emoji', '')
        out.append(f'{ind}> [!nota] {ic}\n{ind}> ' + rt_md(d['rich_text']).replace('\n', '\n> '))
    elif t == 'code':
        out.append(f'{ind}```{d["language"]}\n' + ''.join(x['plain_text'] for x in d['rich_text']) + f'\n{ind}```')
    elif t == 'divider': out.append('\n---\n')
    elif t == 'table':
        linhas = []
        for r in filhos(b['id']):
            linhas.append('| ' + ' | '.join(rt_md(c).replace('\n', ' ').replace('|', '\\|') for c in r['table_row']['cells']) + ' |')
        if linhas:
            out.append(linhas[0]); out.append('|' + '---|' * d['table_width'])
            out += linhas[1:]
        return
    elif t == 'child_page':
        out.append(f'{ind}- [[{d["title"]}]] <!-- {b["id"]} -->')
        if prof:
            out.append(f'\n## {d["title"]}\n')
            corpo_md(b['id'], 0, prof, out)
        return
    elif t == 'child_database': out.append(f'{ind}- (base) {d["title"]} <!-- {b["id"]} -->')
    elif t == 'image':
        u = (d.get('external') or d.get('file') or {}).get('url', '')
        out.append(f'{ind}![imagem]({u})')
    elif t in ('bookmark', 'embed', 'link_preview'): out.append(f'{ind}{d.get("url", "")}')
    elif t == 'equation': out.append(f'{ind}$$ {d["expression"]} $$')
    elif t == 'link_to_page': out.append(f'{ind}(link para pagina {d.get(d["type"], "")})')
    elif t in ('column_list', 'column', 'synced_block'): pass
    else:
        if 'rich_text' in d: out.append(ind + rt_md(d['rich_text']))
    if b.get('has_children') and t not in ('child_page', 'child_database', 'table'):
        corpo_md(b['id'], nivel + (0 if t in ('column_list', 'column', 'synced_block') else 1), prof, out)


def corpo_md(bid, nivel, prof, out):
    for b in filhos(bid):
        bloco_md(b, nivel, prof, out)


def prop_txt(p):
    t = p['type']; v = p[t]
    if t in ('title', 'rich_text'): return ''.join(x['plain_text'] for x in v)
    if t in ('select', 'status'): return v['name'] if v else ''
    if t == 'multi_select': return ', '.join(x['name'] for x in v)
    if t == 'number': return '' if v is None else str(v)
    if t == 'checkbox': return 'sim' if v else 'nao'
    if t == 'date': return (v['start'] + (' -> ' + v['end'] if v.get('end') else '')) if v else ''
    if t in ('url', 'email', 'phone_number', 'created_time', 'last_edited_time'): return v or ''
    if t == 'relation': return ', '.join(x['id'] for x in v)
    if t == 'people': return ', '.join(x.get('name', '') for x in v)
    if t == 'formula': return str(v.get(v['type'], ''))
    return ''


def cmd_buscar(a):
    corpo = {'query': a.termo, 'page_size': min(a.max, 100)}
    if a.tipo: corpo['filter'] = {'property': 'object', 'value': a.tipo}
    d = api('POST', '/search', corpo)
    for x in d['results'][:a.max]:
        print(f"{x['object']}\t{titulo_de(x) or '(sem titulo)'}\t{x['id']}\tpai:{x['parent']['type']}")
    print(f"-- {len(d['results'][:a.max])} resultado(s)" + (' (ha mais, refine o termo)' if d.get('has_more') else ''))


def cmd_ler(a):
    pid = pegar_id(a.alvo)
    try:
        pag = api('GET', f'/pages/{pid}')
    except RuntimeError:
        a.id_banco = pid; a.filtro = None; a.max = 200; return cmd_base(a)
    tit = titulo_de(pag)
    out = [f'# {tit}', '']
    for nome, p in pag['properties'].items():
        if p['type'] != 'title':
            v = prop_txt(p)
            if v: out.append(f'- {nome}: {v}')
    out.append('')
    corpo_md(pid, 0, a.profundo, out)
    md = '\n'.join(out).strip() + '\n'
    if a.stdout:
        print(md); return
    os.makedirs(SAIDA, exist_ok=True)
    dest = a.saida or f'{SAIDA}/{slug(tit)}.md'
    open(dest, 'w', encoding='utf-8').write(md)
    print(f'{dest}\n{md.count(chr(10))} linhas, {len(md)} caracteres')


def cmd_schema(a):
    d = api('GET', '/databases/' + pegar_id(a.id_banco))
    print('banco:', titulo_de(d))
    for nome, p in d['properties'].items():
        ops = ''
        if p['type'] in ('select', 'status', 'multi_select'):
            ops = ' | opcoes: ' + ', '.join(o['name'] for o in p[p['type']]['options'])
        if p['type'] == 'relation':
            ops = ' | -> ' + str(p['relation'].get('database_id', ''))
        print(f'{nome}\t{p["type"]}{ops}')


def cmd_base(a):
    bid = pegar_id(a.id_banco)
    db = api('GET', '/databases/' + bid)
    nomes = list(db['properties'].keys())
    tp = next(n for n, p in db['properties'].items() if p['type'] == 'title')
    corpo = {'page_size': 100}
    if getattr(a, 'filtro', None):
        corpo['filter'] = {'property': tp, 'title': {'contains': a.filtro}}
    linhas, cur = [], None
    while len(linhas) < a.max:
        if cur: corpo['start_cursor'] = cur
        d = api('POST', f'/databases/{bid}/query', corpo)
        linhas += d['results']
        if not d['has_more']: break
        cur = d['next_cursor']
    linhas = linhas[:a.max]
    md = [f'# {titulo_de(db)}', '', '| ' + ' | '.join(nomes) + ' | id |', '|' + '---|' * (len(nomes) + 1)]
    for r in linhas:
        md.append('| ' + ' | '.join(prop_txt(r['properties'][n]).replace('\n', ' ').replace('|', '\\|') for n in nomes) + f' | {r["id"]} |')
    texto = '\n'.join(md) + '\n'
    os.makedirs(SAIDA, exist_ok=True)
    dest = getattr(a, 'saida', None) or f'{SAIDA}/base-{slug(titulo_de(db))}.md'
    open(dest, 'w', encoding='utf-8').write(texto)
    print(f'{dest}\n{len(linhas)} linha(s)')


def cmd_arquivar(a):
    pid = pegar_id(a.alvo)
    api('PATCH', f'/pages/{pid}', {'archived': True})
    print('arquivada (lixeira do Notion):', pid)


def cmd_teste(a):
    me = api('GET', '/users/me')
    d = api('POST', '/search', {'page_size': 100})
    n = len(d['results'])
    print(f'ok: integracao "{me.get("name")}" | enxerga {n}{"+" if d["has_more"] else ""} item(ns)')
    if n == 0:
        print('AVISO: o token vale, mas a integracao nao esta conectada a nenhuma pagina. '
              'No Notion: abra a pagina principal, "..." > Conexoes > adicione a integracao.')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    sp.add_parser('teste')
    x = sp.add_parser('buscar'); x.add_argument('termo'); x.add_argument('--tipo', choices=['page', 'database']); x.add_argument('--max', type=int, default=20)
    x = sp.add_parser('ler'); x.add_argument('alvo'); x.add_argument('--saida'); x.add_argument('--profundo', action='store_true'); x.add_argument('--stdout', action='store_true')
    x = sp.add_parser('schema'); x.add_argument('id_banco')
    x = sp.add_parser('base'); x.add_argument('id_banco'); x.add_argument('--filtro'); x.add_argument('--max', type=int, default=200); x.add_argument('--saida')
    x = sp.add_parser('arquivar'); x.add_argument('alvo')
    a = ap.parse_args()
    try:
        {'teste': cmd_teste, 'buscar': cmd_buscar, 'ler': cmd_ler, 'schema': cmd_schema, 'base': cmd_base, 'arquivar': cmd_arquivar}[a.cmd](a)
    except RuntimeError as e:
        sys.exit('ERRO: ' + str(e))


if __name__ == '__main__':
    main()
