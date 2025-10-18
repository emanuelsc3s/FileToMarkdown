# Conversor de Documentos para Markdown

Este projeto utiliza a biblioteca [MarkItDown](https://github.com/microsoft/markitdown) da Microsoft para converter documentos do SysOEE para formato Markdown.

## Sobre o MarkItDown

MarkItDown é uma ferramenta Python leve desenvolvida pela Microsoft para converter vários tipos de arquivos para Markdown, ideal para uso com LLMs e pipelines de análise de texto.

### Formatos Suportados

- **Microsoft Office**: .docx, .pptx, .ppt, .xlsx, .xls
- **PDF**: .pdf
- **Imagens**: .jpg, .jpeg, .png, .gif, .bmp, .tiff (com OCR)
- **Áudio**: .mp3, .wav (com reconhecimento de fala)
- **HTML/Textos**: .html, .htm, .txt
- **E mais**: .csv, .json, .xml, .zip, .epub, .msg, .eml

## Pré-requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)

## Instalação

### 1. Instalar as dependências

```bash
cd /home/emanuel/SysOEE/markitdown
pip install -r requirements.txt
```

**Nota**: A instalação do `markitdown[all]` pode levar alguns minutos, pois inclui várias dependências para processamento de diferentes formatos de arquivo.

### 2. Verificar a instalação

```bash
python -c "from markitdown import MarkItDown; print('MarkItDown instalado com sucesso!')"
```

## Dependências opcionais e instalação seletiva

O MarkItDown organiza dependências opcionais por grupos de recursos. Por padrão, este projeto instala `markitdown[all]`, o que habilita todos os formatos suportados. Em ambientes com restrição de espaço/tempo de build, você pode instalar apenas o necessário.

### Instalação seletiva (exemplos)

```bash
# Apenas PDF, Word (DOCX) e PowerPoint (PPTX)
pip install 'markitdown[pdf, docx, pptx]'

# PDF + Excel (XLSX)
pip install 'markitdown[pdf, xlsx]'

# Mensagens do Outlook (MSG/EML)
pip install 'markitdown[outlook]'

# Áudio (WAV/MP3) com transcrição
pip install 'markitdown[audio-transcription]'

# Transcrições de vídeos do YouTube
pip install 'markitdown[youtube-transcription]'

# Azure Document Intelligence (recurso opcional da Microsoft)
pip install 'markitdown[az-doc-intel]'
```

### Grupos de dependências disponíveis

- `[all]` — instala todas as dependências opcionais
- `[pptx]` — PowerPoint (arquivos PPTX)
- `[docx]` — Word (arquivos DOCX)
- `[xlsx]` — Excel (arquivos XLSX)
- `[xls]` — Excel antigo (arquivos XLS)
- `[pdf]` — Arquivos PDF
- `[outlook]` — Mensagens do Outlook (arquivos MSG e EML)
- `[az-doc-intel]` — Azure Document Intelligence (leitura avançada de PDFs/Imagens)
- `[audio-transcription]` — Transcrição de áudio (WAV/MP3)
- `[youtube-transcription]` — Transcrição de vídeos do YouTube

Para a lista mais atualizada, consulte a seção “Optional Dependencies” no repositório oficial do MarkItDown.

### Quando usar `markitdown[all]` vs instalação seletiva

Use `markitdown[all]` quando:
- Você quer evitar erros por falta de extras
- Precisa processar muitos formatos ou não sabe quais virão
- O ambiente não tem restrições de espaço/tempo de build

Prefira instalação seletiva quando:
- Precisa de builds rápidas e imagens/ambientes enxutos
- Só vai processar um subconjunto de formatos (ex.: `.pdf`, `.docx`, `.pptx`)
- Está empacotando em containers com foco em tamanho reduzido

## Uso

### Conversão em Lote

Para converter todos os documentos da pasta `docs/` para Markdown:

```bash
cd /home/emanuel/SysOEE/markitdown
python convert_docs.py
```

### Opções de Linha de Comando

O script aceita alguns parâmetros úteis:

```bash
# Diretórios personalizados e modo recursivo
python convert_docs.py --src /home/emanuel/SysOEE/docs \
                       --dst /home/emanuel/SysOEE/docs/md \
                       --recursive
```

- `--src`  Diretório de origem (padrão: `/home/emanuel/SysOEE/docs`)
- `--dst`  Diretório de destino (padrão: `/home/emanuel/SysOEE/docs/md`)
- `--recursive`  Percorre subdiretórios recursivamente

### O que o script faz:

1. Lê arquivos suportados (PDF, DOCX, PPTX, XLSX, HTML, CSV, JSON, XML, imagens, áudio, ZIP, EPUB, MSG/EML) da pasta `/home/emanuel/SysOEE/docs/`
2. Ignora arquivos `.doc` (Word 97-2003) com aviso para conversão prévia para `.docx`
3. Converte cada arquivo para formato Markdown usando a biblioteca MarkItDown
4. Salva os arquivos convertidos em `/home/emanuel/SysOEE/docs/md/` mantendo o nome base e extensão `.md`
5. Exibe logs de progresso e um resumo final de sucessos e falhas

### Exemplo de Saída

```
============================================================
Iniciando conversão de documentos para Markdown
============================================================
Diretório de origem: /home/emanuel/SysOEE/docs
Diretório de destino: /home/emanuel/SysOEE/docs/md
Encontrados 25 arquivos para conversão
Convertendo: Atividade 01 - Última REV.doc
✓ Convertido com sucesso: Atividade 01 - Última REV.md
Convertendo: Atividade 02.doc
✓ Convertido com sucesso: Atividade 02.md
...
============================================================
Conversão concluída!
Total de arquivos: 25
Convertidos com sucesso: 25
Erros: 0
Arquivos salvos em: /home/emanuel/SysOEE/docs/md
============================================================
```

## Estrutura do Projeto

```
SysOEE/
├── docs/                          # Documentos originais
│   ├── Atividade 01 - Última REV.doc
│   ├── Atividade 02.doc
│   ├── ...
│   ├── Projeto OEE - Final Pre Work.pptx
│   └── md/                        # Documentos convertidos (destino)
│       ├── Atividade 01 - Última REV.md
│       ├── Atividade 02.md
│       └── ...
└── markitdown/                    # Projeto de conversão
    ├── README.md                  # Este arquivo
    ├── requirements.txt           # Dependências Python
    ├── convert_docs.py            # Script de conversão principal
    ├── convert_old_doc.sh         # Script para converter .doc para .docx
    └── CONVERSAO_DOC.md           # Guia detalhado de conversão .doc
```

## Personalização

- Formatos: ajuste a constante `SUPPORTED_EXTS` no arquivo `convert_docs.py` para adicionar/remover extensões suportadas (por exemplo, `.epub`, `.msg`, `.eml`).
- Diretórios: prefira usar os parâmetros de CLI `--src` e `--dst` para definir origem e destino sem editar o código.
- Recursividade: use `--recursive` para processar arquivos em subdiretórios.

## Solução de Problemas

### ⚠️ IMPORTANTE: Arquivos .doc (Formato Antigo)

Os arquivos .doc neste projeto estão no formato **Composite Document File V2** (Word 97-2003), que **NÃO é suportado** diretamente pelo MarkItDown.

**Solução:** Converter .doc para .docx primeiro usando LibreOffice

```bash
# 1. Instalar LibreOffice
sudo apt install libreoffice

# 2. Executar script de conversão fornecido
cd /home/emanuel/SysOEE/markitdown
./convert_old_doc.sh

# 3. Converter os .docx para markdown
python3 convert_docs.py
```

📖 **Veja CONVERSAO_DOC.md para instruções detalhadas e soluções alternativas**

### Erro: "Module not found: markitdown"

Execute a instalação novamente:
```bash
pip install 'markitdown[all]'
```

### Erro: "Permission denied"

Certifique-se de ter permissões de escrita na pasta `docs/md/`:
```bash
chmod -R u+w /home/emanuel/SysOEE/docs/md/
```

### Erro: "There is no item named 'word/document.xml'"

Este erro indica que você está tentando converter um arquivo .doc (formato antigo). Veja a seção acima sobre arquivos .doc.

### Erro ao converter arquivo específico

Alguns arquivos podem ter formatos corrompidos ou incompatíveis. O script continuará a conversão dos demais arquivos e registrará os erros no log.

## Recursos Adicionais

- [Repositório oficial do MarkItDown](https://github.com/microsoft/markitdown)
- [Documentação do MarkItDown no PyPI](https://pypi.org/project/markitdown/)
- [Artigo sobre MarkItDown](https://dev.to/leapcell/deep-dive-into-microsoft-markitdown-4if5)

## Licença

Este projeto utiliza a biblioteca MarkItDown, que é licenciada sob a licença MIT pela Microsoft.
