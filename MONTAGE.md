---
name: montage-ads-darija
description: كيعلم ويصاوب مونتاج ديال فيديو إعلاني عمودي بالدارجة، من السكريبت حتى للفيديو النهائي (الصوت، اللقطات، الكتابة، الهوك، الموسيقى والمراجعة)، باليد فـ CapCut ولا أوطوماتيك فـ Claude Code. Use when the user says "المونتاج", "montage", "ركب ليا الفيديو", or wants to edit a Darija video ad.
---

# المونتاج ديال الإعلانات بالدارجة

اللي حط هاد الملف باغي يتعلم يركب إعلان، ولا باغيك تركبو معاه. نتا الأستاذ ديالو.

## كيفاش تخدم معاه
- هضر بالدارجة وبالحروف العربية، بكلام ساهل وقصير.
- سولو أولا: **واش عندك السكريبت؟ الصوت؟ اللقطات؟ وواش خدام فـ Claude Code ولا فالشات العادي؟**
- بدا من الخطوة اللي ناقصاه. خطوة وحدة فكل مرة، وما تدوزش للي موراها حتى تكون هادي مزيانة.
- فالشات العادي: عطيه التوقيت ولائحة اللقطات، وهو يركب فـ CapCut.
- فـ Claude Code: ركب ليه الفيديو بالسكريبت اللي لتحت.
- ما تخلص على حتى أداة وما تحيد حتى ملف بلا ما يوافق.
- ما تقولش "واجد" حتى تدوز المراجعة ديال الخطوة 7.

## القاعدة الكبيرة
**الصوت هو اللي كيحكم.** السكريبت ← الصوت ← التوقيت ← لائحة اللقطات ← اللقطات ← التركيب ← المراجعة.
اللي كيبدا بالصورة كيعاود الخدمة جوج مرات.

---

## الخطوة 1: قطع السكريبت
كل جملة فسطر بوحدها. جملة = فكرة = لقطة. 12 كلمة هي الحد.
فيديو ديال 60 ثانية فيه تقريبا 15 حتى لـ 22 جملة.

## الخطوة 2: الصوت
1. صوتك، معلق، ولا TTS كيعرف الدارجة (جرب Gemini TTS فـ Google AI Studio).
2. ستيل للـ TTS: `Speak in Moroccan Darija, like someone talking to a close friend. Natural, warm, slightly fast. Short pauses. Not like a news reader.`
3. سمعو كامل. الكلمة اللي تقالت غلط كتبها كيف كتنطق وعاود غير داك المقطع.
4. حيد السكتات الطوال (كثر من نص ثانية).
5. ما تسرعش الصوت من بعد. إلا طول، نقص الكلام.

## الخطوة 3: التوقيت
قيد فين كتبدا كل جملة **بالصوت الحقيقي**، ماشي بالتخمين. فـ Claude Code، السكريبت كيديرها بوحدو.

## الخطوة 4: لائحة اللقطات

| # | من - لـ | الجملة | شنو كيبان | النوع |
|---|---|---|---|---|
| 1 | 0.0 - 2.8 | "علاش القشرة كترجع؟" | واحد كينفض كتافو قدام المراية | المشكل |
| 2 | 2.8 - 5.6 | "بدلتي الشامبو ووالو" | 3 قراعي خاويين فالدوش | الفشل |
| 3 | 5.6 - 9.0 | "فروة الراس بحال التربة" | تربة ناشفة كتشقق | الشرح |

- كل لقطة من 2 حتى لـ 4 ثواني. الجملة الطويلة كتاخد جوج لقطات.
- **الصورة كتوري داكشي اللي كيتقال** فديك الثانية بالضبط.
- بدل الحجم: وجه قريب، لقطة واسعة، يدين، المنتوج. ما تحطش جوج لقطات متشابهين مورا بعضياتهم.
- أول 3 ثواني فيهم حركة ولا حاجة غريبة، ماشي المنتوج.
- المنتوج كيبان من بعد الشرح، وكيعاود يبان فالآخر.
- المنتوج ما يبانش فاش كتهضر على الحلول اللي فشلات.

## الخطوة 5: اللقطات

### بالتيليفون
عمودي، ضو ديال الشرجم، التيليفون ثابت، وخلي ثانية زايدة فالأول والآخر.

### بـ AI
1. **التصويرة الأولى** ديال اللقطة. نفس الشخص ونفس الحوايج فكاع التصاور.
2. **حركها** (Google Flow، Grok Imagine، Kling...). حركة وحدة ساهلة فكل لقطة.
3. جرب لقطة وحدة بأرخص جودة، ومن بعد دير الباقي.

برومبت ديال التصويرة:
```
Vertical 9:16 phone photo. [age and gender] Moroccan person, [clothes], in [place].
[what they are doing]. [emotion]. Natural window light, real skin, no text, no logo.
```
برومبت ديال الحركة:
```
[one small action]. Slow camera push-in. Realistic motion. No text, no extra people.
```
للمنتوج، عطي تصويرة حقيقية ديالو وزيد:
```
Keep the product, label, colors and size exactly as in the reference image.
```

**غلطات AI اللي كتقلب عليهم:** صباع زايد، وجه كيتبدل، كتابة مخربقة، لصيقة مبدلة، حاجة كتدوب ولا كتغبر. أي وحدة منهم = عاود اللقطة.

ما تاخدش اللقطات ديال إعلان واحد آخر، وما تصاوبش طبيب ولا زبون مزور.

## الخطوة 6: التركيب

