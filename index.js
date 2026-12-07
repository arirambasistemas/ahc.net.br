/*!
 * Açaí Hacker Club — index.js
 * JavaScript do site (sem dependências). Tudo aqui é melhoria progressiva:
 * sem JS, o conteúdo continua legível e navegável.
 *
 * Módulos:
 *  1. Marca a página como "com JS" (libera os filtros de projetos)
 *  2. Menu mobile
 *  3. Botão "voltar ao topo"
 *  4. Terminal do hero (digitação discreta, respeita prefers-reduced-motion)
 *  5. Filtros de projetos (por nível e por laboratório)
 *  6. Formulário de membros fundadores (validação + envio ao endpoint)
 */
'use strict';

const doc = document;
const reduzMovimento = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (seletor, raiz = doc) => raiz.querySelector(seletor);
const $$ = (seletor, raiz = doc) => Array.from(raiz.querySelectorAll(seletor));

/* ------------------------------------------------------------------ *
 * 1. Flag "js" no <html>
 * ------------------------------------------------------------------ */
doc.documentElement.classList.add('js');

/* ------------------------------------------------------------------ *
 * 2. Menu mobile (<details>): fecha ao escolher um link ou ao apertar Esc
 * ------------------------------------------------------------------ */
function iniciarMenu() {
  const menu = $('[data-mnav]');
  if (!menu) return;

  menu.addEventListener('click', (evento) => {
    if (evento.target.closest('a')) menu.open = false;
  });

  doc.addEventListener('keydown', (evento) => {
    if (evento.key === 'Escape' && menu.open) {
      menu.open = false;
      $('summary', menu)?.focus();
    }
  });
}

/* ------------------------------------------------------------------ *
 * 3. Botão "voltar ao topo": aparece depois de rolar 700 px
 * ------------------------------------------------------------------ */
function iniciarBotaoTopo() {
  const botao = $('[data-to-top]');
  if (!botao) return;

  const atualizar = () => botao.classList.toggle('is-visible', window.scrollY > 700);
  window.addEventListener('scroll', atualizar, { passive: true });
  atualizar();
}

/* ------------------------------------------------------------------ *
 * 4. Terminal do hero
 *    O texto completo já está no HTML (acessível e indexável). Com JS e
 *    sem "reduzir movimento", as linhas são digitadas uma a uma.
 * ------------------------------------------------------------------ */
function iniciarTerminal() {
  const terminal = $('[data-terminal]');
  if (!terminal || reduzMovimento) return;

  const linhas = $$('li', terminal);
  const alvos = linhas.map((li) => $('.t', li));
  const textos = alvos.map((alvo) => alvo.textContent);
  const esperar = (ms) => new Promise((resolver) => setTimeout(resolver, ms));

  terminal.dataset.anim = 'run'; // CSS esconde as linhas, mas mantém o espaço (sem salto de layout)
  alvos.forEach((alvo) => (alvo.textContent = ''));

  (async () => {
    await esperar(500);
    for (let i = 0; i < linhas.length; i++) {
      linhas[i].classList.add('is-shown');
      for (const letra of textos[i]) {
        alvos[i].textContent += letra;
        await esperar(16);
      }
      await esperar(180);
    }
    delete terminal.dataset.anim;
  })();
}

/* ------------------------------------------------------------------ *
 * 5. Filtros de projetos
 *    - botões "Todos / Iniciantes / Intermediários / Avançados"
 *    - link "Ver projetos desta área" nos cards de laboratório
 * ------------------------------------------------------------------ */
