import streamlit as st
import numpy as np
import pandas as pd
from pandas import read_csv
from pandas.plotting import scatter_matrix
import seaborn as sns
from matplotlib import pyplot as plt

st.sidebar.title("Statistiques descriptives:")
menu = st.sidebar.selectbox("Navigation", ['Les données','Peek at the data','Statistiques','Corrélation','Visualisation','Rapport'])

st.markdown(
    """
    <div style='text-align:center'>
    <h1> Analyse des ventes - Beans & Pods </h1>
    <p style="color:green;">Statistiques descriptives des ventes de café</p>
    </div>
    """, unsafe_allow_html=True
)

chemin = 'BeansDataSet.csv'
data = read_csv(chemin)



if menu == 'Les données':
    st.header('Affichage des données')
    st.dataframe(data)

elif menu == 'Peek at the data':
    st.header('Peek at the data:')
    
    st.subheader('Les dimensions : ')
    st.write('Le nombre de lignes :', data.shape[0])
    st.write('Le nombre de colonnes :', data.shape[1])

    st.subheader('Les 5 premières lignes : ')
    st.dataframe(data.head())
    
    st.subheader('Les 5 dernières lignes : ')
    st.dataframe(data.tail())
    
    st.header('Les types des données :')
    st.write(data.dtypes)

   
    st.header('Distribution des canaux')
    count_channel = data.groupby('Channel').size()
    st.write(count_channel)

    figure, ax = plt.subplots()
    data['Channel'].value_counts().plot(kind='bar', ax=ax)
    ax.set_xlabel('Channel')
    ax.set_ylabel('Nombre')
    st.pyplot(figure)

    figure, ax = plt.subplots()
    data['Channel'].value_counts().plot(kind='pie', ax=ax)
    st.pyplot(figure)

   
    st.header('Distribution des régions')
    count_region = data.groupby('Region').size()
    st.write(count_region)

    figure, ax = plt.subplots()
    data['Region'].value_counts().plot(kind='bar', ax=ax)
    ax.set_xlabel('Region')
    ax.set_ylabel('Nombre')
    st.pyplot(figure)

elif menu == 'Statistiques':
    st.header('Statistiques descriptives')
    st.write(data.describe())

    st.header('La Moyenne :')
    st.write(data.mean(numeric_only=True))



elif menu == 'Corrélation':
    st.header('La corrélation de Pearson')

    corr = data.corr(numeric_only=True)

    figure, ax = plt.subplots(figsize=(10,8))
    sns.heatmap(
        corr,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
        ax=ax
    )

    ax.set_title("Matrice de corrélation")
    st.pyplot(figure)



elif menu == 'Visualisation':
    st.header('Techniques de visualisations :')

    st.subheader('Histogramme des variables :')
    data.hist(bins=20, figsize=(15,10), grid=True)
    st.pyplot(plt.gcf())

    st.subheader('Histogramme Arabica:')
    figure, ax = plt.subplots(figsize=(10,5))
    ax.hist(data['Arabica'], bins=20)
    st.pyplot(figure)

    st.subheader('Graphes de densités :')
    data.plot(kind='density', figsize=(15,10), subplots=True, sharex=False, sharey=False)
    st.pyplot(plt.gcf())
    
    st.subheader('Scatter Matrices :')
    scatter_matrix(data.select_dtypes(include="number"), figsize=(15,15))
    st.pyplot(plt.gcf())

   
    st.subheader('Les Pairplots :')

    pairplot = sns.pairplot(
        data,
        hue="Channel",
        diag_kind="hist"
    )

    st.pyplot(pairplot.figure)

    st.subheader('Les Boites à Moustaches :')
    data.plot(kind='box', figsize=(15,10), subplots=True)
    st.pyplot(plt.gcf())

    st.subheader('Ventes totales par canal :')
    ventes_canal = data.groupby('Channel').sum(numeric_only=True)
    st.write(ventes_canal)

    figure, ax = plt.subplots()
    ventes_canal.plot(kind='bar', ax=ax)
    st.pyplot(figure)

    st.subheader('Ventes totales par région :')
    ventes_region = data.groupby('Region').sum(numeric_only=True)
    st.write(ventes_region)

    figure, ax = plt.subplots()
    ventes_region.plot(kind='bar', ax=ax)
    st.pyplot(figure)

    
    st.subheader('Produits les plus vendus :')
    produits = data.drop(columns=['Channel','Region']).sum()
    st.write(produits.sort_values(ascending=False))

    figure, ax = plt.subplots()
    produits.sort_values(ascending=False).plot(kind='bar', ax=ax)
    st.pyplot(figure)



elif menu == 'Rapport':

    st.header("Rapport d'analyse - Beans & Pods")

    st.subheader("1. Introduction")
    st.write("""
    Ce rapport présente une analyse des ventes de Beans & Pods afin de mieux comprendre
    les tendances selon les produits, les régions et les canaux de vente. L'objectif est
    d'identifier des opportunités pour améliorer les performances et soutenir les
    futures campagnes marketing.
    """)

    st.subheader("2. Description du jeu de données")
    st.write("""
    Le dataset contient des transactions de ventes de différents produits de café.

    Variables principales :

    • Channel : canal de vente (Store ou Online)

    • Region : région du client (North, Central ou South)

    • Robusta et Arabica : ventes de grains de café

    • Espresso, Lungo, Latte et Cappuccino : ventes de capsules
    """)

    st.subheader("3. Analyse des données")
    st.write("""
    L'analyse statistique descriptive montre que les ventes varient selon les produits,
    les régions et les canaux de vente. Certains produits génèrent une part importante
    des ventes totales tandis que d'autres sont moins populaires.

    Les visualisations réalisées dans l'application permettent d'identifier les
    tendances principales et les différences entre les catégories de produits.
    """)

    st.subheader("4. Tendances observées")
    st.write("""
    L'exploration des données met en évidence plusieurs tendances :

    • certains produits dominent les ventes

    • certaines régions génèrent plus de ventes que d'autres

    • les ventes diffèrent entre les magasins physiques et la plateforme en ligne
    """)

    st.subheader("5. Recommandations")
    st.write("""
    Sur la base de l'analyse réalisée, plusieurs recommandations peuvent être proposées :

    - Investir davantage dans les produits les plus vendus
    - Cibler les régions les plus rentables pour les campagnes marketing
    - Développer davantage le marketing et la visibilité en ligne
    - Proposer des offres combinées ou des packs de produits (ex : Espresso + Latte)
    - Mettre en place des promotions pour les produits moins vendus
    - Analyser régulièrement les données afin d’adapter la stratégie commerciale
    """)

    st.subheader("6. Données supplémentaires à collecter")
    st.write("""
    Pour améliorer les analyses futures, l'entreprise pourrait collecter :

    - Informations sur les clients
    - Historique d'achat
    - Impact des promotions
    - Données saisonnières des ventes
    - Fréquence d'achat des clients
    """)

    st.subheader("7. Conclusion")
    st.write("""
    Cette analyse permet de mieux comprendre les performances des ventes de Beans & Pods.
    Les résultats peuvent aider l'entreprise à améliorer sa stratégie marketing et à
    prendre des décisions basées sur les données afin d'augmenter ses ventes.
    """)