# CLAUDE.md

Este arquivo fornece orientações ao Claude Code (claude.ai/code) ao trabalhar com código neste repositório.

## Idioma e Comunicação

**IMPORTANTE**: Sempre responda em português brasileiro, escreva comentários no código em português e gere toda documentação em português. Este é um sistema brasileiro para gestão de OEE e toda comunicação deve ser em português.

## Visão Geral do Projeto

Este é o projeto SysOEE (Sistema OEE), que contém documentação e ferramentas de conversão para materiais de atividades de OEE (Overall Equipment Effectiveness - Eficiência Geral dos Equipamentos).

## Estrutura do Projeto

```
SysOEE/
├── docs/           # Documentos originais (arquivos Word .doc e PowerPoint .pptx)
│   └── md/         # Destino dos arquivos markdown convertidos
└── markitdown/     # Ferramentas de conversão usando a biblioteca markitdown da Microsoft
```

## Informações Principais

### Repositório de Documentos
- **Localização**: `/home/emanuel/SysOEE/docs/`
- **Conteúdo**: Contém 12 atividades (Atividade 01-12) e 1 arquivo de apresentação
- **Formato**: Arquivos Microsoft Word (.doc) e PowerPoint (.pptx)
- **Saída**: Conversões em markdown são armazenadas em `/home/emanuel/SysOEE/docs/md/`

### Projeto de Conversão
- **Ferramenta**: Biblioteca Python Microsoft MarkItDown
- **Propósito**: Converter todos os arquivos .doc e .pptx de docs/ para formato markdown
- **Alvo**: Conversão em lote de todos os documentos de atividades para markdown

### Detalhes dos Documentos
A pasta docs contém:
- Documentos de atividades numerados de 01-12 (a maioria com duplicatas indicadas pelo sufixo "_1")
- Cada atividade está no formato Microsoft Word .doc (Composite Document File V2)
- Uma apresentação PowerPoint: "Projeto OEE - Final Pre Work.pptx"
- Todos os documentos são relacionados a materiais de treinamento/projeto de OEE (Eficiência Geral dos Equipamentos)

## Comandos de Desenvolvimento

### Configurando o ambiente de conversão
```bash
# Navegar para a pasta do projeto markitdown
cd /home/emanuel/SysOEE/markitdown

# Instalar markitdown (se ainda não estiver instalado)
pip install markitdown

# Executar o script de conversão
python convert_docs.py
```

### Testando conversões
O processo de conversão deve:
1. Ler todos os arquivos .doc e .pptx de `/home/emanuel/SysOEE/docs/`
2. Convertê-los para formato markdown
3. Salvar a saída em `/home/emanuel/SysOEE/docs/md/`
4. Preservar os nomes dos arquivos originais com extensão .md
