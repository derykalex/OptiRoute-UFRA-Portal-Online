# OptiRoute UFRA 3.0 — Tema 9
Alex Oliveira, Gustavo Coelho e Atyla Yuri. Projeto acadêmico de Sistemas de Informação, UFRA Paragominas.

## Uso
Extraia todos os arquivos. Abra `simulador.html` no Chrome ou Edge. Ajuste os parâmetros, clique Gerar / reiniciar, depois Uma iteração ou Executar / pausar. Exporte o histórico CSV. O laboratório v2 preserva os algoritmos complementares. O artigo é imprimível em A4 e incorpora gráficos.

## Reprodução
Python 3: `python experimento.py` (biblioteca padrão). Gera três CSV e ambiente.json. Para regenerar artigo, gráficos, planilha e slides: `pip install matplotlib python-pptx artifact_tool` e `python build.py` (artifact_tool depende de disponibilidade no ambiente; os materiais prontos não exigem essa biblioteca). As sementes do navegador e Python usam geradores diferentes. A interface usa 30 formigas e 220 iterações por padrão; o protocolo científico usa 20 e 60. As repetições temporais usam a mesma semente; sensibilidade usa sementes independentes. Não há dados pessoais de pacientes.

## GitHub
Crie um repositório, envie os arquivos extraídos via Add file > Upload files e faça commit. Em Settings > Pages selecione main e / (root). O index.html será a entrada do portal. Não publique dados pessoais ou credenciais. A licença deve ser acordada pela equipe antes de publicação pública.

## Arquivos
- simulador.html: laboratório ACO animado; laboratorio_v2.html: versão anterior.
- experimento.py: Ant System e protocolo; algoritmos_base.py: algoritmos reaproveitados.
- resultados.csv, convergencia.csv, sensibilidade.csv, ambiente.json: evidências.
- resultados.xlsx: quatro abas; PNG: gráficos; artigo.html: artigo; seminario.pptx: slides; roteiro.html: defesa.

## Limitações
Não garante ótimo; instâncias sintéticas, sem roteamento viário. JavaScript verificado sintaticamente, não validado integralmente em navegador. Formato acadêmico sujeito à confirmação docente.

## Documentação complementar
Abra central.html. Inclui especificações, arquitetura, pseudocódigo, manual, relatório técnico e validação adicional. Os testes manuais de navegador continuam pendentes.
