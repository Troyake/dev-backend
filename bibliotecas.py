# from translate import Translator

# text = input("Digite o texto a ser traduzido: ")
# translator = Translator(from_lang="en", to_lang="pt")
# result = translator.translate(text)
# print(result)

import PyPDF2
from PyPDF2.errors import PdfReadError

def ler_pdf(caminho_arquivo):
    texto_primera_pagina = None  # Inicializa a variável
    try:
        with open(caminho_arquivo, 'rb') as arquivo_pdf:
            pdf = PyPDF2.PdfReader(arquivo_pdf)
            texto_primera_pagina = pdf.pages[0].extract_text()
            return texto_primera_pagina
        
    except FileNotFoundError:
        print("Arquivo não encontrado")
        return None
    except PdfReadError:
        print("Erro ao ler arquivo .pdf")
        return None
    
caminho_arquivo = 'lorem-ipsum.pdf'
conteudo = ler_pdf(caminho_arquivo)

if conteudo:
    print(conteudo)