function iniciarFiltroProjetos() {
  const grupo = $('[data-filter-group]');
  if (!grupo) return;

  const botoes = $$('[data-filter]', grupo);
  const cards = $$('.project[data-nivel]');
  const aviso = $('[data-filter-status]');
  const vazio = $('[data-projects-empty]');
  const selo = $('[data-lab-chip]');
  const seloNome = $('[data-lab-name]');
  const estado = { nivel: 'todos', lab: null, labNome: '' };
  const labs = {
    'eletronica-lab': 'Eletrônica Lab',
    'esp-lab': 'ESP Lab',
    'micropython-lab': 'MicroPython Lab',
    'arduino-lab': 'Arduino Lab',
    'iot-lab': 'IoT Lab',
    'rehack-lab': 'ReHack Lab',
  };
  const labInicial = window.location.hash.match(/^#lab-(.+)$/)?.[1];
  if (labInicial && labs[labInicial]) {
    estado.lab = labInicial;
    estado.labNome = labs[labInicial];
  }

  function aplicar(anunciar = true) {
    let visiveis = 0;
    cards.forEach((card) => {
      const passaNivel = estado.nivel === 'todos' || card.dataset.nivel === estado.nivel;
      const passaLab = !estado.lab || card.dataset.lab === estado.lab;
      card.hidden = !(passaNivel && passaLab);
      if (!card.hidden) visiveis++;
    });

    botoes.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.filter === estado.nivel)));
    if (selo) selo.hidden = !estado.lab;
    if (seloNome) seloNome.textContent = estado.labNome;
    if (vazio) vazio.hidden = visiveis !== 0;
    if (aviso && anunciar) {
      aviso.textContent = `${visiveis} ${visiveis === 1 ? 'proposta de projeto exibida' : 'propostas de projeto exibidas'}.`;
    }
  }

  botoes.forEach((botao) =>
    botao.addEventListener('click', () => {
      estado.nivel = botao.dataset.filter;
      aplicar();
    }),
  );

  $$('[data-lab-filter]').forEach((link) =>
    link.addEventListener('click', () => {
      estado.lab = link.dataset.labFilter;
      estado.labNome = $('h3', link.closest('article'))?.textContent.trim() ?? '';
      estado.nivel = 'todos';
      aplicar();
      // o href="#projetos" do link cuida da rolagem
    }),
  );

  $('[data-lab-clear]')?.addEventListener('click', () => {
    estado.lab = null;
    estado.labNome = '';
    if (window.location.hash.startsWith('#lab-')) {
      history.replaceState(null, '', `${window.location.pathname}${window.location.search}`);
    }
    aplicar();
  });

  aplicar(false);
}

/* ------------------------------------------------------------------ *
 * 6. Formulário de membros fundadores
 *    O destino do envio está em data-endpoint no <form>. Sem endpoint,
 *    nada é enviado e a página avisa que a integração está pendente.
 *    Mensagens de sucesso só aparecem quando o servidor responde 2xx.
 * ------------------------------------------------------------------ */
function iniciarFormulario() {
  const form = $('[data-founders-form]');
  if (!form) return;

  const endpoint = form.dataset.endpoint ?? '';
  const aviso = $('[data-form-status]', form);
  const botao = $('[data-submit]', form);
  const rotuloOriginal = botao.innerHTML;
  const carregadaEm = Date.now(); // o servidor descarta envios rápidos demais (robôs)

  const mostrarAviso = (estado, mensagem = '') => {
    if (estado) aviso.dataset.state = estado;
    else delete aviso.dataset.state;
    aviso.textContent = mensagem;
    if (estado) aviso.focus();
  };

  const limparErros = () => {
    $$('.field.is-invalid', form).forEach((campo) => campo.classList.remove('is-invalid'));
    $$('[data-error-for]', form).forEach((erro) => (erro.textContent = ''));
    $$('[aria-invalid]', form).forEach((el) => el.removeAttribute('aria-invalid'));
  };

  const marcarErro = (nome, mensagem) => {
    const alvo = $(`[data-error-for="${nome}"]`, form);
    if (!alvo) return;
    alvo.textContent = mensagem;
    alvo.closest('.field')?.classList.add('is-invalid');
    $(`[name="${nome}"]`, form)?.setAttribute('aria-invalid', 'true');
  };

  const lerDados = () => {
    const d = new FormData(form);
    const texto = (nome) => String(d.get(nome) ?? '').trim();
    return {
      nome: texto('nome'),
      email: texto('email'),
      cidade: texto('cidade'),
      nivel: String(d.get('nivel') ?? ''),
      areas: d.getAll('areas').map(String),
      tecnologias: texto('tecnologias'),
      contribuicao: texto('contribuicao'),
      disponibilidade: String(d.get('disponibilidade') ?? ''),
      consentimento: d.get('consentimento') === 'sim',
      website: String(d.get('website') ?? ''), // isca anti-spam (deve ficar vazia)
      tempo_ms: Date.now() - carregadaEm,
    };
  };

  // A validação definitiva é feita no servidor; esta só poupa uma ida e volta.
  const validar = (v) => {
    const erros = {};
    if (v.nome.length < 2) erros.nome = 'Informe seu nome.';
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.email)) erros.email = 'Informe um e-mail válido.';
    if (v.cidade.length < 2) erros.cidade = 'Informe sua cidade.';
    if (!v.nivel) erros.nivel = 'Selecione seu nível de conhecimento.';
    if (v.areas.length === 0) erros.areas = 'Escolha pelo menos uma área de interesse.';
    if (!v.disponibilidade) erros.disponibilidade = 'Selecione uma opção.';
    if (!v.consentimento) erros.consentimento = 'Para registrar interesse, é preciso concordar com o tratamento dos dados.';
    return erros;
  };

  form.addEventListener('submit', async (evento) => {
    evento.preventDefault();
    limparErros();
    mostrarAviso('');

    if (!endpoint) {
      mostrarAviso('pending', 'Integração pendente: o endpoint do formulário não foi configurado. Nenhum cadastro foi enviado.');
      return;
    }

    const dados = lerDados();
    const erros = validar(dados);
    const campos = Object.keys(erros);
    if (campos.length > 0) {
      campos.forEach((campo) => marcarErro(campo, erros[campo]));
      $(`[name="${campos[0]}"]`, form)?.focus();
      return;
    }

    botao.disabled = true;
    botao.textContent = 'Enviando…';
    try {
      const resposta = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(dados),
      });

      if (resposta.ok) {
        form.reset();
        mostrarAviso('ok', 'Recebemos o seu interesse. Obrigado por ajudar a construir o laboratório coletivo! Nenhum pagamento é necessário.');
      } else if (resposta.status === 422) {
        const corpo = await resposta.json().catch(() => ({}));
        Object.entries(corpo.erros ?? {}).forEach(([campo, mensagem]) => marcarErro(campo, String(mensagem)));
        mostrarAviso('error', 'Revise os campos destacados e tente novamente.');
      } else if (resposta.status === 429) {
        mostrarAviso('error', 'Muitas tentativas em pouco tempo. Aguarde alguns minutos e tente novamente.');
      } else {
        mostrarAviso('error', 'Não foi possível registrar o seu interesse agora. Tente novamente mais tarde.');
      }
    } catch {
      mostrarAviso('error', 'Não foi possível conectar ao serviço de cadastro. Verifique sua conexão e tente novamente.');
    } finally {
      botao.disabled = false;
      botao.innerHTML = rotuloOriginal;
    }
  });
}

