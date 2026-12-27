# Live pictures: WakaTime week and the contribution table with a cat. GitHub runs this every morning.
import base64,json,os,sys,urllib.error,urllib.request
from banner import text
import kartlar as K
def get(u,h,b=None): return json.load(urllib.request.urlopen(urllib.request.Request(u,data=b,headers={'User-Agent':'profile-card',**h}),timeout=40))
LC=['#3d8fe0','#ffc53d','#3fb96b','#f0564a','#9b7bea','#c07a35']
def waka(d):
    tot=round(d['total_seconds']/60); L=[l for l in d['languages'] if l['total_seconds']>=60][:5]; mx=max([l['total_seconds'] for l in L] or [1])
    def f(t):
        o=f'<rect x="1" y="1" width="1198" height="298" rx="18" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="2"/>'+text('This week',64,72,24,'r',t['dim'])+text(f'{tot//60} h {tot%60:02d} m',62,152,72,'b',t['ink'])+text('coding time, from WakaTime',64,196,20,'r',t['dim'])
        o+=f'<g class="ti">'+''.join(f'<rect x="{66+i*16}" y="{232}" width="8" height="26" rx="4" fill="{K.SKY}" class="tk" style="animation-delay:{i*.09:.2f}s"/>' for i in range(24))+'</g>'
        if not L: o+=text('Nothing yet, the kettle is on.',600,160,24,'r',t['dim'])
        for i,l in enumerate(L):
            y=46+i*46; m=round(l['total_seconds']/60); w=max(10,360*l['total_seconds']/mx)
            o+=text(l['name'][:16],760,y+22,21,'b',t['ink'],'r')+f'<rect x="780" y="{y+4}" width="360" height="22" rx="7" fill="{t["pan2"]}"/><rect class="b" style="animation-delay:{.12*i:.2f}s;transform-origin:780px 0" x="780" y="{y+4}" width="{w:.0f}" height="22" rx="7" fill="{LC[i]}"/>'+text(f'{m//60}:{m%60:02d}',1128,y+21,16,'m',t['ink'],'r')
        return K.svg(1200,300,o,'.b{animation:gr 1.1s cubic-bezier(.2,.8,.2,1) both}@keyframes gr{from{transform:scaleX(0)}}.tk{animation:tk 2.2s ease-in-out infinite}@keyframes tk{0%,30%,100%{opacity:.25}12%{opacity:1}}',f'WakaTime, last 7 days: {tot//60} hours {tot%60} minutes')
    K.save('waka',f)
def cat(cal):
    W=cal['weeks'][-53:]; T=26.0; S=21; X0=44; Y0=96
    C=['.k..k.....','kkkkk.....','kykyk....k','kkkkk....k','.kkkkkkkk.','.kkkkkkkk.','.k.k..k.k.']; C2=C[:-1]+['..kk..kk..']
    def f(t):
        base=['#1a2430','#1d4f8f','#2b78cf','#5aa6f0','#a9d2ff'] if t is K.D else ['#e6ebf0','#b5d5f7','#6fadeb','#2f7fd0','#174a80']
        lv={'NONE':0,'FIRST_QUARTILE':1,'SECOND_QUARTILE':2,'THIRD_QUARTILE':3,'FOURTH_QUARTILE':4}; o=f'<rect x="1" y="1" width="1198" height="288" rx="18" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="2"/>'; css=''
        for i,w in enumerate(W):
            a=(i+.5)/53*46+1; cells=''
            for d in w['contributionDays']:
                l=lv[d['contributionLevel']]; r=f'<rect x="{X0+i*S}" y="{Y0+d["weekday"]*S}" width="17" height="17" rx="4" fill="{base[l]}"/>'
                if l: cells+=r
                else: o+=r
            if cells: o+=f'<g class="w{i}">{cells}</g>'; css+=f'.w{i}{{animation:w{i} {T}s infinite}}@keyframes w{i}{{0%,{a-.8:.1f}%{{transform:none}}{a+.4:.1f}%{{transform:translateY(-9px)}}{a+1.6:.1f}%{{transform:none}}{100-a-1.6:.1f}%{{transform:none}}{100-a-.4:.1f}%{{transform:translateY(-9px)}}{100-a+.8:.1f}%,100%{{transform:none}}}}'
        P={'k':'#2a2e38' if t is K.L else '#4a5262','y':K.YEL}
        o+=f'<g class="go"><g class="fl"><g class="s1">{K.px(C,-25,0,6,P)}</g><g class="s2">{K.px(C2,-25,0,6,P)}</g></g></g>'
        o+=text(f'{cal["totalContributions"]} contributions in the last year',X0,268,18,'r',t['dim'])+text('Piksel is on patrol',X0+53*S-4,268,18,'r',t['dim'],'r')
        css+=f'.go{{animation:go {T}s linear infinite}}@keyframes go{{0%{{transform:translate({X0+4}px,46px)}}50%{{transform:translate({X0+53*S-12}px,46px)}}100%{{transform:translate({X0+4}px,46px)}}}}.fl{{animation:fl {T}s steps(1) infinite}}@keyframes fl{{0%{{transform:scaleX(-1)}}50%,100%{{transform:none}}}}.s1{{animation:st .5s steps(1) infinite}}.s2{{animation:st .5s steps(1) -.25s infinite}}@keyframes st{{0%{{opacity:1}}50%,100%{{opacity:0}}}}'
        return K.svg(1200,290,o,css,f'{cal["totalContributions"]} contributions in the last year')
    K.save('cat',f)
if __name__=='__main__':
    u=os.environ.get('GITHUB_REPOSITORY_OWNER','Apof1')
    q='query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionLevel weekday}}}}}}'
    r=get('https://api.github.com/graphql',{'Authorization':'bearer '+os.environ['GITHUB_TOKEN']},json.dumps({'query':q,'variables':{'u':u}}).encode()); cat(r['data']['user']['contributionsCollection']['contributionCalendar'])
    k=os.environ.get('WAKATIME_API_KEY')
    if k:
        try: waka(get('https://api.wakatime.com/api/v1/users/current/stats/last_7_days',{'Authorization':'Basic '+base64.b64encode(k.strip().encode()).decode()})['data'])
        except urllib.error.HTTPError as e: print('::warning::WakaTime',e.code,e.read()[:200].decode('utf8','replace'))  # the cat must still be drawn
    else: print('WAKATIME_API_KEY yok, WakaTime resmi eskisi gibi kaldi')
