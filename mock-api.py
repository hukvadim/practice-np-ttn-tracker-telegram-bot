from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import json,re
FIX=json.loads((Path(__file__).parent/'fixtures.json').read_text(encoding='utf-8'))
class Handler(BaseHTTPRequestHandler):
 def respond(self,status,obj):
  data=json.dumps(obj,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def do_POST(self):
  if self.path!='/tracking':return self.respond(404,{'error':'unknown_route'})
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 1<=n<=4096:return self.respond(400,{'error':'invalid_request'})
   body=json.loads(self.rfile.read(n));ttn=body.get('ttn');alias=body.get('chat_alias')
   if not isinstance(ttn,str) or not re.fullmatch('[0-9]{14}',ttn):return self.respond(400,{'error':'invalid_format'})
   if not isinstance(alias,str) or ttn not in FIX['allowed'].get(alias,[]):return self.respond(403,{'error':'not_allowed'})
   record=FIX['records'].get(ttn)
   if record is None:return self.respond(404,{'error':'not_found'})
   return self.respond(record['http'],{k:v for k,v in record.items() if k!='http'})
  except (ValueError,TypeError,AttributeError):return self.respond(400,{'error':'invalid_request'})
 def log_message(self,*a):pass
if __name__=='__main__':ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
