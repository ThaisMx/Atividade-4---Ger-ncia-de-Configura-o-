# 100 Dates - App para Casais

Um aplicativo web completo para casais viverem experiências reais e criativas juntos — uma lista interativa de 100 ideias de encontros, que eles podem marcar, registrar com fotos e acompanhar o progresso.

## Objetivo

Criar um espaço compartilhado para casais se conectarem fora da rotina. A ideia é sair do "Netflix e pizza" e transformar o relacionamento numa jornada divertida de 100 momentos.

## Funcionalidades Implementadas

### 1. Conta Compartilhada
- Cada casal cria um perfil conjunto (login duplo)
- Ambos têm acesso simultâneo à mesma conta
- Sistema de autenticação seguro com hash de senha
- Registro com nome do casal e nomes dos parceiros

### 2. Lista de 100 Dates
- 100 ideias criativas divididas em 6 categorias:
  - **Aventura** (20 dates): Andar a cavalo, fazer trilha, tirolesa, caiaque, etc.
  - **Natureza** (15 dates): Piquenique, ver nascer do sol, cachoeira, etc.
  - **Cultura** (15 dates): Museu, teatro, show, cinema clássico, etc.
  - **Em Casa** (15 dates): Cozinhar juntos, noite sem celular, spa em casa, etc.
  - **Desafio** (15 dates): 24h dizendo sim, trocar de papéis, voluntariado, etc.
  - **Aleatório** (20 dates): Feirinha, visitar cidade vizinha, boliche, etc.

### 3. Dashboard Gamificado
- Estatísticas em tempo real:
  - Total de dates completados
  - Dates restantes
  - Percentual de progresso
- Barra de progresso visual do desafio
- Estatísticas por categoria
- Lista de dates recentemente completados

### 4. Gerenciamento de Dates
- Visualizar todos os dates com filtros por categoria
- Busca por palavras-chave
- Marcar dates como completados
- Adicionar fotos e notas a cada date
- Desmarcar dates se necessário
- Interface modal para detalhes completos

### 5. Galeria de Memórias
- Visualização de todos os dates completados
- Galeria de fotos organizada
- Ordenação por data (recente/antigo) ou categoria
- Visualizador de fotos com thumbnails
- Estatísticas da galeria (total de fotos, categorias exploradas)
- Preview de notas adicionadas a cada date

### 6. Sorteio Aleatório (Rolar Dados)
- Animação de dado rolando
- Filtros para o sorteio:
  - Todos os dates
  - Apenas não completados
  - Por categoria específica
- Sugestão visual com emoji da categoria
- Possibilidade de marcar como completado diretamente
- Estatísticas de dates disponíveis

### 7. Sincronização em Tempo Real
- Atualização automática a cada 30 segundos em todas as páginas
- Ambos os parceiros veem as mudanças em tempo real
- Sistema de sessão compartilhada

## Estrutura do Projeto

```
100-dates/
├── app.py                  # Backend Flask com todas as rotas e API
├── requirements.txt        # Dependências Python
├── data/                   # Dados em JSON (simulando banco de dados)
│   ├── couples.json       # Dados dos casais
│   ├── dates.json         # Lista de 100 dates
│   └── progress.json      # Progresso de cada casal
├── static/
│   ├── css/
│   │   └── style.css      # CSS completo e responsivo
│   └── uploads/           # Fotos enviadas pelos casais
└── templates/             # Páginas HTML
    ├── login.html         # Login e Registro
    ├── dashboard.html     # Dashboard principal
    ├── dates.html         # Lista de todos os dates
    ├── gallery.html       # Galeria de memórias
    └── random.html        # Sorteio aleatório
```

## Como Executar

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

Ou:

```bash
python3 -m pip install -r requirements.txt
```

### 2. Executar o Aplicativo

```bash
python3 app.py
```

O servidor será iniciado em: `http://localhost:5000`

### 3. Acessar o App

