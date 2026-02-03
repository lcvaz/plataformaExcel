# 📊 Plataforma de Tratamento e Análise de Arquivos Excel

Plataforma web desenvolvida com Python e Streamlit para análise, limpeza e visualização de dados de arquivos Excel.

## 🚀 Funcionalidades

### 1. Visualização de Dados
- Upload de arquivos Excel (.xlsx, .xls)
- Visualização completa dos dados em tabela interativa
- Informações detalhadas sobre colunas (tipo, valores únicos, nulos)
- Métricas de qualidade dos dados

### 2. Limpeza de Dados
- **Remover Duplicadas**: Elimina linhas duplicadas do dataset
- **Remover Nulos**: Remove linhas com valores nulos (todas ou qualquer)
- **Limpeza por Coluna**: Remove nulos de colunas específicas
- **Download**: Baixe os dados limpos em formato Excel
- **Reset**: Volte aos dados originais a qualquer momento

### 3. Análise de Qualidade
- **Visualizar Nulos**: Exibe apenas linhas com valores nulos
- **Visualizar Duplicadas**: Mostra todas as linhas duplicadas
- **Gráfico de Nulos**: Visualização da distribuição de nulos por coluna
- **Download Seletivo**: Baixe apenas as linhas problemáticas

### 4. Geração de Gráficos
Crie diversos tipos de visualizações:
- 📊 Gráfico de Barras
- 📈 Gráfico de Linhas
- 🥧 Gráfico de Pizza
- 🔵 Gráfico de Dispersão
- 📊 Histograma
- 📦 Box Plot
- ↔️ Barras Horizontais
- 🔥 Heatmap de Correlação

### 5. Filtros Personalizados
Sistema flexível de filtros compatível com qualquer arquivo Excel:

#### Seleção de Coluna:
- Por nome da coluna
- Por número/índice da coluna

#### Tipos de Filtro:
- Igual a
- Diferente de
- Contém texto
- Não contém texto
- Começa com
- Termina com
- Maior que / Menor que
- Maior ou igual / Menor ou igual
- Entre valores
- Está na lista

#### Filtros Múltiplos:
- Combine até 5 filtros simultâneos
- Operações AND entre filtros
- Filtros avançados para análises complexas

## 📦 Instalação

### Pré-requisitos
- Python 3.8 ou superior

### Passos de Instalação

1. Clone ou baixe os arquivos do projeto

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 🎯 Como Usar

### Iniciar a aplicação:
```bash
streamlit run app.py
```

A aplicação abrirá automaticamente no navegador em `http://localhost:8501`

### Fluxo de Trabalho:

1. **Upload do Arquivo**
   - Clique em "Browse files" ou arraste o arquivo Excel
   - Formatos suportados: .xlsx, .xls

2. **Navegue pelas Abas**
   - 🔍 Visualizar Dados
   - 🧹 Limpeza de Dados
   - 🔎 Análise de Qualidade
   - 📈 Gráficos
   - 🔧 Filtros Personalizados

3. **Processe seus Dados**
   - Aplique limpezas necessárias
   - Crie visualizações
   - Aplique filtros personalizados

4. **Download dos Resultados**
   - Baixe dados limpos
   - Exporte linhas filtradas
   - Salve análises específicas

## 💡 Exemplos de Uso

### Exemplo 1: Limpar Duplicadas
1. Faça upload do arquivo
2. Vá para aba "Limpeza de Dados"
3. Clique em "Remover Duplicadas"
4. Baixe o arquivo limpo

### Exemplo 2: Filtrar por Cidade
1. Vá para aba "Filtros Personalizados"
2. Selecione a coluna "Cidade" (por nome ou número)
3. Escolha "Igual a"
4. Digite "São Paulo"
5. Clique em "Aplicar Filtro"

### Exemplo 3: Filtrar Vendas Acima de 1000
1. Selecione a coluna "Vendas" (ex: coluna número 3)
2. Escolha "Maior que"
3. Digite 1000
4. Aplique o filtro

### Exemplo 4: Múltiplos Filtros
1. Configure filtros múltiplos:
   - Filtro 1: Cidade == "São Paulo"
   - Filtro 2: Vendas > 1000
   - Filtro 3: Status == "Ativo"
2. Clique em "Aplicar Filtros Múltiplos"

## 🛠️ Tecnologias Utilizadas

- **Streamlit**: Framework para interface web
- **Pandas**: Manipulação e análise de dados
- **Plotly**: Visualizações interativas
- **OpenPyXL**: Leitura e escrita de arquivos Excel

## 📝 Estrutura do Projeto

```
projeto/
│
├── app.py                 # Aplicação principal
├── requirements.txt       # Dependências
└── README.md             # Documentação
```

## ⚙️ Configurações

A plataforma vem configurada com:
- Layout wide (tela completa)
- Tema padrão do Streamlit
- Limite de upload: 200MB (padrão Streamlit)

## 🔒 Segurança

- Os dados são processados localmente
- Nenhum dado é enviado para servidores externos
- Arquivos são mantidos apenas durante a sessão

## 🆘 Solução de Problemas

### Erro ao carregar arquivo:
- Verifique se o arquivo é .xlsx ou .xls válido
- Tente abrir o arquivo no Excel para verificar integridade

### Filtros não funcionam:
- Certifique-se de que o valor digitado corresponde ao tipo de dado
- Para filtros numéricos, use apenas números
- Para filtros de texto, use texto sem aspas

### Gráficos não aparecem:
- Verifique se a coluna selecionada tem o tipo de dado correto
- Para gráficos numéricos, use colunas numéricas

## 📊 Dicas de Uso

1. **Performance**: Para arquivos muito grandes (>100k linhas), considere filtrar primeiro
2. **Backup**: Sempre faça download dos dados originais antes de modificações
3. **Filtros**: Use filtros múltiplos para análises complexas
4. **Visualização**: Experimente diferentes tipos de gráficos para insights variados

## 🎨 Personalização

Você pode personalizar a aparência editando o arquivo `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"
```

## 📧 Suporte

Para dúvidas ou problemas:
1. Verifique este README
2. Consulte a documentação do Streamlit
3. Revise os exemplos de uso acima

## 🔄 Atualizações Futuras

Possíveis melhorias:
- [ ] Suporte para arquivos CSV
- [ ] Exportação em múltiplos formatos
- [ ] Análise estatística avançada
- [ ] Machine Learning integrado
- [ ] Comparação entre múltiplos arquivos

## 📄 Licença

Projeto de código aberto para uso livre.

---

**Desenvolvido com ❤️ usando Python e Streamlit**