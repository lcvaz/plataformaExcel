import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO

# Configuração da página
st.set_page_config(
    page_title="Plataforma de Análise Excel",
    page_icon="📊",
    layout="wide"
)

# Título principal
st.title("📊 Plataforma de Tratamento e Análise de Arquivos Excel")
st.markdown("---")

# Função para carregar o arquivo
def load_excel(file):
    """Carrega arquivo Excel ou CSV e retorna DataFrame"""
    try:
        # Verificar extensão do arquivo
        file_extension = file.name.split('.')[-1].lower()
        
        if file_extension == 'csv':
            # Tentar diferentes encodings comuns
            encodings = ['utf-8', 'latin1', 'iso-8859-1', 'cp1252']
            df = None
            
            for encoding in encodings:
                try:
                    file.seek(0)  # Resetar ponteiro do arquivo
                    df = pd.read_csv(file, encoding=encoding)
                    st.info(f"✅ CSV carregado com encoding: {encoding}")
                    break
                except UnicodeDecodeError:
                    continue
            
            if df is None:
                st.error("Erro: Não foi possível detectar o encoding do CSV. Tente salvar o arquivo com encoding UTF-8.")
                return None
            
            return df
        else:
            # Carregar Excel
            df = pd.read_excel(file)
            return df
            
    except Exception as e:
        st.error(f"Erro ao carregar arquivo: {e}")
        return None

# Função para converter DataFrame para Excel
def to_excel(df):
    """Converte DataFrame para arquivo Excel em bytes"""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Dados')
    processed_data = output.getvalue()
    return processed_data

# Função para converter DataFrame para CSV
def to_csv(df):
    """Converte DataFrame para arquivo CSV em bytes"""
    return df.to_csv(index=False).encode('utf-8')

# Upload do arquivo
uploaded_file = st.file_uploader("📁 Faça upload do seu arquivo Excel ou CSV", type=['xlsx', 'xls', 'csv'])

