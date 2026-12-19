import json
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import Request, urlopen


def public_data(query):
    params = parse_qs(query)
    coords=(params['latitude'][0],params['longitude'][0])
    if coords not in [('12.97','77.59'),('25.59','85.14'),('28.61','77.21')]:
        raise ValueError('Pick a listed city')
    url='https://api.open-meteo.com/v1/forecast?latitude='+coords[0]+'&longitude='+coords[1]+'&current=wind_speed_10m,shortwave_radiation'
    req = Request(url, headers={'User-Agent': 'ProductPortfolio/1.0', 'Accept':'application/json'})
    with urlopen(req,timeout=9) as response:
        data = json.loads(response.read(2_000_000))
    return data

if __name__ == '__main__':
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from pathlib import Path

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            route = urlsplit(self.path)
            if route.path in ('/', '/index.html'):
                body = Path(__file__).with_name('index.html').read_bytes()
                mime = 'text/html; charset=utf-8'
            elif route.path == '/public-feed':
                try:
                    body = json.dumps(public_data(route.query)).encode()
                except Exception:
                    return self.send_error(502,'Public data unavailable')
                mime = 'application/json'
            else:
                return self.send_error(404)
            self.send_response(200)
            self.send_header('Content-Type',mime)
            self.send_header('Cache-Control','no-store')
            self.end_headers()
            self.wfile.write(body)

    print('Open http://127.0.0.1:8014',flush=True)
    ThreadingHTTPServer(('127.0.0.1',8014), Handler).serve_forever()