/* ------------------------------------------------------------------ *
 * 7. Galeria: filtros e ampliação acessível de imagens
 * ------------------------------------------------------------------ */
function iniciarGaleria() {
  const galeria = $('[data-media-gallery]');
  if (!galeria) return;
  const itens = $$('[data-media-item]', galeria);
  const filtros = $$('[data-media-filter]');
  const status = $('[data-media-status]');
  filtros.forEach((botao) => botao.addEventListener('click', () => {
    const filtro = botao.dataset.mediaFilter;
    let visiveis = 0;
    itens.forEach((item) => {
      item.hidden = filtro !== 'todos' && item.dataset.mediaItem !== filtro;
      if (!item.hidden) visiveis++;
    });
    filtros.forEach((outro) => outro.setAttribute('aria-pressed', String(outro === botao)));
    if (status) status.textContent = `${visiveis} ${visiveis === 1 ? 'item exibido' : 'itens exibidos'}.`;
  }));

  const dialogo = $('[data-lightbox-dialog]');
  if (!dialogo) return;
  const imagem = $('[data-lightbox-image]', dialogo);
  const legenda = $('[data-lightbox-caption]', dialogo);
  if (!imagem || !legenda) return;
  $$('[data-lightbox-src]', galeria).forEach((botao) => botao.addEventListener('click', () => {
    imagem.src = botao.dataset.lightboxSrc;
    imagem.alt = botao.dataset.lightboxAlt || '';
    legenda.textContent = botao.dataset.lightboxCaption || '';
    dialogo.showModal();
  }));
  dialogo.addEventListener('click', (evento) => {
    if (evento.target === dialogo) dialogo.close();
  });
}

/* ------------------------------------------------------------------ *
 * 8. Animação de entrada ao rolar, com melhoria progressiva
 * ------------------------------------------------------------------ */
function iniciarRevelacao() {
  if (reduzMovimento || !('IntersectionObserver' in window)) return;
  const alvos = $$('.section-head, .home-summary > div, .grid > .card, .roadmap > li, .media-card');
  if (!alvos.length) return;
  const observador = new IntersectionObserver((entradas, atual) => {
    entradas.forEach((entrada) => {
      if (entrada.isIntersecting) {
        entrada.target.classList.add('is-revealed');
        atual.unobserve(entrada.target);
      }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  alvos.forEach((alvo) => observador.observe(alvo));
  doc.documentElement.classList.add('reveal-ready');
}

/* ------------------------------------------------------------------ *
 * Inicialização
 * ------------------------------------------------------------------ */
iniciarMenu();
iniciarBotaoTopo();
iniciarTerminal();
iniciarFiltroProjetos();
iniciarFormulario();
iniciarGaleria();
iniciarRevelacao();