if uploaded_file is not None:
    # Carregar dados
    df_original = load_excel(uploaded_file)
    
    if df_original is not None:
        # Criar cópia para manipulação
        if 'df_working' not in st.session_state:
            st.session_state.df_working = df_original.copy()
        
        df = st.session_state.df_working
        
        # Informações básicas
        st.success(f"✅ Arquivo carregado com sucesso! {len(df)} linhas e {len(df.columns)} colunas")
        
        # Criar abas
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "🔍 Visualizar Dados", 
            "🧹 Limpeza de Dados", 
            "🔎 Análise de Qualidade",
            "📈 Gráficos",
            "🔧 Filtros Personalizados"
        ])
        
        # TAB 1: VISUALIZAR DADOS
        with tab1:
            st.subheader("📋 Visualização dos Dados")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total de Linhas", len(df))
            with col2:
                st.metric("Total de Colunas", len(df.columns))
            with col3:
                st.metric("Memória Usada", f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
            
            st.dataframe(df, use_container_width=True, height=400)
            
            # Informações das colunas
            st.subheader("ℹ️ Informações das Colunas")
            info_df = pd.DataFrame({
                'Coluna': df.columns,
                'Tipo': df.dtypes.values,
                'Valores Únicos': [df[col].nunique() for col in df.columns],
                'Valores Nulos': [df[col].isnull().sum() for col in df.columns],
                'Percentual Nulos': [f"{(df[col].isnull().sum() / len(df) * 100):.2f}%" for col in df.columns]
            })
            st.dataframe(info_df, use_container_width=True)
        
        # TAB 2: LIMPEZA DE DADOS
        with tab2:
            st.subheader("🧹 Limpeza de Dados")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Remover Duplicadas")
                duplicadas_antes = df.duplicated().sum()
                st.info(f"Duplicadas encontradas: {duplicadas_antes}")
                
                if st.button("🗑️ Remover Duplicadas", key="remove_dup"):
                    df_limpo = df.drop_duplicates()
                    duplicadas_removidas = len(df) - len(df_limpo)
                    st.session_state.df_working = df_limpo
                    st.success(f"✅ {duplicadas_removidas} linhas duplicadas removidas!")
                    st.rerun()
            
            with col2:
                st.markdown("### Remover Linhas com Nulos")
                nulos_total = df.isnull().any(axis=1).sum()
                st.info(f"Linhas com valores nulos: {nulos_total}")
                
                opcao_nulos = st.radio(
                    "Escolha o método:",
                    ["Remover linhas com qualquer nulo", "Remover linhas com todos nulos"],
                    key="metodo_nulos"
                )
                
                if st.button("🗑️ Remover Nulos", key="remove_null"):
                    if "qualquer" in opcao_nulos:
                        df_limpo = df.dropna()
                    else:
                        df_limpo = df.dropna(how='all')
                    
                    linhas_removidas = len(df) - len(df_limpo)
                    st.session_state.df_working = df_limpo
                    st.success(f"✅ {linhas_removidas} linhas removidas!")
                    st.rerun()
            
            st.markdown("---")
            
            # Remover nulos por coluna específica
            st.markdown("### Remover Nulos de Colunas Específicas")
            colunas_selecionadas = st.multiselect(
                "Selecione as colunas para remover nulos:",
                df.columns.tolist(),
                key="cols_nulos"
            )
            
            if colunas_selecionadas and st.button("🗑️ Remover Nulos das Colunas Selecionadas"):
                df_limpo = df.dropna(subset=colunas_selecionadas)
                linhas_removidas = len(df) - len(df_limpo)
                st.session_state.df_working = df_limpo
                st.success(f"✅ {linhas_removidas} linhas removidas!")
                st.rerun()
            
            st.markdown("---")
            
            # Download dos dados limpos
            st.markdown("### 💾 Baixar Dados Limpos")
            
            col1, col2 = st.columns(2)
            
            with col1:
                excel_data = to_excel(df)
                st.download_button(
                    label="📥 Download Excel Limpo",
                    data=excel_data,
                    file_name="dados_limpos.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            
            with col2:
                csv_data = to_csv(df)
                st.download_button(
                    label="📥 Download CSV Limpo",
                    data=csv_data,
                    file_name="dados_limpos.csv",
                    mime="text/csv"
                )
            
            # Resetar dados
            if st.button("🔄 Resetar para Dados Originais"):
                st.session_state.df_working = df_original.copy()
                st.success("✅ Dados resetados para o original!")
                st.rerun()
        
        # TAB 3: ANÁLISE DE QUALIDADE
        with tab3:
            st.subheader("🔎 Análise de Qualidade dos Dados")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📊 Apenas Linhas com Nulos")
                linhas_nulas = df[df.isnull().any(axis=1)]
                st.info(f"Total de linhas com valores nulos: {len(linhas_nulas)}")
                
                if len(linhas_nulas) > 0:
                    st.dataframe(linhas_nulas, use_container_width=True, height=300)
                    
                    # Download linhas nulas
                    col_a, col_b = st.columns(2)
                    with col_a:
                        excel_nulas = to_excel(linhas_nulas)
                        st.download_button(
                            label="📥 Excel - Linhas com Nulos",
                            data=excel_nulas,
                            file_name="linhas_nulas.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            key="download_nulas_xlsx"
                        )
                    with col_b:
                        csv_nulas = to_csv(linhas_nulas)
                        st.download_button(
                            label="📥 CSV - Linhas com Nulos",
                            data=csv_nulas,
                            file_name="linhas_nulas.csv",
                            mime="text/csv",
                            key="download_nulas_csv"
                        )
                else:
                    st.success("✅ Nenhuma linha com valores nulos!")
            
            with col2:
                st.markdown("### 🔁 Apenas Linhas Duplicadas")
                linhas_duplicadas = df[df.duplicated(keep=False)]
                st.info(f"Total de linhas duplicadas: {len(linhas_duplicadas)}")
                
                if len(linhas_duplicadas) > 0:
                    st.dataframe(linhas_duplicadas, use_container_width=True, height=300)
                    
                    # Download linhas duplicadas
                    col_a, col_b = st.columns(2)
                    with col_a:
                        excel_dup = to_excel(linhas_duplicadas)
                        st.download_button(
                            label="📥 Excel - Linhas Duplicadas",
                            data=excel_dup,
                            file_name="linhas_duplicadas.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            key="download_dup_xlsx"
                        )
                    with col_b:
                        csv_dup = to_csv(linhas_duplicadas)
                        st.download_button(
                            label="📥 CSV - Linhas Duplicadas",
                            data=csv_dup,
                            file_name="linhas_duplicadas.csv",
                            mime="text/csv",
                            key="download_dup_csv"
                        )
                else:
                    st.success("✅ Nenhuma linha duplicada!")
            
            st.markdown("---")
            
            # Mapa de calor de nulos
            st.markdown("### 🗺️ Mapa de Valores Nulos por Coluna")
            nulos_por_coluna = df.isnull().sum()
            if nulos_por_coluna.sum() > 0:
                fig = px.bar(
                    x=nulos_por_coluna.index,
                    y=nulos_por_coluna.values,
                    labels={'x': 'Colunas', 'y': 'Quantidade de Nulos'},
                    title='Distribuição de Valores Nulos'
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.success("✅ Nenhum valor nulo encontrado no dataset!")
        
        # TAB 4: GRÁFICOS
        with tab4:
            st.subheader("📈 Geração de Gráficos")
            
            tipo_grafico = st.selectbox(
                "Selecione o tipo de gráfico:",
                [
                    "Gráfico de Barras",
                    "Gráfico de Linhas",
                    "Gráfico de Pizza",
                    "Gráfico de Dispersão",
                    "Histograma",
                    "Box Plot",
                    "Gráfico de Barras Horizontais",
                    "Heatmap de Correlação"
                ]
            )
            
            if tipo_grafico == "Gráfico de Barras":
                col1, col2 = st.columns(2)
                with col1:
                    x_col = st.selectbox("Coluna X (categorias):", df.columns, key="bar_x")
                with col2:
                    y_col = st.selectbox("Coluna Y (valores):", df.select_dtypes(include=['number']).columns, key="bar_y")
                
                if st.button("Gerar Gráfico de Barras"):
                    fig = px.bar(df, x=x_col, y=y_col, title=f"{y_col} por {x_col}")
                    st.plotly_chart(fig, use_container_width=True)
            
            elif tipo_grafico == "Gráfico de Linhas":
                col1, col2 = st.columns(2)
                with col1:
                    x_col = st.selectbox("Coluna X:", df.columns, key="line_x")
                with col2:
                    y_col = st.selectbox("Coluna Y:", df.select_dtypes(include=['number']).columns, key="line_y")
                
                if st.button("Gerar Gráfico de Linhas"):
                    fig = px.line(df, x=x_col, y=y_col, title=f"{y_col} ao longo de {x_col}")
                    st.plotly_chart(fig, use_container_width=True)
            
            elif tipo_grafico == "Gráfico de Pizza":
                col1, col2 = st.columns(2)
                with col1:
                    names_col = st.selectbox("Coluna de Categorias:", df.columns, key="pie_names")
                with col2:
                    values_col = st.selectbox("Coluna de Valores:", df.select_dtypes(include=['number']).columns, key="pie_values")
                
                if st.button("Gerar Gráfico de Pizza"):
                    fig = px.pie(df, names=names_col, values=values_col, title=f"Distribuição de {values_col}")
                    st.plotly_chart(fig, use_container_width=True)
            
            elif tipo_grafico == "Gráfico de Dispersão":
                col1, col2, col3 = st.columns(3)
                with col1:
                    x_col = st.selectbox("Coluna X:", df.select_dtypes(include=['number']).columns, key="scatter_x")
                with col2:
                    y_col = st.selectbox("Coluna Y:", df.select_dtypes(include=['number']).columns, key="scatter_y")
                with col3:
                    color_col = st.selectbox("Cor por (opcional):", ["Nenhum"] + df.columns.tolist(), key="scatter_color")
                
                if st.button("Gerar Gráfico de Dispersão"):
                    if color_col != "Nenhum":
                        fig = px.scatter(df, x=x_col, y=y_col, color=color_col, title=f"{y_col} vs {x_col}")
                    else:
                        fig = px.scatter(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
                    st.plotly_chart(fig, use_container_width=True)
            
            elif tipo_grafico == "Histograma":
                col = st.selectbox("Selecione a coluna:", df.select_dtypes(include=['number']).columns, key="hist_col")
                bins = st.slider("Número de bins:", 10, 100, 30)
                
                if st.button("Gerar Histograma"):
                    fig = px.histogram(df, x=col, nbins=bins, title=f"Distribuição de {col}")
                    st.plotly_chart(fig, use_container_width=True)
            
            elif tipo_grafico == "Box Plot":
                col1, col2 = st.columns(2)
                with col1:
                    y_col = st.selectbox("Coluna para análise:", df.select_dtypes(include=['number']).columns, key="box_y")
                with col2:
                    x_col = st.selectbox("Agrupar por (opcional):", ["Nenhum"] + df.columns.tolist(), key="box_x")
                
                if st.button("Gerar Box Plot"):
                    if x_col != "Nenhum":
                        fig = px.box(df, x=x_col, y=y_col, title=f"Box Plot de {y_col} por {x_col}")
                    else:
                        fig = px.box(df, y=y_col, title=f"Box Plot de {y_col}")
                    st.plotly_chart(fig, use_container_width=True)
            
            elif tipo_grafico == "Gráfico de Barras Horizontais":
                col1, col2 = st.columns(2)
                with col1:
                    y_col = st.selectbox("Coluna Y (categorias):", df.columns, key="barh_y")
                with col2:
                    x_col = st.selectbox("Coluna X (valores):", df.select_dtypes(include=['number']).columns, key="barh_x")
                
                if st.button("Gerar Gráfico de Barras Horizontais"):
                    fig = px.bar(df, y=y_col, x=x_col, orientation='h', title=f"{x_col} por {y_col}")
                    st.plotly_chart(fig, use_container_width=True)
            
            elif tipo_grafico == "Heatmap de Correlação":
                st.info("Este gráfico mostra a correlação entre colunas numéricas")
                
                if st.button("Gerar Heatmap de Correlação"):
                    numeric_df = df.select_dtypes(include=['number'])
                    if len(numeric_df.columns) > 1:
                        corr = numeric_df.corr()
                        fig = px.imshow(
                            corr,
                            labels=dict(color="Correlação"),
                            x=corr.columns,
                            y=corr.columns,
                            title="Matriz de Correlação",
                            color_continuous_scale="RdBu_r"
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.warning("⚠️ É necessário ter pelo menos 2 colunas numéricas!")
        
        # TAB 5: FILTROS PERSONALIZADOS
        with tab5:
            st.subheader("🔧 Filtros Personalizados")
            
            st.info("💡 Digite o nome ou número da coluna e os critérios de filtro")
            
            # Seleção de coluna
            metodo_selecao = st.radio(
                "Como deseja selecionar a coluna?",
                ["Por Nome", "Por Número (índice)"],
                horizontal=True
            )
            
            if metodo_selecao == "Por Nome":
                coluna_filtro = st.selectbox(
                    "Selecione a coluna:",
                    df.columns.tolist()
                )
            else:
                st.caption(f"Colunas disponíveis: {', '.join([f'{i}: {col}' for i, col in enumerate(df.columns)])}")
                numero_coluna = st.number_input(
                    "Digite o número da coluna:",
                    min_value=0,
                    max_value=len(df.columns)-1,
                    value=0
                )
                coluna_filtro = df.columns[numero_coluna]
                st.success(f"Coluna selecionada: {coluna_filtro}")
            
            # Tipo de filtro
            tipo_filtro = st.selectbox(
                "Tipo de filtro:",
                [
                    "Igual a",
                    "Diferente de",
                    "Contém texto",
                    "Não contém texto",
                    "Começa com",
                    "Termina com",
                    "Maior que",
                    "Menor que",
                    "Maior ou igual a",
                    "Menor ou igual a",
                    "Entre valores",
                    "Está na lista"
                ]
            )
            
            # Valor do filtro
            if tipo_filtro in ["Maior que", "Menor que", "Maior ou igual a", "Menor ou igual a"]:
                valor_filtro = st.number_input("Digite o valor:", value=0.0)
            elif tipo_filtro == "Entre valores":
                col1, col2 = st.columns(2)
                with col1:
                    valor_min = st.number_input("Valor mínimo:", value=0.0)
                with col2:
                    valor_max = st.number_input("Valor máximo:", value=100.0)
            elif tipo_filtro == "Está na lista":
                valores_lista = st.text_area(
                    "Digite os valores separados por vírgula:",
                    placeholder="valor1, valor2, valor3"
                )
            else:
                valor_filtro = st.text_input("Digite o valor:")
            
            # Aplicar filtro
            if st.button("🔍 Aplicar Filtro", type="primary"):
                try:
                    df_filtrado = df.copy()
                    
                    if tipo_filtro == "Igual a":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro] == valor_filtro]
                    elif tipo_filtro == "Diferente de":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro] != valor_filtro]
                    elif tipo_filtro == "Contém texto":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro].astype(str).str.contains(valor_filtro, case=False, na=False)]
                    elif tipo_filtro == "Não contém texto":
                        df_filtrado = df_filtrado[~df_filtrado[coluna_filtro].astype(str).str.contains(valor_filtro, case=False, na=False)]
                    elif tipo_filtro == "Começa com":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro].astype(str).str.startswith(valor_filtro, na=False)]
                    elif tipo_filtro == "Termina com":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro].astype(str).str.endswith(valor_filtro, na=False)]
                    elif tipo_filtro == "Maior que":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro] > valor_filtro]
                    elif tipo_filtro == "Menor que":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro] < valor_filtro]
                    elif tipo_filtro == "Maior ou igual a":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro] >= valor_filtro]
                    elif tipo_filtro == "Menor ou igual a":
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro] <= valor_filtro]
                    elif tipo_filtro == "Entre valores":
                        df_filtrado = df_filtrado[(df_filtrado[coluna_filtro] >= valor_min) & (df_filtrado[coluna_filtro] <= valor_max)]
                    elif tipo_filtro == "Está na lista":
                        lista_valores = [v.strip() for v in valores_lista.split(',')]
                        df_filtrado = df_filtrado[df_filtrado[coluna_filtro].isin(lista_valores)]
                    
                    st.success(f"✅ Filtro aplicado! {len(df_filtrado)} linhas encontradas de {len(df)} total")
                    
                    # Mostrar resultado
                    st.dataframe(df_filtrado, use_container_width=True, height=400)
                    
                    # Opções de ação
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        excel_filtrado = to_excel(df_filtrado)
                        st.download_button(
                            label="📥 Excel Filtrado",
                            data=excel_filtrado,
                            file_name="dados_filtrados.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                        )
                    
                    with col2:
                        csv_filtrado = to_csv(df_filtrado)
                        st.download_button(
                            label="📥 CSV Filtrado",
                            data=csv_filtrado,
                            file_name="dados_filtrados.csv",
                            mime="text/csv"
                        )
                    
                    with col3:
                        if st.button("✅ Manter Apenas Estes Dados"):
                            st.session_state.df_working = df_filtrado
                            st.success("Dados atualizados!")
                            st.rerun()
                    
                    with col4:
                        if st.button("🗑️ Remover Estes Dados"):
                            df_restante = df[~df.index.isin(df_filtrado.index)]
                            st.session_state.df_working = df_restante
                            st.success(f"{len(df_filtrado)} linhas removidas!")
                            st.rerun()
                
                except Exception as e:
                    st.error(f"❌ Erro ao aplicar filtro: {e}")
            
            st.markdown("---")
            
            # Filtros múltiplos
            st.markdown("### 🎯 Filtros Múltiplos Combinados")
            st.info("Adicione múltiplos filtros que serão aplicados em conjunto (AND)")
            
            num_filtros = st.number_input("Quantos filtros deseja adicionar?", min_value=1, max_value=5, value=1)
            
            filtros = []
            for i in range(num_filtros):
                st.markdown(f"**Filtro {i+1}**")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    col_f = st.selectbox(f"Coluna:", df.columns.tolist(), key=f"multi_col_{i}")
                with col2:
                    op_f = st.selectbox(
                        f"Operação:",
                        ["==", "!=", ">", "<", ">=", "<=", "contém"],
                        key=f"multi_op_{i}"
                    )
                with col3:
                    val_f = st.text_input(f"Valor:", key=f"multi_val_{i}")
                
                filtros.append((col_f, op_f, val_f))
            
            if st.button("🔍 Aplicar Filtros Múltiplos"):
                try:
                    df_multi = df.copy()
                    
                    for col_f, op_f, val_f in filtros:
                        if op_f == "==":
                            df_multi = df_multi[df_multi[col_f] == val_f]
                        elif op_f == "!=":
                            df_multi = df_multi[df_multi[col_f] != val_f]
                        elif op_f == ">":
                            df_multi = df_multi[df_multi[col_f] > float(val_f)]
                        elif op_f == "<":
                            df_multi = df_multi[df_multi[col_f] < float(val_f)]
                        elif op_f == ">=":
                            df_multi = df_multi[df_multi[col_f] >= float(val_f)]
                        elif op_f == "<=":
                            df_multi = df_multi[df_multi[col_f] <= float(val_f)]
                        elif op_f == "contém":
                            df_multi = df_multi[df_multi[col_f].astype(str).str.contains(val_f, case=False, na=False)]
                    
                    st.success(f"✅ {len(df_multi)} linhas encontradas!")
                    st.dataframe(df_multi, use_container_width=True)
                    
                    col_m1, col_m2 = st.columns(2)
                    
                    with col_m1:
                        excel_multi = to_excel(df_multi)
                        st.download_button(
                            label="📥 Excel - Resultado",
                            data=excel_multi,
                            file_name="filtros_multiplos.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            key="download_multi_xlsx"
                        )
                    
                    with col_m2:
                        csv_multi = to_csv(df_multi)
                        st.download_button(
                            label="📥 CSV - Resultado",
                            data=csv_multi,
                            file_name="filtros_multiplos.csv",
                            mime="text/csv",
                            key="download_multi_csv"
                        )
                
                except Exception as e:
                    st.error(f"❌ Erro: {e}")

else:
    st.info("👆 Por favor, faça upload de um arquivo Excel (.xlsx, .xls) ou CSV (.csv) para começar")
    
    # Instruções
    st.markdown("""
    ### 📖 Como usar a plataforma:
    
    1. **Upload**: Carregue seu arquivo Excel (.xlsx, .xls) ou CSV (.csv)
    2. **Visualizar**: Veja seus dados e informações das colunas
    3. **Limpar**: Remova duplicadas, nulos ou linhas específicas
    4. **Analisar**: Identifique problemas de qualidade nos dados
    5. **Gráficos**: Crie visualizações interativas
    6. **Filtrar**: Aplique filtros personalizados por nome ou número da coluna
    7. **Download**: Baixe os resultados em Excel ou CSV
    
    ### ✨ Funcionalidades:
    - ✅ Suporte para Excel e CSV
    - ✅ Limpeza de duplicadas
    - ✅ Remoção de valores nulos
    - ✅ Visualização de dados problemáticos
    - ✅ Múltiplos tipos de gráficos
    - ✅ Filtros flexíveis e personalizados
    - ✅ Download em Excel ou CSV
    - ✅ Detecção automática de encoding (CSV)
    """)

# Rodapé
st.markdown("---")
st.markdown("💡 **Dica**: Use os filtros personalizados para criar análises específicas do seu arquivo Excel!")