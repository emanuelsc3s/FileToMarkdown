# Conversão de Arquivos .doc (Formato Antigo)

## Problema

Os arquivos .doc neste projeto estão no formato **Composite Document File V2** (formato binário antigo do Microsoft Word 97-2003). Este formato não é suportado nativamente pelo MarkItDown nem pela maioria das bibliotecas Python modernas como docx2txt.

## Soluções

### Solução 1: Usar LibreOffice (Recomendado)

A melhor solução é converter os arquivos .doc para .docx primeiro usando o LibreOffice, que tem suporte excelente para formatos antigos do Office.

#### Instalação do LibreOffice

**Ubuntu/Debian/WSL:**
```bash
sudo apt update
sudo apt install libreoffice
```

**Fedora:**
```bash
sudo dnf install libreoffice
```

**Arch Linux:**
```bash
sudo pacman -S libreoffice-fresh
```

#### Uso do Script de Conversão

Fornecemos um script bash que automatiza a conversão:

```bash
cd /home/emanuel/SysOEE/markitdown
./convert_old_doc.sh
```

Este script irá:
1. Encontrar todos os arquivos .doc na pasta `docs/`
2. Converter cada um para .docx usando LibreOffice
3. Salvar os arquivos convertidos em `docs/converted/`
4. Após isso, você pode executar `python3 convert_docs.py` para converter os .docx para markdown

#### Conversão Manual com LibreOffice

Se preferir converter manualmente:

```bash
# Converter um arquivo individual
libreoffice --headless --convert-to docx:"MS Word 2007 XML" \
    --outdir /home/emanuel/SysOEE/docs/converted \
    "/home/emanuel/SysOEE/docs/Atividade 01 - Última REV.doc"

# Converter todos os arquivos .doc de uma vez
for file in /home/emanuel/SysOEE/docs/*.doc; do
    libreoffice --headless --convert-to docx:"MS Word 2007 XML" \
        --outdir /home/emanuel/SysOEE/docs/converted "$file"
done
```

### Solução 2: Usar antiword (Alternativa Leve)

O `antiword` é uma ferramenta CLI leve para extrair texto de arquivos .doc:

#### Instalação

```bash
sudo apt install antiword
```

#### Uso

```bash
# Extrair texto de um arquivo .doc
antiword "Atividade 01 - Última REV.doc" > output.txt

# Converter para markdown básico
echo "# Atividade 01" > output.md
antiword "Atividade 01 - Última REV.doc" >> output.md
```

**Limitações do antiword:**
- Não preserva formatação complexa
- Não extrai imagens
- Não suporta tabelas elaboradas
- Saída é texto puro, sem markdown

### Solução 3: Usar Serviços Online

Se não puder instalar o LibreOffice:

1. **CloudConvert**: https://cloudconvert.com/doc-to-docx
2. **Zamzar**: https://www.zamzar.com/convert/doc-to-docx/
3. **Online-Convert**: https://document.online-convert.com/convert-to-docx

**Nota:** Para conversão em lote de 24+ arquivos, essas opções podem ser trabalhosas.

### Solução 4: Usar Microsoft Word

Se você tiver acesso ao Microsoft Word:

1. Abrir cada arquivo .doc
2. Salvar Como → Formato: "Documento do Word (*.docx)"
3. Ou usar VBA/PowerShell para automação

## Workflow Recomendado

```bash
# 1. Instalar LibreOffice (se necessário)
sudo apt install libreoffice

# 2. Converter .doc para .docx
cd /home/emanuel/SysOEE/markitdown
./convert_old_doc.sh

# 3. Atualizar source_dir no convert_docs.py para usar docs/converted
# OU copiar os .docx para docs/

# 4. Executar conversão para markdown
python3 convert_docs.py
```

## Por Que Não Funciona Direto?

O formato .doc (97-2003) usa uma estrutura binária proprietária complexa (OLE/COM). Bibliotecas modernas como:
- `docx2txt` → Espera formato .docx (Office Open XML/ZIP)
- `python-docx` → Apenas .docx
- `mammoth` → Apenas .docx
- `markitdown` → Usa mammoth internamente, então apenas .docx

Apenas ferramentas especializadas como LibreOffice, antiword ou Word conseguem ler .doc nativamente.

## Resultado Esperado

Após a conversão .doc → .docx → .md, você terá:

```
docs/
├── *.doc                      # Arquivos originais
├── converted/
│   └── *.docx                 # Arquivos convertidos
└── md/
    └── *.md                   # Arquivos markdown finais
```

## Estatísticas do Projeto

- Total de arquivos .doc: 24
- Total de arquivos .pptx: 1
- Arquivo .pptx convertido com sucesso: ✓

## Próximos Passos

1. Escolher uma das soluções acima
2. Converter os arquivos .doc para .docx
3. Executar `python3 convert_docs.py` novamente
4. Verificar os arquivos markdown em `docs/md/`
