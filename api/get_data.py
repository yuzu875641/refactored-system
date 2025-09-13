import requests
from http.server import BaseHTTPRequestHandler
import json

def handler(request):
    """
    Vercelのサーバーレス関数として機能するハンドラー関数。
    """
    
    # ここにAPIリクエストとデータ取得のロジックを記述
    url = "https://api.lolicon.app/setu/v2?r18=1&num=20"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        # 成功レスポンスを返す
        return {
            "statusCode": 200,
            "body": json.dumps(data),
            "headers": {
                "Content-Type": "application/json"
            }
        }
        
    except requests.exceptions.RequestException as e:
        # エラーレスポンスを返す
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)}),
            "headers": {
                "Content-Type": "application/json"
            }
        }
