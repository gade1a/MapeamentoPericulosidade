import folium
import plotly.express as px
import pandas as pd
from branca.element import Template, MacroElement

# Dados
cidades_seguras = [
    {"nome": "Brusque", "rank": 1, "taxa": 1.43, "coords": (-27.0977, -48.9107)},
    {"nome": "Jaraguá do Sul", "rank": 2, "taxa": 1.80, "coords": (-26.4851, -49.0713)},
    {"nome": "Tubarão", "rank": 3, "taxa": 2.10, "coords": (-28.4713, -49.0144)},
    {"nome": "Blumenau", "rank": 4, "taxa": 2.50, "coords": (-26.9156, -49.0706)},
    {"nome": "Palhoça", "rank": 5, "taxa": 2.80, "coords": (-27.6455, -48.6677)},
    {"nome": "Criciúma", "rank": 6, "taxa": 3.00, "coords": (-28.6723, -49.3739)},
    {"nome": "Camboriú", "rank": 7, "taxa": 3.20, "coords": (-27.0244, -48.6503)},
    {"nome": "Joinville", "rank": 8, "taxa": 3.50, "coords": (-26.3045, -48.8487)},
    {"nome": "Lages", "rank": 9, "taxa": 3.70, "coords": (-27.8150, -50.3259)},
    {"nome": "Florianópolis", "rank": 10, "taxa": 4.00, "coords": (-27.5954, -48.5480)}
]

cidades_perigosas = [
    {"nome": "Joinville", "rank": 1, "taxa": 51, "coords": (-26.3045, -48.8487)},
    {"nome": "Florianópolis", "rank": 2, "taxa": 40, "coords": (-27.5954, -48.5480)},
    {"nome": "São José", "rank": 3, "taxa": 28, "coords": (-27.6136, -48.6366)},
    {"nome": "Blumenau", "rank": 4, "taxa": 23, "coords": (-26.9156, -49.0706)},
    {"nome": "Balneário Camboriú", "rank": 5, "taxa": 12, "coords": (-26.9926, -48.6350)},
    {"nome": "Itajaí", "rank": 6, "taxa": 11, "coords": (-26.9101, -48.6705)},
    {"nome": "Navegantes", "rank": 7, "taxa": 10, "coords": (-26.8982, -48.6546)},
    {"nome": "Chapecó", "rank": 8, "taxa": 9, "coords": (-27.1004, -52.6152)},
    {"nome": "Camboriú", "rank": 9, "taxa": 8, "coords": (-27.0244, -48.6503)},
    {"nome": "Palhoça", "rank": 10, "taxa": 7, "coords": (-27.6455, -48.6677)}
]

pontos_turisticos = [
    {"nome": "Beto Carrero World", "cidade": "Penha", "ocorrencia": "Furtos e estelionatos em alta temporada", "coords": (-26.7690, -48.6226)},
    {"nome": "Praia da Joaquina", "cidade": "Florianópolis", "ocorrencia": "Redução de furtos (-17%) e roubos (-22%) na temporada", "coords": (-27.6376, -48.4528)},
    {"nome": "Parque Unipraias", "cidade": "Balneário Camboriú", "ocorrencia": "Taxa de homicídios: 12,9 por 100 mil habitantes", "coords": (-26.9926, -48.6350)},
    {"nome": "Serra do Rio do Rastro", "cidade": "Lauro Müller", "ocorrencia": "Ocorrências ligadas a acidentes e segurança viária", "coords": (-28.3900, -49.5900)},
    {"nome": "Praia do Rosa", "cidade": "Imbituba", "ocorrencia": "Furtos ocasionais durante alta temporada", "coords": (-28.1267, -48.6667)},
    {"nome": "Praça de Esportes Mauricio Foitte", "cidade": "Campo Alegre", "ocorrencia": "Furtos e pequenos roubos", "coords": (-26.1935119, -49.2623351)}
]

# Criar mapa
mapa = folium.Map(location=[-27.5954, -48.5480], zoom_start=7)

def criar_popup(nome, info):
    return f"<div style='width:200px;'><h4>{nome}</h4>{info}</div>"

grupo_seguras = folium.FeatureGroup(name="Cidades Mais Seguras")
grupo_perigosas = folium.FeatureGroup(name="Cidades Mais Perigosas")
grupo_turismo = folium.FeatureGroup(name="Pontos Turísticos com Ocorrências")

# Adicionar marcadores
for cidade in cidades_seguras:
    info = f"Ranking: {cidade['rank']}<br>Taxa homicídios: {cidade['taxa']} por 100 mil"
    folium.Marker(location=cidade['coords'], popup=criar_popup(cidade['nome'], info), icon=folium.Icon(color='green')).add_to(grupo_seguras)

for cidade in cidades_perigosas:
    info = f"Ranking: {cidade['rank']}<br>Homicídios: {cidade['taxa']} casos"
    folium.Marker(location=cidade['coords'], popup=criar_popup(cidade['nome'], info), icon=folium.Icon(color='red')).add_to(grupo_perigosas)

for ponto in pontos_turisticos:
    info = f"Cidade: {ponto['cidade']}<br>Ocorrência: {ponto['ocorrencia']}"
    folium.Marker(location=ponto['coords'], popup=criar_popup(ponto['nome'], info), icon=folium.Icon(color='blue')).add_to(grupo_turismo)

mapa.add_child(grupo_seguras)
mapa.add_child(grupo_perigosas)
mapa.add_child(grupo_turismo)
folium.LayerControl().add_to(mapa)

# Gráfico integrado
df_turismo = pd.DataFrame(pontos_turisticos)
fig = px.bar(df_turismo, x="nome", y=df_turismo["ocorrencia"].apply(len), title="Complexidade das Ocorrências por Ponto Turístico")
fig_html = fig.to_html(include_plotlyjs='cdn')

html_template = f"""
<div style='position: fixed; bottom: 10px; right: 10px; width: 500px; height: 400px; background-color: white; overflow:auto; border:2px solid grey; z-index:9999;'>
<h4>Gráfico Comparativo</h4>
{fig_html}
<a href='dados_turisticos.csv' download>Exportar dados em CSV</a>
</div>
"""
macro = MacroElement()
macro._template = Template(html_template)
mapa.get_root().add_child(macro)

# Exportar CSV
df_turismo.to_csv("dados_turisticos.csv", index=False)

# Título e legenda
titulo_html = """
<div style='position: fixed; top: 10px; left: 50%; transform: translateX(-50%); background-color: white; padding: 10px; border: 2px solid grey; z-index:9999; font-size:18px; font-weight:bold;'>Ranking de Segurança - Santa Catarina</div>
"""
mapa.get_root().html.add_child(folium.Element(titulo_html))

legend_html = """
<div style='position: fixed; bottom: 20px; left: 20px; width: 280px; height: 130px; background-color: white; border:2px solid grey; z-index:9999; font-size:14px;'>
<b>Legenda:</b><br>
<i class='fa fa-map-marker' style='color:green'></i> Cidades Seguras<br>
<i class='fa fa-map-marker' style='color:red'></i> Cidades Perigosas<br>
<i class='fa fa-map-marker' style='color:blue'></i> Pontos Turísticos com Ocorrências
</div>
"""
mapa.get_root().html.add_child(folium.Element(legend_html))

# Salvar mapa
mapa.save("mapa_santa_catarina.html")

# Exibir mapa
import os
import webbrowser
mapa_path = os.path.abspath("mapa_santa_catarina.html")
webbrowser.open(f"file://{mapa_path}")
