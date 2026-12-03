import json
from flask import Flask, jsonify, request
from gevent.pywsgi import WSGIServer

app = Flask(__name__)
token ='dXh8WY2TsQsBBVd8WQvF2nsYL1_YLdolvzLUJRScV0wNTKdN7yRTFNxczUJmhCNQXk_4fpCEgM5K8KMWwdOweRQWGNoPG_XKQyio'

@app.route('/api/datasync', methods=['POST'])
  
def handle_request():
 datas = json.loads(request.data)['data']

 return jsonify(json.loads(datas)["token"]),200

if __name__ == '__main__':
  http_server = WSGIServer(('172.18.16.1', 8080), app)
  http_server.serve_forever()
#    app.run(host="172.18.16.1", port=8080)
#    web.run_app(app, host="172.18.16.1", port=8080)