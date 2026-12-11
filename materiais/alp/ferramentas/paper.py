"""Caderno imprimível: problemas sem soluções, espaço de desenho e teste de mesa."""
from pathlib import Path
import json,html,shutil
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor,Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

HERE=Path(__file__).parent;root=HERE/'generated';summary=json.loads((root/'summary.json').read_text(encoding='utf-8'));problems=summary['problems'];chapters=summary['chapters'];graphs={g['id']:g for g in json.loads((root/'data.json').read_text(encoding='utf-8'))}
out=root/'fluxogramas';(out/'fichas').mkdir(parents=True,exist_ok=True)
font_pairs=[('C:/Windows/Fonts/arial.ttf','C:/Windows/Fonts/arialbd.ttf'),('/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf','/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf')]
font_regular,font_bold=next((a,b) for a,b in font_pairs if Path(a).exists() and Path(b).exists())
pdfmetrics.registerFont(TTFont('ALP',font_regular));pdfmetrics.registerFont(TTFont('ALP-Bold',font_bold))
W,H=A4;M=44;CW=W-2*M;INK=HexColor('#18382d');GREEN=HexColor('#1c6550');MUTED=HexColor('#52685e')
style=ParagraphStyle('body',fontName='ALP',fontSize=10,leading=14,textColor=INK,spaceAfter=7)
small=ParagraphStyle('small',parent=style,fontSize=9,leading=12)
title=ParagraphStyle('title',parent=style,fontName='ALP-Bold',fontSize=17,leading=21)
def paragraph(c,text,y,st=style,x=M,width=CW):
    p=Paragraph(text,st);_,h=p.wrap(width,1000);p.drawOn(c,x,y-h);return y-h-st.spaceAfter
def plain(c,text,y,font='ALP',size=10,x=M,color=INK):c.setFillColor(color);c.setFont(font,size);c.drawString(x,y,text)
def footer(c,n,topic=''):
    c.setStrokeColor(HexColor('#bacbc1'));c.line(M,34,W-M,34);plain(c,'ALP · Lojas Blue · dados didáticos',21,size=8,color=MUTED);c.setFont('ALP',8);c.drawRightString(W-M,21,str(n)+' / 35'+(' · '+topic if topic else ''))
def symbol(c,kind,x,y,w,h):
    colors={'manual':'#dcecfb','display':'#e8e1fa','decision':'#fff0cc'};c.setFillColor(HexColor(colors.get(kind,'#dcefe4')));c.setStrokeColor(GREEN);c.setLineWidth(1.2)
    if kind=='terminal':c.roundRect(x,y,w,h,h/2,fill=1)
    elif kind=='process':c.roundRect(x,y,w,h,3,fill=1)
    elif kind=='subprogram':c.rect(x,y,w,h,fill=1);c.line(x+8,y,x+8,y+h);c.line(x+w-8,y,x+w-8,y+h)
    else:
        p=c.beginPath()
        if kind=='manual':p.moveTo(x,y);p.lineTo(x+w,y);p.lineTo(x+w,y+h);p.lineTo(x,y+h-10);p.close()
        elif kind=='decision':p.moveTo(x+w/2,y);p.lineTo(x+w,y+h/2);p.lineTo(x+w/2,y+h);p.lineTo(x,y+h/2);p.close()
        else:p.moveTo(x+10,y);p.lineTo(x+w-14,y);p.curveTo(x+w+9,y+h/3,x+w+9,y+2*h/3,x+w-14,y+h);p.lineTo(x+10,y+h);p.lineTo(x,y+h/2);p.close()
        c.drawPath(p,fill=1)

pdf=root/'arquivos/ALP_Caderno_Fluxogramas.pdf';c=canvas.Canvas(str(pdf),pagesize=A4);c.setTitle('ALP - Caderno de Fluxogramas e Pensamento Computacional');c.setAuthor('Portal de Estudos')
y=H-65;plain(c,'ALP · CADERNO DE PROBLEMAS',y,font='ALP-Bold',size=12,color=GREEN)
y=paragraph(c,'Pensar, desenhar<br/>e programar',y-32,ParagraphStyle('cover',parent=title,fontSize=32,leading=38))
y=paragraph(c,'32 problemas conectados às explicações, aos laboratórios de fluxograma e aos exercícios Python.',y-12)
y=paragraph(c,'<b>Aluno(a):</b> __________________________________________<br/><br/><b>Turma:</b> ___________________ <b>Período:</b> ___________________',y-22)
y=paragraph(c,'Como usar',y-25,title)
for text in ['Leia a situação e declare dados, resultado e regras antes de desenhar.','Faça uma primeira versão sem consultar o fluxograma pronto do site.','Execute seu desenho no papel com dois cenários e registre o percurso.','Implemente o exercício Python com o mesmo identificador F01-F32 no capítulo indicado.','Compare plano, teste de mesa e programa. Registre e justifique as revisões.']:
    y=paragraph(c,'• '+text,y-4)