Abra seu navegador e acesse:
- **URL Local**: http://localhost:5000
- **URL de Rede**: http://192.168.x.x:5000 (para acessar de outros dispositivos na mesma rede)

## Como Usar

### Primeiro Acesso

1. **Criar Conta**:
   - Clique em "Criar conta"
   - Escolha um nome para o casal (será usado para login)
   - Insira os nomes dos dois parceiros
   - Crie uma senha segura (mínimo 6 caracteres)

2. **Fazer Login**:
   - Use o nome do casal e a senha cadastrada
   - Ambos os parceiros podem fazer login simultaneamente

### Usando o Dashboard

- Veja seu progresso geral
- Confira estatísticas por categoria
- Visualize os últimos dates completados
- Acesse rapidamente as outras páginas

### Explorando os Dates

1. **Ver Todos os Dates**:
   - Filtre por categoria ou use "Todos"
   - Use a busca para encontrar dates específicos
   - Clique em "Marcar como Feito" para completar

2. **Completar um Date**:
   - Adicione fotos da experiência (opcional)
   - Escreva notas sobre como foi (opcional)
   - Confirme para marcar como completado

3. **Ver Detalhes**:
   - Clique em dates já completados para ver fotos e notas
   - Possibilidade de desmarcar se necessário

### Galeria de Memórias

- Veja todos os dates completados com fotos
- Ordene por data ou categoria
- Clique em qualquer card para ver detalhes completos
- Navegue pelas fotos usando os thumbnails

### Date Aleatório

1. Escolha um filtro (ou deixe em "Todos os Dates")
2. Clique em "Rolar Dados"
3. Veja a animação do sorteio
4. Receba uma sugestão aleatória
5. Comprometam-se a fazer o date sorteado!

## Tecnologias Utilizadas

### Backend
- **Flask** 2.3.3 - Framework web Python
- **Werkzeug** 2.3.7 - Segurança (hash de senhas)
- **JSON** - Armazenamento de dados (fácil migração para banco de dados)

### Frontend
- **HTML5** - Estrutura semântica
- **CSS3** - Design moderno e responsivo
  - Gradientes coloridos
  - Animações suaves
  - Grid e Flexbox
- **JavaScript Vanilla** - Interatividade
  - Fetch API para comunicação com backend
  - Manipulação do DOM
  - Animações de sorteio

### Features
- Upload de imagens
- Sistema de sessões
- API RESTful
- Atualização em tempo real
- Design responsivo (mobile-friendly)

## Características do Design

- **Paleta de Cores**: Rosa e roxo com gradientes românticos
- **Emojis**: Interface amigável com emojis para cada categoria
- **Responsivo**: Funciona perfeitamente em desktop, tablet e mobile
- **Animações**: Transições suaves e animação do dado
- **UX Moderna**: Cards, modais, progress bars, filtros

## Dados Salvos

Os dados são salvos em arquivos JSON:

- `data/couples.json` - Informações dos casais cadastrados
- `data/dates.json` - Lista completa dos 100 dates
- `data/progress.json` - Progresso de cada casal (dates completados, fotos, notas)
- `static/uploads/` - Fotos enviadas pelos casais

## Funcionalidades Futuras (Ideias)

- Exportar galeria como PDF ou álbum digital
- Adicionar mais categorias personalizadas
- Sistema de conquistas e badges
- Lembretes para fazer dates
- Compartilhar progresso nas redes sociais
- Estatísticas avançadas (date favorito, categoria mais completada)
- Migração para banco de dados real (SQLite, PostgreSQL)

## Segurança

- Senhas criptografadas com Werkzeug (SHA-256)
- Validação de sessões
- Proteção contra uploads maliciosos
- Sanitização de inputs

## Suporte

Para dúvidas ou problemas:
1. Verifique se todas as dependências estão instaladas
2. Certifique-se de que a porta 5000 está disponível
3. Confira os logs no terminal

## Licença

Projeto criado para uso pessoal. Sinta-se livre para adaptar e melhorar!

---

**Feito com ❤️ para casais que querem viver mais momentos juntos!**
