require('node:child_process').execFileSync('python3',['publish.py'],{cwd:__dirname,stdio:'inherit'});
