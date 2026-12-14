"""Tradução em tempo de build: troca os textos do HTML em inglês pelos do dicionário.

Chave = texto em inglês como aparece no HTML (espaços normalizados). O que não
estiver no dicionário nem na lista KEEP aparece no relatório de faltantes.
"""
import re

SKIP = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>)', re.S)
TEXT = re.compile(r'>([^<>]+)<')
ATTR = re.compile(r'\b(alt|aria-label|placeholder)="([^"]+)"')
META = re.compile(r'(<meta (?:name="description"|property="og:(?:title|description)") content=")([^"]+)(")')
NUM = re.compile(r'^[\d\s/+.,:·\-—–%€$£R↗→©]*$')

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def _mask(doc):
    """Troca script/style/svg por marcadores, para o texto em volta continuar entre > e <."""
    blocks = []
    def keep(m):
        blocks.append(m.group(0)); return f'<x-skip {len(blocks)-1}>'
    return SKIP.sub(keep, doc), blocks

def _unmask(doc, blocks):
    return re.sub(r'<x-skip (\d+)>', lambda m: blocks[int(m.group(1))], doc)

def segments(doc):
    """Lista (na ordem) de todos os textos traduzíveis de um documento."""
    part, _ = _mask(doc)
    out = [norm(m.group(1)) for m in TEXT.finditer(part)]
    out += [norm(m.group(2)) for m in ATTR.finditer(part)]
    out += [norm(m.group(2)) for m in META.finditer(part)]
    return [s for s in out if s and not NUM.match(s) and not s.endswith('&#8288;')]

def translate(doc, table, keep, missing):
    def tr(s):
        k = norm(s)
        if not k or NUM.match(k) or k in keep or k.endswith('&#8288;'):
            return s
        if k in table:
            lead = s[:len(s) - len(s.lstrip())]; tail = s[len(s.rstrip()):]
            return lead + table[k] + tail
        missing.add(k)
        return s
    part, blocks = _mask(doc)
    part = TEXT.sub(lambda m: '>' + tr(m.group(1)) + '<', part)
    part = ATTR.sub(lambda m: f'{m.group(1)}="{tr(m.group(2))}"', part)
    part = META.sub(lambda m: m.group(1) + tr(m.group(2)) + m.group(3), part)
    return _unmask(part, blocks)
