from pathlib import Path
import sys
import piexif


def show_exif(image_path: str):
  path = Path(image_path)
  if not path.is_file():
    print(f"エラー: ファイルが見つかりません -> {image_path}")
    sys.exit(1)

  print(f"=== Exif確認: {path.name} ===")
  try:
    exif_dict = piexif.load(str(path))
  except Exception as e:
    print(f"読み込みエラー（非対応形式または破損）: {e}")
    sys.exit(1)

  has_exif = False

  for ifd_name in ("0th", "Exif", "GPS", "1st", "Interop"):
    ifd_data = exif_dict.get(ifd_name)
    if not ifd_data:
      continue

    for tag_id, value in ifd_data.items():
      has_exif = True
      tag_info = piexif.TAGS.get(ifd_name, {}).get(tag_id, {})
      tag_name = tag_info.get("name", f"Unknown({tag_id})")

      if isinstance(value, bytes):
        if len(value) > 64:
          display_val = f"<バイナリデータ: {len(value)} bytes>"
        else:
          display_val = value.decode("utf-8", errors="ignore").strip("\x00")
      else:
        display_val = value

      print(f"[{ifd_name}] {tag_name}: {display_val}")

  if not has_exif:
    print("Exif情報は含まれていません。（削除済み、または元々なし）")


if __name__ == "__main__":
  # コマンドライン引数がちょうど1つ（スクリプト名を含めて2つ）かチェック
  if len(sys.argv) != 2:
    print(f"使い方: python3 {Path(sys.argv[0]).name} <画像ファイルパス>")
    sys.exit(1)

  show_exif(sys.argv[1])