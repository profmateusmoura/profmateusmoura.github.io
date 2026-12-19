/* CATÁLOGO DO PORTAL — um objeto por disciplina.
   Ao preparar o conteúdo de uma disciplina, crie a pasta indicada
   em materiais/SIGLA/ e altere disponivel para true.
   Todos os caminhos são RELATIVOS, portanto funcionam tanto em
   repositórios de usuário quanto em repositórios de projeto. */
window.CATALOGO_MATERIAIS = [
  {
    titulo: 'PSE', subtitulo: 'Programação de Sistemas Embarcados',
    descricao: 'ESP32 e MicroPython para Mecatrônica: saídas digitais, sensores, filtros, estados, controle e conectividade em uma sequência de 38 aulas.',
    categoria: 'Hardware', nivel: 'Básico a intermediário',
    detalhes: '38 aulas · 3 partes · 18 projetos · prática completa (.zip)', destaque: 'PSE',
    caminho: 'materiais/pse/index.html', cor: 'azul', disponivel: true,
    temas: ['ESP32', 'MicroPython', 'Wokwi', 'Sensores', 'PWM', 'PID', 'MQTT']
  },
  {
    titulo: 'ALP',
    subtitulo: 'Algoritmos e Lógica de Programação',
    descricao: 'Do problema ao programa: pensamento computacional, fluxogramas interativos, dados, decisões, repetições, funções e projeto em Python.',
    categoria: 'Fundamentos', nivel: 'Iniciante',
    detalhes: '16 cadernos · 32 fluxogramas · 206 exemplos · 369 exercícios', destaque: 'ALP',
    caminho: 'materiais/alp/index.html', cor: 'azul', disponivel: true,
    temas: ['Pensamento computacional', 'Fluxogramas', 'Python', 'Condições', 'Repetição', 'Funções', 'Teste de mesa']
  },
  {
    titulo: 'PED',
    subtitulo: 'Programação e Estruturas de Dados',
    descricao: 'Listas, tuplas, dicionários, conjuntos, JSON, buscas, cinco métodos de ordenação, pilhas, filas, árvores e grafos.',
    categoria: 'Programação', nivel: 'Básico a intermediário',
    detalhes: '10 cadernos · 91 exemplos · 188 exercícios · simuladores', destaque: 'PED',
    caminho: 'materiais/ped/index.html', cor: 'verde', disponivel: true,
    temas: ['Listas', 'Dicionários', 'JSON', 'Busca binária', 'Merge Sort', 'Quick Sort', 'Big O']
  },
  {
    titulo: 'POO',
    subtitulo: 'Programação Orientada a Objetos',
    descricao: 'Dos objetos aos padrões Strategy, Factory, Observer e Singleton, com contratos, inversão de dependência, laboratórios visuais e prática nas Lojas Blue.',
    categoria: 'Programação', nivel: 'Intermediário',
    detalhes: '17 cadernos · 103 exemplos · 170 exercícios', destaque: 'POO',
    caminho: 'materiais/poo/index.html', cor: 'roxo', disponivel: true,
    temas: ['Classes', 'Encapsulamento', 'Polimorfismo', 'Inversão de dependência', 'Padrões de projeto', 'Testes']
  },
  {
    titulo: 'DW1',
    subtitulo: 'Desenvolvimento Web I',
    descricao: 'HTML5 semântico, CSS3 moderno (Box Model, Flexbox, Grid e responsividade) e JavaScript DOM com simuladores visuais ao vivo na Vitrine Lojas Blue.',
    categoria: 'Desenvolvimento Web', nivel: 'Iniciante',
    detalhes: '12 cadernos interativos · 12 simuladores · 120 práticas (.zip)', destaque: 'DW1',
    caminho: 'materiais/dw1/index.html', cor: 'azul', disponivel: true,
    temas: ['HTML5', 'CSS3', 'Flexbox', 'CSS Grid', 'JavaScript', 'DOM', 'localStorage']
  },
  {
    titulo: 'DW2',
    subtitulo: 'Desenvolvimento Web II',
    descricao: 'Programação para Web, processamento de dados, formulários, JSON e comunicação com APIs.',
    categoria: 'Desenvolvimento Web', nivel: 'Intermediário',
    detalhes: 'Material em preparação', destaque: 'DW2',
    caminho: 'materiais/dw2/index.html', cor: 'verde', disponivel: false,
    temas: ['PHP', 'AJAX', 'JSON', 'APIs', 'Regex']
  },
  {
    titulo: 'DW3',
    subtitulo: 'Desenvolvimento Web III',
    descricao: 'Desenvolvimento de aplicações com arquitetura organizada, frameworks e integração de serviços.',
    categoria: 'Desenvolvimento Web', nivel: 'Avançado',
    detalhes: 'Material em preparação', destaque: 'DW3',
    caminho: 'materiais/dw3/index.html', cor: 'roxo', disponivel: false,
    temas: ['Laravel', 'Vue.js', 'Postman', 'APIs']
  },
  {
    titulo: 'PJE',
    subtitulo: 'Programação de Jogos Eletrônicos',
    descricao: 'Criação de jogos 2D com Godot: cenas, nós, movimento, colisão, sinais, interface e projetos autorais.',
    categoria: 'Jogos', nivel: 'Iniciante a intermediário',
    detalhes: '13 cadernos · 9 versões Godot · 52 atividades (.zip)', destaque: 'PJE',
    caminho: 'materiais/pje/index.html', cor: 'azul', disponivel: true,
    temas: ['Godot', 'Jogos 2D', 'Cenas', 'Movimentação', 'GDScript']
  },
  {
    titulo: 'EMI',
    subtitulo: 'Empreendedorismo e Inovação',
    descricao: 'Formulário interativo no padrão PNBOX que estrutura a equipe e a ideia de negócio para gerar com IA a 1ª versão completa do Plano de Negócios.',
    categoria: 'Gestão e Inovação', nivel: 'Técnico em Administração · 4º módulo',
    detalhes: 'Gerador de prompt PNBOX · Individual ou em equipe', destaque: 'EMI',
    caminho: 'materiais/emi/index.html', cor: 'verde', disponivel: true,
    temas: ['Plano de Negócios', 'Padrão PNBOX', 'Marketing 4Ps', 'Plano Financeiro e DRE', 'Matriz SWOT']
  },
  {titulo:'AOC',subtitulo:'Arquitetura e Organização de Computadores',descricao:'Representação de dados, lógica digital, ULA, RISC-V, pipeline, caches, memória virtual, desempenho e DMA.',categoria:'Hardware',nivel:'Básico a intermediário',detalhes:'10 capítulos detalhados · 65 laboratórios',destaque:'AOC',caminho:'materiais/aoc/index.html',cor:'verde',disponivel:true,temas:['Binário','Lógica digital','ULA','RISC-V','Pipeline','Cache','Memória virtual','DMA']}
];
