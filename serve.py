import os,re,http.server as h
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class S(h.ThreadingHTTPServer): request_queue_size=128
class H(h.SimpleHTTPRequestHandler):
    # byte ranges, so Safari can play and loop the videos
    def do_GET(self):
        m=re.fullmatch(r'bytes=(\d+)-(\d*)',self.headers.get('Range','')); p=self.translate_path(self.path)
        if not m or not os.path.isfile(p): return super().do_GET()
        n=os.path.getsize(p); a=int(m[1]); z=min(int(m[2] or n-1),n-1)
        if a>z: self.send_error(416); return
        self.send_response(206); self.send_header('Content-Type',self.guess_type(p)); self.send_header('Content-Range',f'bytes {a}-{z}/{n}'); self.send_header('Content-Length',str(z-a+1)); self.end_headers()
        with open(p,'rb') as f:
            f.seek(a); left=z-a+1
            try:
                while left>0:
                    c=f.read(min(65536,left)); self.wfile.write(c); left-=len(c)
            except (BrokenPipeError,ConnectionResetError): pass
    def end_headers(self): self.send_header('Cache-Control','no-cache'); self.send_header('Accept-Ranges','bytes'); super().end_headers()
S(('127.0.0.1',4550),H).serve_forever()
