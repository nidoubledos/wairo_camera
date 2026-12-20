# 和色カメラ

カメラや写真に写った色を、日本の伝統色345色の中からいちばん近い色に言い当てるWebアプリです。

- 画面をタップした場所の色名・ローマ字・カラーコードを表示
- 写真と色名を1枚のカードにして保存・シェア
- 見つけた色は図鑑に集まり、全色のコンプリートを目指せます

写真や映像はブラウザの中だけで処理され、どこにも送信されません。図鑑の記録もその端末のブラウザにだけ保存されます。

## 使い方

`index.html` 1ファイルで動きます。https で配信すると、ブラウザのカメラ許可を経てライブカメラが使えます。

## 色のデータ

345色の一覧は `data/colors.tsv`（色名・ローマ字・カラーコード・出典）にもあります。

- [NIPPON COLORS](https://nipponcolors.com/) の250色（書籍『日本の伝統色 The Traditional Colors of Japan』PIE Books を元にした一覧）。データは [wsuzume/jpcolor](https://github.com/wsuzume/jpcolor) から
- Wikipedia「[日本の色の一覧](https://ja.wikipedia.org/wiki/日本の色の一覧)」から89色、英語版「[Traditional colors of Japan](https://en.wikipedia.org/wiki/Traditional_colors_of_Japan)」から6色。どちらも [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.ja) で、Wikipediaから取った色データもこの条件で再配布します。抜き出しには [twill3c/iro-koyomi](https://github.com/twill3c/iro-koyomi) の `palette.json` を使い、一部をWikipedia本文と照合しました

まとめ方:

- 同じ色名（「色」の有無、カタカナとひらがな、異体字・別表記を含む）は1色にまとめ、先に入っていたNIPPON COLORSの値を残しました。両方のWikipediaにある色は日本語版の値です
- 名前が違っても色の値がほぼ同じもの（色差1未満）は、先にあった方だけ残しました（乳白色・卯の花色→胡粉、若菜色→若苗色、金色→黄色）
- 外来語の色名（カーキ色）は入れていません
- どの出典も「近似色であり一例」で、同じ色名でも出典によって値がかなり違います

## しくみ

- 色の近さ: CIEDE2000 色差。図鑑に入るのは色差10以内のとき
- フォント: Shippori Mincho / Zen Kaku Gothic New（Google Fonts, SIL Open Font License）
