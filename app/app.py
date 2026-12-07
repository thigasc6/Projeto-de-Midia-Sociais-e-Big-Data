import pandas as pd
import streamlit as st 
import matplotlib.pyplot as plt
import seaborn as sn

queries = ('hive/queries')

@st.cache_data
def ler_consulta(nome_arquivos):
    df = pd.read_csv(f'{queries}/{nome_arquivos}')
    return df


df_limite = ler_consulta('consulta_01_limite_coleta.csv')

total = df_limite['total_videos_com_comentarios'].iloc[0]
no_limite = df_limite['videos_com_limite_maximo'].iloc[0]
percentual = df_limite['percentual_com_limite'].iloc[0]

st.header('Vídeos que atingiram o limite da coleta')
col1, col2, col3 = st.columns(3)
col1.metric('Total de Videos', total)
col2.metric('Limite Maximo', no_limite)
col3.metric('Percentual', f'{percentual}%')
st.text('Mais de um quarto dos vídeos alcançou o limite de coleta, indicando que parte da amostra pode não representar o volume total de comentários desses vídeos.')

abaixo_limite = total - no_limite
lista_textos = ['Atingiram o Limite (15)', 'Abaixo do limite']
valores = [no_limite, abaixo_limite]

fig, ax = plt.subplots() 
fig.patch.set_alpha(0)
ax.pie(valores, labels= lista_textos, autopct='%1.1f%%',textprops={'color': 'white'})
st.pyplot(fig)

st.divider()

st.header('Distribuição de comentários por vídeo')
df_distribuicao = ler_consulta('consulta_02_distribuicao_comentarios.csv').sort_values('total_comentarios')

fig2, ax2 = plt.subplots()
fig2.patch.set_alpha(0)
ax2.patch.set_alpha(0)
ax2.bar(df_distribuicao['total_comentarios'], df_distribuicao['quantidade_videos'])
ax2.set_xlabel('Quantidade de comentários', color='white')
ax2.set_ylabel('Quantidade de vídeos', color='white')
ax2.tick_params(colors='white')
for borda in ax2.spines.values():
    borda.set_color('white')
st.pyplot(fig2)
st.text('De 53 vídeos (48,62%) apresentaram de 1 a 3 comentários coletados, enquanto 30 vídeos (27,52%) atingiram o limite de 15.')

st.divider()

st.header('Comprimento dos comentários')
df_comprimento = ler_consulta('consulta_03_comprimento_comentarios.csv')

fig3, ax3 = plt.subplots()
fig3.patch.set_alpha(0)
ax3.patch.set_alpha(0)
ax3.barh(df_comprimento['faixa_comprimento'], df_comprimento['quantidade_comentarios'])
ax3.set_xlabel('Quantidade de comentários', color='white')
ax3.invert_yaxis()
ax3.tick_params(colors='white')
for borda in ax3.spines.values():
    borda.set_color('white')
st.pyplot(fig3)

st.text('De 82,27% dos comentários possuem até 150 caracteres, indicando predominância de interações textuais breves.')

st.divider()

st.header('Menções a consultoria e cursos por vídeo')
df_mencoes = ler_consulta('consulta_04_mencoes_comerciais.csv')

qtd_videos = len(df_mencoes)
men_consultoria = df_mencoes.mencoes_consultoria.sum()
men_curso = df_mencoes.mencoes_curso.sum()

caixa1, caixa2, caixa3 = st.columns(3)
caixa1.metric('Quantidade de Videos', qtd_videos)
caixa2.metric('Menções a Mentoria', men_consultoria)
caixa3.metric('Menções a Cueso', men_curso)

st.dataframe(df_mencoes[['titulo', 'canal', 'mencoes_consultoria', 'mencoes_curso', 'total_comentarios_comerciais']], hide_index=True)
st.text('11 vídeos apresentaram pelo menos uma menção. Foram identificadas 16 ocorrências de comentários contendo "consultoria" e 12 contendo "curso".\nAs menções indicam a presença de assuntos relacionados a serviços de consultoria e capacitação nas interações do público')

st.divider()

st.header('Palavras mais recorrentes nos comentários')
df_palavras = ler_consulta('consulta_05_palavras_frequentes.csv')

top_n = st.slider('Quantidade de palavras no ranking', min_value=5, max_value=len(df_palavras), value=15)
df_top_palavras = df_palavras.head(top_n)

fig5, ax5 = plt.subplots(figsize=(8, 6))
fig5.patch.set_alpha(0)
ax5.patch.set_alpha(0)

ax5.barh(df_top_palavras['palavra'], df_top_palavras['frequencia'])
ax5.invert_yaxis()
ax5.set_xlabel('Frequência', color='white')
ax5.tick_params(colors='white')

for borda in ax5.spines.values():
    borda.set_color('white')

st.pyplot(fig5)

st.write(
    'Além de termos comuns da fala cotidiana, destacam-se palavras ligadas diretamente '
    'ao tema financeiro e tributário, como "imposto", "governo", "dinheiro", "lucro" e "mercado".'
)
