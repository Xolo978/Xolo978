import json, urllib.request, html, pathlib, datetime, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
def request(url, payload=None):
    headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'}
    if payload is not None: headers.update({'Content-Type':'application/json','Referer':'https://leetcode.com/'})
    with urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(payload).encode() if payload is not None else None, headers=headers),timeout=30) as r: return json.load(r)
def lc():
    q='query ($username: String!) { userContestRanking(username: $username) { rating attendedContestsCount } userContestRankingHistory(username: $username) { attended rating } }'
    d=request('https://leetcode.com/graphql/',{'query':q,'variables':{'username':'Xolo_12'}})['data']; r=d['userContestRanking']; return round(r['rating']),r['attendedContestsCount'],[x['rating'] for x in d['userContestRankingHistory'] if x['attended']]
def ac():
    d=request('https://atcoder.jp/users/Xolo/history/json'); d=[x for x in d if x['IsRated']]; d.sort(key=lambda x:x['EndTime']); return d[-1]['NewRating'],len(d),[x['NewRating'] for x in d]
def card(name,user,color,data=None):
    rating,count,history=data if data else ('—','—',[])
    lo=min(history,default=0); hi=max(history,default=1); points=' '.join(f'{24+312*i/max(1,len(history)-1):.1f},{151-43*(v-lo)/max(1,hi-lo):.1f}' for i,v in enumerate(history))
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d') if data else 'Awaiting first refresh'
    peak=round(max(history)) if history else '—'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="360" height="192" viewBox="0 0 360 192"><rect x="1" y="1" width="358" height="190" rx="12" fill="#0d1117" stroke="#30363d"/><g font-family="Arial,sans-serif"><text x="24" y="30" fill="{color}" font-size="17" font-weight="bold">{name}</text><text x="336" y="30" text-anchor="end" fill="#8b949e" font-size="12">{user}</text><text x="24" y="72" fill="#f0f6fc" font-size="34" font-weight="bold">{rating}</text><text x="336" y="57" text-anchor="end" fill="#8b949e" font-size="12">Peak: {peak}</text><text x="336" y="75" text-anchor="end" fill="#8b949e" font-size="12">Contests: {count}</text><text x="24" y="91" fill="#8b949e" font-size="11">CONTEST RATING</text><path d="M24 151 H336" stroke="#30363d"/><polyline points="{points}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/><text x="24" y="177" fill="#8b949e" font-size="11">{stamp}</text></g></svg>'''
def main():
    failed=False
    for name,user,color,fetch in [('LeetCode','Xolo_12','#ffa116',lc),('AtCoder','Xolo','#b58b65',ac)]:
        p=ROOT/'assets'/f'{name.lower()}.svg'
        try: p.write_text(card(name,user,color,fetch()),encoding='utf-8')
        except Exception as e:
            print(f'{name}: {e}',file=sys.stderr); failed=True
            if not p.exists(): p.write_text(card(name,user,color),encoding='utf-8')
    return int(failed)
if __name__=='__main__': sys.exit(main())
