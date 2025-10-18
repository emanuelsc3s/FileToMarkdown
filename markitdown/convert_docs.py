#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor em lote para Markdown usando a biblioteca oficial Microsoft MarkItDown.

- Lê arquivos da pasta docs/ (por padrão) e salva em docs/md/
- Suporta os principais formatos aceitos pelo MarkItDown (PDF, DOCX, PPTX, XLSX, HTML,
  CSV, JSON, XML, imagens, áudio, ZIP, EPUB, etc.)
- Arquivos .doc (Word 97-2003) NÃO são suportados diretamente — serão ignorados
  com mensagem orientando a conversão prévia para .docx (veja CONVERSAO_DOC.md).

Execução:
    python convert_docs.py               # usa caminhos padrão
    python convert_docs.py --src ./docs --dst ./docs/md --recursive
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Iterable, List

# Configuração de logging (console)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Extensões mais comuns suportadas pelo MarkItDown (exclui .doc antigo)
SUPPORTED_EXTS = {
    ".docx", ".pptx", ".ppt", ".pdf",
    ".xlsx", ".xls", ".csv", ".json", ".xml",
    ".html", ".htm", ".txt", ".zip",
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff",
    ".mp3", ".wav", ".epub", ".msg", ".eml"
}

DOC_LEGADO_EXT = ".doc"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Converter documentos para Markdown usando MarkItDown"
    )

    default_base = Path(__file__).resolve().parents[1]
    parser.add_argument(
        "--src", dest="src", type=Path,
        default=default_base / "docs",
        help="Diretório de origem (padrão: <repo>/docs)"
    )
    parser.add_argument(
        "--dst", dest="dst", type=Path,
        default=default_base / "docs" / "md",
        help="Diretório de destino (padrão: <repo>/docs/md)"
    )
    parser.add_argument(
        "--recursive", action="store_true",
        help="Percorrer subdiretórios recursivamente"
    )

    return parser.parse_args()


def ensure_output_dir(dst: Path) -> None:
    dst.mkdir(parents=True, exist_ok=True)
    logger.info(f"Diretório de origem: {args.src}")
    logger.info(f"Diretório de destino: {args.dst}")


def list_files(src: Path, recursive: bool) -> List[Path]:
    pattern = "**/*" if recursive else "*"
    files: Iterable[Path] = src.glob(pattern)
    selected: List[Path] = []

    for p in files:
        if not p.is_file():
            continue
        ext = p.suffix.lower()
        if ext == ".md":  # não reprocessar markdown
            continue
        if ext == DOC_LEGADO_EXT:
            # Tratado separadamente (não suportado)
            selected.append(p)
            continue
        if ext in SUPPORTED_EXTS:
            selected.append(p)

    selected.sort(key=lambda x: x.name.lower())
    logger.info(f"Encontrados {len(selected)} arquivos candidatos à conversão")
    return selected


def convert_with_markitdown(input_path: Path, output_path: Path) -> None:
    # Import atrasado para permitir --help mesmo sem dependências instaladas
    from markitdown import MarkItDown

    md = MarkItDown(enable_plugins=False)
    result = md.convert(str(input_path))
    output_path.write_text(result.text_content, encoding="utf-8")


def main() -> None:
    global args
    args = parse_args()

    if not args.src.exists():
        logger.error(f"Diretório de origem não encontrado: {args.src}")
        return

    ensure_output_dir(args.dst)

    files = list_files(args.src, recursive=args.recursive)
    if not files:
        logger.warning("Nenhum arquivo encontrado para conversão")
        return

    success = 0
    errors = 0

    for f in files:
        ext = f.suffix.lower()
        out_path = args.dst / (f.stem + ".md")

        if ext == DOC_LEGADO_EXT:
            logger.warning(
                f"Ignorando '{f.name}': formato .doc (97-2003) não é suportado. "
                f"Converta para .docx primeiro (veja CONVERSAO_DOC.md)."
            )
            errors += 1
            continue

        logger.info(f"Convertendo: {f.name}")
        try:
            convert_with_markitdown(f, out_path)
            logger.info(f"✓ Sucesso: {out_path.name}")
            success += 1
        except Exception as e:
            logger.exception(f"✗ Erro ao converter {f.name}: {e}")
            errors += 1

    # Resumo
    logger.info("=" * 60)
    logger.info("Conversão concluída!")
    logger.info(f"Total de arquivos processados: {len(files)}")
    logger.info(f"Convertidos com sucesso: {success}")
    logger.info(f"Falhas/ignorados: {errors}")
    logger.info(f"Saída: {args.dst}")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
