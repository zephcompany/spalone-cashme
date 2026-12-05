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
| `assets/css/site.css` | Visual, responsivo e estados dos efeitos |
| `assets/js/site.js` | Efeitos de scroll, menu, filtros e alternância de planos |
| `assets/img/app/` | Telas reais do app |
| `assets/img/people/` | Fotos |

## Efeitos de scroll

O JavaScript escreve duas variáveis CSS e o CSS faz o resto:

- `--p`: passagem do elemento pela tela (0 a 1), em elementos com `data-scroll`.
- `--pin`: progresso de um trecho preso na tela (0 a 1), em elementos com `data-pin` (tour do app, galeria horizontal e foto que expande).

O scroll suave usa a biblioteca Lenis (via CDN) apenas em dispositivos com mouse. Com "reduzir movimento" ativado no sistema, as animações são desligadas.

## Publicação

Os caminhos são relativos, então o site funciona em qualquer pasta, inclusive no GitHub Pages (Settings → Pages → branch `main`, pasta `/`).
