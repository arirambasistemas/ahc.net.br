# Especificação de Funcionalidade: Adoção da Identidade Visual Oficial do Açaí Hacker Club

**Feature Branch**: `002-official-brand-identity`

**Created**: 2026-12-06

**Status**: Draft

**Input**: Descrição do usuário: "adicinar a identidade visual, icones, favicon e logos. mudar tudo que foi prototipado e adicoinar a ID oficial" (com pacote oficial `AHC_identidade_visual.zip`).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Substituir Emblemas e Logos Prototipados pela Identidade Visual Oficial (Priority: P1)

Um visitante acessa qualquer página do Açaí Hacker Club (`https://acaihackerclub.com.br/`) e visualiza imediatamente a identidade visual oficial — o emblema detalhado no Hero, a logo horizontal oficial no cabeçalho e o emblema simplificado no rodapé — no lugar dos desenhos prototipados na primeira etapa.

**Why this priority**: A marca oficial é o elemento central de reconhecimento institucional; manter protótipos visuais compromete a autenticidade do lançamento.

**Independent Test**: Acessar a página inicial e as rotas internas verificando que o emblema principal, a logo horizontal e o ícone simplificado exibidos correspondem exatamente às artes oficiais do pacote entregue, sem distorção ou perda de nitidez.

**Acceptance Scenarios**:

1. **Given** um visitante acessando a página inicial, **When** a seção Hero e o cabeçalho carregam, **Then** o cabeçalho exibe a logo horizontal oficial (`AÇAÍ HACKER CLUB`) e o Hero exibe o emblema principal oficial em pixel art 16-bit com nitidez preservada.
2. **Given** um visitante navegando até o rodapé ou áreas de espaço reduzido, **When** o ícone simplificado é renderizado, **Then** é exibida a versão simplificada oficial (64×64 nativo / vetorial correspondente) respeitando o tamanho mínimo recomendado e a interpolação nítida de pixels.

---

### User Story 2 - Disponibilizar Favicons, Ícones de Dispositivo e Manifesto Oficiais (Priority: P1)

Um visitante adiciona o site aos favoritos, abre em aba do navegador ou fixa na tela inicial de um dispositivo móvel, visualizando os ícones oficiais do Açaí Hacker Club em todas as resoluções necessárias.

**Why this priority**: Favicons e ícones de aplicativo garantem identidade consistente na barra do navegador, resultados de busca, compartilhamentos e atalhos móveis.

**Independent Test**: Verificar no código das páginas e na raiz publicada a presença e carregamento válido dos favicons oficiais (`16px`, `32px`, `48px`, `64px`, `128px`, vetorial e `.ico`), ícone Apple Touch (`180px`), ícones PWA (`192px`, `512px`), imagem de compartilhamento social e manifesto web atualizado.

**Acceptance Scenarios**:

1. **Given** um navegador desktop ou móvel acessando o site, **When** lê os metadados da página, **Then** encontra referências válidas ao favicon vetorial, `.ico`, PNGs multi-resolução, `apple-touch-icon` (`180px`) e manifesto web apontando para os ícones `192px` e `512px` oficiais.
2. **Given** um compartilhamento de link do site em redes sociais ou mensageiros, **When** a prévia Open Graph é gerada, **Then** utiliza a imagem oficial da marca em alta resolução do pacote oficial.

---

### User Story 3 - Consolidar o Pacote Oficial e Atualizar Diretrizes da Marca (Priority: P2)

Mantenedores e colaboradores da comunidade encontram o pacote completo da identidade visual oficial organizado no repositório (incluindo variantes transparentes, monocromáticas, redes sociais, prancha da marca e documentação de uso), sem vestígios dos emblemas/favicons prototipados.

**Why this priority**: Garante fonte única de verdade para futuras páginas, materiais de divulgação, oficinas e evolução do projeto.

**Independent Test**: Inspecionar o diretório de identidade visual e a documentação da marca verificando que os ativos prototipados foram substituídos pelos oficiais e que as regras de uso, tamanhos mínimos e paleta oficial estão documentadas.

**Acceptance Scenarios**:

