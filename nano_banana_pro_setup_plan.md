# Nano Banana Pro (Gemini 3 Pro Image) 画像生成セットアップ計画

## 概要

Google Gemini API の **Nano Banana Pro**（正式名: `gemini-3-pro-image-preview`）を使用して画像生成を行うための環境構築手順です。

---

## Step 1: Google AI Studio で API Key を取得

### 1.1 Google AI Studio にアクセス

1. ブラウザで以下のURLを開く:
   ```
   https://aistudio.google.com/
   ```

2. Googleアカウントでログイン

### 1.2 API Key を発行

1. 左側メニューから **「Get API key」** をクリック
2. **「Create API key」** ボタンをクリック
3. プロジェクトを選択（または新規作成）
4. 生成された API Key をコピーして安全な場所に保存

> **注意**: API Key は他人に公開しないでください。GitHubなどにアップロードしないよう注意。

### 1.3 課金設定（必要な場合）

Nano Banana Pro は有料機能のため、課金設定が必要な場合があります:

1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. プロジェクトを選択
3. 「お支払い」から請求先アカウントをリンク

---

## Step 2: uv で Python 環境をセットアップ

[uv](https://docs.astral.sh/uv/) は高速な Python パッケージマネージャーです。仮想環境の作成と依存関係管理をクリーンに行えます。

### 2.1 uv のインストール

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# または Homebrew (macOS)
brew install uv
```

インストール確認:
```bash
uv --version
```

### 2.2 プロジェクトの初期化とパッケージインストール

```bash
cd /Users/a_t/project/slide-generater-v1

# 仮想環境を作成
uv venv

# パッケージをインストール
uv pip install google-genai pillow --python-platform macos --python-version 3.12
```

> **注意**: M4 Mac でビルドエラーが発生する場合は `--python-platform macos --python-version 3.12` オプションを追加してください。

### 2.3 仮想環境の有効化（任意）

uv コマンドは自動で `.venv` を使用しますが、手動で有効化する場合:

```bash
source .venv/bin/activate
```

---

## Step 3: 環境変数の設定

取得した API Key を環境変数に設定します。

### macOS / Linux

ターミナルで実行:
```bash
export GEMINI_API_KEY="your-api-key-here"
```

永続化する場合は `~/.zshrc` または `~/.bashrc` に追加:
```bash
echo 'export GEMINI_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### Windows (PowerShell)

```powershell
$env:GEMINI_API_KEY = "your-api-key-here"
```

### .env ファイルを使う場合

プロジェクトルートに `.env` ファイルを作成:
```
GEMINI_API_KEY=your-api-key-here
```

> **重要**: `.env` ファイルは `.gitignore` に追加してください。

---

## Step 4: テストスクリプトの作成

`test_nano_banana_pro.py` を作成:

```python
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
```

---

## Step 5: テスト実行

```bash
# uv を使って実行（推奨）
uv run python test_nano_banana_pro.py

# または仮想環境を有効化している場合
python test_nano_banana_pro.py
```

### 成功時の出力例

```
プロンプト: A cute cat wearing a tiny hat, digital art style
画像を生成中...
画像を保存しました: output_1.png
完了!
```

### よくあるエラーと対処法

| エラー | 原因 | 対処法 |
|--------|------|--------|
| `GEMINI_API_KEY 環境変数が設定されていません` | API Key未設定 | Step 2 を確認 |
| `API key not valid` | API Key が無効 | Google AI Studio で再発行 |
| `Billing account required` | 課金設定が必要 | Step 1.3 を参照 |
| `Model not found` | モデル名が間違っている | `gemini-3-pro-image-preview` を確認 |

---

## オプション設定

### アスペクト比の指定

```python
from google.genai.types import ImageConfig

config=GenerateContentConfig(
    response_modalities=[Modality.TEXT, Modality.IMAGE],
    image_config=ImageConfig(
        aspect_ratio="16:9",  # "1:1", "4:3", "16:9" など
    ),
)
```

### 画像サイズの指定

```python
image_config=ImageConfig(
    image_size="2K",  # "1K", "2K", "4K"
)
```

---

## 参考リンク

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API 画像生成ドキュメント](https://ai.google.dev/gemini-api/docs/image-generation)
- [Gemini 3 Developer Guide](https://ai.google.dev/gemini-api/docs/gemini-3)
- [google-genai PyPI](https://pypi.org/project/google-genai/)
- [uv 公式ドキュメント](https://docs.astral.sh/uv/)

---

## uv クイックリファレンス

| コマンド | 説明 |
|---------|------|
| `uv init` | プロジェクト初期化 |
| `uv add <package>` | パッケージ追加 |
| `uv remove <package>` | パッケージ削除 |
| `uv sync` | 依存関係を同期（他環境で復元時） |
| `uv run <command>` | 仮想環境内でコマンド実行 |
| `uv lock` | ロックファイル更新 |

---

## チェックリスト

- [ ] Google AI Studio で API Key を取得した
- [ ] uv をインストールした
- [ ] `uv init` でプロジェクトを初期化した
- [ ] `uv add google-genai pillow` で依存パッケージを追加した
- [ ] 環境変数 `GEMINI_API_KEY` を設定した（または .env ファイルを作成）
- [ ] テストスクリプトを作成した
- [ ] `uv run python test_nano_banana_pro.py` で画像が生成された
