import ply.lex as lex

#palavras reservadas: o enunciado só exige LIMIT
reserved = {
    'limit':  'LIMIT',
}

tokens = ['VAR', 'LANG', 'STRING', 'NUM', 'CONCEITO',
          'LCHAV', 'RCHAV', 'PONTO'] + list(reserved.values())

t_LCHAV = r'\{'
t_RCHAV = r'\}'
t_PONTO = r'\.'

t_ignore = ' \t'                 #espaços e tabs são ignorados
t_ignore_COMMENT = r'\#.*'       #comentário até ao fim da linha

def t_VAR(t):
    r'\?\w+'
    t.value = t.value[1:]        #guarda só o nome, sem o '?'
    return t

def t_LANG(t):
    r'@[a-zA-Z]{2}'
    t.value = t.value[1:]
    return t

def t_STRING(t):
    r'"[^"]*"'
    t.value = t.value[1:-1]      #tira as aspas
    return t

def t_NUM(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_CONCEITO(t):
    r'\w+(:\w+)?'
    t.type = reserved.get(t.value.lower(), 'CONCEITO')
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"Caráter ilegal '{t.value[0]}' na linha {t.lexer.lineno}")
    t.lexer.skip(1)

lexer = lex.lex()

if __name__ == '__main__':
    import sys
    lexer.input(sys.stdin.read())
    for tok in lexer:
        print(tok)