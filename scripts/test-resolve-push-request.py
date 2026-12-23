import os, pathlib, subprocess, tempfile
script=pathlib.Path(__file__).with_name('resolve-push-request.sh').resolve()
a='4e0912111e09ddb9097e406bc9dc77edc1f12f44'
b='863d1436e00bb48eda39bb70ed6d80f28f026a91'
def git(cwd,*args):
    return subprocess.check_output(['git','-C',str(cwd),*args],text=True,stderr=subprocess.DEVNULL).strip()
with tempfile.TemporaryDirectory() as tmp:
    root=pathlib.Path(tmp); src=root/'source'; src.mkdir(); origin=root/'origin.git'
    git(src,'init','-b','main'); git(src,'config','user.name','Test');git(src,'config','user.email','test@example.invalid')
    def commit(label):
        git(src,'add','-A');git(src,'commit','--allow-empty','-m',label);return git(src,'rev-parse','HEAD')
    def request(s):
        p=src/'requests/build.txt';p.parent.mkdir(exist_ok=True);p.write_text(s)
    empty=commit('empty');request('# old\n'+a+' old\n');first=commit('first');same=commit('same');request('# new\n'+b+' new\n');second=commit('second')
    for i in range(311): (src/f'f{i}').write_text('x')
    request(a+'\n');many=commit('many'); request('# no request\n');invalid=commit('invalid'); (src/'requests/build.txt').unlink();deleted=commit('deleted');(src/'requests/build.txt').symlink_to('../f0');symlink=commit('symlink')
    git(src,'checkout','-b','side',first);request(b+'\n');side=commit('side');git(src,'checkout','main')
    git(root,'clone','--bare',str(src),str(origin))
    count=0
    def case(name,before,after,expected,dirty=False,wrong=False,origin_missing=False):
        global count
        clone=root/f'c{count}';git(root,'clone','--depth=1','--no-tags',origin.as_uri(),str(clone));git(clone,'fetch','--depth=1','origin',after);git(clone,'checkout','--detach',after if not wrong else git(clone,'rev-parse','HEAD'))
        if dirty:
            p=clone/'requests/build.txt';p.write_text('bad dirty worktree\n')
        if origin_missing:git(clone,'remote','set-url','origin',(root/'nonexistent').as_uri())
        env={**os.environ,'PUSH_BEFORE':before,'PUSH_AFTER':after}
        p=subprocess.run(['bash',str(script)],cwd=clone,env=env,capture_output=True,text=True)
        got=p.stdout.strip() if p.returncode==0 else None
        assert got==expected,(name,got,p.returncode,p.stderr)
        count+=1;print('PASS',name)
    case('new file, fetch shallow before',empty,first,a)
    case('unchanged file',first,same,'')
    case('changed file, fetch shallow before',same,second,b)
    case('311 additional paths',second,many,a)
    case('comment-only refusal',many,invalid,None)
    case('deleted refusal',invalid,deleted,None)
    case('symlink refusal',deleted,symlink,None)
    case('divergent endpoints',second,side,b)
    case('divergent reverse',side,second,b)
    case('dirty worktree ignored',same,second,b,dirty=True)
    case('zero before','0'*40,second,None)
    case('missing before','',second,None)
    case('unknown before','1'*40,second,None)
    case('wrong checkout',same,second,None,wrong=True)
    case('unavailable origin',same,second,None,origin_missing=True)
    case('identical endpoints',second,second,'')
    print(f'{count}/{count} cases passed')
