import requests

# APIのエンドポイントURL
url = "https://api.lolicon.app/setu/v2?r18=1&num=20&keyword=search_term"

try:
    response = requests.get(url)
    response.raise_for_status()  # HTTPエラーがあれば例外を発生させる
    
    # レスポンスをJSONとして解析
    data = response.json()
    
    # "data"キーのリストを取得
    illustrations = data.get("data", [])
    
    if not illustrations:
        print("データが見つかりませんでした。")
    else:
        # リストの各要素をループ処理
        for item in illustrations:
            # タイトルを取得
            title = item.get("title", "タイトルなし")
            
            # 画像のURLを取得
            urls = item.get("urls", {})
            image_url = urls.get("original", "URLなし")
            
            print(f"タイトル: {title}")
            print(f"URL: {image_url}")
            print("-" * 20)

except requests.exceptions.RequestException as e:
    print(f"エラーが発生しました: {e}")
