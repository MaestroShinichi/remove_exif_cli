from pathlib import Path
import shutil
import sys
import piexif


def remove_exif_lossless(input_path: str, output_path: str):
  in_file = Path(input_path)
  out_file = Path(output_path)

  # 入力ファイルの存在チェック
  if not in_file.is_file():
    print(f"エラー: 入力ファイルが見つかりません -> {input_path}")
    sys.exit(1)

  # 誤って同じファイルを指定していないかチェック（resolveで実体パスを比較）
  if in_file.resolve() == out_file.resolve():
    print(
        "エラー:"
        " 入力と出力に同じファイルが指定されています。別のファイル名を指定してください。"
    )
    sys.exit(1)

  try:
    # 出力先フォルダが存在しない場合は自動作成
    out_file.parent.mkdir(parents=True, exist_ok=True)

    # 元ファイルをコピーしてから、コピー先のExif領域だけをバイナリ削除
    shutil.copy2(in_file, out_file)
    piexif.remove(str(out_file))
    print(f"無劣化でExifを削除しました: {in_file.name} -> {out_file}")

  except Exception as e:
    # 処理に失敗した場合、作りかけのコピーファイルが残っていたら掃除する
    if out_file.exists():
      out_file.unlink()
    print(f"エラー: Exifの削除に失敗しました -> {e}")
    sys.exit(1)


if __name__ == "__main__":
  # 引数がちょうど2つ（スクリプト名を含めて3つ）かチェック
  if len(sys.argv) != 3:
    script_name = Path(sys.argv[0]).name
    print(f"使い方: python3 {script_name} <入力画像パス> <出力画像パス>")
    sys.exit(1)

  remove_exif_lossless(sys.argv[1], sys.argv[2])