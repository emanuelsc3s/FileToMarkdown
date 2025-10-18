#!/bin/bash
#
# Script para converter arquivos .doc (formato antigo) para .docx
# Requer LibreOffice instalado
#
# Uso: ./convert_old_doc.sh
#

echo "============================================================"
echo "Conversor de .doc para .docx usando LibreOffice"
echo "============================================================"

# Diretórios
SOURCE_DIR="../docs"
OUTPUT_DIR="../docs/converted"

# Verificar se LibreOffice está instalado
if ! command -v libreoffice &> /dev/null && ! command -v soffice &> /dev/null; then
    echo "ERRO: LibreOffice não encontrado!"
    echo ""
    echo "Para instalar o LibreOffice:"
    echo "  Ubuntu/Debian: sudo apt install libreoffice"
    echo "  Fedora: sudo dnf install libreoffice"
    echo "  Arch: sudo pacman -S libreoffice-fresh"
    echo ""
    exit 1
fi

# Criar diretório de saída
mkdir -p "$OUTPUT_DIR"

# Contar arquivos
DOC_COUNT=$(find "$SOURCE_DIR" -maxdepth 1 -name "*.doc" | wc -l)

if [ "$DOC_COUNT" -eq 0 ]; then
    echo "Nenhum arquivo .doc encontrado em $SOURCE_DIR"
    exit 0
fi

echo "Encontrados $DOC_COUNT arquivos .doc para conversão"
echo ""

# Comando LibreOffice
SOFFICE=$(which soffice || which libreoffice)

# Converter cada arquivo .doc
find "$SOURCE_DIR" -maxdepth 1 -name "*.doc" | while read -r file; do
    filename=$(basename "$file")
    echo "Convertendo: $filename"

    # Converter para .docx usando LibreOffice em modo headless
    "$SOFFICE" --headless --convert-to docx:"MS Word 2007 XML" \
        --outdir "$OUTPUT_DIR" "$file" &> /dev/null

    if [ $? -eq 0 ]; then
        echo "✓ Convertido com sucesso: ${filename%.doc}.docx"
    else
        echo "✗ Erro ao converter: $filename"
    fi
done

echo ""
echo "============================================================"
echo "Conversão concluída!"
echo "Arquivos .docx salvos em: $OUTPUT_DIR"
echo "============================================================"
echo ""
echo "Para converter os arquivos .docx para markdown, execute:"
echo "  python3 convert_docs.py"
