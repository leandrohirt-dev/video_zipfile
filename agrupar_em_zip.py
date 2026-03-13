import zipfile

print("Criando arquivo ZIP normal")

with zipfile.ZipFile("pacote_normal.zip", "w") as zipf:
    zipf.write("dados.txt")
    zipf.write("relatorio.txt")

print("Arquivo ZIP normal criado!")