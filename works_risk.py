import streamlit as st
import pandas as pd
import numpy as np
import altair as alt

st.set_page_config(layout="wide", page_title="Análise de Impacto da IA por Cargo")


@st.cache_data
def carregar_dados(caminho):
    try:
        df = pd.read_csv(caminho)

        df['Monthly_Salary_USD'] = df['Average_Salary'] / 12

        job_translation_map = {
            'Security Guard': 'Guarda de Segurança',
            'Research Scientist': 'Cientista Pesquisador',
            'Construction Worker': 'Trabalhador da Construção',
            'Software Engineer': 'Engenheiro de Software',
            'Financial Analyst': 'Analista Financeiro',
            'AI Engineer': 'Engenheiro de IA',
            'Mechanic': 'Mecânico',
            'Teacher': 'Professor(a)',
            'HR Specialist': 'Especialista em RH',
            'Customer Support': 'Suporte ao Cliente',
            'UX Researcher': 'Pesquisador de UX',
            'Lawyer': 'Advogado(a)',
            'Data Scientist': 'Cientista de Dados',
            'Graphic Designer': 'Designer Gráfico',
            'Retail Worker': 'Trabalhador de Varejo',
            'Doctor': 'Médico(a)',
            'Truck Driver': 'Motorista de Caminhão',
            'Chef': 'Chef de Cozinha',
            'Nurse': 'Enfermeiro(a)',
            'Marketing Manager': 'Gerente de Marketing'
        }

        education_translation_map = {
            "High School": "Ensino Médio",
            "Bachelor's": "Bacharelado",
            "Master's": "Mestrado",
            "PhD": "Doutorado"
        }

        grupo_map = {
            'Cientista Pesquisador': 'Inovação & Dados',
            'Engenheiro de Software': 'Inovação & Dados',
            'Engenheiro de IA': 'Inovação & Dados',
            'Cientista de Dados': 'Inovação & Dados',
            'Designer Gráfico': 'Inovação & Dados',
            'Pesquisador de UX': 'Inovação & Dados',
            'Gerente de Marketing': 'Estratégia & Suporte',
            'Analista Financieiro': 'Estratégia & Suporte',
            'Suporte ao Cliente': 'Estratégia & Suporte',
            'Especialista em RH': 'Estratégia & Suporte',
            'Professor(a)': 'Estratégia & Suporte',
            'Advogado(a)': 'Estratégia & Suporte',
            'Motorista de Caminhão': 'Operações Essenciais',
            'Chef de Cozinha': 'Operações Essenciais',
            'Mecânico': 'Operações Essenciais',
            'Trabalhador da Construção': 'Operações Essenciais',
            'Guarda de Segurança': 'Operações Essenciais',
            'Trabalhador de Varejo': 'Operações Essenciais',
            'Enfermeiro(a)': 'Saúde & Cuidado',
            'Médico(a)': 'Saúde & Cuidado'
        }

        df['Job_Title'] = df['Job_Title'].map(job_translation_map)
        df['Education_Level'] = df['Education_Level'].map(education_translation_map)
        df['Grupo'] = df['Job_Title'].map(grupo_map)

        def calcular_moda(x):
            return x.mode()[0] if not x.mode().empty else np.nan

        df_grupos = df.groupby('Grupo').agg(
            AI_Exposure_Index_Group=('AI_Exposure_Index', 'mean'),
            Tech_Growth_Factor_Group=('Tech_Growth_Factor', 'mean'),
            Risk_Category_Group=('Risk_Category', calcular_moda),
            Automation_Probability_Group=('Automation_Probability_2030', 'mean')
        ).reset_index()

        df = df.merge(df_grupos, on='Grupo', how='left')

        return df, df_grupos
    except FileNotFoundError:
        st.error(f"Erro: O arquivo não foi encontrado no caminho: {caminho}")
        return pd.DataFrame(), pd.DataFrame()


NOME_ARQUIVO = "AI_Impact_on_Jobs_2030.csv"

df, df_grupos = carregar_dados(NOME_ARQUIVO)

if df.empty:
    st.stop()

st.title("🤖 Impacto da IA em Cargos Profissionais")
st.markdown("Feito por: Bruno Carvalho")
st.markdown("Fonte dos dados: Kaggle | Khushi Yadav")

col_filtro1, col_filtro2 = st.columns(2)

with col_filtro1:
    job_titles_pt = df['Job_Title'].unique()
    titulo_selecionado = st.selectbox(
        "1. Escolha o Cargo:",
        options=job_titles_pt,
        index=0
    )

