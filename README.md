# Cash Me — site institucional

Site estático da Cash Me (conta global), em tema claro institucional (fundo branco, texto azul-marinho, azul da marca nos acentos), com 9 páginas: Home, Personal, Business, Pricing, Crypto, Company, Help & support, Open account e Log in.

## Como ver localmente

```bash
python3 -m http.server 4198
```

Depois abra http://localhost:4198.

## Como editar

Todo o conteúdo (textos, preços, perguntas frequentes) fica em `build.py`. Depois de alterar, gere as páginas de novo:

```bash
python3 build.py
```

| Arquivo | O que é |
|---|---|
| `build.py` | Conteúdo e gerador das 9 páginas |
| `i18n/` + `i18n_data.py` + `i18n_tools.py` | Traduções e motor de tradução |
| `assets/css/site.css` | Visual, responsivo e estados dos efeitos |
| `assets/js/site.js` | Efeitos de scroll, menu, filtros e alternância de planos |
| `assets/img/app/` | Telas reais do app |
| `assets/img/people/` | Fotos |

## Idiomas

O site sai em três idiomas: inglês na raiz, português em `/pt/` e espanhol em `/es/`. As versões traduzidas são geradas pelo `build.py` a partir do inglês, usando os dicionários em `i18n/pt.json` e `i18n/es.json` (a chave é o texto em inglês). Se um texto novo ficar sem tradução, o `build.py` avisa no fim.

Na primeira visita, o idioma é escolhido pela localização do visitante:

1. Fuso horário de país de língua portuguesa abre em português; de país de língua espanhola, em espanhol.
2. Fora desses fusos, vale o idioma do navegador (português, espanhol ou inglês).
3. Nos demais casos, inglês.

Quem troca o idioma no seletor (EN / PT / ES) tem a escolha guardada no navegador e ela passa a valer sempre. Links diretos para `/pt/` ou `/es/` são respeitados. Para forçar um idioma num link, use `?lang=pt`, `?lang=es` ou `?lang=en`.

## Efeitos de scroll

O JavaScript escreve duas variáveis CSS e o CSS faz o resto:

- `--p`: passagem do elemento pela tela (0 a 1), em elementos com `data-scroll`.
- `--pin`: progresso de um trecho preso na tela (0 a 1), em elementos com `data-pin` (tour do app, galeria horizontal e foto que expande).

O scroll suave usa a biblioteca Lenis (via CDN) apenas em dispositivos com mouse. Com "reduzir movimento" ativado no sistema, as animações são desligadas.

## Publicação

Os caminhos são relativos, então o site funciona em qualquer pasta, inclusive no GitHub Pages (Settings → Pages → branch `main`, pasta `/`).
