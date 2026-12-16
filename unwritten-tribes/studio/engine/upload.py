"""Upload a video to YouTube (Data API v3, resumable). Auth header is injected by the session proxy.
usage: python engine/upload.py ep01 long|short [--privacy private]
"""
import json, os, sys, urllib.request, urllib.error
ep, cut = sys.argv[1], sys.argv[2]
privacy = sys.argv[sys.argv.index('--privacy') + 1] if '--privacy' in sys.argv else 'private'
m = json.load(open(f'{ep}/meta.json'))[cut]
H = {'Authorization': 'Bearer PROXY_INJECTED'}

def req(url, data=None, method='GET', headers=None):
    r = urllib.request.Request(url, data=data, method=method, headers={**H, **(headers or {})})
    try: return urllib.request.urlopen(r, timeout=600)
    except urllib.error.HTTPError as e: sys.exit(f'HTTP {e.code}: {e.read().decode()[:800]}')

body = {'snippet': {k: m[k] for k in ('title', 'description', 'tags', 'categoryId')} | {'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'},
        'status': {'privacyStatus': privacy, 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': True}}
size = os.path.getsize(m['file'])
r = req('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',
        json.dumps(body).encode(), 'POST', {'Content-Type': 'application/json; charset=UTF-8',
                                            'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)})
loc = r.headers['Location']
with open(m['file'], 'rb') as f:
    vid = json.load(req(loc, f.read(), 'PUT', {'Content-Type': 'video/mp4', 'Content-Length': str(size)}))
print(cut, 'uploaded:', vid['id'], vid['status']['privacyStatus'], 'https://youtu.be/' + vid['id'])
if m.get('thumb') and os.path.exists(m['thumb']):
    try:
        req(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid['id']}", open(m['thumb'], 'rb').read(), 'POST', {'Content-Type': 'image/jpeg'})
        print('thumbnail set')
    except SystemExit as e: print('thumbnail not set:', e)
json.dump(vid, open(f"build/{ep}/uploaded_{cut}.json", 'w'), indent=1)
