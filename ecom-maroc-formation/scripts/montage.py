"""Vertical ad editor: voice + clips -> synced 720x1280 MP4 with captions, hook title and quiet music.
python montage.py project.json [project2.json ...]     (needs ffmpeg/ffprobe in PATH and: pip install faster-whisper)
project.json: voice, lines[{text, clip, from?, start?}], hook[2]?, music?, output?, font?, language?
"""
import difflib, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

W, H, FPS = 720, 1280, 30
MODEL = None

def run(*c, cwd=None):
    r = subprocess.run([str(x) for x in c], capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=cwd)
    if r.returncode: sys.exit('FAILED: ' + c[0] + '\n' + r.stderr[-1500:])
    return r.stdout

def dur(f): return float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f))

def norm(s):
    s = re.sub('[\u064b-\u065f\u0640]', '', s)
    s = re.sub('[أإآ]', 'ا', s).replace('ة', 'ه').replace('ى', 'ي')
    return re.sub(r'[\W_]', '', s).lower()

def word_times(voice, lang, script):
    """Start time of every script word: whisper timings mapped to our own text by character alignment."""
    cache, key = voice + '.words.json', [os.path.getsize(voice), int(os.path.getmtime(voice)), lang]
    try: d = json.load(open(cache, encoding='utf-8')); ws = d['words'] if d['key'] == key else None
    except Exception: ws = None
    if ws is None:
        global MODEL
        if MODEL is None:
            from faster_whisper import WhisperModel
            MODEL = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=min(8, os.cpu_count() or 4))
        segs, _ = MODEL.transcribe(voice, language=lang, word_timestamps=True, beam_size=1)
        ws = [[w.word, w.start, w.end] for s in segs for w in s.words or []]
        json.dump({'key': key, 'words': ws}, open(cache, 'w', encoding='utf-8'), ensure_ascii=False)
    heard, times = '', []
    for w, a, b in ws:
        n = norm(w)
        times += [a + (b - a) * i / max(1, len(n)) for i in range(len(n))]
        heard += n
    if not heard: sys.exit('No speech found in the voice file.')
    text = ''.join(norm(w) for w in script)
    m = {}
    for b in difflib.SequenceMatcher(None, text, heard, autojunk=False).get_matching_blocks():
        for i in range(b.size): m[b.a + i] = times[b.b + i]
    print(f'aligned {len(m) * 100 // max(1, len(text))}% of the script letters with the voice')
    if len(m) < len(text) * .5: print('WARNING: weak match. Is the script the same as the voice? Add "start" to lines that are off.')
    known = sorted(m)
    if not known: sys.exit('The script does not match the voice.')
    def at(i):
        if i in m: return m[i]
        a = [k for k in known if k < i]; b = [k for k in known if k > i]
        if a and b: return m[a[-1]] + (m[b[0]] - m[a[-1]]) * (i - a[-1]) / (b[0] - a[-1])
        return m[a[-1]] if a else m[b[0]]
    out, i = [], 0
    for w in script: out.append(at(i)); i += len(norm(w))
    return out

def ts(t):
    c = max(0, round(t * 100))
    return f'{c // 360000}:{c // 6000 % 60:02}:{c // 100 % 60:02}.{c % 100:02}'

def clean(s): return s.replace('\\', '').replace('{', '(').replace('}', ')').replace('\n', ' ')

