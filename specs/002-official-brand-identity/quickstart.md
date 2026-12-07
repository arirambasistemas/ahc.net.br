# Quickstart de Validação: Identidade Visual Oficial

**Feature**: `002-official-brand-identity`

## Comandos de Validação

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
python3 build.py
python3 build.py --preview
python3 tools/check.py dist
python3 tools/check.py preview
```

## Critérios Esperados
- `unittest` aprova todos os testes, incluindo verificação dos novos favicons, `apple-touch-icon-180.png`, `icon-192.png`, `icon-512.png`, `ahc-social-1024.png` em `og:image`, emblema principal no Hero e logo horizontal no cabeçalho.
- `tools/check.py dist` e `tools/check.py preview` finalizam com código `0` sem imagens ou links quebrados.
