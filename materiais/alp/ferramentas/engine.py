"""Compilação do roteiro pedagógico para Python e grafo de controle."""
import operator, json, copy, math

def pyexpr(x):
    if isinstance(x,str):return x[1:] if x.startswith('$') else repr(x)
    if not isinstance(x,list):return repr(x)
    op,*a=x
    if op=='call':return a[0]+'('+', '.join(map(pyexpr,a[1:]))+')'
    if op=='typename':return 'type('+pyexpr(a[0])+').__name__'
    if op in ['int','str']:return op+'('+pyexpr(a[0])+')'
    if op=='not':return '(not '+pyexpr(a[0])+')'
    return '('+pyexpr(a[0])+' '+op+' '+pyexpr(a[1])+')'

def python_code(problem):
    lines=[]
    for name,f in problem['functions'].items():
        lines += [f'def {name}('+', '.join(f['params'])+'):', '    """Devolve um resultado; não lê nem imprime."""','    return '+pyexpr(f['expr']),'','']
    def block(statements,indent=0):
        for s in statements:
            pad='    '*indent;k=s['kind']
            if k=='read':
                expr='input('+repr(s['prompt'])+')'
                if s['type']=='int':
                    lines.append(pad+'texto_'+s['name']+' = '+expr)
                    lines.append(pad+s['name']+' = int(texto_'+s['name']+')')
                else:lines.append(pad+s['name']+' = '+expr)
            elif k=='set':lines.append(pad+s['name']+' = '+pyexpr(s['expr']))
            elif k=='show':lines.append(pad+'print('+', '.join(map(pyexpr,s['values']))+')')
            elif k=='if':
                lines.append(pad+'if '+pyexpr(s['expr'])+':');block(s['yes'],indent+1)
                if not s['yes']:lines.append(pad+'    pass')
                if s['no']:lines.append(pad+'else:');block(s['no'],indent+1)
            elif k=='while':
                lines.append(pad+'while '+pyexpr(s['expr'])+':');block(s['body'],indent+1)
            elif k=='for':
                args=[s['start'],s['stop']]+([s['step']] if s['step']!=1 else [])
                lines.append(pad+'for '+s['name']+' in range('+', '.join(map(pyexpr,args))+'):');block(s['body'],indent+1)
            elif k=='try':
                lines.append(pad+'try:');block(s['body'],indent+1);lines.append(pad+'except ValueError:');block(s['handler'],indent+1)
    block(problem['body'])
    return '\n'.join(lines)+'\n'

def human(x):
    return pyexpr(x).replace(' and ',' e ').replace(' or ',' ou ').replace('not ','não ').replace('>=','≥').replace('<=','≤').replace('!=','≠').replace('==','=')

def compile_graph(problem):
    nodes={};counter=0
    def node(shape,label,op=None,**fields):
        nonlocal counter
        counter+=1;key='n'+str(counter)
        nodes[key]=dict(id=key,shape=shape,label=label,op=op or 'none',**fields)
        return key
    end=node('terminal','Fim')
    def block(statements,following,catch=None):
        entry=following
        for s in reversed(statements):
            k=s['kind'];next_key=entry
            if k=='read':
                if s['type']=='int':
                    temp='texto_'+s['name']
                    conversion=dict(kind='set',name=s['name'],expr=['int','$'+temp])
                    entry=node('process',s['name']+' ← inteiro('+temp+')',op='set',statement=conversion,next=entry,code=s['name']+' = int('+temp+')')
                    if catch:nodes[entry]['error']=catch;nodes[entry]['errorLabel']='ValueError'
                    raw=dict(kind='read',name=temp,type='str',inputKey=s['name'],prompt=s['prompt'])
                    entry=node('manual','Ler '+s['name'].replace('_',' ')+' como texto',op='read',statement=raw,next=entry,code=temp+' = input('+repr(s['prompt'])+')')
                else:entry=node('manual','Ler '+s['name'].replace('_',' '),op='read',statement=s,next=entry,code=s['name']+' = input('+repr(s['prompt'])+')')
            elif k=='set':
                iscall=isinstance(s['expr'],list) and s['expr'][0]=='call'
                entry=node('subprogram' if iscall else 'process',s['name']+' ← '+human(s['expr']),op='set',statement=s,next=entry,code=s['name']+' = '+pyexpr(s['expr']))
            elif k=='show':entry=node('display','Exibir '+', '.join(human(x) for x in s['values']),op='show',statement=s,next=entry,code='print('+', '.join(map(pyexpr,s['values']))+')')
            elif k=='if':
                yes=block(s['yes'],entry,catch);no=block(s['no'],entry,catch)
                entry=node('decision',human(s['expr'])+'?',op='if',expr=s['expr'],yes=yes,no=no,code='if '+pyexpr(s['expr'])+':')
            elif k=='while':
                cond=node('decision',human(s['expr'])+'?',op='if',expr=s['expr'],yes='',no=entry,code='while '+pyexpr(s['expr'])+':')
                nodes[cond]['yes']=block(s['body'],cond,catch);entry=cond
            elif k=='for':
                args=', '.join(pyexpr(x) for x in [s['start'],s['stop'],s['step']]);code=f'for {s["name"]} in range({args}):'
                cond=node('decision','Há próximo valor em range?',op='forcond',yes='',no=entry,code=code)
                body=block(s['body'],cond,catch)
                obtain=node('process',s['name']+' recebe o próximo valor',op='fornext',range=cond,name=s['name'],next=body,code=code)
                nodes[cond]['yes']=obtain
                entry=node('process','Preparar range('+args+')',op='forinit',range=cond,start=s['start'],stop=s['stop'],step=s['step'],next=cond,code=code)
            elif k=='try':
                handler=block(s['handler'],entry,catch)
                entry=block(s['body'],entry,handler)
                continue
            def converts_integer(expr):
                return isinstance(expr,list) and (expr[0]=='int' or any(converts_integer(x) for x in expr[1:]))
            if catch and k=='set' and converts_integer(s['expr']):
                nodes[entry]['error']=catch
                nodes[entry]['errorLabel']='ValueError'
        return entry
    entry=block(problem['body'],end)
    start=node('terminal','Início',next=entry)
    return dict(id=problem['id'],title=problem['title'],nodes=nodes,start=start,end=end,functions=problem['functions'])

