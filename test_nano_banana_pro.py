"""
Nano Banana Pro (gemini-3-pro-image-preview) 画像生成テストスクリプト
"""
import os
from io import BytesIO

from google import genai
from google.genai.types import GenerateContentConfig, Modality
from PIL import Image


def main():
    # API Key の確認
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("エラー: GEMINI_API_KEY 環境変数が設定されていません")
        return

    # クライアント初期化
    client = genai.Client(api_key=api_key)

    # プロンプト
    prompt = "A cute cat wearing a tiny hat, digital art style"

    print(f"プロンプト: {prompt}")
    print("画像を生成中...")

    # 画像生成リクエスト
    response = client.models.generate_content(
        model="gemini-3-pro-image-preview",
        contents=prompt,
        config=GenerateContentConfig(
            response_modalities=[Modality.TEXT, Modality.IMAGE],
        ),
    )

    # 結果の処理
    for i, part in enumerate(response.candidates[0].content.parts):
        if part.text:
            print(f"テキスト応答: {part.text}")
        elif part.inline_data:
            image = Image.open(BytesIO(part.inline_data.data))
            output_path = f"output_{i}.png"
            image.save(output_path)
            print(f"画像を保存しました: {output_path}")

    print("完了!")


if __name__ == "__main__":
    main()
