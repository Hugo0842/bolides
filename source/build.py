import subprocess,os
r=subprocess.run(['npx','esbuild','main.js','--bundle','--minify','--format=iife','--charset=utf8','--outfile=out.js','--log-level=warning'],capture_output=True,text=True);print(r.stderr[-2500:]);assert r.returncode==0
p=open('/home/claude/potager/index.html').read();f=p[p.index("<style>@font-face"):];f=f[:f.index('</style>')+8];i=p.index("<script>(()=>{function e(e,t,n,r)");peer=p[i:p.index('</script>',i)+9]
j=open('out.js').read().replace('</script','<\\/script');o=open('page.html').read().replace('{{FONTS}}',f).replace('{{PEER}}',peer).replace('{{GAME}}',j);os.makedirs('site',exist_ok=True);open('site/index.html','w').write(o);open('test.html','w').write(o.replace('<body>','<body><script>window.__test=1</script>',1));print(len(o)//1024,'Ko')
