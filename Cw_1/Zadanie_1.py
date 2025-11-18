import arcpy
import os
import shutil

folder_path = r"C:\Users\abc\OneDrive\Dokumenty\Podst_prog_ap\Zadanie_1_Stare_shp"
folder_out = r"C:\Users\abc\OneDrive\Dokumenty\Podst_prog_ap\Zadanie_1_Nowe_shp"

year = "2025"

for file in os.listdir(folder_path):
    name, ext = os.path.splitext(file)
    new_file = name.replace('.', '_') + ext
    print(f'{folder_path}\\{file}', f'{folder_out}\\{new_file}')
    shutil.copy(f'{folder_path}\\{file}', f'{folder_out}\\{new_file}')

geobaza = r"C:\Users\abc\OneDrive\Dokumenty\ArcGis_nowy\zadanie1\zadanie1.gdb"

arcpy.env.workspace = geobaza

for file in os.listdir(folder_out):
    if '.shp' in file:
        name_in = f'{folder_out}\\{file}'
        print(name_in)
        
        original_name = file.split("__")[1][:-4]
        new_name_with_year = f"R{year}_{original_name}"
        
        print(new_name_with_year)
        
        arcpy.conversion.ExportFeatures(
            in_features=name_in,
            out_features=new_name_with_year,
        )

print("KONIEC")


