# Como Testar o App 100 Dates

## Status do Servidor

✅ O servidor Flask está rodando em: **http://localhost:5000**

## Passos para Testar

### 1. Acesse o App

Abra seu navegador e acesse:
```
http://localhost:5000
```

### 2. Criar uma Conta de Casal

1. Na página inicial, clique em **"Criar conta"**
2. Preencha os campos:
   - **Nome do Casal**: Ex: "Ana & João"
   - **Parceiro(a) 1**: Ex: "Ana"
   - **Parceiro(a) 2**: Ex: "João"
   - **Senha**: Mínimo 6 caracteres
   - **Confirmar Senha**: Repita a senha
3. Clique em **"Criar Conta"**
4. Após a confirmação, você será redirecionado para o login

### 3. Fazer Login

1. Use o **Nome do Casal** criado
2. Digite a **Senha**
3. Clique em **"Entrar"**

### 4. Explorar o Dashboard

Você será direcionado ao Dashboard onde verá:
- Boas-vindas com os nomes do casal
- Estatísticas (ainda zeradas):
  - Dates Completados: 0
  - Dates Restantes: 100
  - Progresso: 0%
- Barra de progresso visual
- Progresso por categoria (todas em 0%)
- Ações rápidas (botões para outras páginas)

### 5. Testar "Ver Todos os Dates"

1. Clique em **"Ver Todos os Dates"** no Dashboard
2. Você verá os 100 dates organizados em cards
3. Teste os filtros:
   - Clique em **"Aventura"** - verá apenas dates de aventura
   - Clique em **"Natureza"** - verá apenas dates de natureza
   - Clique em **"Todos"** - volta a mostrar todos
4. Teste a busca:
   - Digite "trilha" na barra de busca
   - Verá apenas dates que contenham "trilha"

### 6. Completar um Date

1. Escolha um date (ex: "#2 - Fazer trilha")
2. Clique em **"Marcar como Feito"**
3. Um modal abrirá com opções:
   - **Notas** (opcional): Escreva algo como "Fizemos a trilha do Pico da Bandeira!"
   - **Fotos** (opcional): Você pode fazer upload de fotos
4. Clique em **"Marcar como Completado"**
5. Aguarde a confirmação "Date marcado como completado! 🎉"

### 7. Ver Progresso Atualizado

1. Volte ao **Dashboard** (clique em "Dashboard" no menu)
2. Observe que as estatísticas foram atualizadas:
   - Dates Completados: 1
   - Dates Restantes: 99
   - Progresso: 1%
3. A barra de progresso terá avançado
4. O date aparecerá em "Últimos Dates Completados"

### 8. Testar a Galeria

1. Clique em **"Galeria"** no menu
2. Veja os dates completados com fotos
3. Teste o filtro de ordenação:
   - Mais Recentes
   - Mais Antigos
   - Por Categoria
4. Clique em um card para ver detalhes completos
5. Navegue pelas fotos (se houver múltiplas)

### 9. Testar o Sorteio Aleatório

1. Clique em **"Aleatório"** no menu
2. Escolha um filtro (ex: "Apenas Não Completados")
3. Clique em **"Rolar Dados"**
4. Veja a animação do dado girando
5. Um date será sorteado aleatoriamente
6. Você pode:
   - Marcar como completado diretamente
   - Sortear outro
7. Teste com diferentes filtros

### 10. Completar Mais Dates

Para testar completamente a funcionalidade, complete alguns dates:

**Sugestão de Testes:**
1. Complete 1 date de cada categoria
2. Adicione fotos em alguns
3. Adicione notas em outros
4. Deixe alguns sem fotos/notas

### 11. Verificar Funcionalidades Avançadas

**Filtros e Busca:**
- Teste filtrar por todas as categorias
- Teste buscar por palavras diferentes
- Combine filtro + busca

**Estatísticas:**
- Observe como as estatísticas por categoria mudam
- Veja a porcentagem de progresso aumentar

**Galeria:**
- Veja como fica a galeria com múltiplos dates
- Teste visualizar fotos em tela cheia

**Desmarcar Date:**
1. Vá em "Dates"
2. Clique em um date completado (tem ✅)
3. Clique em "Desmarcar Date"
4. Confirme

## Fluxo Completo de Teste Recomendado

```
1. Criar conta → Login
2. Ver Dashboard (vazio)
3. Ir para Dates
4. Completar 5 dates de categorias diferentes (com fotos/notas)
5. Voltar ao Dashboard e ver progresso
6. Ir para Galeria e explorar
7. Testar sorteio aleatório (fazer 3 sorteios)
8. Completar date sorteado
9. Voltar ao Dashboard e ver estatísticas atualizadas
10. Fazer logout e login novamente (dados persistem)
```

## Testando Sincronização (Opcional)

Para simular dois usuários:
1. Abra o app em duas abas do navegador
2. Faça login em ambas
3. Complete um date em uma aba
4. Aguarde 30 segundos (auto-refresh)
5. Veja a atualização na outra aba

Ou force refresh:
- Recarregue a página (F5) na segunda aba

## Screenshots Esperados

### Página de Login
- Fundo gradiente rosa/roxo
- Formulário centralizado
- Opção de criar conta

### Dashboard
- Cards de estatísticas coloridos
- Barra de progresso visual
- Categorias com mini progress bars
- Cards de ações rápidas
- Últimos dates completados (com fotos se tiver)

### Lista de Dates
- Grid de cards com 100 dates
- Filtros coloridos no topo
- Barra de busca
- Dates completados têm badge verde (✅)

### Galeria
- Grid de cards com fotos
- Cards mostram até 4 fotos
- Informações do date (título, categoria, data)
- Ordenação personalizável

### Sorteio Aleatório
- Dado grande no centro
- Animação de rotação
- Card de resultado com emoji
- Opções de ação (completar/sortear outro)

## Dados de Teste Sugeridos

### Casal de Teste 1:
- Nome: Ana & Pedro
- Partner 1: Ana
- Partner 2: Pedro
- Senha: 123456

### Casal de Teste 2:
- Nome: Julia & Lucas
- Partner 1: Julia
- Partner 2: Lucas
- Senha: senha123

## Troubleshooting

### Servidor não está respondendo?
```bash
# Pare o servidor (Ctrl+C)
# Reinicie:
python3 app.py
```

### Erro de porta ocupada?
```bash
# Use outra porta:
# Edite app.py, última linha para:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Fotos não aparecem?
- Verifique se o diretório `static/uploads/` existe
- Verifique permissões de escrita
- Tente uma imagem menor (< 5MB)

### Dados não persistem?
- Verifique se o diretório `data/` existe
- Verifique os arquivos JSON em `data/`
- Veja se há erros no console do servidor

## Próximos Passos

Após testar tudo:
1. Complete mais dates e veja o progresso crescer
2. Adicione fotos reais de vocês
3. Use no dia-a-dia como casal!
4. Personalize as ideias de dates se quiser

---

**Aproveite o app e vivam muitos momentos inesquecíveis juntos! ❤️**
