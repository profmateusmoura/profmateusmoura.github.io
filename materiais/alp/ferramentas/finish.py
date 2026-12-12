"""Índices, guias e pacotes completos da edição gerada."""
from pathlib import Path
import json,html,shutil,zipfile,re
HERE=Path(__file__).parent;root=HERE/'generated';summary=json.loads((root/'summary.json').read_text(encoding='utf-8'));chapters=summary['chapters'];problems=summary['problems'];counts=summary['counts'];practice=root/'pratica';graphs={g['id']:g for g in json.loads((root/'data.json').read_text(encoding='utf-8'))}
def pack(path,folder,prefix):
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(folder.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                info=zipfile.ZipInfo(prefix+'/'+p.relative_to(folder).as_posix(),(2026,12,11,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,p.read_bytes())
for name in ['LICENSE','LICENSE-CONTENT']:
    if (HERE/'original/pratica'/name).exists():shutil.copyfile(HERE/'original/pratica'/name,practice/name)
readme=f'''# ALP - Pensar, representar e programar

16 cadernos, 32 problemas conectados, {counts['examples']} exemplos Python e {counts['exercises']} exercícios em arquivos .py. A contagem de exercícios inclui quatro enunciados de planejamento no papel dos capítulos iniciais.

## Comece aqui

1. Extraia o pacote completo e abra INDICE_OFFLINE.html para navegar.
2. Consulte ORDEM_DE_ESTUDO.md e o PDF em fluxogramas/.
3. Resolva primeiro a ficha de fluxograma no caderno. Os identificadores F01-F32 ligam o desenho à implementação.
4. Execute exemplos em arquivos separados e responda aos inputs na ordem indicada no cabeçalho.
5. Implemente os exercícios e compare plano, teste de mesa e programa.

Python 3.10+, UTF-8 e biblioteca padrão. Os exemplos não usam rede nem gravam arquivos. As entradas guiadas informam respostas para uma execução; não são limites universais do problema.

Os arquivos 00_F... acompanham os problemas novos. Os arquivos 10_... preservam os 117 exemplos e 301 exercícios da edição anterior, reorganizados por assunto e com referências atualizadas. São prática adicional, não pré-requisito para entender os planos iniciais.

O caderno de papel não contém soluções. Os exemplos Python trazem saídas previstas; os exercícios trazem enunciados e critérios, sem implementação pronta. Os laboratórios visuais ficam nas páginas do curso.
'''
(practice/'README.md').write_text(readme,encoding='utf-8')
order=['# Ordem de estudo - ALP\n\nSiga os 16 cadernos. Pensamento computacional, teste de mesa e revisão acompanham todo o percurso. Os dois primeiros cadernos podem ser realizados sem computador.\n']
for i,c in enumerate(chapters,1):order.append(f'## {i:02} - {c["title"]}\n\n{c["goal"]}\n\n{c["thinking"]}\n\n[Pasta de prática]({c["slug"]}/README.md): {c["examples"]} exemplos; {c["exercises"]} exercícios.\n')
order.append('## Mapa dos problemas\n\n| Ficha | Começa no papel | Implementação Python | Arquivo |\n|---|---:|---:|---|')
for p in problems:order.append(f'| {p["id"]} - {p["title"]} | {p["chapter"]:02} | {p["python_chapter"]:02} | [{Path(p["exercise"]).name}]({p["exercise"]}) |')
(practice/'ORDEM_DE_ESTUDO.md').write_text('\n'.join(order)+'\n',encoding='utf-8')
guide=['# Guia docente - ALP\n\n## Um ciclo de aula\n\nSituação concreta; previsão individual; desenho no caderno; execução literal por uma colega; comparação com laboratório; implementação; teste; revisão justificada. Não entregue a solução antes da primeira tentativa de planejamento.\n\n## Observar pensamento computacional\n\nConfira se o aluno identifica dados e regras, decompõe a tarefa, reconhece um padrão aplicável, justifica a abstração e avalia seu procedimento. A presença de um desenho bonito não comprova esses comportamentos; peça explicações sobre cenários e revisões.\n\n## Representações\n\nEntrada manual e saída na tela têm símbolos específicos. Ler e converter ficam separados. Um losango escolhe um ramo por avaliação. O desenho de for explicita o funcionamento de range e não exige transformar o código em while. Chamadas de funções são passos conceituais com argumentos e retorno; subdiagramas permitem abrir o cálculo.\n\n## Conferência por problema\n']
for p in problems:
    guide.append(f'### {p["id"]} - {p["title"]}\n\nFoco: {p["computational"]}\n\nPapel no capítulo {p["chapter"]:02}; Python em {p["python_chapter"]:02}.\n')
    for case in graphs[p['id']]['cases']:guide.append('Cenário '+case['title']+'\n\n```text\n'+'\n'.join(case['output'])+'\n```\n')
guide.append('## Limites da simulação\n\nOs roteiros novos e os programas Python são gerados de uma mesma definição e comparados por cenários. O navegador não executa Python arbitrário. O domínio indicado em cada problema continua necessário; o limite de etapas protege a demonstração de entradas sem encerramento. Os dados das Lojas Blue são sintéticos.\n')
(practice/'GUIA_DOCENTE.md').write_text('\n'.join(guide),encoding='utf-8')
esc=html.escape
s='<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prática offline de ALP</title><style>body{font:1rem/1.6 system-ui,sans-serif;max-width:1000px;margin:auto;padding:1.3rem;background:#f7faf8;color:#18382d}a{color:#175d48;overflow-wrap:anywhere}section{padding:1rem;background:white;border:1px solid #bbcdc1;border-radius:.8rem;margin:1rem 0}summary{font-weight:700;cursor:pointer;padding:.5rem}li{margin:.5rem 0}:focus-visible{outline:3px solid #175d48;outline-offset:3px}</style></head><body><h1>ALP · prática completa</h1><p>Extraia o ZIP antes de usar os links. Abra um arquivo .py no editor e execute pelo terminal; clicar no link não executa Python no navegador.</p><p><a href="README.md">Orientações</a> · <a href="ORDEM_DE_ESTUDO.md">Ordem de estudo</a> · <a href="fluxogramas/ALP_Caderno_Fluxogramas.pdf">Caderno de fluxogramas para imprimir</a></p>'
for i,c in enumerate(chapters,1):
    s+=f'<section><h2>{i:02} · {esc(c["title"])}</h2><p>{esc(c["goal"])}</p>'
    for sub,label in [('exemplos','Exemplos completos'),('exercicios','Exercícios para resolver')]:
        files=sorted((practice/c['slug']/sub).glob('*.py'));s+='<details><summary>'+label+' ('+str(len(files))+')</summary><ol>'
        for f in files:s+='<li><a href="'+f.relative_to(practice).as_posix()+'">'+esc(f.name)+'</a></li>'
        s+='</ol></details>'
    s+='</section>'
s+='</body></html>';(practice/'INDICE_OFFLINE.html').write_text(s,encoding='utf-8');(practice/'index.html').write_text(s,encoding='utf-8')
shutil.copytree(root/'fluxogramas',practice/'fluxogramas',dirs_exist_ok=True)
pack(root/'arquivos/ALP_Lojas_Blue.zip',practice,'ALP')
pack(root/'arquivos/ALP_Exercicios_Fluxogramas.zip',root/'fluxogramas','ALP_Fluxogramas')
# Preservar downloads antigos com a prática atual do assunto correspondente.
from chapters import legacy_map
for old,index in legacy_map.items():pack(root/'arquivos'/f'ALP_{old}.zip',practice/chapters[index-1]['slug'],'ALP/'+chapters[index-1]['slug'])
(root/'README.md').write_text(f'# ALP\n\n16 cadernos em sequência, 32 problemas F01-F32, {counts["examples"]} exemplos e {counts["exercises"]} exercícios. Pensamento computacional, fluxogramas e teste de mesa acompanham os assuntos. Pacote completo e caderno imprimível em arquivos/.\n\nNavegação, tema, cópia, busca e progresso usam os componentes de ../shared/. Interações locais em assets/flow-*. Os 117 exemplos e 301 exercícios anteriores foram preservados e reorganizados.\n\nOs enunciados iniciais no papel são contados entre os arquivos de exercícios; a implementação reaparece nos capítulos indicados. O PDF possui 35 páginas: abertura, legenda, mapa e 32 fichas sem solução.\n',encoding='utf-8')
with (root/'README.md').open('a',encoding='utf-8') as f:f.write('\nComplementos nos cadernos 01, 02, 03, 04, 07 e 13: catálogo de nove símbolos, montagem por posições, correspondência com código, memória, conversões e fronteiras de bloco. Os 16 cadernos e F01-F32 mantêm sua numeração. Interações em assets/extras-*.js, sem dependências de execução externas.\n')
print('Pacotes completos e guias preparados.')