y=paragraph(c,'Pensamento computacional acompanha o percurso',y-20,title)
y=paragraph(c,'Decompor tarefas, reconhecer padrões, selecionar o que importa e construir procedimentos são práticas de todas as aulas. Testar e revisar ajudam a avaliar as escolhas. O caderno guarda as evidências desse processo, e não somente uma resposta final.',y)
y=paragraph(c,'Os problemas iniciais podem ser planejados antes de conhecer Python. As fichas indicam quando a implementação será retomada. Preços novos usam centavos inteiros; as quantidades e os formatos permitidos são declarados em cada situação.',y-10,small)
footer(c,1);c.showPage()

y=paragraph(c,'Legenda e roteiro de conferência',H-48,title)
items=[('terminal','Início / Fim','Marca o começo e o encerramento daquele percurso.'),('manual','Entrada manual','Receber uma resposta pelo teclado.'),('display','Exibição na tela','Apresentar uma mensagem ou resultado.'),('process','Processamento','Atribuir, converter ou calcular um valor.'),('decision','Decisão','Pergunta com caminhos identificados Sim e Não.'),('subprogram','Subprograma','Chamar uma função e continuar após seu retorno.')]
for kind,label,desc in items:
    symbol(c,kind,M,y-55,125,43);plain(c,label,y-26,font='ALP-Bold',size=10,x=M+145);y2=paragraph(c,html.escape(desc),y-37,small,x=M+145,width=CW-145);y-=84
y=paragraph(c,'Antes de considerar o desenho concluído',y-5,title)
for txt in ['Cada seta tem um destino compreensível; as decisões têm seus caminhos identificados.','Os dados existem antes de serem usados; leitura e conversão estão separadas quando necessário.','Uma repetição tem uma condição de saída e uma mudança que permite progresso.','O teste de mesa registra blocos visitados, condições, valores e saídas.','A revisão explica a causa de uma alteração, não somente qual seta foi apagada.']:
    y=paragraph(c,'• '+txt,y-2,small)
assert y>42,y
footer(c,2);c.showPage()

y=paragraph(c,'Mapa dos reencontros',H-48,title);y=paragraph(c,'Use o mesmo identificador para localizar a ficha, a explicação e a implementação. Os problemas F03 e F04 começam no desenho e voltam ao estudar cálculos.',y,small)
for p in problems:
    label=f'{p["id"]} · {p["title"]} | papel: {p["chapter"]:02} | Python: {p["python_chapter"]:02}'
    y=paragraph(c,html.escape(label),y,small)
assert y>42,y
footer(c,3);c.showPage()

for i,p in enumerate(problems,4):
    y=paragraph(c,p['id']+' · '+html.escape(p['title']),H-43,title)
    plain(c,'Aluno(a): ____________________________ Turma: ______ Data: __________',y-8,size=9);y-=28
    y=paragraph(c,'<b>Situação:</b> '+html.escape(p['statement']),y)
    y=paragraph(c,'<b>Domínio e regras:</b> '+html.escape(p['domain']),y,small)
    y=paragraph(c,'<b>Pensamento computacional:</b> '+html.escape(p['computational']),y,small)
    y=paragraph(c,'<b>Reencontro:</b> papel no capítulo '+str(p['chapter']).zfill(2)+'; implementação em '+str(p['python_chapter']).zfill(2)+' - '+html.escape(chapters[p['python_chapter']-1]['title'])+'.',y,small)
    scenarios=[]
    for case in graphs[p['id']]['cases'][:2]:scenarios.append(html.escape(case['title']+': '+json.dumps(case['inputs'],ensure_ascii=False)))
    y=paragraph(c,'<b>Cenários para percorrer:</b><br/>'+'<br/>'.join(scenarios),y,small)
    y=paragraph(c,'<b>Entradas:</b> ___________________________________________________<br/><b>Saídas:</b> _____________________________________________________',y,small)
    plain(c,'Seu fluxograma - use os símbolos e identifique os caminhos',y-6,font='ALP-Bold',size=9);y-=18
    grid_height=min(180,y-200)
    assert grid_height>=135,(p['id'],y)
    bottom=y-grid_height;c.setStrokeColor(HexColor('#cedbd3'));c.setLineWidth(.5);c.rect(M,bottom,CW,grid_height)
    c.setStrokeColor(HexColor('#e4ebe6'))
    for xx in range(int(M)+12,int(W-M),12):c.line(xx,bottom,xx,y)
    for yy in range(int(bottom)+12,int(y),12):c.line(M,yy,W-M,yy)
    y=bottom-17;plain(c,'Teste de mesa - use mais linhas no caderno quando necessário',y,font='ALP-Bold',size=9);y-=13
    widths=[60,90,65,175,CW-390];heads=['Bloco','Condição','Caminho','Valores após o bloco','Saída']
    c.setStrokeColor(HexColor('#bacbc1'));c.setLineWidth(.6);x=M
    for width,head in zip(widths,heads):
        c.setFillColor(HexColor('#e6f1e9'));c.rect(x,y-16,width,16,fill=1);plain(c,head,y-11,size=7,x=x+4);x+=width
    for row in range(4):
        x=M
        for width in widths:c.rect(x,y-16-(row+1)*18,width,18);x+=width
    y-=104
    y=paragraph(c,'<b>Revisão justificada:</b> o que precisou mudar e por quê?<br/>________________________________________________________________________',y,small)
    assert y>40,(p['id'],y)
    footer(c,i,p['id']);c.showPage()
    md=f'# {p["id"]} - {p["title"]}\n\n## Situação\n\n{p["statement"]}\n\n## Domínio\n\n{p["domain"]}\n\n## Pensamento computacional\n\n{p["computational"]}\n\n## Entrega no caderno\n\n1. Dados de entrada, saídas e regras.\n2. Fluxograma com os símbolos da legenda.\n3. Teste de mesa de dois cenários.\n4. Revisão justificada após comparar com o programa.\n\n## Reencontro\n\nPapel: capítulo {p["chapter"]:02}. Python: capítulo {p["python_chapter"]:02}, {chapters[p["python_chapter"]-1]["title"]}.\nExercício no pacote completo: `{p["exercise"]}`.\n\n## Cenários\n\n'+'\n'.join('- '+case['title']+': '+json.dumps(case['inputs'],ensure_ascii=False) for case in graphs[p['id']]['cases'][:2])+'\n'
    (out/'fichas'/f'{p["id"]}.md').write_text(md,encoding='utf-8')