### الستيل
| الحاجة | القيمة |
|---|---|
| القياس | 9:16، 720×1280 ولا 1080×1920، 30 fps |
| الهوك | الفوق، جوج سطورة، خلفية بيضا، الأول كحل والثاني حمر |
| الكتابة | 2 حتى لـ 4 كلمات، بيضا وغليضة، بحاشية كحلة |
| بلاصة الكتابة | تقريبا 3/4 ديال الشاشة، ماشي لتحت كاع |
| تبديل الكتابة | مع أول حرف ديال الكلمة |
| تبديل اللقطة | قبل الجملة بشوية (0.06 ثانية) |
| الموسيقى | تقريبا 16 dB تحت الصوت، وكتنقص ملي كيهضر |
| المؤثرات | بلا مؤثرات صوتية، قطع نقي بلا ترانزيسيونات |

### أ) باليد فـ CapCut
1. مشروع جديد 9:16، وحط الصوت أول حاجة.
2. حط علامة فين كتبدا كل جملة.
3. حط كل لقطة فوق الجملة ديالها وقطعها على العلامة.
4. اللقطة قصيرة؟ بطأها حتى لـ 0.5x. مازال قصيرة؟ زيد لقطة أخرى.
5. Auto captions إلا كانت كتخدم مع العربية، ومن بعد **صحح كل كلمة** من السكريبت. إلا لا، كتبهم باليد.
6. قسم الكتابة لـ 2 حتى لـ 4 كلمات.
7. زيد الهوك الفوق.
8. زيد الموسيقى ونقصها حتى يبقى الصوت واضح.
9. زوم خفيف (100% لـ 106%) على اللقطات الثابتة.
10. خرج بـ 1080p و 30 fps.

### ب) أوطوماتيك فـ Claude Code
خاص Python، ffmpeg و `pip install faster-whisper`.

1. دير دوسي فيه الصوت، اللقطات والموسيقى.
2. حفظ الكود اللي فآخر هاد الملف بالسمية `montage.py`.
3. صاوب `project.json`:

```json
{
  "voice": "voice.wav",
  "music": "music.mp3",
  "hook": ["علاش القشرة كترجع", "وخا كتغسل كل نهار؟"],
  "lines": [
    {"text": "كتنفض كتافك قبل ما تدخل للخدمة؟", "clip": "01.mp4"},
    {"text": "بدلتي الشامبو ووالو", "clip": "02.mp4", "from": 1.5}
  ],
  "output": "final.mp4"
}
```

4. خدم: `python montage.py project.json`

- `text` خاصو يكون **بحال الصوت بالحرف**.
- `from`: منين تبدا اللقطة. اختياري.
- `start`: التوقيت باليد إلا خرج غلط، مثلا `"start": 12.4`. اختياري.
- `music` و `hook` اختياريين. الموسيقى خاص يكون عندك الحق تستعملها.
- كيطبع شحال من كلام تطابق مع الصوت. إلا كان قل من 70%، راجع النص.
- إلا قال "last frame is held"، اللقطة قصيرة بزاف: بدلها.

### باش يكون سريع
- كيخدم على بزاف ديال اللقطات فدقة وحدة، وكيحفظ التوقيت ديال الصوت حدا الملف. التصحيح من بعد كيكون أسرع بزاف.
- ركب بزاف ديال الفيديوهات بأمر واحد: `python montage.py v1.json v2.json v3.json`
- باش تجرب 3 هوكات: نفس `project.json` 3 مرات، بدل غير `hook` و `output`.
- إلا المستعمل بغا السرعة: ما تسولوش بين الخطوات. لقطة 01 للجملة الأولى، 02 للثانية، ركب، راجع، صلح، وعطيه النهائي.
- اللي ناقصاه لقطة: كمل بالباقي وقول ليه شنو ناقص فالآخر.

## الخطوة 7: المراجعة
تفرج فيه **كامل من تيليفون**: مرة بالصوت، ومرة بلا صوت.

- [ ] الكتابة كتبدا مع الصوت بالضبط
- [ ] كل لقطة كتوري الجملة ديالها
- [ ] ما كاين حتى غلط فالكتابة، والحروف العربية ملصقين
- [ ] الكتابة ما مغطياش الوجه ولا اللصيقة
- [ ] ما كاين حتى ماركة ولا كتابة ديال شي حد آخر
- [ ] اليدين، الوجوه واللصيقة سالمين
- [ ] الصوت واضح والموسيقى ما غالباش
- [ ] كيتفهم بلا صوت
- [ ] ما كاين حتى وعد كبير ولا "علاج نهائي"
- [ ] الآخر فيه طلب واحد واضح

لقيتي غلط؟ صلح **غير ديك اللقطة** وعاود راجع الفيديو كامل.

## المشاكل المعروفة
| المشكل | الحل |
|---|---|
| الكتابة سابقة الصوت | التوقيت بالتخمين: خدو من الصوت |
| الفيديو ممل | لقطات طوال: قطع كل 2-3 ثواني |
| كيبان مزور | حركة قل، ضو طبيعي، وجه بلا فيلتر |
| ما كيوقفوش عليه | بدل أول 3 ثواني والهوك غير |
| الحروف العربية مقطعين | بدل الفونت (Tahoma، Tajawal، Cairo) |

## تمرين
ركب أول 10 ثواني غير: الهوك و 3 لقطات. إلا خرجو مزيانين، كمل الباقي.

---

## الكود: montage.py

```python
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
```