df_opcoes_educacao = df[df['Job_Title'] == titulo_selecionado]
opcoes_educacao = df_opcoes_educacao['Education_Level'].unique()

with col_filtro2:
    default_index = 0 if opcoes_educacao.size > 0 else 0
    nivel_educacao_selecionado = st.selectbox(
        "2. Nível de Educação:",
        options=opcoes_educacao,
        index=default_index
    )

try:
    dados_cargo_final = df.query(
        "Job_Title == @titulo_selecionado and Education_Level == @nivel_educacao_selecionado"
    ).iloc[0]
except IndexError:
    st.error("Erro: Combinação de Cargo e Nível de Educação não encontrada nos dados.")
    st.stop()

grupo_selecionado = dados_cargo_final['Grupo']
st.subheader(f"Indicadores para: **{titulo_selecionado}** | Grupo: **{grupo_selecionado}** 🎓")

col_ind1, col_grp1, col_ind2, col_grp2, col_ind3, col_grp3 = st.columns([2, 0.8, 2, 0.8, 2, 0.8])

cards_data_individual = {
    "Índice de Exposição à IA": (f"{dados_cargo_final['AI_Exposure_Index']:.2f}", "💡"),
    "Fator de Crescimento Tech": (f"{dados_cargo_final['Tech_Growth_Factor']:.2f}", "🚀"),
    "Categoria de Risco (2030)": (dados_cargo_final['Risk_Category'], "⚠️"),
}

cards_data_grupo = {
    "Índice de Exposição à IA": (f"{dados_cargo_final['AI_Exposure_Index_Group']:.2f}", "💡"),
    "Fator de Crescimento Tech": (f"{dados_cargo_final['Tech_Growth_Factor_Group']:.2f}", "🚀"),
    "Categoria de Risco (2030)": (dados_cargo_final['Risk_Category_Group'], "⚠️"),
}

cols_individual = [col_ind1, col_ind2, col_ind3]
cols_grupo = [col_grp1, col_grp2, col_grp3]

keys = list(cards_data_individual.keys())

for i, key in enumerate(keys):
    with cols_individual[i]:
        valor_ind, emoji = cards_data_individual[key]
        with st.container(border=True):
            st.metric(label=f"{emoji} {key}", value=valor_ind)

    with cols_grupo[i]:
        valor_grp, _ = cards_data_grupo[key]
        with st.container(border=True):
            st.caption("Média do Grupo")
            st.markdown(f"**{valor_grp}**", unsafe_allow_html=True)

st.divider()
st.subheader("Detalhes e Métricas Adicionais")

salario_mensal_usd_formatado = f"US$ {dados_cargo_final['Monthly_Salary_USD']:.2f}"

st.info(
    f"**Probabilidade de Automação (2030):** {dados_cargo_final['Automation_Probability_2030']:.1%} "
    f"| **Salário Mensal Estimado:** {salario_mensal_usd_formatado}"
)

st.divider()
st.header("📈 Análise de Impacto por Grupo")

st.subheader("Probabilidade Média de Automação (2030) por Grupo")
st.markdown("Compare o risco médio de automação entre os grupos.")

chart = alt.Chart(df_grupos).mark_bar().encode(
    # AQUI ESTÁ A MUDANÇA: 'labels=False' para remover os nomes dos grupos do eixo X
    x=alt.X('Grupo', title='Grupo', sort='-y', axis=alt.Axis(labels=False)),
    y=alt.Y('Automation_Probability_Group', title='Probabilidade Média de Automação', axis=alt.Axis(format='.1%')),
    color='Grupo',
    tooltip=[
        alt.Tooltip('Grupo', title='Grupo'),
        alt.Tooltip('Automation_Probability_Group', title='Probabilidade Média', format='.2%')
    ]
).properties(
    title='Risco de Automação Média por Setor'
).interactive()

st.altair_chart(chart, use_container_width=True)

st.markdown("---")
st.subheader("📋 Cargos por Grupo de Atuação")
st.markdown("Lista completa de profissões incluídas em cada grupo para fins desta análise.")

grupos_e_cargos = df[['Grupo', 'Job_Title']].drop_duplicates().sort_values(by='Grupo')

grupos_unicos = grupos_e_cargos['Grupo'].dropna().unique()

for grupo in grupos_unicos:
    cargos_do_grupo = grupos_e_cargos[grupos_e_cargos['Grupo'] == grupo]['Job_Title']

    tabela_display = pd.DataFrame(cargos_do_grupo.rename('Cargo'))

    st.subheader(f"➡️ {grupo}")
    st.dataframe(tabela_display, use_container_width=True, hide_index=True)

st.stop()