1. **Given** um colaborador consultando o repositório e a documentação da marca, **When** verifica os ativos disponíveis e o guia de identidade visual, **Then** encontra todas as variantes oficiais organizadas (emblema principal, social, logo horizontal, monocromática, fundo transparente, favicons e prancha visual) e as regras oficiais de escala inteira, tamanhos mínimos e paleta.

---

### Edge Cases

- O que acontece ao exibir artes pixeladas oficiais em telas de alta densidade (Retina/HiDPI)? As imagens DEVEM preservar a nitidez dos pixels sem suavização borrada e respeitar proporções inteiras ou vetoriais.
- O que acontece em aplicações de tamanho muito pequeno (como `16px` e `32px`)? Deve ser utilizada exclusivamente a variante oficial desenhada para baixa resolução (favicons oficiais), nunca reduzindo o emblema principal detalhado abaixo de `192px` de largura.
- O que acontece caso exista referência antiga aos nomes dos arquivos prototipados em páginas ou testes? Todas as referências internas DEVEM ser atualizadas para que nenhum link ou imagem fique quebrado.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: O site DEVE substituir integralmente o emblema principal, a logo horizontal, o ícone simplificado e a variante monocromática prototipados pelas artes oficiais contidas no pacote `AHC_identidade_visual.zip`.
- **FR-002**: O site DEVE substituir integralmente os favicons prototipados (`favicon.svg`, `favicon.ico` e variantes PNG) pelos favicons oficiais (`16`, `32`, `48`, `64`, `128`, `180` Apple Touch, `192` e `512` PWA) e atualizar o manifesto web correspondente.
- **FR-003**: As áreas de destaque (como Hero e metadados Open Graph de compartilhamento) DEVEM utilizar os ativos oficiais correspondentes (emblema principal oficial e emblema social `1024px`), sem redimensionar o emblema detalhado abaixo de `192px` de largura nem o emblema social abaixo de `64px`.
- **FR-004**: Todas as imagens pixel art oficiais DEVEM preservar a nitidez dos pixels (renderização sem suavização) e possuir textos alternativos descritivos adequados à acessibilidade.
- **FR-005**: Os arquivos prototipados substituídos NÃO DEVEM permanecer em uso no site publicado nem causar links ou imagens quebradas em nenhuma rota.
- **FR-006**: A documentação da marca e as diretrizes visuais no repositório DEVEM ser atualizadas com a paleta oficial, regras de escala em múltiplos inteiros, tamanhos mínimos e catálogo completo de variantes oficiais disponíveis.

### Key Entities

- **Variante de Marca Oficial**: Representa cada ativo oficial do pacote `AHC_identidade_visual.zip` (emblema principal, emblema para redes sociais, logo horizontal, versão monocromática, fundo transparente, favicons e prancha visual), com dimensões nativas, tamanho mínimo de uso e finalidade.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% das páginas geradas exibem exclusivamente os emblemas, logos e favicons oficiais do pacote `AHC_identidade_visual.zip`, com zero referências quebradas ou ativos prototipados remanescentes.
- **SC-002**: 100% das imagens da marca respeitam os tamanhos mínimos oficiais (`>= 192px` para o emblema principal e `>= 64px` para o emblema simplificado/social) e preservam nitidez em desktop e dispositivos móveis.
- **SC-003**: Todos os metadados de ícone (`favicon.ico`, `favicon.svg`, `apple-touch-icon`, ícones `192px`/`512px` e imagem Open Graph) apontam para arquivos existentes e válidos no build final.

## Assumptions

- **Origem dos ativos**: Os arquivos oficiais são extraídos diretamente do pacote `AHC_identidade_visual.zip` fornecido pelo mantenedor, sem alteração manual nas artes originais.
- **Preservação de ilustrações temáticas**: Ilustrações de cena/contexto criadas para seções específicas (como paisagem de Belém, bancada e ESP32-C6) permanecem como ilustrações complementares enquanto não houver pacote ilustrativo específico para substituí-las, sendo foco desta especificação toda a identidade visual oficial da marca (emblemas, logos, ícones, favicons e prancha/diretrizes).
- **Alinhamento tipográfico e cromático**: A fonte principal `Work Sans` já aplicada no site permanece alinhada às instruções do `README.md` do pacote oficial.
