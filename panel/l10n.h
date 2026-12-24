#pragma once
// 表示文字列の翻訳 (Language\zh.ColorGradePanel.aul2 など)。セクション名はこのプラグインのファイル名
#include <string>
#include <initializer_list>
#include "sdk/config2.h"

// 現在の言語設定にある訳文を返す。無ければ元の文字列を返す
LPCWSTR Tr(LPCWSTR s);

// メニューの項目名。末尾のタブ以降 (ショートカット表示) は訳さずに残す
inline std::wstring TrLabel(const wchar_t* s) {
    if (!s) return std::wstring();
    const wchar_t* tab = s;
    while (*tab && *tab != L'\t') tab++;
    if (!*tab) return Tr(s);
    std::wstring r = Tr(std::wstring(s, tab - s).c_str());
    r.append(tab);
    return r;
}

// 表示する文字列だけを訳すメニュー / メッセージボックス
inline BOOL TrAppendMenu(HMENU m, UINT f, UINT_PTR id, LPCWSTR s) { return AppendMenuW(m, f, id, TrLabel(s).c_str()); }
inline BOOL TrInsertMenu(HMENU m, UINT at, UINT f, UINT_PTR id, LPCWSTR s) { return InsertMenuW(m, at, f, id, TrLabel(s).c_str()); }
inline int TrMessageBox(HWND h, LPCWSTR t, LPCWSTR c, UINT f) { return MessageBoxW(h, Tr(t), Tr(c), f); }

// ファイル選択のフィルタ文字列 (名前\0パターン\0...\0\0)。translate には渡せないので部品ごとに訳して組み立てる
inline std::wstring TrFilters(std::initializer_list<const wchar_t*> parts) {
    std::wstring r;
    for (auto p : parts) { r += Tr(p); r += L'\0'; }
    r += L'\0';
    return r;
}
