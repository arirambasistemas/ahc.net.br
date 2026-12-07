# Quickstart de Validação: Fidelidade Visual Shieldra (index-2)

**Feature**: `003-shieldra-layout-fidelity`

## Validação Executável

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
python3 build.py
python3 build.py --preview
python3 tools/check.py dist
python3 tools/check.py preview
```

## Inspeção Visual
1. Abrir `http://localhost:8080` (ou `preview/index.html`) em `1280px+` e `375px`.
2. Conferir Hero em camadas, cartão do emblema AHC, Hardware Lab console, Manifesto com selo verídico, cards numerados `01`–`06`, grade respirada de Princípios, destaque central no Modelo de Participação e FAQ em acordeão.
