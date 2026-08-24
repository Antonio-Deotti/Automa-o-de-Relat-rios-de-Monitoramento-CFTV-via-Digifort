# Automação de Relatórios de Monitoramento CFTV

## Objetivo

Este projeto automatiza a geração de relatórios diários de monitoramento de sistemas CFTV a partir de mosaicos de câmeras.

A aplicação realiza as seguintes etapas automaticamente:

* Lê uma lista de mosaicos a partir de uma planilha Excel.
* Pesquisa cada mosaico no software de monitoramento utilizando automação de interface.
* Captura screenshots dos mosaicos.
* Compara a imagem atual com um gabarito de referência.
* Utiliza Inteligência Artificial (Google Gemini) para identificar falhas nas câmeras.
* Gera documentos Word individuais contendo:

  * Imagem atual do mosaico;
  * Imagem de referência;
  * Diagnóstico automático.
* Converte os documentos para PDF.
* Realiza o merge de todos os PDFs em um único relatório final.

---

## Estrutura do Projeto

```text
Projeto/
│
├── app_sem_ia.py
├── comando_ia.py
├── template.docx
├── DBmosaicos.xlsx
├── .env
│
├── img_mosaicos/
├── gb_mosaicos/
├── docx_mosaicos/
├── pdf_mosaicos/
│
└── Relatorio.pdf
```

---

## Descrição das Pastas

| Pasta           | Finalidade                             |
| --------------- | -------------------------------------- |
| `img_mosaicos`  | Screenshots capturados automaticamente |
| `gb_mosaicos`   | Imagens de referência (gabaritos)      |
| `docx_mosaicos` | Documentos Word gerados                |
| `pdf_mosaicos`  | PDFs individuais gerados               |

---

## Arquivo Excel

O arquivo `DBmosaicos.xlsx` deve possuir, no mínimo, as colunas:

| conta | nome         |
| ----- | ------------ |
| 1001  | Condomínio A |
| 1002  | Condomínio B |

Exemplo:

```text
conta | nome
1001  | Residencial Alfa
1002  | Residencial Beta
```

---

## Configuração da API Gemini

Criar um arquivo `.env` na raiz do projeto:

```env
API_GEMINI_KEY=SUA_CHAVE_AQUI
```

---

## Instalação do Python

Instalar Python 3.11 ou superior:

https://www.python.org/downloads/

Durante a instalação, marcar:

```text
Add Python to PATH
```

---

## Instalação das Bibliotecas

Instalação individual:

```bash
pip install python-docx
pip install docx2pdf
pip install pypdf
pip install google-genai
pip install python-dotenv
pip install pandas
pip install openpyxl
pip install pyautogui
```

Instalação completa:

```bash
pip install python-docx docx2pdf pypdf google-genai python-dotenv pandas openpyxl pyautogui
```

---

## Configuração para Outro Computador

O projeto utiliza caminhos relativos, portanto não é necessário alterar caminhos de pastas como:

```text
C:\Users\Usuario\Desktop\...
```

Basta manter a estrutura das pastas do projeto.

Entretanto, é necessário ajustar as coordenadas utilizadas pelo `PyAutoGUI`, pois elas dependem da resolução do monitor e da posição das janelas.

Exemplo:

```python
gui.click(x=1739, y=299)

gui.doubleClick(x=1737, y=371)
```

Para descobrir novas coordenadas:

```python
import pyautogui

while True:
    print(pyautogui.position())
```

---

## Dependências Externas

Para conversão DOCX → PDF é necessário:

* Microsoft Word instalado no computador.

A biblioteca `docx2pdf` utiliza o Word para realizar a conversão.

---

## Execução

Criar um arquivo `executar.bat`:

```bat
cd /d "%~dp0"

python app_sem_ia.py

pause
```

Executar:

```text
executar.bat
```

---

## Fluxo da Aplicação

```text
Excel
   ↓
PyAutoGUI
   ↓
Screenshot
   ↓
Gemini IA
   ↓
Word
   ↓
PDF
   ↓
Merge
   ↓
Relatorio.pdf
```

---

## Bibliotecas Utilizadas

| Biblioteca      | Função                                    |
| --------------- | ----------------------------------------- |
| `python-docx`   | Manipulação de documentos Word            |
| `docx2pdf`      | Conversão DOCX → PDF                      |
| `pypdf`         | Merge de PDFs                             |
| `google-genai`  | Integração com Gemini                     |
| `python-dotenv` | Leitura de variáveis do `.env`            |
| `pandas`        | Leitura de planilhas                      |
| `openpyxl`      | Manipulação de arquivos Excel             |
| `pyautogui`     | Automação de mouse, teclado e screenshots |
| `json`          | Tratamento de respostas estruturadas      |
| `base64`        | Conversão de imagens para envio à IA      |
| `os`            | Manipulação de arquivos e diretórios      |
| `time`          | Controle de temporização                  |

---

## Observações

* A automação depende da interface gráfica do software de monitoramento.
* Mudanças de resolução, escala do Windows ou layout do software podem exigir ajustes nas coordenadas.
* A análise por IA pode gerar falsos positivos e deve ser validada operacionalmente.
* Recomenda-se utilizar ambiente virtual (`venv`) para instalação das dependências.
