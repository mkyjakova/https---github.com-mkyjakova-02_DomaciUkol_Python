import csv
#otevru soubor, delimiter je tab
with open('netflix_titles.tsv', encoding='utf-8') as file:
    data = csv.DictReader(file, delimiter="\t")
#vytvorim prazdny seznam     
    output_data = []

#kazdy radek je ted slovnik
    for row in data:
        new_row = {}                                                                 #vytvarim novy prazdny slovnik
        new_row['title'] = row['PRIMARYTITLE']                                       #pridam donho novy sloupec pod novym nazvem
        new_row['directors'] = row['DIRECTOR'].split(',') if row['DIRECTOR'] else [] #pridam donho novy sloupec pod novym nazvem a kdyz je prazdny, pridam jenom prazdny seznam   
        new_row['cast'] = row['CAST'].split(',') if row['CAST'] else []
        new_row['genres'] = row['GENRES'].split(',')if row['GENRES'] else []
        new_row['decade'] = (int(row['STARTYEAR']) // 10) * 10                        #stejne jak vys, ale jeste pretypuju na int, celociselne vydelim 10 a pak znova vynasobim

        output_data.append(new_row)                                                   #pridam novy upraveny radek do vysledneho seznamu slovniku a jde se na dalsi radek


#nasypu novy slovnik do noveho souboru
with open('hy_output_PY.json', mode='w', encoding='utf-8') as output_file:
    print(output_data, file=output_file)
    