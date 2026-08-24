from docx import Document
from docx.shared import Cm
from docx2pdf import convert
from pypdf import PdfWriter
from google import genai
import base64
from comando_ia import prompt_ia_flash_lite
from dotenv import load_dotenv
import pandas as pd
import pyautogui as gui
import time
import os
import json

load_dotenv()

def imagem_base64(caminho):
    with open (caminho, "rb") as arquivo:
        return base64.b64encode(arquivo.read()).decode("utf-8")

client = genai.Client(api_key=os.getenv("API_GEMINI_KEY"))

gui.PAUSE = 1

print("Automação inciada... aguarde")

dados_mosaicos = pd.read_excel("DBmosaicos.xlsx")

time.sleep(2)

for linha in dados_mosaicos.index:
    template = Document("template.docx")
    conta = dados_mosaicos.loc[linha, "conta"]
    nome_condominio = dados_mosaicos.loc[linha, "nome"]
    print(conta, nome_condominio)
    gui.click(x=1739, y=299)
    gui.hotkey('ctrl', 'a')
    gui.write(nome_condominio)
    gui.doubleClick(x=1737, y=371)
    time.sleep(10)
    gui.screenshot(rf"img_mosaicos\{nome_condominio}.png")

    paragrafo_mosaico = template.add_paragraph()
    paragrafo_mosaico.add_run(f'Mosaico - {nome_condominio}').bold = True

    imagem_mosaico = template.add_paragraph()
    imagem_mosaico.add_run().add_picture(rf"img_mosaicos\{nome_condominio}.png", height=Cm(6))

    paragrafo_gabarito = template.add_paragraph()
    paragrafo_gabarito.add_run(f'Gabarito - {nome_condominio}').bold = True

    imagem_gabarito = template.add_paragraph()
    imagem_gabarito.add_run().add_picture(rf"gb_mosaicos\{conta} - {nome_condominio}.png", height=Cm(6))

    paragrafo_analise = template.add_paragraph()
    paragrafo_analise.add_run('Analise automática:').bold = True

    #ANALISE DA IA

    mosaico_atual = imagem_base64(rf"img_mosaicos\{nome_condominio}.png")
    mosaico_gabarito = imagem_base64(rf"gb_mosaicos\{conta} - {nome_condominio}.png")


    client = genai.Client(api_key=os.getenv("API_GEMINI_KEY"))

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=[
            {"type": "text", "text": prompt_ia_flash_lite},
            {
                "type": "image",
                "data": mosaico_atual,
                "mime_type": "image/jpeg"
            },
            {
                "type": "image",
                "data": mosaico_gabarito,
                "mime_type": "image/jpeg"
            }
        ],
        response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": {
            "type": "object",
            "properties": {
                "falha_encontrada": {
                    "type": "boolean"
                },
                "quantidade_falhas": {
                    "type": "integer"
                },
                "cameras_com_falha": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "linha": {"type": "integer"},
                            "coluna": {"type": "integer"},
                            "tipo": {"type": "string"},
                            "descricao": {"type": "string"},
                            "confianca": {"type": "string"}
                        },
                        "required": [
                            "linha",
                            "coluna",
                            "tipo",
                            "descricao",
                            "confianca"
                        ]
                    }
                }
            },
            "required": [
                "falha_encontrada",
                "quantidade_falhas",
                "cameras_com_falha"
            ]
        }
    }
    )

    resultado = json.loads(interaction.output_text)

    if resultado["falha_encontrada"]:

        template.add_paragraph(f"Falhas encontradas:{resultado['quantidade_falhas']}")

        for camera in resultado["cameras_com_falha"]:
            template.add_paragraph(f"Camera: Linha {camera['linha']} - " f"Coluna {camera['coluna']} - " f"{camera['tipo']}")
            template.add_paragraph(f"Descrição: {camera['descricao']}")
            template.add_paragraph(f"Confiança: {camera['confianca']}")

    else:
        template.add_paragraph("Nenhuma falha encontradada")

    #FIM DA INTEGRAÇÃO COM A ia


    template.save(rf"docx_mosaicos\{nome_condominio}.docx")
    convert(rf"docx_mosaicos\{nome_condominio}.docx", rf"pdf_mosaicos\{conta} - {nome_condominio}.pdf")

merger = PdfWriter()

pasta_pdf = r"pdf_mosaicos"
pasta_pdf_final = r"."
pdf_final = "Relatorio.pdf"

arquivos = sorted(os.listdir(pasta_pdf))

for arquivo in arquivos:
    if arquivo.lower().endswith(".pdf") and arquivo != pdf_final:
        caminho_pdf = os.path.join(pasta_pdf, arquivo)
        print(f"Adicionando: {caminho_pdf}")
        merger.append(caminho_pdf)

caminho_final = os.path.join(pasta_pdf_final, pdf_final)

merger.write(caminho_final)
merger.close()

print(f"PDF criado com sucesso em: {caminho_final}")