c.save()

style_html='body{font:1rem/1.6 system-ui,sans-serif;max-width:950px;margin:auto;padding:1.3rem;color:#18382d;background:#f7faf8}a{color:#185d49;overflow-wrap:anywhere}.ficha{background:white;border:1px solid #bbcdc1;border-radius:1rem;padding:1.3rem;margin:1.5rem 0}.desenho{height:220px;border:1px solid #bccbc2;background:repeating-linear-gradient(0deg,transparent,transparent 19px,#e8eee9 20px),repeating-linear-gradient(90deg,transparent,transparent 19px,#e8eee9 20px)}table{border-collapse:collapse;width:100%}th,td{border:1px solid #bbcdc1;padding:.5rem}td{height:25px}img{max-width:100%}@media print{body{padding:0;font-size:10pt;background:white}.ficha{break-before:page;border:0;padding:0}.desenho{height:9cm}.online{display:none}a{color:inherit;text-decoration:none}}'
s=f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Caderno de fluxogramas · ALP</title><style>{style_html}</style></head><body><h1>ALP · Caderno de fluxogramas</h1><p>32 problemas ligados aos cadernos e exercícios Python. Resolva primeiro no papel; depois compare com o laboratório.</p><p class="online"><a href="ALP_Caderno_Fluxogramas.pdf" download>Baixar PDF para imprimir</a> · <a href="README.md">Orientações</a></p><img src="legenda.svg" alt="Legenda: terminal, entrada manual, exibição, processamento, decisão e subprograma">'
for p in problems:
    s+='<section class="ficha" id="'+p['id']+'"><h2>'+p['id']+' · '+html.escape(p['title'])+'</h2><p>'+html.escape(p['statement'])+'</p><p><strong>Domínio:</strong> '+html.escape(p['domain'])+'</p><p><strong>Pensamento computacional:</strong> '+html.escape(p['computational'])+'</p><p>Entradas: ______________________ Saídas: ______________________</p><div class="desenho" aria-label="Espaço para seu fluxograma"></div><h3>Teste de mesa</h3><table><tr><th>Bloco</th><th>Condição / caminho</th><th>Valores</th><th>Saída</th></tr>'+('<tr><td></td><td></td><td></td><td></td></tr>'*5)+'</table><p>Revisão justificada: ___________________________________________________</p><p>Python: capítulo '+str(p['python_chapter']).zfill(2)+' · '+html.escape(chapters[p['python_chapter']-1]['title'])+'</p></section>'
s+='</body></html>';(out/'index.html').write_text(s,encoding='utf-8');shutil.copyfile(root/'assets/fluxos/legenda.svg',out/'legenda.svg');shutil.copyfile(pdf,out/pdf.name)
(out/'README.md').write_text('# Exercícios de fluxogramas — ALP\n\nCaderno com 32 problemas, legenda, espaço de desenho e teste de mesa. Comece pelo PDF ou abra index.html. Cada ficha informa o reencontro com Python no pacote completo.\n\nResolva primeiro sem consultar o fluxograma pronto. As respostas não estão neste caderno. Os links online da versão HTML funcionam dentro do site; para trabalhar no papel, use o PDF.\n',encoding='utf-8')
print('Caderno PDF e HTML criado: 35 páginas; 32 fichas sem soluções.')
