import zipfile

print("Analisando o tamanho do ZIP")

with zipfile.ZipFile("pacote_comprimido.zip", "r") as zipf:
    print(f"Arquivos encontrados: {zipf.namelist()}")

    info = zipf.getinfo("relatorio.txt")
    print(f"Tamanho original do relatório: {info.file_size} bytes")
    print(f"Tamanho após compressão do relatório: {info.compress_size} bytes")