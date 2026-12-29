"""配布用の .au2pkg.zip を 配布 フォルダに作る: panel\\build.bat dll の後に python build_release.py"""
import hashlib, pathlib, zipfile
VER = "1.9"
TAG = "1.9-zh"
ASSET = f"ColorGrading_v{TAG}.au2pkg.zip"          # GitHub では日本語のファイル名が崩れる
here = pathlib.Path(__file__).resolve().parent
assert f"カラーグレーディング v{VER}" in (here / "カラーグレーディング.anm2").read_text("utf-8"), "anm2 の版が違う"
dll = here / "panel/build/ColorGradePanel.aux2"
assert f"パネル v{VER}".encode("utf-16-le") in dll.read_bytes(), "DLL の版が違う"
crlf = lambda s: s.replace("\n", "\r\n")
package_ini = crlf(f"""[package]
id=ColorGrading
name=カラーグレーディング
information=カラーグレーディング v{VER} (zh-CN 简体中文版) by 10ri3N
file={ASSET}
uninstallSubFolderFile=0
""")
package_txt = crlf(f"""カラーグレーディング v{VER} (AviUtl2 用) - 简体中文版

動画の色を細かく調整するためのプラグインです。
原作: カラーグレーディング v{VER} by 10ri3N (MIT License)
簡体字中国語翻訳: gasdyueer

■ 必要なもの
  Windows 10 / 11 (64bit)、AviUtl ExEdit2 version 2.1.23 以降

■ 内容
  Plugin\\ColorGradePanel.aux2          パネル（プラグイン本体） / 面板插件
  Script\\カラーグレーディング.anm2      本体の効果スクリプト / 调色效果脚本
  Language\\zh.ColorGradePanel.aul2     面板界面简体中文
  Language\\zh.カラーグレーディング.aul2  效果与参数简体中文
  licenses\\                            ライセンス

■ 使い方
  1. タイムラインで動画を右クリック →「カラグレ画面へ切り替え」
     （中文界面: 右键视频 →「切换到调色画面」）
  2. 動画を選び、左下の「＋効果を追加」（中文界面: 「＋添加效果」）
  3. 丸いホイールをドラッグして色を変える
  4. 自动调色: 点击「自动调色」（原「自動で色を整える」），从 10 种预览中选择
  AviUtl2 の言語設定が「简体中文」なら、UI は自動的に中国語表示になります。

■ 注意
  大事なプロジェクトは、コピーを取ってから試してください
  4K の動画では、枝分かれしたノードと、ノイズ除去の「時間」は使えません

使い方の続き、制限、削除の方法: https://github.com/gasdyueer/ColorGrading
""")
out = here / "配布" / ASSET
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.writestr("package.ini", package_ini.encode("utf-8"))
    z.writestr("package.txt", package_txt.encode("utf-8"))
    z.write(dll, "Plugin/ColorGradePanel.aux2")
    z.write(here / "カラーグレーディング.anm2", "Script/カラーグレーディング.anm2")
    for lang in sorted((here / "Language").glob("*.aul2")):
        z.write(lang, f"Language/{lang.name}")
    z.write(here / "LICENSE", "licenses/LICENSE.txt")
    z.write(here / "panel/sdk/license.txt", "licenses/AviUtl2_SDK_license.txt")
sums = hashlib.sha256(out.read_bytes()).hexdigest() + "  " + ASSET + "\n"
(here / "配布" / "SHA256SUMS.txt").write_text(sums, encoding="utf-8", newline="\n")
print(out, out.stat().st_size, "bytes")
print(sums.strip())
