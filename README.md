# 🚀 Projeto: Manipulação de Arquivos ZIP com Python

Bem-vindo ao repositório deste projeto!

## 📖 Sobre o Projeto

Este projeto tem como objetivo demonstrar na prática como manipular arquivos `.zip` em Python usando a biblioteca nativa `zipfile`. Nele, você aprenderá a criar arquivos de texto gigantes, agrupá-los em arquivos ZIP normais e comprimidos, inspecionar o conteúdo dos arquivos ZIP e extrair os dados.

## 🛠️ Tecnologias Utilizadas

*   **Python 3.x**
*   Biblioteca Nativa: `zipfile` e `os` (Não é necessário instalar nenhuma dependência externa!)

## 📁 Arquivos do Projeto

O projeto é dividido em pequenos scripts para facilitar o aprendizado:

1.  **`criar_arquivos.py`**: Cria arquivos de texto pesados (`dados.txt` e `relatorio.txt`) para servirem de base de teste.
2.  **`agrupar_em_zip.py`**: Cria um arquivo ZIP padrão (`pacote_normal.zip`) sem compressão avançada.
3.  **`zip_comprimido.py`**: Cria um arquivo ZIP comprimido (`pacote_comprimido.zip`) para demonstrar a redução de tamanho.
4.  **`inspecionar_zip.py`**: Inspeciona os metadados do ZIP criado, comparando o tamanho original dos arquivos com o tamanho comprimido.
5.  **`extrair.py`**: Extrai o conteúdo do ZIP para uma pasta separada (`arquivos_extraidos`).

## ⚙️ Como Executar na Sua Máquina

Siga os passos simples abaixo para rodar o projeto localmente. Como estamos utilizando apenas bibliotecas nativas, você não precisa se preocupar com ambiente virtual ou ficheiro `requirements.txt`!

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
    cd NOME-DO-REPOSITORIO
    ```

2.  **Execute os scripts na ordem sugerida:**
    ```bash
    python criar_arquivos.py
    python zip_comprimido.py
    python extrair.py
    ```

## 📄 Licença

Este código é disponibilizado para fins educacionais. Você tem total liberdade para clonar, estudar e utilizar trechos nos seus próprios projetos e no seu portfólio. Bons estudos e muito sucesso!
