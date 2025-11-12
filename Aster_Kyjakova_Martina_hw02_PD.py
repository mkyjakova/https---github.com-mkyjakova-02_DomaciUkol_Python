import pandas as pd

#vytvorim dataframe prectenim .tsv souboru, separator je tabulator
df_original = pd.read_csv('netflix_titles.tsv', sep='\t', encoding='utf-8')

#vyberu jenom pozadovane sloupce    
df_selected = df_original[['PRIMARYTITLE', 'DIRECTOR', 'CAST', 'GENRES', 'STARTYEAR']]

#sloupce prejmenuju
df_renamed = df_selected.rename(columns={'PRIMARYTITLE': "title", 'DIRECTOR': "directors",'CAST' : "cast", 'GENRES': "genres", 'STARTYEAR':"decade" }) 

#spocitam dekadu ze sloupce STARTYEAR: pro jistotu pretypuju na cislo, pouziju celociselne deleni a nasobeni (nebo posledni cislici nahradim nulou :D ?)
df_renamed.decade = (pd.to_numeric(df_renamed.decade) // 10) * 10

#zmenim pozadovane sloupce ze stringu na seznamy-split podle carky, NAN hodnoty nahradim prazdnym retezcem
#potom pripadny prazdny retezec nahradim prazdnym seznamem
for column in ['directors', 'cast', 'genres']:
    df_renamed[column] = df_renamed[column].fillna('').str.split(',')
    df_renamed[column] = df_renamed[column].replace([''], [[]])

#ulozim do jsonu
df_renamed.to_json('HW02_output_PD.json', orient='records')