def build(pj):
    pj = os.path.abspath(pj); base = os.path.dirname(pj)
    P = json.load(open(pj, encoding='utf-8-sig')); f = lambda x: os.path.join(base, x)
    L, voice = P['lines'], f(P['voice'])
    for x in [voice] + [f(l['clip']) for l in L] + ([f(P['music'])] if P.get('music') else []):
        if not os.path.exists(x): sys.exit('Missing file: ' + x)
    total = dur(voice) + .6
    words = [(k, w) for k, l in enumerate(L) for w in l['text'].split()]
    T = word_times(voice, P.get('language', 'ar'), [w for _, w in words])
    for i in range(1, len(T)): T[i] = max(T[i], T[i - 1])
    W_ = [[(w, t) for (k, w), t in zip(words, T) if k == n] for n in range(len(L))]
    starts = [float(l['start']) if 'start' in l else W_[n][0][1] for n, l in enumerate(L)]
    for n, l in enumerate(L):
        if 'start' in l:
            sh = starts[n] - W_[n][0][1]; W_[n] = [(w, t + sh) for w, t in W_[n]]
    cuts = [0.0] + [max(0, s - .06) for s in starts[1:]] + [total]
    for n in range(len(L)):
        if cuts[n + 1] - cuts[n] < .3: sys.exit(f'Line {n + 1} is only {cuts[n + 1] - cuts[n]:.2f} s long: set "start" on lines {n + 1}/{n + 2}.')
        print(f'{cuts[n]:6.2f} -> {cuts[n + 1]:6.2f}  {L[n]["clip"]}  {L[n]["text"][:50]}')
    font = P.get('font', 'Tahoma')
    ass = ['[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}', 'WrapStyle: 0', '', '[V4+ Styles]',
        'Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
        f'Style: Cap,{font},50,&H00FFFFFF,&H0,&H00000000,&H0,-1,0,0,0,100,100,0,0,1,4,0,2,50,50,330,-1',
        f'Style: H1,{font},38,&H00000000,&H0,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,10,0,8,40,40,120,-1',
        f'Style: H2,{font},38,&H001F1FE0,&H0,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,10,0,8,40,40,192,-1',
        '', '[Events]', 'Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text']
    ev = lambda s, e, st, t: ass.append(f'Dialogue: 0,{ts(s)},{ts(e)},{st},,0,0,0,,{clean(t)}')
    for st, t in zip(('H1', 'H2'), P.get('hook', [])): ev(0, total, st, t)
    chunks = []
    for ws in W_:
        i = 0
        while i < len(ws):
            k = 3 if len(ws) - i != 4 else 2
            chunks.append((ws[i][1], ' '.join(w for w, _ in ws[i:i + k]).strip('،.,؛;: '))); i += k
    for i, (s, t) in enumerate(chunks):
        e = chunks[i + 1][0] if i + 1 < len(chunks) else total
        if e > s and t: ev(s, e, 'Cap', t)
    out = f(P.get('output', 'final.mp4'))
    with tempfile.TemporaryDirectory() as tmp:
        open(os.path.join(tmp, 'a.ass'), 'w', encoding='utf-8').write('\n'.join(ass))
        def shot(n):
            l = L[n]
            fr = round(cuts[n + 1] * FPS) - round(cuts[n] * FPS); need = fr / FPS
            src, a = f(l['clip']), float(l.get('from', 0)); have = dur(src) - a
            if have <= .1: sys.exit(f'Line {n + 1}: "from" is past the end of {l["clip"]}')
            slow = min(2, max(1, need / have))   # short clip: slow down to half speed at most, then hold the last frame
            vf = (f'setpts={slow:.4f}*(PTS-STARTPTS),scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},'
                  f'tpad=stop_mode=clone:stop_duration={need:.2f},format=yuv420p')
            run('ffmpeg', '-y', '-v', 'error', '-ss', a, '-i', src, '-an', '-vf', vf, '-frames:v', fr, '-c:v', 'libx264', '-crf', 16, '-preset', 'ultrafast', os.path.join(tmp, f'{n}.mp4'))
            if need / have > 2: print(f'NOTE line {n + 1}: clip too short, last frame is held')
        with ThreadPoolExecutor(max(2, min(4, (os.cpu_count() or 4) // 2))) as ex: list(ex.map(shot, range(len(L))))
        names = [f"file '{n}.mp4'" for n in range(len(L))]
        open(os.path.join(tmp, 'l.txt'), 'w').write('\n'.join(names))
        cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-i', 'l.txt', '-i', voice]
        v = '[1:a]aresample=48000,loudnorm=I=-16:TP=-1.5,aresample=48000,apad'
        if P.get('music'):
            cmd += ['-stream_loop', '-1', '-i', f(P['music'])]
            au = (v + ',asplit[v][k];[2:a]aresample=48000,loudnorm=I=-32:TP=-6,aresample=48000[m];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[d];'
                  '[v][d]amix=inputs=2:duration=first:normalize=0')
        else: au = v
        au += f',alimiter=limit=0.9,afade=t=out:st={max(0, total - .5):.2f}:d=0.5[a]'
        run(*cmd, '-filter_complex', '[0:v]ass=a.ass[o];' + au, '-map', '[o]', '-map', '[a]', '-t', f'{total:.3f}', '-c:v', 'libx264', '-crf', 19, '-preset', 'veryfast',
            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out, cwd=tmp)
    print(f'DONE {out}  {dur(out):.1f} s')

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    for x in sys.argv[1:]: build(x)
