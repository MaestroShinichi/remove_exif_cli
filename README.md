# remove_exif_cli

画像ファイルに含まれる Exif メタデータ（撮影日時、GPS位置情報、カメラ機種名など）を、**再エンコードなしの無劣化（ロスレス）**で確認・削除するためのシンプルな Python 製 CLI ツールです。

SNSやブログへ写真をアップロードする前のプライバシー保護や、位置情報漏洩対策としてローカル環境で安全に利用できます。

> **関連リポジトリ:** ブラウザ上で動作する版は [remove_exif](https://github.com/MaestroShinichi/remove_exif) をご覧ください。

---

## 機能

* **`show_exif.py`**: 画像ファイル内の Exif 情報（`0th`, `Exif`, `GPS`, `1st`, `Interop`）を一覧表示します。削除前後の確認に便利です。
* **`remove_exif.py`**: 元画像に手を加えず別ファイルへコピーしたうえで、Exif 領域のバイナリデータのみを無劣化で削除します。

## 動作要件

* Python 3.8 以上
* [piexif](https://pypi.org/project/piexif/)

## セットアップ

リポジトリをクローンし、依存ライブラリをインストールします。

```bash
git clone https://github.com/MaestroShinichi/remove_exif_cli.git
cd remove_exif_cli

# 仮想環境を使う場合（推奨）
python3 -m venv .venv
source .venv/bin/activate

pip install piexif
```

*(※ `requirements.txt` を配置する場合は `pip install -r requirements.txt` で導入可能です)*

## 使い方

### 1. Exif 情報の確認 (`show_exif.py`)

```bash
python3 show_exif.py <画像ファイルパス>
```

**実行例:**

```bash
python3 show_exif.py sample.jpg
```

Exif が含まれていない場合は「`Exif情報は含まれていません。（削除済み、または元々なし）`」と表示されます。

### 2. Exif 情報の無劣化削除 (`remove_exif.py`)

```bash
python3 remove_exif.py <入力画像パス> <出力画像パス>
```

**実行例:**

```bash
python3 remove_exif.py input/photo.jpg output/photo_clean.jpg
```

* 出力先ディレクトリが存在しない場合は自動的に作成されます。
* 元ファイルを誤って上書きしないよう、入力と出力に同じパスを指定した場合はエラーで停止します。
* 処理中にエラーが発生した場合、不完全な出力ファイルは自動的に削除されます。

## 注意事項

* `piexif` の仕様上、主な対応フォーマットは **JPEG / WebP / TIFF** です（PNG などの非対応形式を読み込むとエラーになります）。
* 画像の回転情報（`Orientation` タグ）も削除されるため、スマホ等で縦向きに撮影した画像は、削除後に向きが変わって表示される場合があります。

## ライセンス

MIT License
