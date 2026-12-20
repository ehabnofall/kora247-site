import json, os, urllib.request
T = os.environ['FACEBOOK_PAGE_TOKEN']; P = '1467601473107029'
def g(path):
    try:
        with urllib.request.urlopen(f'https://graph.facebook.com/v21.0/{path}{"&" if "?" in path else "?"}access_token={T}', timeout=30) as r: return json.loads(r.read())
    except Exception as e: return {'error': str(e), 'body': getattr(e, 'read', lambda: b'')().decode()[:400]}
print('page', g(f'{P}?fields=name,instagram_business_account'))
print('perms', g('me/permissions'))
d = g(f'debug_token?input_token={T}'); print('debug', {k: d.get('data', {}).get(k) for k in ('type', 'scopes', 'expires_at', 'app_id')} if 'data' in d else d)
