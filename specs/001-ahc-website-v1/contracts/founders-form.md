# Contrato do Formulário de Membros Fundadores

**Feature**: `001-ahc-website-v1` | **Referência**: `FR-010`, Constituição Princípios `I` e `IX`

## 1. Configuração do Endpoint

- Variável centralizada de build/configuração: `FOUNDERS_FORM_ENDPOINT` (URL HTTPS ou string vazia `""`).
- **Modo integrado** (`FOUNDERS_FORM_ENDPOINT` configurado):
  - Método: `POST`
  - `Content-Type`: `application/json`
  - `Accept`: `application/json`
- **Modo pendente** (`FOUNDERS_FORM_ENDPOINT` vazio):
  - O formulário permanece visível e validável no cliente, mas exibe um aviso explícito e permanente de que o envio automático está **pendente de configuração de infraestrutura** (sem simular sucesso `200 OK`), oferecendo alternativa de contato por e-mail (`mailto:`) com os dados preenchidos ou instrução clara de contato.

## 2. Payload JSON (`POST`)

```json
{
  "name": "string (obrigatório, >= 2 chars)",
  "email": "string (obrigatório, formato e-mail)",
  "city": "string (obrigatório, >= 2 chars)",
  "electronics_level": "Iniciante | Básico | Intermediário | Avançado",
  "interest_areas": ["Eletrônica Lab", "ESP Lab"],
  "technologies_to_learn": "string (opcional)",
  "contribution_way": "string (opcional)",
  "availability": "string (obrigatório)",
  "consent": true,
  "submitted_at": "ISO-8601 UTC"
}
```

## 3. Regras de Segurança, Privacidade e UX

- **Anti-spam**: campo honeypot oculto (`website` / `_gotcha`) + limitação de reenvio no cliente (cooldown mínimo de 30s após tentativa) + expectativa de rate limiting no provedor de endpoint.
- **Consentimento LGPD**: checkbox obrigatório não pré-marcado, com link para `/politica-de-privacidade/` e aviso explícito de que o cadastro é apenas manifestação de interesse, sem vínculo associativo formal ou obrigação financeira.
- **Tratamento de erro**: se a requisição falhar (rede, HTTP 4xx/5xx ou endpoint ausente), exibir mensagem acessível (`role="alert"`) mantendo os dados digitados pelo usuário.
