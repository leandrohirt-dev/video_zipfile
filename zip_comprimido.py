import zipfile

print("Criando arquivo ZIP comprimido")

with zipfile.ZipFile("pacote_comprimido.zip", "w", compression=zipfile.ZIP_DEFLATED) as zipf:
    zipf.write("dados.txt")
    zipf.write("relatorio.txt")

print("Arquivo ZIP comprimido criado!")