def evaluate(x,variables,functions):
    if isinstance(x,str):return variables[x[1:]] if x.startswith('$') else x
    if not isinstance(x,list):return x
    op,*a=x
    if op=='and':return evaluate(a[0],variables,functions) and evaluate(a[1],variables,functions)
    if op=='or':return evaluate(a[0],variables,functions) or evaluate(a[1],variables,functions)
    if op=='not':return not evaluate(a[0],variables,functions)
    if op=='call':
        f=functions[a[0]];args=[evaluate(v,variables,functions) for v in a[1:]]
        return evaluate(f['expr'],dict(zip(f['params'],args)),functions)
    if op=='typename':return type(evaluate(a[0],variables,functions)).__name__
    if op=='int':return int(evaluate(a[0],variables,functions))
    if op=='str':return str(evaluate(a[0],variables,functions))
    operations={'+':operator.add,'-':operator.sub,'*':operator.mul,'/':operator.truediv,'//':operator.floordiv,'%':operator.mod,'<':operator.lt,'>':operator.gt,'<=':operator.le,'>=':operator.ge,'==':operator.eq,'!=':operator.ne}
    return operations[op](*(evaluate(v,variables,functions) for v in a))

def trace(graph,inputs,limit=1000):
    variables={};ranges={};offsets={};output=[];frames=[];consumed=[];pc=graph['start']
    while pc is not None:
        if len(frames)>=limit:raise ValueError('Limite de etapas: confira parada e dados suficientes.')
        n=graph['nodes'][pc];op=n['op'];nxt=n.get('next');branch=None;error=None;changed=[];call=None
        try:
            if op=='read':
                s=n['statement'];name=s['name'];input_key=s.get('inputKey',name);idx=offsets.get(input_key,0);queue=inputs.get(input_key,[])
                if idx>=len(queue):raise EOFError('Faltam entradas para '+name)
                value=str(queue[idx]);offsets[input_key]=idx+1;consumed.append((input_key,value));variables[name]=int(value) if s['type']=='int' else value;changed=[name]
            elif op=='set':
                s=n['statement'];value=evaluate(s['expr'],variables,graph['functions']);variables[s['name']]=value;changed=[s['name']]
                if isinstance(s['expr'],list) and s['expr'][0]=='call':
                    fname=s['expr'][1];f=graph['functions'][fname]
                    call=dict(name=fname,params={k:evaluate(v,variables,graph['functions']) for k,v in zip(f['params'],s['expr'][2:])},result=value)
            elif op=='show':output.append(' '.join(str(evaluate(v,variables,graph['functions'])) for v in n['statement']['values']))
            elif op=='if':branch=bool(evaluate(n['expr'],variables,graph['functions']));nxt=n['yes'] if branch else n['no']
            elif op=='forinit':
                start,stop,step=(evaluate(n[x],variables,graph['functions']) for x in ['start','stop','step'])
                if not all(type(x) is int for x in [start,stop,step]) or step==0:raise ValueError('range exige inteiros e passo diferente de zero')
                ranges[n['range']]=dict(cursor=start,stop=stop,step=step)
            elif op=='forcond':
                r=ranges[pc];branch=r['cursor']<r['stop'] if r['step']>0 else r['cursor']>r['stop'];nxt=n['yes'] if branch else n['no']
            elif op=='fornext':
                r=ranges[n['range']];variables[n['name']]=r['cursor'];r['cursor']+=r['step'];changed=[n['name']]
        except ValueError as exc:
            if 'error' not in n:raise
            error=type(exc).__name__;nxt=n['error']
        frames.append(dict(node=pc,next=nxt,branch=branch,error=error,variables=copy.deepcopy(variables),types={k:type(v).__name__ for k,v in variables.items()},changed=changed,output=output[:],consumed=copy.deepcopy(consumed),call=call))
        pc=nxt
    return frames

def graph_edges(graph):
    for key,n in graph['nodes'].items():
        if n.get('next'):yield (key,n['next'],'')
        if n.get('yes'):yield (key,n['yes'],'Sim')
        if n.get('no'):yield (key,n['no'],'Não')
        if n.get('error'):yield (key,n['error'],n.get('errorLabel','Erro'))

if __name__=='__main__':
    from problems import problems
    for p in problems:
        g=compile_graph(p)
        for c in p['scenarios']:trace(g,c['inputs'])
    print('32 grafos e cenários válidos.')
